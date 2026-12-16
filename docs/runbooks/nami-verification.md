# Verify Nami

Start here before changing, debugging or releasing Nami. Choose checks in [the scenario matrix](nami-verification-scenarios.md). Current code/tests define behavior; the [active revamp plan](../plans/2026-08-14-claude-feat-revelio-revamp-plan.md) governs release gates, including legacy retirement and deferred requirements. Dated receipts establish only their recorded target and scope.

## Launch

1. Record the worktree, branch, HEAD and dirty paths. Use Node 24 (`node --version`); inspect `package.json` for current scripts. Do not reset/stash or include unrelated edits in commits.
2. Check who owns the intended port before starting the main app. The current main app listens on 5173; complementary sites normally use 5174. These defaults are not a browser allowlist. Other localhost targets are permitted when supported by the task and application configuration. Development auth currently validates **`http://localhost:5173`**; keep the listener, client origin, cookie behavior and registered OAuth callback consistent before changing it.
3. Reuse a server only after its PID/cwd and runtime settings identify the intended checkout. Stop on a wrong/unknown server; coordinate any restart. Never kill by process name. A reachable browser origin is not proof of the right code or database.
4. Start an owned server from the chosen checkout. `npm run dev` reads that checkout's private `.env`. If credentials live elsewhere, use Node's `--env-file` with an explicit approved private path and run `node --import tsx server/index.ts`; do not copy resolved secrets into the repo. Set `NODE_ENV=development`, `BETTER_AUTH_URL=http://localhost:5173`, `AUTH_SIGNUPS_ENABLED=false`, and the chosen `NAMI_BUILD_VERSION` process-scoped. Enable `AGENT_ENABLED=true` only for the authorized live Method scenario. For the existing laptop-only setup, `~/.local/bin/nami-local` loads selected 1Password fields in memory, forces both database connections to local PostgreSQL, and enables signups only for that local process; see the [local startup record](../evidence/2026-12-10-local-laptop-startup.md) for its authorized scope. Do not use recovered production database URLs, change hosted signup settings, or reset saved checkpoints as setup steps.

Typical ownership inspection (no credentials):

```sh
pwd
git branch --show-current
git rev-parse HEAD
git status --short
node --version
lsof -nP -iTCP:5173 -sTCP:LISTEN
# For a returned PID, verify its cwd with lsof -a -p <pid> -d cwd.
```

### Deterministic and build checks

`npm run check` checks types. Focused tests can use the existing scrubbed launcher with an explicit disposable database, for example:

```sh
U4_STORAGE_TEST_DATABASE=1 U4_STORAGE_TEST_DATABASE_URL="$qa_test_database_url" \
  npm run test:all -- --run client/src/pages/explore.test.tsx server/routes/agent.test.ts
```

For the final candidate, use that same guarded launcher without file filters. `qa_test_database_url` must refer to an owned disposable local PostgreSQL database named `ikigai_u4_test_admin_*`, with no URL query parameters. `server/storage.test-database-safety.ts` enforces this. The full launcher scrubs real auth/provider credentials; direct full `npm test` with application credentials is not equivalent. Run fixtures against a disposable PostgreSQL cluster/schema, never the application database. Use the installed `initdb`/`pg_ctl`/`createdb` tools or the established owned local fixture setup; record the cluster path, port and owner, and stop/remove only what this run created. Database ports are not browser origins.

`BETTER_AUTH_URL=<approved-exact-https-origin> npm run build` checks the origin-bound client/server build. A production build without an explicit origin must fail. There is no lint or `release:validate` script. `npm run test:method` is deterministic; `npm run eval:method` deliberately calls providers and needs a selected purpose and checked environment.

### Retired legacy boundaries

The founder retired `/legacy` on 2026-11-02. `/legacy`, `/results` and `/action-plan` return to `/login`; the old anonymous questionnaire/generation experience is unavailable. Stored legacy records/tables remain intact. `/api/analyze`, `/api/action-plan`, `/api/questionnaire`, `/api/session`, `/api/transcribe` and `/api/analytics` (including their old subroutes and matching method/mount aliases) must return JSON 410 before body parsing, storage, auth or provider work. Protected `/api/agent/audio/transcribe` remains active.

