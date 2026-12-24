"""Minimal Streamable HTTP MCP client (JSON-RPC over HTTPS).

Client-side only. The MCP URL is provided to an approved pilot account;
do not guess endpoints. The access token comes from the OAuth flow in
auth.py and must never be committed to git.
"""
from __future__ import annotations

import json
import os
import urllib.request


class GraviRunMCPClient:
    def __init__(self, mcp_url: str | None = None, access_token: str | None = None):
        self.mcp_url = mcp_url or os.environ["GRAVRUN_MCP_URL"]
        self.access_token = access_token or os.environ["GRAVRUN_ACCESS_TOKEN"]
        self._id = 0

    def _call(self, method: str, params: dict | None = None) -> dict:
        self._id += 1
        body = json.dumps(
            {"jsonrpc": "2.0", "id": self._id, "method": method, "params": params or {}}
        ).encode()
        req = urllib.request.Request(
            self.mcp_url,
            data=body,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json, text/event-stream",
                "Authorization": f"Bearer {self.access_token}",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = resp.read().decode()
        # Streamable HTTP may answer as JSON or as an SSE stream.
        for line in payload.splitlines():
            if line.startswith("data:"):
                payload = line[5:].strip()
                break
        result = json.loads(payload)
        if "error" in result:
            raise RuntimeError(result["error"])
        return result.get("result", {})

    def list_tools(self) -> list[dict]:
        return self._call("tools/list").get("tools", [])

    def call_tool(self, name: str, arguments: dict | None = None) -> dict:
        return self._call("tools/call", {"name": name, "arguments": arguments or {}})
