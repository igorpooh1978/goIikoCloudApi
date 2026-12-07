#!/usr/bin/env python3
"""Generate the SDK or compare its baseline against the public iikoCloud contract."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = "https://api-ru.iiko.services/api-docs/docs"
GENERATOR = "github.com/oapi-codegen/oapi-codegen/v2/cmd/oapi-codegen@v2.9.0"
BASELINE = ROOT / "docs" / "contract.json"
METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}
PROSE = {"description", "summary", "example", "examples", "externalDocs", "title", "x-logo"}
MEMBER_MAPS = {"properties", "schemas", "paths", "responses", "x-webhooks", "mapping"}


def contract_node(value, member_map=False):
    """Keep the wire contract and omit iiko's prose and sample values."""
    if isinstance(value, dict):
        return {
            key: contract_node(item, not member_map and key in MEMBER_MAPS)
            for key, item in value.items()
            if member_map or key not in PROSE
        }
    if isinstance(value, list):
        return [contract_node(item) for item in value]
    return value


def fingerprint(value):
    canonical = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


def load_contract(source):
    if source:
        spec = json.loads(source.read_text(encoding="utf-8-sig"))
    else:
        with urllib.request.urlopen(UPSTREAM, timeout=60) as response:
            spec = json.load(response)
    if not spec["openapi"].startswith("3.0.") or not spec["paths"] or not spec["components"]["schemas"]:
        raise ValueError("unexpected iikoCloud OpenAPI format")
    return spec


def operation_name(path, method, operations):
    parts = re.findall(r"[a-zA-Z0-9]+", path.removeprefix("/api/"))
    if parts[0].isdigit():
        parts[0] = "v" + parts[0]
    name = "".join(part[:1].upper() + part[1:] for part in parts)
    if method != "post" and "post" in operations:
        name += method.title()
    return name


def snapshot(spec):
    operations = {}
    seen = set()
    for path, path_item in sorted(spec["paths"].items()):
        for method, operation in sorted(path_item.items()):
            if method not in METHODS:
                continue
            name = operation_name(path, method, path_item)
            if name in seen:
                raise ValueError("duplicate Go operation name: " + name)
            seen.add(name)
            operations[method.upper() + " " + path] = {
                "go": name,
                "tags": operation.get("tags", []),
                "deprecated": operation.get("deprecated", False),
                "sha256": fingerprint({
                    "pathParameters": contract_node(path_item.get("parameters", [])),
                    "operation": contract_node(operation),
                }),
            }
    schemas = spec["components"]["schemas"]
    return {
        "source": UPSTREAM,
        "openapi": spec["openapi"],
        "operations": operations,
        "schemas": {name: fingerprint(contract_node(schema)) for name, schema in schemas.items()},
        "webhooks": {
            name: fingerprint(contract_node(schema))
            for name, schema in spec.get("x-webhooks", {}).items()
        },
    }


def schema_comment(schema):
    """Annotate inline properties while leaving reference objects intact."""
    if not isinstance(schema, dict) or "$ref" in schema:
        return
    # The upstream document contains a few human-readable spellings in type.
    shorthand = {
        "bool": {"type": "boolean"},
        "int": {"type": "integer"},
        "float": {"type": "number", "format": "float"},
        "uuid": {"type": "string", "format": "uuid"},
        "enum": {"type": "string"},
        "Array of strings <uuid>": {"type": "array", "items": {"type": "string", "format": "uuid"}},
        "integer <int32>": {"type": "integer", "format": "int32"},
        "integer <int64>": {"type": "integer", "format": "int64"},
    }
    value_type = schema.get("type", "")
    if value_type in shorthand:
        schema.update(shorthand[value_type])
    elif value_type.startswith("constant string '") and value_type.endswith("'"):
        schema.update(type="string", enum=[value_type.removeprefix("constant string '")[:-1]])
    required = set(schema.get("required", []))
    for name, field in schema.get("properties", {}).items():
        if "$ref" not in field:
            presence = "Required" if name in required else "Optional"
            nullability = " Accepts null." if field.get("nullable", False) else ""
            field["description"] = f"{presence} JSON field {name}.{nullability}"
        schema_comment(field)
    for name in ("items", "additionalProperties"):
        schema_comment(schema.get(name))
    for name in ("allOf", "anyOf", "oneOf"):
        for member in schema.get(name, []):
            schema_comment(member)


def prepare(spec, state):
    clean = contract_node(spec)
    clean["info"]["title"] = "iikoCloud API"
    for schema in clean["components"]["schemas"].values():
        schema_comment(schema)
    for route, entry in state["operations"].items():
        method, path = route.split(" ", 1)
        operation = clean["paths"][path][method.lower()]
        operation["operationId"] = entry["go"]
        operation["summary"] = route
        operation["parameters"] = [
            param for param in operation.get("parameters", [])
            if (param.get("in"), param.get("name", "").lower()) != ("header", "authorization")
        ]
        for param in operation["parameters"]:
            if param.get("name") == "Timeout" and param.get("in") == "header":
                param["description"] = "Optional iikoCloud request timeout in seconds."
        for media in operation.get("requestBody", {}).get("content", {}).values():
            schema_comment(media.get("schema"))
        for response in operation["responses"].values():
            if "$ref" not in response:
                response["description"] = "HTTP response."
            for media in response.get("content", {}).values():
                schema_comment(media.get("schema"))
    return clean


