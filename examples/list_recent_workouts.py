"""List recent workouts for the authorized athlete.

Requires an approved pilot account:
  GRAVRUN_MCP_URL       provided after pilot approval
  GRAVRUN_ACCESS_TOKEN  obtained via OAuth, never committed
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gravirun_mcp import GraviRunMCPClient


def main() -> None:
    client = GraviRunMCPClient()
    print(json.dumps(client.call_tool("list_recent_workouts", {"limit": 5}), indent=2))


if __name__ == "__main__":
    main()
