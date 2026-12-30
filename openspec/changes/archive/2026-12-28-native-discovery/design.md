## Context
The home feed already supplies ranked summaries and availability is batched.
## Goals / Non-Goals
Keep existing defaults. Leave playback and requests to the authenticated client.
## Decisions
Use the existing language format and language-aware catalog cache. Omit false flags for compatibility. Avoid per-card detail queries.
## Security considerations
Existing session checks and typed responses remain mandatory. Validate the optional locale before passing it to TMDB. No new origins, mutations, credentials, raw responses or logging. Flags support client filtering and grant no permissions.
## Risks / Trade-offs
Localized cache entries can increase cache usage. Older deployments lack the new flags.
