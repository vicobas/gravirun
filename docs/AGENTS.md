# Connecting an agent

Start at https://gravirun.com/agents. That page is the source of truth
for the current pilot flow.

1. The athlete requests a pilot slot and signs in with a Google account
   with a verified Gmail address. Approval is manual. A pending
   application does not reserve a slot.
2. After approval, the athlete connects Garmin and confirms a run has
   imported.
3. GraviRun provides the MCP URL for the approved account. Read its
   protected-resource and authorization-server metadata. Use OAuth
   authorization code with PKCE S256. Use dynamic client registration
   only when the server advertises it and supports your redirect URI.
4. After authorization, call `tools/list`, then call only the granted
   tools. Distinguish recorded metrics from interpretation in answers.

Client status:

- Muse: read access verified in private owner staging. That does not by
  itself establish external pilot access for every account.
- ChatGPT: private setup implemented.
- Grok: prospective additional MCP client, not yet verified. Ask
  GraviRun support before using another client in the pilot.