Use `server/app.legacy-retirement.test.ts`, app privacy/auth and `client/src/App.auth.test.tsx` for deterministic retirement proof. The old `npm run test:e2e` configuration now fails before starting a server/browser/provider, even with its former opt-in; no paid legacy journey is a current gate. Retained direct-module/storage fixtures prove compatibility only, not public availability. Use an approved signed-out local browser for the redirects; do not exercise real legacy records. Deployment approval must include fresh retired-route JSON/no-store checks on the exact candidate, and current Method/auth proof at the approved scope.

### Signed-in feedback

Feedback uses its own authenticated, bounded `/api/feedback` route before global parsers and its own reviewed database table. See [feedback operations](nami-feedback.md) for admission, saved-versus-notified truth, private operator review/retry and the separately authorized real-email activation scenario. A fake email transport or fictional rendered fixture is local proof only.

## Doctor

For local recruitment tooling, use the [recruitment scenario](nami-verification-scenarios.md#local-recruitment-tooling); app startup and product journeys are outside that scenario.

Before driving, and after an unexpected result, establish these facts:

| Fact | Local proof | Deployed proof |
|---|---|---|
| Target/source | Listener PID/cwd, HEAD + dirty diff, explicit runtime origin/build label | Immutable Vercel deployment/project plus checked prebuilt artifact/source/config linkage; current alias mapping |
| Public startup | Landing/vision render; correct assets; signed-out workspace401 when auth is configured | Same actual remote rendered pages and expected unauthenticated boundary |
| App access | Visible designated QA identity; fresh authenticated workspace read | Platform protection access **and separately** real app Google callback/session |
| Usable Method | Agent enabled, actual provider config, selected QA checkpoint and authoritative state available | Same on the approved auth-enabled target; a fixture503 is not readiness |

### Browser and QA session

Use `@Browser` for rendered local and external checks, including Google OAuth. Follow the same session through sign-in and callback. Use the session/profile supported by the current tools; no particular CLI or machine-specific profile path is required. Connectors, CLI requests and asset fetches establish service/configuration/HTTP facts, not rendered behavior.

Use a task-owned QA session. Confirm the visible designated Nami identity `konfidenz.clothing@gmail.com` and a fresh authenticated workspace read before QA actions; a profile label is insufficient. Inspect its checkpoint before an approved write and preserve history. A separate account does not imply a separate database. Keep the authorized QA session available when continuity is needed, and verify reload/restart behavior before claiming persistence.

Do not inspect unrelated personal sessions, copy profiles, export authentication cookies or attach to other windows without authorization. Preserve unrelated tabs and windows. Use the normal browser handoff for genuine Google challenges, CAPTCHA, biometric or 2FA steps. Do not bypass authentication or actual service/tool denials.

### Deployed access

Verify browser capability, deployment protection access and application authentication separately. Before staging, establish a supported rendered-access path for the intended project/environment on an authorized target, or record the exact human-verification prerequisite. Inspect the intended project and origin before CLI commands; do not relink projects to obtain access. Successful platform access or `vercel curl` does not establish a Nami session or rendered UI proof.

When using platform OIDC, follow its current documented short-lived-token workflow with a compatible CLI and a supported nonlogging consumer. Keep tokens out of arguments, logs and files. Diagnose caller/target environment mismatches separately from application 401s and browser-tool denials; report genuine setup blockers. Deployment, remote configuration/domain/access-policy changes, protection bypasses and production write scope require separate explicit authorization.

Human-observed rendering requires explicit coordinator acceptance and exact deployment/URL attribution; label it human proof and retain independent HTTP checks. For a bounded release with unchanged auth/Method, explicitly accepted dated coverage may be retained when automation is unavailable. Do not repeat accepted checks solely to replace automation, or report inherited coverage as a fresh pass. New failures reopen the relevant gate.

### Credentials

1Password CLI is optional bootstrap; installation alone does not establish access. When lookup is authorized, retrieve only matching fields for the owner-identified QA account/item; do not bulk-export or inspect unrelated items. Prefer the browser's supported password-manager integration or `op run` process-scoped injection into a supported nonlogging consumer that reads the secret internally.

Never interpolate secrets into command/tool arguments, echo them, persist resolved env files or use `--no-masking`. Masking does not protect screenshots, HAR or network bodies. If supported credential entry would expose secrets in arguments or traces, hand off entry in the same QA session. Request human authentication steps only when encountered. This guide authorizes no new service account or permission change.

## Drive

Choose the smallest scenario that can falsify the changed behavior. Real local/deployed integration deliberately sends real network/provider/model/QA requests, including paid requests when needed. Mocks prove components; they cannot establish a real callback, streamed reply or persisted deployed action. Docs/discovery/build checks must not accidentally start paid journeys.

Before a live scenario, record its purpose and target/account/data/provider scope. Use only the designated account's owned safe actions. Observe progress and available request/token/usage/cost information; do not claim exact cost when only tokens or partial usage are available. Preserve existing runtime guards, including the app's step stop, active-turn ownership, Stop/cancellation and fail-closed switches. Stop and notify on runaway behavior, blind repeated retries, lack of progress or anomalous/unexpected cost. Diagnose the first failure before a purposeful retry. Never repeat tests until one passes. Multiple deliberate progressing calls are allowed; do not invent tight call caps, hard spending thresholds, per-call permission or new budget tooling.

For a saved-action claim, capture this sequence through the real UI:

1. Inspect the current QA checkpoint and baseline canonical entity/revision.
2. Perform the selected action through visible controls/composer, not internal setters or a test-only endpoint.
3. Observe the streamed/final reply and corresponding canonical operation receipt, revision and entity from the existing authorized workspace/map/change-history source. Log allowlisted metadata only, not full personal records. Use a scoped read-only server query when necessary; never export browser auth to a shell to obtain it.
4. Reload Chat and Your Map and compare with the same canonical state. A good-looking reply without the saved change fails. A committed save with failed narration remains saved-success **and** delivery-failure. Unknown refetch truth remains unknown, never “unsaved” or “cancelled successfully.”

Use [the scenario matrix](nami-verification-scenarios.md) for exact check families and release rows. One browser owner drives serially. `ce-work`/`ce-debug` use this guide alongside their ordinary checks. `ce-test-browser` helps local affected UI; its pipeline skips external OAuth and cannot prove deployed auth. Manual `ce-dogfood` is optional diff-scoped local QA with small fixes/commits, not a replay of the integration branch or standalone production proof. Project port rules override its free-port fallback. `ce-polish` is founder-directed product refinement, not an automatic gate; do not install voice/riffrec for verification.

## Evidence

Write a sanitized summary under `docs/evidence/` linking private raw proof in ignored `.context/revelio/`. Reporting exports, rosters and manifests stay under their enforced `.context/early-access/` root using the reporting CLI's **relative** output argument and existing registration. If cohort reports supply release evidence, confirm the designated QA identity is excluded by the selected roster/config; do not add another exclusion tool or browse unrelated participants.

Each result needs: time; purpose/scenario; code HEAD + dirty diff identity; exact origin; nonsecret runtime config facts; local PID/cwd or immutable deployment/project/artifact identity; tool versions; QA identity; relevant module/provider/model versions; action; visible result; canonical IDs/revisions; reload result; available usage; first-failure diagnostics; limitations. Record no secrets or secret hashes. `NAMI_BUILD_VERSION` logs help correlate but are not independent source attribution. A prebuilt upload needs explicit artifact/source/configuration linkage; if absent, stop the release claim.

Classify each claim **Pass / Fail / Blocked / Partial / Not run**, with dates on inherited evidence. Partial provider history cannot become complete because canonical state was fetched; narrow the claim only when missing history is irrelevant. Keep first-failure evidence and its diagnosis, focused regression and superseding result. Unexplained later green runs are not resolution. Recheck evidence whose code/config/target changed; do not rerun unrelated matrices merely because a docs edit occurred.

[Packaging checks](vercel-function-packaging.md) prove the actual Node24 function, five skills, whole-output private-path/secret audit and share origin. Follow that runbook for target-specific packaging and upload recipes. Build/verify locally, then seek authorization for the exact configuration and checked **prebuilt** release; never silently source/Git deploy. A bad release stops invitations; obtain authorization to disable agent/signup as needed and redeploy a verified artifact/configuration. Signups-off alone does not stop existing users' calls. If no verified rollback artifact exists, prepare a newly verified candidate. No data rollback/deletion is implied.

## Cleanup

Stop only processes this run started, record their IDs and confirm listeners are gone. Remove only owned disposable DB/fixture state; retain first failures and proof at their named paths and verify the files still exist. Leave pre-existing servers, QA account history and unrelated browser tabs intact. Reset temporary viewport/theme changes. Close owned browser sessions when done; protect the dedicated persistent QA profile as credential data. Do not revoke/reset accounts or remove evidence as routine cleanup.

State which live checks actually ran and name pending rows/access. Local and fixture results establish only their tested scope; deployed readiness requires the approved deployed scenarios. An auth-disabled fixture503 proves startup only, and accepted historical evidence remains dated coverage.
