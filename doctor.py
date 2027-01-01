"""Validate ComfyUI API-format workflows offline."""
import argparse
import json
from pathlib import Path
from collections import deque

def inspect(workflow):
    if not isinstance(workflow, dict) or not workflow:
        return ["Expected a non-empty API workflow object"]
    if "nodes" in workflow:
        return ["Export in API format first"]
    issues = []
    edges = {key: [] for key in workflow}
    for key, node in workflow.items():
        if not isinstance(node, dict):
            issues.append(f"{key}: invalid node")
            continue
        if not isinstance(node.get("class_type"), str) or not node["class_type"]:
            issues.append(f"{key}: missing class_type")
        inputs = node.get("inputs")
        if not isinstance(inputs, dict):
            issues.append(f"{key}: invalid inputs")
            continue
        for name, value in inputs.items():
            if isinstance(value, list) and len(value) == 2 and isinstance(value[0], str) and type(value[1]) is int:
                source, slot = value
                if source not in workflow:
                    issues.append(f"{key}.{name}: missing source {source}")
                else:
                    edges[key].append(source)
                if slot < 0:
                    issues.append(f"{key}.{name}: negative output index")
    dependents = {key: [] for key in edges}
    degree = {key: len(sources) for key, sources in edges.items()}
    for key, sources in edges.items():
        for source in sources:
            dependents[source].append(key)
    queue = deque(key for key in degree if degree[key] == 0)
    visited = 0
    while queue:
        key = queue.popleft()
        visited += 1
        for target in dependents[key]:
            degree[target] -= 1
            if degree[target] == 0:
                queue.append(target)
    if visited != len(edges):
        issues.append("Dependency cycle detected")
    return issues

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workflow", type=Path)
    args = parser.parse_args()
    try:
        issues = inspect(json.loads(args.workflow.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        print(f"Cannot read workflow: {exc}")
        return 2
    for issue in issues:
        print(issue)
    if not issues:
        print("No structural issues detected")
    return int(bool(issues))

if __name__ == "__main__":
    raise SystemExit(main())
