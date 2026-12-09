# Conversation export classification: local verification

Date: 2026-11-23 (Europe/Madrid). Scope: export-reader classification only.

Checkout: `/Users/andresm/Documents/Cursor Projects/ikigai`, branch
`codex/feedback-email-activation`, HEAD
`3731e69f5a7e06288f379c100b95de0d135b7d65`.
Implementation diff: `server/reporting/conversations.ts` and its test file.
Pre-existing changes to AGENTS.md, pilot documents and research documents were
left untouched. No branch switch, commit, push, PR or deployment was performed.

## Diagnosis and change

Completed-turn persistence in `server/routes/agent.ts` saves resolved
`internalContextItemIds` without necessarily saving markers. The reader already
excluded those IDs, but warned about their marker-shaped contents unless the
marker was separately saved. Classification now checks the existing verified ID
set before adding an unknown-marker warning, then adds the candidate to the
excluded set. Saved-marker resolution still runs even for verified IDs.

No text heuristic, runtime configuration, persistence behavior, output format,
path card or UI change was added.

Causal chain confirmed under ce-debug: completed persistence at
`server/routes/agent.ts:1836` records IDs; the reader loads them at
`server/reporting/conversations.ts:106`; the old marker branch emitted a gap
despite those IDs; the gap made coverage partial at line 181. The fictional
red-then-green fixtures isolate that chain from pagination and missing messages.
Existing marker-only tests lacked the completed-turn ID-only case. A repository
search found only one `unclassified-internal-context` emission site.

Post-fix quality: Code review: targeted manual due to unrelated branch work.
The scan covered every implementation/test diff line and the marker parser,
exclusion, binding and coverage consumers; no residual findings. Simplification
was skipped because the fix is a tiny conditional change without a new
abstraction. No competing repair development was necessary. The founder's
explicit local/uncommitted instruction stops the shipping handoff. The existing
WIP is documentation and cannot cause this mocked reader failure; no stash
experiment was needed. All completed proof was reused when the founder selected
ce-debug; no code changes followed the successful checks.

## Checks

Selected scenario: Reporting/private output in the verification matrix, plus
type checking. All test inputs were fictional snapshots and mocked read-only
provider clients. Commands used Node 24.19.0 and Vitest 3.2.3 through an empty
environment (`env -i`) with only PATH, HOME and NODE_ENV=test supplied; no dotenv
preload, credentials, application database or real provider client was used.

- **Pass (red proof):** before the fix, the conversation suite had two expected
  regression failures: a false gap for a verified internal ID and an extra false
  gap alongside genuinely unknown context. The other 18 tests passed.
- **Pass:** `node node_modules/vitest/vitest.mjs run server/reporting server/ai/history.test.ts`
  after the fix: seven files passed, 95 tests passed, one existing optional source
  test skipped. Includes complete pagination, partial reads, cancellation,
  missing bound messages and marker-only exclusion coverage.
- **Pass:** new fixtures prove ID-only verification excludes context without a
  false gap; user/assistant text survives in the report and Markdown; reasoning
  and tool payloads stay excluded; unknown context remains partial; saved-marker
  recovery and missing-marker gaps remain intact. Ordinary user text containing
  a similar prefix and JSON field names remains visible.
- **Pass:** `npm run check` (TypeScript), using the same empty environment and Node 24.
- **Pass:** `git diff --check`.
- **Not run:** full database suite, browser, live provider, production export,
  build/deployed release checks. Database writes and live data access were outside
  the authorized scope. This receipt establishes local fixture behavior only.

No server/browser session was started, so origin, PID, QA identity, canonical
revisions, reload proof and provider usage are not applicable. No credentials,
production data, private export or participant note was read. No database,
account, live user data or chat history was created, modified or deleted.
No migrations, repairs or backfills were run. No owned service or database
required cleanup. Deployed release verification remains pending and is not
claimed by this local change.
