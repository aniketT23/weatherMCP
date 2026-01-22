import json
import subprocess
import time

proc = subprocess.Popen(
    ["fastmcp", "run", "server.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

time.sleep(1)  # let server start

def send(msg):
    proc.stdin.write(json.dumps(msg) + "\n")
    proc.stdin.flush()

# REQUIRED handshake
send({
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {}
    }
})

send({
    "jsonrpc": "2.0",
    "method": "initialized",
    "params": {}
})

# Call tool
send({
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/call",
    "params": {
        "name": "get_weather_alert_types",
        "arguments": {}
    }
})

# Read output
for _ in range(5):
    print(proc.stdout.readline())
