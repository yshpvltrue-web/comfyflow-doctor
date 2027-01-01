# Workflow Passport

A small dependency manifest for sharing compatibility requirements separately from a ComfyUI API workflow.

Export: `python passport.py export workflow.json object_info.json > passport.json`

Check on the destination machine: `python passport.py check passport.json destination_object_info.json`

The manifest includes node class names and recognized model selectors verified against source metadata. It excludes free-text prompts, images, graph topology and arbitrary input values. Model names and node class names can themselves be sensitive; review before sharing. It does not hash model files, verify model versions, guarantee compatibility or capture all custom selectors. Missing source metadata may result in incomplete model coverage. This is a compatibility aid, not a privacy guarantee.

Use case: a creator can send a dependency manifest to a collaborator before sharing the full workflow.
