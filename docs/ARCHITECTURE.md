# Architecture

```text
Garmin wearable
  -> Garmin Connect
  -> Garmin OAuth 2.0 consent (athlete authorizes their own account)
  -> GraviRun hosted service
  -> GraviRun MCP server (Streamable HTTP over HTTPS, not stdio)
  -> Google sign-in + OAuth 2.0 consent, scoped per athlete and agent
  -> AI agent (Muse / ChatGPT / Grok as a prospective client)
```

Implementation details of the hosted service are not part of this
public repo. This repo contains only a client, examples, tool names
and integration docs.

Design rules that matter for agents:

- Access is scoped to one athlete and granted per agent. Connecting a
  data source and authorizing an agent are separate decisions.
- Agents discover tools with `tools/list` after authorization. Tool
  visibility follows granted scopes.
- Reports separate recorded measurements from interpretation and state
  missing data and limitations.
- The server returns authorized results. It does not expose backend
  code, analytical algorithms, or prompts.
- Garmin data is not used for AI model training, testing, or evaluation.
