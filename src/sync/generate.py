import json
import re
import keyword
from pathlib import Path


# -------------------------
# Helpers
# -------------------------
def to_python_identifier(name: str) -> str:
    """Convert OpenAPI names (camelCase, kebab-case, PascalCase) into valid Python snake_case identifiers."""
    if not name:
        name = "unnamed"
    name = re.sub(r"[-\s]", "_", name)
    name = re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()
    name = re.sub(r"[^0-9a-zA-Z_]", "_", name)
    if re.match(r"^[0-9]", name):
        name = "_" + name
    return name


def sanitize_param(name: str):
    """Return tuple (python_safe_name, original_name)"""
    return to_python_identifier(name), name


# -------------------------
# Load OpenAPI spec
# -------------------------
def load_spec(path):
    path_obj = Path(path)
    if not path_obj.exists():
        raise FileNotFoundError(f"{path} does not exist")
    ext = path_obj.suffix.lower()
    if ext in [".yaml", ".yml"]:
        import yaml

        with open(path, "r") as f:
            return yaml.safe_load(f)
    elif ext == ".json":
        with open(path, "r") as f:
            return json.load(f)
    else:
        raise ValueError("Unsupported file format. Use .yaml, .yml, or .json")


# -------------------------
# Resolve $ref in schemas
# -------------------------
def resolve_schema(schema, root, seen=None):
    if not schema:
        return None
    if seen is None:
        seen = set()
    if "$ref" in schema:
        ref_path = schema["$ref"].strip("#/").split("/")
        ref_key = "/".join(ref_path)
        if ref_key in seen:
            return None
        seen.add(ref_key)
        ref_schema = root
        for part in ref_path:
            ref_schema = ref_schema.get(part, {})
        return resolve_schema(ref_schema, root, seen)
    schema_type = schema.get("type")
    if schema_type == "object":
        return {
            k: resolve_schema(v, root, seen)
            for k, v in schema.get("properties", {}).items()
        }
    if schema_type == "array":
        return [resolve_schema(schema.get("items", {}), root, seen)]
    if "example" in schema:
        return schema["example"]
    if "enum" in schema:
        return schema["enum"][0]
    if schema_type == "string":
        return "string"
    if schema_type == "integer":
        return 0
    if schema_type == "number":
        return 0.0
    if schema_type == "boolean":
        return True
    return None


# -------------------------
# Extract example from requestBody
# -------------------------
def extract_example(request_body, root):
    if not request_body:
        return ""
    content = request_body.get("content", {}).get("application/json", {})
    schema = content.get("schema", {})
    example = content.get("example")
    example_obj = example or resolve_schema(schema, root)
    if example_obj is None:
        return ""
    return json.dumps(example_obj, indent=4)


# -------------------------
# Path utilities
# -------------------------
def build_path_tree(paths):
    tree = {}
    for path, methods in paths.items():
        parts = [p for p in path.strip("/").split("/")]
        node = tree
        for part in parts:
            if part.startswith("{") and part.endswith("}"):
                var_name = part.strip("{}")
                key = f"by_{to_python_identifier(var_name)}"
            else:
                key = part
            node = node.setdefault(key, {})
        node["_methods"] = methods
    return tree


def add_raw_paths(paths):
    for path, methods in paths.items():
        for m in methods.values():
            m["x-path"] = path


def get_path_params(method_details):
    """Return list of tuples (name, required) for path parameters."""
    params = method_details.get("parameters", [])
    return [
        (p["name"], True) for p in params if p["in"] == "path"
    ]  # path params are always required


def get_query_params(method_details):
    """Return list of tuples (name, required) for query parameters."""
    params = method_details.get("parameters", [])
    return [(p["name"], p.get("required", False)) for p in params if p["in"] == "query"]


