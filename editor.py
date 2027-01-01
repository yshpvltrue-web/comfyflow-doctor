"""Structural validation of classic ComfyUI editor exports."""
def inspect_editor(data):
    if not isinstance(data, dict) or not isinstance(data.get("nodes"), list) or not isinstance(data.get("links"), list):
        return ["Expected editor workflow with nodes and links arrays"]
    issues = []
    ids = set()
    for node in data["nodes"]:
        if not isinstance(node, dict) or type(node.get("id")) not in (int, str):
            issues.append("Invalid node ID")
            continue
        key = str(node["id"])
        if key in ids:
            issues.append(f"Duplicate node ID {key}")
        ids.add(key)
        if not isinstance(node.get("type"), str):
            issues.append(f"{key}: missing node type")
    links = set()
    for link in data["links"]:
        if not isinstance(link, list) or len(link) < 5 or type(link[0]) not in (int, str):
            issues.append("Invalid classic link record")
            continue
        key = str(link[0])
        if key in links:
            issues.append(f"Duplicate link ID {key}")
        links.add(key)
        for endpoint in (link[1], link[3]):
            if str(endpoint) not in ids:
                issues.append(f"Link {key}: missing endpoint {endpoint}")
        for slot in (link[2], link[4]):
            if type(slot) is not int or slot < 0:
                issues.append(f"Link {key}: invalid slot")
    return issues
