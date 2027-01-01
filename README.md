# ComfyFlow Doctor

**Check dependencies before sharing or running a workflow.**

Workflow Passport separates recorded model and node requirements from the creative graph. Share a small compatibility manifest rather than the full workflow. See [the passport guide](docs/passport.md) for commands, privacy limitations and coverage.

An early-stage, dependency-free Python CLI for offline structural diagnostics of ComfyUI API-format workflows.

## Usage

Export your workflow in API format and run:

```sh
python doctor.py workflow.json
python -m unittest -v
```

Requires Python 3.9+. Exit codes: 0 no detected structural issues; 1 issues found; 2 unreadable or malformed JSON.

Checks missing source nodes, negative output indices, malformed nodes and dependency cycles. It does not yet verify installed custom nodes, model availability, output types or runtime compatibility. Two-element input arrays matching the API link convention are treated as links.

## Roadmap

- Expand editor validation to newer link schemas and subgraphs.

Contributions and reproducible bug reports are welcome.

## Local inventory diagnostics

With ComfyUI running locally, open http://127.0.0.1:8188/object_info in your browser and save the JSON as object_info.json. Then run:

```sh
python inventory.py workflow.json object_info.json
```

This checks unavailable node classes, missing required inputs and unavailable enumerated options (including model names exposed by loaders). It does not scan model files directly or validate every runtime constraint. Metadata reflects the instance that exported it. No network access is required by the CLI itself.

## Desktop interface

Run `python gui.py` with Python and Tk installed (some Linux distributions require python3-tk). Choose a workflow JSON and optionally local object_info metadata. Classic editor exports with array-based links are supported for structural checks; newer link schemas and subgraphs are not yet supported. Inventory checks require API format. No installer is currently provided.

## Project status

Early-stage software seeking real-world feedback. See CONTRIBUTING.md for reporting issues and contributing tests.

## Verify exact model contents

Export a SHA-256 fingerprint with `python fingerprint.py model.safetensors > model-fingerprint.json`. On another machine run `python fingerprint.py local-model.safetensors --against model-fingerprint.json`. This detects same-name files with different bytes, uses bounded memory and does not transmit model data or include paths in the fingerprint. This is a separate manual check, not yet integrated into Passport. Matching model bytes alone does not guarantee identical generation results.