# -------------------------
# Generate Python class code recursively
# -------------------------
def generate_class_code(tree, root, indent=0):
    code = []
    ind = " " * (indent * 4)
    if indent == 0:
        code.append(f"{ind}class service:")
        code.append(f"{ind}    BASE_PATH = '{root['x-client-base']}'")
    else:
        code.append(f"{ind}class {tree.get('_name','unnamed')}:")
    if not tree:
        code.append(f"{ind}    pass")

    for key, value in tree.items():
        if key == "_methods":
            for method, details in value.items():
                summary = details.get("summary", "").strip()
                http_verb = method.lower()
                summary_clean = to_python_identifier(summary) if summary else ""
                func_name = (
                    f"{http_verb}_{summary_clean}"
                    if summary_clean and summary_clean != http_verb
                    else http_verb
                )
                # Ensure function name is not a Python keyword
                if keyword.iskeyword(func_name):
                    func_name += "_"

                example_data = extract_example(details.get("requestBody"), root)
                path_params = get_path_params(details)
                query_params = get_query_params(details)

                python_path_params = [
                    (sanitize_param(p[0])[0], sanitize_param(p[0])[1], p[1])
                    for p in path_params
                ]
                python_query_params = [
                    (sanitize_param(p[0])[0], sanitize_param(p[0])[1], p[1])
                    for p in query_params
                ]

                # -------------------
                # Construct method signature safely
                # -------------------
                required_params = [py_name for py_name, _, _ in python_path_params]
                required_params += [
                    py_name for py_name, _, req in python_query_params if req
                ]

                optional_params = [
                    f"{py_name}=None"
                    for py_name, _, req in python_query_params
                    if not req
                ]

                all_params = (
                    ["client"] + required_params + optional_params + ["data=None"]
                )
                params_sig_str = ", ".join(all_params)

                method_indent = " " * ((indent + 1) * 4)
                code.append(f"{method_indent}@staticmethod")
                code.append(
                    f"{method_indent}async def {func_name}({params_sig_str}) -> dict:"
                )

                # docstring
                doc_lines = [f'{method.upper()} {details.get("x-path","")}']
                if summary:
                    doc_lines.append(f"Summary: {summary}")
                if python_path_params:
                    doc_lines.append(
                        "Path params: "
                        + ", ".join(
                            f"{orig_name} (required)"
                            for _, orig_name, _ in python_path_params
                        )
                    )
                if python_query_params:
                    doc_lines.append(
                        "Query params: "
                        + ", ".join(
                            f"{orig_name} ({'required' if required else 'optional'})"
                            for _, orig_name, required in python_query_params
                        )
                    )
                docstring = "\n".join(
                    [f"{method_indent}    {line}" for line in doc_lines]
                )
                code.append(
                    f'{method_indent}    """\n{docstring}\n{method_indent}    """'
                )

                # URL formatting
                if python_path_params:
                    code.append(f"{method_indent}    path_params = {{")
                    for py_name, orig_name, _ in python_path_params:
                        code.append(f"{method_indent}        '{orig_name}': {py_name},")
                    code.append(f"{method_indent}    }}")
                    code.append(
                        f"{method_indent}    url = (service.BASE_PATH + '{details.get('x-path','')}').format(**path_params)"
                    )
                else:
                    code.append(
                        f"{method_indent}    url = service.BASE_PATH + '{details.get('x-path','')}'"
                    )

                # query params
                if python_query_params:
                    code.append(f"{method_indent}    query_params = {{")
                    for py_name, orig_name, _ in python_query_params:
                        code.append(f"{method_indent}        '{orig_name}': {py_name},")
                    code.append(f"{method_indent}    }}")
                    code.append(
                        f"{method_indent}    # Remove optional query params with None"
                    )
                    code.append(
                        f"{method_indent}    query_params = {{k: v for k, v in query_params.items() if v is not None}} or None"
                    )
                    # runtime check for required query params
                    for py_name, orig_name, required in python_query_params:
                        if required:
                            code.append(f"{method_indent}    if {py_name} is None:")
                            code.append(
                                f"{method_indent}        raise ValueError('Query parameter \"{orig_name}\" is required')"
                            )
                else:
                    code.append(f"{method_indent}    query_params = None")

                # HTTP request
                code.append(f"{method_indent}    return await client.request(")
                code.append(
                    f"{method_indent}        '{method.upper()}', url, json=data, params=query_params,"
                )
                code.append(f"{method_indent}    )")

                # Example request body
                if example_data:
                    code.append(f"{method_indent}    # Example request body:")
                    for line in example_data.splitlines():
                        code.append(f"{method_indent}    # {line}")

                code.append("")  # blank line
        else:
            if isinstance(value, dict):
                value["_name"] = to_python_identifier(key)
                code += generate_class_code(value, root, indent + 1)

    return code


# -------------------------
# Main generator
# -------------------------
def generate_client(spec_path, output_path):
    spec = load_spec(spec_path)
    paths = spec.get("paths", {})
    add_raw_paths(paths)
    tree = build_path_tree(paths)

    # Determine client base from filename
    base_name = Path(output_path).stem
    spec["x-client-base"] = "/" + base_name.replace("_", "-")

    code_lines = generate_class_code(tree, spec)
    with open(output_path, "w") as f:
        f.write("\n".join(code_lines))
    print(f"Client generated at {output_path}")


# -------------------------
# CLI
# -------------------------
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 3:
        print("Usage: python generate_client.py <spec-file.json|.yaml> <service.py>")
        sys.exit(1)

    spec_path = sys.argv[1]
    service_file = sys.argv[2]
    generate_client(spec_path, service_file)
