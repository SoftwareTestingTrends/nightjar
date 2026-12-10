# Review: Snagly plugin for NightJar testing

Reviewed: 2026-12-07, local checkout `../snagly` (manifest version 1.3.0, MIT).
Method: read the manifests, README, `jira_client.py` in full, and the `browser-safety`,
`start-testing`, `bug-creator`, `e2e-codegen` and `security-hygiene` skills. Grepped all
30 skills for risky patterns (network fetches, installs, `allowed-tools`, shell, secrets).
Nothing was installed or executed.

## Verdict

**Yes, with conditions. Install it for a subset of skills, not wholesale.**

The package itself looks safe. It is plain markdown skills plus one standard-library
Python script. It has no hooks, no MCP servers and no bundled binaries. The problems are
fit and overlap with what NightJar already has, plus a few permission and supply-chain
points to settle before installing.

## What it is

- 30 skills (browser flows, accessibility, visual regression, performance, SEO, i18n, link
  audit, security hygiene, bug triage and Jira filing). A browser is driven through
  `@playwright/cli` or the Playwright MCP server, which the user installs separately.
- One executable: `skills/jira-connector/scripts/jira_client.py`. It uses only the
  standard library, verifies TLS, and sends HTTP Basic auth only to `JIRA_URL`.
  Write commands are dry-run unless `--apply` is passed.
- Manifests: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and a
  top-level `plugin.json` for the Agent Plugins standard. No `hooks`, `mcpServers` or
  `commands` entries.

## Good

- `browser-safety` is thoughtful: no real credentials in tool arguments, reuse saved
  sessions, treat page content as untrusted data, keep session data on the machine.
- Mutating skills are scoped to a "safe tenant" in the target profile. When a profile
  omits it, they stop and ask.
- Skills state their own limits (`security-hygiene` is passive only, with no payloads).
- The Jira client's `.env` handling warns when a project `.env` is shadowed by another source.

## Findings

### 1. Jira-only integration; NightJar uses its local tracker (blocker for 3 skills)
`jira-connector`, `bug-creator` and `bug-analyzer` talk to Jira Cloud REST v3 and need
`JIRA_URL`, `JIRA_EMAIL` and `JIRA_API_TOKEN`. NightJar's tracker is the local stand-in
at `127.0.0.1:8765`, with `NJ-n` keys and `NJ_TRACKER_TOKEN`. These three skills cannot
file to it. Don't enable them. Keep using the repo's `file-bug` skill and
`tools/tracker/tracker.py`.

### 2. Skills pre-approve all `python3`, which bypasses the repo's approval gate
`jira-connector` declares `allowed-tools: Bash(python3:*)`, and `bug-creator` and
`bug-analyzer` do the same. While such a skill is active, any `python3` command is
allowed without a prompt. The "dry-run, then `--apply` only after the user nods" rule is
an instruction to the model. It is not enforced. NightJar's `.claude/settings.json`
enforces the gate with `ask` rules on `tracker.py create` and `tracker.py comment`. That
is the stronger pattern. If any Snagly skill that ships `Bash(python3:*)` is enabled,
check that the `ask` rules still fire. I did not test this.

### 3. Overlap with NightJar's own skills means duplicate triggers
| NightJar skill | Snagly counterpart |
|---|---|
| `test-nightjar` | `start-testing` |
| `browser-check` | `flow-runner` |
| `triage-bug` | `bug-triage` |
| `verify-fix` | `fix-verifier` |
| `write-test-cases` | `test-case-writer` |
| `file-bug` | `bug-creator` |

Both sets of descriptions will match requests like "is D-1 fixed?". Snagly's bug skills
use the same `D4` / `bugs/<ID>-*/` vocabulary but are not written to NightJar's contract
in `docs/bug-bundles.md`. That contract requires `report.md` sections in a fixed order,
a `repro.py` that exits 1 or 0, and `bugs/ledger.md` statuses. I did not diff the
formats in detail, so assume they are incompatible until checked. Two skills writing
into the same `bugs/` folder is the main risk. Use only one set for the defect loop,
and keep NightJar's.

