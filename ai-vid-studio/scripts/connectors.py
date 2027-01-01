"""Print local MCP configuration snippets without modifying client settings."""
import json
from pathlib import Path
import sys
import shutil

source = Path(__file__).resolve().parents[1] / "assets" / "servers.json"
servers = json.loads(source.read_text().replace("@HOME@", str(Path.home())))
if sys.argv[1:] not in (["codex"], ["gemini"]):
    raise SystemExit("Usage: python3 scripts/connectors.py codex|gemini")
available = {}
node = shutil.which("node")
if node:
    servers["nodetool_local"]["command"] = node
for name, server in servers.items():
    paths = [server["command"]] + [a for a in server.get("args", []) if a.startswith("/")]
    if not all(Path(p).is_file() for p in paths):
        print("Missing local server:", name, file=sys.stderr)
        continue
    available[name] = server
if sys.argv[1] == "gemini":
    for server in available.values():
        server.pop("startup_timeout_sec", None)
        if "tool_timeout_sec" in server:
            server["timeout"] = server.pop("tool_timeout_sec") * 1000
        if "enabled_tools" in server:
            server["includeTools"] = server.pop("enabled_tools")
    print(json.dumps({"mcpServers": available}, indent=2))
else:
    for name, server in available.items():
        print(f"[mcp_servers.{name}]")
        for key, value in server.items():
            if key != "env":
                print(f"{key} = {json.dumps(value)}")
        if "env" in server:
            print(f"[mcp_servers.{name}.env]")
            for key, value in server["env"].items():
                print(f"{key} = {json.dumps(value)}")
