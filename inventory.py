"""Compare API workflows against local ComfyUI metadata."""
import argparse
import json
from pathlib import Path
from doctor import inspect

def check_inventory(workflow, metadata):
    issues = []
    if not isinstance(metadata, dict):
        raise ValueError("Expected object_info JSON object")
    for key, node in workflow.items():
        if not isinstance(node, dict):
            continue
        kind = node.get("class_type")
        if not isinstance(kind, str):
            continue
        if kind not in metadata:
            issues.append(f"{key}: unavailable node class {kind}")
            continue
        schema = metadata[kind].get("input", {})
        inputs = node.get("inputs", {})
        if not isinstance(inputs, dict):
            continue
        for group in ("required", "optional"):
            for name, spec in schema.get(group, {}).items():
                if name not in inputs:
                    if group == "required":
                        issues.append(f"{key}.{name}: required input missing")
                    continue
                value = inputs[name]
                if isinstance(spec, list) and spec and isinstance(spec[0], list) and isinstance(value, str):
                    if value not in spec[0]:
                        issues.append(f"{key}.{name}: unavailable option {value}")
    return issues

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workflow", type=Path)
    parser.add_argument("object_info", type=Path)
    args = parser.parse_args()
    try:
        workflow = json.loads(args.workflow.read_text(encoding="utf-8"))
        metadata = json.loads(args.object_info.read_text(encoding="utf-8"))
        issues = inspect(workflow)
        if isinstance(workflow, dict) and "nodes" not in workflow:
            issues.extend(check_inventory(workflow, metadata))
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print(f"Invalid input: {exc}")
        return 2
    for issue in issues:
        print(issue)
    if not issues:
        print("No issues detected")
    return int(bool(issues))

if __name__ == "__main__":
    raise SystemExit(main())
