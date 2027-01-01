"""Create and compare minimal dependency manifests without exporting prompts."""
import argparse
import json
from pathlib import Path

def build_passport(workflow, metadata, revisions=None):
    if not isinstance(workflow, dict) or not workflow or "nodes" in workflow:
        raise ValueError("Expected API-format workflow")
    classes = set()
    options = set()
    for node in workflow.values():
        if not isinstance(node, dict) or not isinstance(node.get("class_type"), str):
            raise ValueError("Invalid node")
        kind = node["class_type"]
        classes.add(kind)
        inputs = node.get("inputs", {})
        schema = metadata.get(kind, {}).get("input", {})
        for group in ("required", "optional"):
            for name, spec in schema.get(group, {}).items():
                value = inputs.get(name)
                # Only capture explicitly enumerated model-like fields, never free text.
                if name not in {"ckpt_name", "vae_name", "lora_name", "unet_name", "clip_name", "control_net_name", "model_name"}:
                    continue
                if isinstance(value, str) and isinstance(spec, list) and spec and isinstance(spec[0], list) and value in spec[0]:
                    options.add((kind, name, value))
    result = {"version": 1, "classes": sorted(classes), "models": [list(x) for x in sorted(options)]}
    if revisions is not None:
        result["revisions"] = {kind: revision(revisions[kind]) for kind in sorted(classes) if kind in revisions}
    return result

def revision(value):
    import re
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-fA-F]{40}|[0-9a-fA-F]{64}", value):
        raise ValueError("Expected full Git commit hash")
    return value.lower()

def compare_passport(passport, metadata, revisions=None):
    if passport.get("version") != 1:
        raise ValueError("Unsupported passport version")
    issues = [f"Unavailable node: {kind}" for kind in passport["classes"] if kind not in metadata]
    for kind, expected in sorted(passport.get("revisions", {}).items()):
        if kind not in metadata:
            continue
        actual = (revisions or {}).get(kind)
        if actual is None:
            issues.append(f"Revision unverified: {kind}")
        elif revision(actual) != revision(expected):
            issues.append(f"Commit mismatch: {kind} (expected {expected}, found {actual})")
    for kind, name, value in passport["models"]:
        if kind in metadata:
            schema = metadata[kind].get("input", {})
            spec = schema.get("required", {}).get(name, schema.get("optional", {}).get(name))
            if not isinstance(spec, list) or not spec or not isinstance(spec[0], list):
                issues.append(f"Cannot verify {kind}.{name}")
            elif value not in spec[0]:
                issues.append(f"Unavailable model: {kind}.{name}: {value}")
    return issues

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["export", "check"])
    parser.add_argument("source", type=Path)
    parser.add_argument("metadata", type=Path)
    parser.add_argument("--revisions", type=Path, help="JSON mapping node classes to full Git commit hashes")
    args = parser.parse_args()
    try:
        source = json.loads(args.source.read_text(encoding="utf-8"))
        metadata = json.loads(args.metadata.read_text(encoding="utf-8"))
        revisions = json.loads(args.revisions.read_text(encoding="utf-8")) if args.revisions else None
        if args.mode == "export":
            print(json.dumps(build_passport(source, metadata, revisions), indent=2, ensure_ascii=True))
            return 0
        issues = compare_passport(source, metadata, revisions)
        print("\n".join(issues) or "No recorded dependency mismatch detected")
        return int(bool(issues))
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as exc:
        print(f"Invalid input: {exc}", file=__import__("sys").stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
