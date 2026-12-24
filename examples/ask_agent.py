"""The shape of an agent conversation, not a model call.

An MCP client such as Muse, ChatGPT, or prospectively Grok discovers
tools, calls the granted ones, and answers from authorized results.
This example prints the tool surface your grant actually allows.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gravirun_mcp import GraviRunMCPClient


def main() -> None:
    client = GraviRunMCPClient()
    for tool in client.list_tools():
        print(tool["name"], "-", (tool.get("description") or "").splitlines()[0] if tool.get("description") else "")


if __name__ == "__main__":
    main()
