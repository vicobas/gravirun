# GraviRun

**Agents change. Watches change. Your history stays.**

GraviRun is an AI-powered running analytics platform that connects an
athlete's training history to their preferred AI agent via the Model
Context Protocol (MCP). Athletes review workouts, compare performance,
explore running dynamics, and collaborate with coaches using their own
authorized training data.

- Website: https://gravirun.com
- Agent setup guide: https://gravirun.com/agents
- FAQ with anonymized examples: https://gravirun.com/faq
- Privacy: https://gravirun.com/privacy
- Builder: Victor Basin on [X](https://x.com/vicobas7) and
  [LinkedIn](https://www.linkedin.com/in/victorbasin/)

## Status, stated plainly

GraviRun is in a limited pilot with manual approval. It is not open
self-serve signup today, and pilot capacity is not a claim of onboarded
users.

- Muse read access has been verified in private owner staging.
- ChatGPT integration is implemented as a private setup.
- Grok is a prospective additional MCP client. That is the point of the
  Grok for Builders application this repo supports.
- Garmin is the first data source. Each athlete connects their own Garmin
  account and explicitly authorizes access. See `docs/GARMIN.md` for the
  exact Garmin status wording and its limits, including no historical
  backfill before connection under the Starter Activity API.

## What this repo is, and is not

This is a public, client-side companion repo: a small Streamable HTTP MCP
client, OAuth 2.0 + PKCE helpers, example calls, tool names, and docs.

It does not contain the GraviRun backend, analytical algorithms, prompts,
or any athlete data. Agents receive authorized results from the GraviRun
MCP server, not server code or internal algorithms. Garmin data is not
used to train, test, or evaluate AI models.

## MCP tools

33 tools across Owner, public pilot, Teams and Garmin workout-management
interfaces. A given athlete and agent only see the tools their granted
scopes allow, discovered at runtime with `tools/list`.

Workout analysis:
`list_recent_workouts`, `get_workout_report`, `get_workout_chart`,
`open_workout_route`

Public pilot:
`list_runs`, `get_run_kilometers`, `get_run_report`, `get_run_samples`

Garmin workout management:
`send_running_workout_to_garmin`, `list_gravirun_workouts_in_garmin`,
`remove_gravirun_workout_from_garmin_calendar`,
`replace_gravirun_workout_in_garmin_calendar`

Teams and coaching:
`open_teams`, `authorize_team_writes`, `view_team`, `create_team`,
`preview_team_invitation`, `join_team`, `create_team_invitation`,
`share_team_workout`, `set_team_workout_sharing`,
`disable_team_workout_sharing`, `revoke_team_workout_share`,
`view_workout_discussion`, `post_team_message`,
`prepare_shared_workout_review`, `save_plan_version`,
`request_team_coach`, `approve_team_coach`, `view_team_plan_draft`,
`preview_team_plan`, `save_team_plan_draft`, `publish_team_plan`

Schemas: `mcp-schema/tools.json`. Always trust the live `tools/list`
response over this file.

## Quick start

You need an approved pilot account first. After approval GraviRun provides
the MCP URL for that account. Do not guess an endpoint, and never put a
token in code or in git.

```bash
export GRAVRUN_MCP_URL="https://.../mcp"   # provided after pilot approval
export GRAVRUN_ACCESS_TOKEN="..."          # obtained via OAuth, see docs/AGENTS.md
python3 examples/list_recent_workouts.py
```

## Example questions an agent can answer

Real anonymized examples are on https://gravirun.com/faq - for example,
which long runs finished faster without a heart-rate jump, whether form
deteriorated as heart rate increased, and what changed when the athlete
ran faster. GraviRun reports distinguish recorded measurements from
interpretation and name missing data and limitations, such as terrain
differences limiting conclusions about improved fitness.

## Architecture in one line

Garmin wearable -> Garmin Connect -> Garmin OAuth 2.0 consent -> GraviRun
hosted service -> GraviRun MCP server (Streamable HTTP over HTTPS) ->
Google sign-in + OAuth consent -> the athlete's AI agent.
Details: `docs/ARCHITECTURE.md`.
