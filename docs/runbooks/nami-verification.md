# Verify Nami

Start here before changing, debugging or releasing Nami. Choose checks in [the scenario matrix](nami-verification-scenarios.md). Current code/tests define behavior; the active revamp plan's 2026-11-02 legacy retirement and 2026-10-31 release amendments govern current gates. Dated receipts establish only their recorded target and scope.

## Launch

1. Record the worktree, branch, HEAD and dirty paths. Use Node 24 (`node --version`); inspect `package.json` for current scripts. Do not reset/stash or include unrelated edits in commits.
2. Check who owns the intended port before starting the main app. The current main app listens on 5173; complementary sites normally use 5174. These defaults are not a browser allowlist. Other localhost targets are permitted when supported by the task and application configuration. Development auth currently validates **`http://localhost:5173`**; keep the listener, client origin, cookie behavior and registered OAuth callback consistent before changing it.
3. Reuse a server only after its PID/cwd and runtime settings identify the intended checkout. Stop on a wrong/unknown server; coordinate any restart. Never kill by process name. A reachable browser origin is not proof of the right code or database.
4. Start an owned server from the chosen checkout. `npm run dev` reads that checkout's private `.env`. If credentials live elsewhere, use Node's `--env-file` with an explicit approved private path and run `node --import tsx server/index.ts`; do not copy resolved secrets into the repo. Set `NODE_ENV=development`, `BETTER_AUTH_URL=http://localhost:5173`, `AUTH_SIGNUPS_ENABLED=false`, and the chosen `NAMI_BUILD_VERSION` process-scoped. Enable `AGENT_ENABLED=true` only for the authorized live Method scenario. An app listener alone is not readiness. For the fresh laptop-only database, the owner authorized local account creation on 2026-12-10; `~/.local/bin/nami-local` loads the selected 1Password recovery fields in memory, forces both database connections to local PostgreSQL, and enables signups only for that local process. Do not use recovered production database URLs, change hosted signup settings, or reset saved checkpoints as setup steps.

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

