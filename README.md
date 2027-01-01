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

- Optional local model inventory checks.
- Node schema validation using ComfyUI object metadata.
- Support for editor-format workflow exports.

Contributions and reproducible bug reports are welcome.
