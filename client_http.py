import requests

URL = "http://127.0.0.1:8000/mcp"

headers = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream"
}

def dump(resp, label):
    print(f"\n--- {label} ---")
    print("status:", resp.status_code)
    print("content-type:", resp.headers.get("content-type"))
    print("body:")
    print(resp.text)

# 1️⃣ initialize
init = requests.post(
    URL,
    headers=headers,
    json={
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {
                "name": "python-client",
                "version": "1.0.0"
            }
        }
    }
)

dump(init, "INITIALIZE")

# 2️⃣ initialized
initialized = requests.post(
    URL,
    headers=headers,
    json={
        "jsonrpc": "2.0",
        "method": "initialized",
        "params": {}
    }
)

dump(initialized, "INITIALIZED")

# 3️⃣ tools/call
call = requests.post(
    URL,
    headers=headers,
    json={
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/call",
        "params": {
            "name": "get_weather_alert_types",
            "arguments": {}
        }
    }
)

dump(call, "TOOLS CALL")
