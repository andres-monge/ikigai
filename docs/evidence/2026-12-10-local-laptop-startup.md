# Local laptop startup verification — 2026-12-10

Scope: local startup, Google authentication, one real AI turn with an explicitly fictional QA profile, and reload persistence. This is not full Method coverage or deployed release verification.

- Application: `http://localhost:5173`, `codex/feedback-email-activation` at `33e86a261de079fdf3627eb625ce1c365ae6b646`, with the restored working-document changes and the local PostgreSQL driver change uncommitted.
- Runtime: Node 24.24.0; PostgreSQL on `127.0.0.1:55432`, fresh `nami_local` database for both application and authentication. No recovered hosted database URL enters the app process.
- Credentials: selected fields from the personal 1Password recovery note, held in process memory; no resolved environment file. Local signups and Method enabled for this owner-authorized local test; email delivery unconfigured.
- Browser: `@Browser` for the whole flow. The owner completed Google's passkey verification. Local auth records confirm the designated QA identity `konfidenz.clothing@gmail.com`.
- Pass: rendered signed-in Chat and Your Map; one fictional QA message received a real AI response; the same user message and reply remained after reload, and the session stayed signed in.
- Persistence: one completed local `agent_turns` row and one conversation mapping. The career map is revision 0 with no repair flag and no history operations. The empty map is expected because the test confirmed no map entry. No canonical-map mutation or deeper Method flow was tested.
- Existing validation retained: TypeScript and 93 focused/local-storage tests passed during setup. These were not rerun for the browser-guidance documentation edits.
- Preservation: all 143 indexed prospect checkpoint/history/frozen-evidence files still match their backup hashes. No production configuration/data, saved checkpoints or schedules were changed.

Private browser result: `.context/revelio/local-migration-2026-12-10/browser-verification.json`. Local database metadata: `/Users/elena/andres/private-data/nami-local/browser-test-db-verification.json`. Neither record contains credentials or session tokens.

The runbook, scenario matrix and `AGENTS.md` now use `@Browser` for local and external rendering without the old laptop's browser allowlist or mandatory agent-browser CLI split. The application's actual listener and authentication-origin contract remain explicit.
