# ComfyFlow Doctor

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

- Support for editor-format workflow exports.

Contributions and reproducible bug reports are welcome.

## Local inventory diagnostics

With ComfyUI running locally, open http://127.0.0.1:8188/object_info in your browser and save the JSON as object_info.json. Then run:

```sh
python inventory.py workflow.json object_info.json
```

This checks unavailable node classes, missing required inputs and unavailable enumerated options (including model names exposed by loaders). It does not scan model files directly or validate every runtime constraint. Metadata reflects the instance that exported it. No network access is required by the CLI itself.