def write_index(spec, state):
    groups = {}
    for route, entry in state["operations"].items():
        groups.setdefault(next(iter(entry["tags"]), "Other"), []).append((route, entry))
    lines = [
        "# Операции iikoCloud SDK",
        "",
        f'Операций: {len(state["operations"])}. Схем: {len(state["schemas"])}. '
        f'Типов событий вебхуков: {len(state["webhooks"])}.',
        "",
        "Вызывайте эти методы на результате `Connect`. `Timeout` — необязательный заголовок iiko в секундах.",
        "Ниже — наличие тела, обязательные и необязательные поля верхнего уровня по OpenAPI, а также статусы успеха. "
        "Вложенные поля, ограничения и варианты смотрите в Go-типах и OpenAPI.",
        "",
    ]
    for tag, rows in sorted(groups.items(), key=lambda pair: pair[0].lower()):
        lines.extend([f"## {tag}", "", "| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |",
                      "| --- | --- | --- | --- | --- | --- |"])
        for route, entry in rows:
            method, path = route.split(" ", 1)
            operation = spec["paths"][path][method.lower()]
            body = operation.get("requestBody", {})
            schema = body.get("content", {}).get("application/json", {}).get("schema", {})
            required, properties = schema_fields(schema, spec)
            optional_label = format_fields(properties - required)
            required_label = format_fields(required)
            body_label = ("обязательно" if body.get("required") else "необязательно") if body else "—"
            if entry["deprecated"]:
                body_label += " · deprecated"
            success = ", ".join(code for code in sorted(operation["responses"]) if code.startswith("2"))
            name = entry["go"] + "WithResponse"
            lines.append(f"| `{route}` | `{name}` | {body_label} | {required_label} | {optional_label} | {success} |")
        lines.append("")
    (ROOT / "docs" / "operations.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def schema_fields(schema, spec):
    if "$ref" in schema:
        schema = spec["components"]["schemas"][schema["$ref"].split("/")[-1]]
    required = set(schema.get("required", []))
    properties = set(schema.get("properties", {}))
    for member in schema.get("allOf", []):
        member_required, member_properties = schema_fields(member, spec)
        required.update(member_required)
        properties.update(member_properties)
    return required, properties


def format_fields(fields):
    return ", ".join(f"`{field}`" for field in sorted(fields)) or "—"


def generate(spec, state):
    with tempfile.TemporaryDirectory() as work:
        normalized = Path(work) / "openapi.json"
        normalized.write_text(json.dumps(prepare(spec, state), sort_keys=True), encoding="utf-8")
        generated = Path(work) / "api.gen.go"
        subprocess.run(["go", "run", GENERATOR, "-config", "tools/codegen.yaml",
                        "-o", str(generated), str(normalized)], cwd=ROOT, check=True)
        code = generated.read_text(encoding="utf-8")
        methods = set(re.findall(r"^func \(c \*ClientWithResponses\) (\w+)WithResponse\(", code, re.M))
        missing = {entry["go"] for entry in state["operations"].values()} - methods
        if missing:
            raise ValueError("missing generated operations: " + ", ".join(sorted(missing)))
        (ROOT / "api.gen.go").write_bytes(generated.read_bytes())
    write_index(spec, state)
    BASELINE.write_text(json.dumps(state, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                        encoding="utf-8", newline="\n")


def compare(state):
    previous = json.loads(BASELINE.read_text(encoding="utf-8"))
    changed = False
    if previous["openapi"] != state["openapi"]:
        print(f'OpenAPI version: {previous["openapi"]} -> {state["openapi"]}')
        changed = True
    for kind in ("operations", "schemas", "webhooks"):
        old, new = previous[kind], state[kind]
        for name in sorted(new.keys() - old.keys()):
            print(f"+ {kind}: {name}")
            changed = True
        for name in sorted(old.keys() - new.keys()):
            print(f"- {kind}: {name}")
            changed = True
        for name in sorted(old.keys() & new.keys()):
            if old[name] != new[name]:
                print(f"~ {kind}: {name}")
                changed = True
    if not changed:
        print(f'No contract changes ({len(state["operations"])} operations, '
              f'{len(state["schemas"])} schemas, {len(state["webhooks"])} webhooks).')
    return int(changed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["generate", "check"])
    parser.add_argument("--spec", type=Path, help="use a local copy of the upstream OpenAPI JSON")
    args = parser.parse_args()
    try:
        spec = load_contract(args.spec)
        state = snapshot(spec)
        if args.command == "check":
            return compare(state)
        generate(spec, state)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as err:
        print(f"cannot {args.command} iikoCloud contract: {err}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