For local recruitment tooling, use the [recruitment scenario](nami-verification-scenarios.md#local-recruitment-tooling) rather than starting the app or database. Snapshot the installed skills/automation and hash the active checkpoints, reviews, suppression/publication records before changes. Run fixture suites with networking disabled, then deliberately verify real provider reads, actual receipt-backed OP proof, and collection/preparation in isolated copies of the saved checkpoints. Label injected outages separately from real provider failures. Use `engagement_queue.py validate` for a read-only check of the existing pack; it must not write a derived index or republish people. Verify preservation hashes and read back automation configuration. Provider account readiness does not establish a successful thread or complete interval. Noninteractive Keychain success in an unlocked session does not prove a locked-screen run; record that check as pending when the owner defers it. Never weaken global lock settings or make scheduled runs prompt through 1Password.

Before driving, and after an unexpected result, establish these facts:

| Fact | Local proof | Deployed proof |
|---|---|---|
| Target/source | Listener PID/cwd, HEAD + dirty diff, explicit runtime origin/build label | Immutable Vercel deployment/project plus checked prebuilt artifact/source/config linkage; current alias mapping |
| Public startup | Landing/vision render; correct assets; signed-out workspace401 when auth is configured | Same actual remote rendered pages and expected unauthenticated boundary |
| App access | Visible designated QA identity; fresh authenticated workspace read | Platform protection access **and separately** real app Google callback/session |
| Usable Method | Agent enabled, actual provider config, selected QA checkpoint and authoritative state available | Same on the approved auth-enabled target; a fixture503 is not readiness |

Use `@Browser` as the default for rendered local and external checks, including Google OAuth. Follow the same browser session through sign-in and the callback so its cookies and state remain consistent. There is no requirement to use agent-browser CLI or to divide browser tools by localhost versus external URLs. Purpose-built connectors remain useful for service metadata and configuration; they do not prove rendered behavior.

Use a task-owned browser session for QA and verify its actual visible identity. Do not inspect unrelated personal sessions, copy browser profiles, export authentication cookies, or attach to the user's other windows without authorization. Keep an authorized QA session available when continuity is needed, and verify reload/restart behavior before claiming persistence. Use the normal browser handoff for genuine Google challenges, CAPTCHA, biometric or 2FA steps. Do not bypass authentication or actual service/tool denials. Preserve the user's other tabs and windows.

For deployed QA, use the browser session/profile actually supported by the current tools. There is no dependency on an old machine's profile path or a particular CLI. Distinguish the host's available browser capabilities from Vercel protection and the application's authentication requirements.

Verify platform access and app identity separately. Before staging, establish a supported rendered-access path for the intended project and caller→target environment on an authorized target, or record the exact human-verification prerequisite. A local project OIDC token has caller environment `development`; production access can require a human-authorized **same-project development → production** Trusted Sources rule in Vercel Settings → Deployment Protection → Trusted Sources. There is no supported CLI/API for that rule. Never change it, disable protection or create a bypass without explicit authorization. Successful `vercel curl` does not prove agent-browser/OIDC access. The new staged origin still needs valid platform and application access; a Trusted Sources rule alone does not establish either. A normal legitimate platform-owner session is a separate supported path only when actually available in the approved CLI profile.

After platform access, confirm the visible designated Nami identity `konfidenz.clothing@gmail.com` and fresh authorized workspace read before QA actions. Never infer identity from a profile label or inspect founder sessions. Inspect QA's checkpoint before an approved write, preserve history and never reset for a test. A separate account does not imply a separate database; a session may expire on reload. Historical browser transports and machine-specific profile paths do not constrain the current setup or establish current authentication.

Vercel CLI `inspect`, `logs`, `curl` and asset requests establish deployment/status/runtime facts, not rendered UI. Inspect the intended project and origin before commands; do not relink projects just to get access. Use the documented short-lived OIDC workflow and a CLI version meeting its requirement (65.2.0 was inspected here). Inject privately through a supported nonlogging consumer; no token in command arguments, logs or files. `TRUSTED_SOURCES_ENVIRONMENT_MISMATCH` is a caller/target mapping failure, distinct from an app401 or a wrong-tool CUA origin denial. Platform OIDC does not log into Nami. Return genuine access/setup blockers without workaround. A coordinator may explicitly accept human-observed rendering tied to the exact deployment; label it human proof, retain independent HTTP checks and do not make the founder repeat accepted mechanical checks. No new OAuth/QA login is required solely to replace unavailable automation in an unchanged-auth bounded release when inherited coverage is explicitly accepted. Deployment, remote config/domain/access-policy changes and production write scope require separate explicit authorization.

1Password CLI is optional credential bootstrap. Its installed presence does not establish unlocked/access-granted state. Use the owner-identified QA account or item. When the owner authorizes lookup, search relevant item metadata and retrieve only the matching account fields; do not bulk-export credentials or inspect unrelated personal items. Prefer the browser's supported password-manager integration when available. Prefer `op run` process-scoped injection into a supported nonlogging consumer which reads the secret internally. Never interpolate values into command/tool arguments, echo them, persist resolved env files or use `--no-masking`. Default masking does not protect screenshots/HAR/network bodies. If the browser cannot accept the credential through a supported flow without exposing it in tool arguments or traces, hand off credential entry to the user in the same QA browser session. Ask for actual biometric, Google challenge/consent or 2FA steps only when encountered. This guide authorizes no new service account or permission change; report any required setup separately.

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

[Packaging checks](vercel-function-packaging.md) prove the actual Node24 function, five skills, whole-output private-path/secret audit and share origin. The fixture preview's auth-disabled503 proves startup only. Build/verify locally, then seek authorization for the exact configuration and checked **prebuilt** release; never silently source/Git deploy. Old broken production is not a known-good rollback. A bad release stops invitations; obtain authorization to disable agent/signup as needed and redeploy a known verified artifact/configuration. Signups-off alone does not stop existing users' calls. If no verified artifact exists, prepare a newly verified candidate. No data rollback/deletion is implied.

## Cleanup

Stop only processes this run started, record their IDs and confirm listeners are gone. Remove only owned disposable DB/fixture state; retain first failures and proof at their named paths and verify the files still exist. Leave pre-existing servers, QA account history and unrelated browser tabs intact. Reset temporary viewport/theme changes. Close owned browser sessions when done; protect the dedicated persistent QA profile as credential data. Do not revoke/reset accounts or remove evidence as routine cleanup.

A local proof receipt must state which live checks actually ran. Until the approved deployed scenarios pass, say **“kit locally proven; deployed release verification pending”** and name pending rows/access. Never promote fixture503 or accepted historical founder evidence into a fresh deployed pass.
