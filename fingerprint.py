"""Compare model contents locally without uploading model files."""
import argparse
import hashlib
import json
from pathlib import Path

def fingerprint(path):
    digest = hashlib.sha256()
    size = 0
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
            size += len(chunk)
    return {"sha256": digest.hexdigest(), "bytes": size}

def compare(expected, actual):
    return expected["sha256"] == actual["sha256"] and expected["bytes"] == actual["bytes"]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--against", type=Path, help="Previously exported fingerprint JSON")
    args = parser.parse_args()
    try:
        actual = fingerprint(args.model)
        if args.against:
            expected = json.loads(args.against.read_text(encoding="utf-8"))
            match = compare(expected, actual)
            print("Model bytes match" if match else "Model content differs")
            return int(not match)
        print(json.dumps(actual, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Cannot verify model: {exc}", file=__import__("sys").stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