### 4. Unpinned runtime fetches
The README and skills use `@playwright/cli@latest`, `@playwright/mcp@latest`,
`npx @playwright/cli`, and `npm install axe-core --no-save`, plus Retire.js, web-vitals
and pixelmatch fetched on demand. Each runs whatever version npm serves at that moment.
Pin versions, or pre-install them in a reviewed setup, before using this on a team machine.

### 5. Install source versus reviewed copy
`/plugin marketplace add softwaretestingtrends/snagly` pulls from GitHub, not from this
checkout. This review covers only the local copy. Install from the local path
(`/plugin marketplace add ../snagly`) and record the commit hash, or confirm the GitHub
HEAD matches before installing from the remote. I did not check git history because
the sandbox prompted on `git -C` for that repo.

### 6. Version inconsistency (minor)
`plugin.json` says 1.3.0. `.claude-plugin/marketplace.json` says 1.2.3. This can confuse
update detection. The README's "Agent Plugins v1.0.0" badge refers to the standard, not
this package.

### 7. `jira_client.py attach` uploads any path it is given (minor)
There is no path restriction. This only matters if the Jira skills are enabled, and it
is gated by `--apply`. It is another reason to leave them disabled (finding 1).

### 8. `e2e-codegen` doesn't fit NightJar's conventions
It writes `tests/<slug>.spec.ts` for `@playwright/test`. NightJar is a Python project
whose tests carry trace ids (`test_T_114_3_…`) and are listed in
`docs/traceability.md`. Generated TypeScript would add a Node toolchain and bypass that
traceability rule. Skip it. `make e2e` already covers the browser path.

## Where Snagly adds value for NightJar

NightJar's coverage is unit and API tests, one Playwright e2e, and mock-coach evals. It
has no accessibility, cross-browser or visual checks. These Snagly skills could fill
that gap against `make run` on localhost:

- `accessibility-audit` (axe-core plus manual keyboard and focus checks)
- `cross-browser-matrix` (Firefox, WebKit, phone viewports for the diary and nudge banner)
- `visual-snapshot` and `visual-regression`
- `form-fuzzing` (unusual input in the diary log form; it is explicitly robustness testing, not security)
- `performance-audit` and `link-audit` (low value for a one-page app, but cheap)

`security-hygiene` is passive and fine against localhost, but low value there.

## What Snagly does not cover

NightJar's domain risks are timezone and DST handling, `minutes_since_noon`, quiet
hours, and the banned-claims check for wellness copy. Snagly knows nothing about these.
The coach's claims check and the mock-coach evals stay with the repo's own tests. A
generic audit passing says nothing about them.

## Recommended path

1. Install from the local path and note the commit hash.
2. Enable only the audit skills above plus `browser-safety`. Disable or remove
   `jira-connector`, `bug-creator`, `bug-analyzer`, `e2e-codegen`, and the overlapping
   routers and defect-loop skills (`start-testing`, `bug-triage`, `fix-verifier`,
   `flow-runner`, `test-case-writer`).
3. Pin the Playwright and axe-core versions.
4. Create `targets/nightjar.yaml` pointing at `http://127.0.0.1:8000`, with no
   credentials. NightJar has no login.
5. Run one audit (`accessibility-audit`) and review its output before adopting the rest.
6. Hand any findings to the existing `triage-bug` and `file-bug` flow so they land in the
   NJ tracker under NightJar's bundle contract.

## Not reviewed

I read five skills in full and grepped the remaining 25 for risky patterns. I did not
read every skill end to end, check git history or upstream tags, run anything, or test
the permission interaction in finding 2. The author name in the manifests matches this
repo's git user. I made no assumption from that and did not treat it as a trust signal.
