# Laptop development tooling — 2026-12-10

Scope: finish local development tooling, preserve and commit reviewed restored changes, and replace the old rendered-browser restriction. This is not a deployment or prospecting cutover.

## Local setup

- Checkout: `/Users/elena/andres/projects/ikigai`, branch `codex/feedback-email-activation`; starting HEAD `33e86a261de079fdf3627eb625ce1c365ae6b646`.
- Login and interactive zsh now source `~/.local/share/nami-runtime/env.sh`, which exposes the existing Node 24.24.0/npm 11.21.3 runtime and `~/.local/bin` without duplicate PATH entries. Existing terminals can source that file once.
- Repository-local Git author identity matches the existing history: Andres Monge. Global identity was not changed.
- Installed GitHub CLI 2.106.1 from the official arm64 release and Vercel CLI 68.9.0 into the private runtime. GitHub release SHA-256 verified against its release metadata.
- PostgreSQL 17.12 client tools came from the official Postgres.app 2.9.7 PostgreSQL-17 distribution, verified against its release SHA-256. Only its versioned tools were copied into the private runtime; the GUI was not installed or launched. `psql`, database creation and dump/restore clients are exposed through `~/.local/bin`. `initdb` and `pg_ctl` link to the already installed embedded PostgreSQL runtime used by the local launcher.
- Added a private Python virtual environment with PyYAML 6.0.3 for skill validation; system Python was not modified.
- Existing tooling/skill files were backed up under `/Users/elena/andres/private-data/nami-local/dev-tooling-2026-12-10/before/`.

## Browser and API guidance

The installed monitoring/prioritization skill guidance and the private current recruitment note now use `@Browser` for rendered Reddit/profile observations when needed. A rendered check is optional when sufficient API evidence establishes the selected route's required observations. Actual access barriers still stop browser work.

API evidence can establish an OP reply from the matching author in the relevant thread, with the other author's parent comment. Neither a provider status flag nor total comment count establishes that reply. Neither API evidence nor a rendered page establishes DM reachability, delivery or willingness.

This change does not install the staged RedditAPIs proposal. The installed collector remains Redlisten, and the staged deterministic OP-proof publisher gate still awaits its separate review. Preserve this browser-guidance change when later reviewing/promoting the proposal; its frozen snapshot retains historical tool wording.

## Verification

- Pass: fresh login/interactive zsh resolves Node, npm, GitHub CLI, Vercel CLI, 1Password CLI, `nami-local` and PostgreSQL tools.
- Pass: Git author identity resolves for this repository.
- Pass: `npm run check` and all nine `server/database-transport.test.ts` cases. Storage suites were not rerun.
- Pass: both edited skills validate with the bundled skill validator in the private Python environment. Initial validation failed because system Python lacked PyYAML; the private environment resolved that tooling dependency.
- Pass: `psql` completed an explicit read-only transaction against `nami_local` at `127.0.0.1:55432`; no application records were written.
- Pass: `git diff --check`; restored replay guidance references the actual `attachProjectBriefs` and `ChatProjectBrief` implementations. Existing local documentation links resolve.
- Account setup pending: `gh auth status` reports no signed-in GitHub hosts. Vercel reports `loggedIn: false` and `linkedProject: null`. No login, project linking, environment pull or deployment was attempted.
- Not run: a new browser session, paid/provider calls, full storage/build/release gates, or a fresh prospecting run. The separate prospecting audit found 99/100 staged checks passing, with one old-host absolute-path error; fixing that proposal remains phase two.

Production data/configuration, local application history, saved prospect state, frozen proposal files and schedules were not changed. Private ignored recruitment/research documents remain excluded from Git. Repository commits are local only; nothing was pushed or published.
