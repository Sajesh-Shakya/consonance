# Consonance — active development

## Where things stand
Frontend is live on Vercel. Backend is **not yet deployed** — Postgres
database is created on Render; the web service itself still needs to be
created (env vars, build/start commands), then wire `VITE_API_BASE_URL`
on Vercel and `FRONTEND_ORIGINS` on Render to match. Treat finishing that
as an open task, not background context — until it's done, the live URL
doesn't actually work end-to-end.

Backend was switched from SQLite-on-disk to Postgres before first deploy
(Render's free tier has no persistent disk, and Postgres is the better
long-term architecture anyway — not a workaround). `asyncpg` is now a
dependency; `DATABASE_URL` in production must use the
`postgresql+asyncpg://` scheme, not the driver-less URL Render's dashboard
copies by default. Local dev still defaults to SQLite (untouched, still
correct for fast local runs and test isolation).

Known limitations already identified (don't rediscover these, build on them):
- No real auth — every write uses a hardcoded `mock-user-001`.
- `source_service.py`'s `credibility_score` is hardcoded to `0.5` — no real
  scoring engine exists.
- No debate-tree UI yet, though the DB schema already supports
  `parent_argument_id` / `relation_to_parent` for it.
- `POST /v1/sources` exists on the backend but the frontend never calls it.
- Fabricated placeholder content (fake stats, party-position bars) was
  already stripped from the landing page and policy cards — don't
  reintroduce invented numbers presented as real data anywhere else either.

## Goal now
This is no longer a deploy-only task — build real improvements on top of
the working MVP. In rough order of what's most valuable, pick from:
- **Feature gaps**: real auth, source credibility scoring, debate-tree
  rendering, wiring the unused `/v1/sources` endpoint, party-position data
  backed by a real source (or drop the concept if no real source exists).
- **Robustness**: better error handling beyond the network-error UX
  already in `api.ts`, tests, basic monitoring/logging.
- **UI/UX polish**: visual design, responsiveness, interaction quality.

No fixed priority across these — take direction per conversation on what
to tackle. When scope is ambiguous, ask rather than assume.

## Ground rules (carried over, still apply)
- Don't fabricate data in the UI — if something isn't backed by a real
  value, don't hardcode a plausible-looking number. Either wire it to
  something real, clearly label it as an example/placeholder, or leave
  it out.
- No hardcoded secrets/API keys/URLs in source — env vars only. If you
  add a new one, document it in `.env.template` and README.
- You cannot create accounts, sign up for services, or click through
  dashboards — if new work needs a new account/service, tell me what's
  needed and what values to bring back, same as the deployment phase.
  Don't guess at current dashboard UI for services not discussed recently.
- Ask before anything irreversible (deleting data, force-push, key
  rotation, dropping/migrating the production DB).
- Upgrading dependencies, refactoring, and redesigning the UI are all
  fair game now — this is no longer "don't touch working code," but
  explain the reasoning for a change, don't refactor purely for style.
- Full smoke test against the live deployed URL (not just localhost)
  before considering any change done, once the backend is live.
- Keep the README current: live demo link, problem statement, known
  limitations — update it as gaps get closed, don't let it go stale.
