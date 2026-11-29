import json

# Decisive condition status code for creating a valid item
CREATED_STATUS = 201


def handle_items_request(method, path, body=None, store=None):
    """Handle local /items HTTP requests against an injected in-memory store."""
    if store is None:
        store = []

    if path != "/items":
        return {"status": 404, "body": {"error": "not_found"}}

    method_upper = method.upper()

    if method_upper == "GET":
        return {"status": 200, "body": {"items": list(store)}}

    if method_upper == "POST":
        if not body:
            return {"status": 400, "body": {"error": "empty_body"}}
        try:
            payload = json.loads(body)
        except json.JSONDecodeError:
            return {"status": 400, "body": {"error": "malformed_json"}}
        if not isinstance(payload, dict) or "name" not in payload:
            return {"status": 400, "body": {"error": "invalid_item"}}
        item = {"id": len(store) + 1, "name": payload["name"]}
        store.append(item)
        return {"status": CREATED_STATUS, "body": {"item": item}}

    return {"status": 405, "body": {"error": "method_not_allowed"}}


def run_demo():
    store = []
    return [
        handle_items_request("POST", "/items", body='{"name": "notebook"}', store=store),
        handle_items_request("GET", "/items", store=store),
        handle_items_request("POST", "/items", body="{bad-json", store=store),
        handle_items_request("DELETE", "/items", store=store),
    ]


if __name__ == "__main__":
    print(json.dumps(run_demo(), indent=2))
