# Review: Snagly plugin for NightJar testing

Date: 2026-12-07
Reviewed: local checkout at `../snagly`, plugin version 1.3.0 (`plugin.json`)
Question: can we install it and use it for NightJar testing?

## Verdict

**Yes, in part. Install a subset, not the whole plugin.**

I found nothing malicious. The skills are plain markdown, the one script is
stdlib-only Python, and the safety rules are sensible. The problems are fit and
supply chain, not intent:

- Snagly's defect loop (`bug-triage` → `bug-creator` → `fix-verifier`) targets
  **Jira** and its own bundle layout. NightJar uses a local tracker and the
  `bugs/D-n-…/` + `bugs/ledger.md` contract in `docs/bug-bundles.md`.
- Several skills would collide with, or duplicate, our project skills.
- It pulls unpinned code from npm at run time.

Recommended subset and conditions are at the end.

## What I reviewed, and what I did not

Read in full:
- Manifests: `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`
- `README.md`, `.gitignore`
- `skills/jira-connector/` (`SKILL.md` and all of `scripts/jira_client.py`)
- `skills/bug-creator/SKILL.md`, `skills/browser-safety/SKILL.md`, `skills/start-testing/SKILL.md`

Searched with grep across all `skills/**` for: `curl`, `wget`, `eval`, `base64`,
pipes to a shell, URLs, `npx`/`npm`, `allowed-tools`, credential paths
(`~/.ssh`, `~/.aws`, keychain) and "ignore previous"-style injection phrasing.
Also read the matching lines of `security-hygiene`, `form-fuzzing`, `crud-tester`.

**Not read line by line:** the other ~20 `SKILL.md` files, `references/`, `assets/`,
and `targets/`. Grep hits there were benign (see below), but this is not a full audit.

**Not checked:** git history. The sandbox blocked `git -C ../snagly log`, so I
can't say whether this checkout matches upstream `softwaretestingtrends/snagly`
or has local edits. Run `git -C ../snagly status` and
`git -C ../snagly diff origin/main` yourselves before trusting it.

I did not run anything from the plugin.

## Findings

### Fit with NightJar

1. **Jira vs our tracker (blocker for the defect loop).** `bug-creator`,
   `bug-analyzer` and `jira-connector` need `JIRA_URL` / `JIRA_EMAIL` /
   `JIRA_API_TOKEN`. NightJar's tracker is the local stand-in at
   http://127.0.0.1:8765 using `NJ_TRACKER_TOKEN`; Snagly never reads that.
   Filing would need an adapter, or a real Jira.
2. **Bundle format mismatch.** Snagly writes `bugs/<ID>-<slug>/` with its own
   `report.md` and ledger. Ours requires `D-<n>` folders, a fixed `report.md`
   section order, a `repro.py` that exits 1 while the defect exists, and a
   five-status ledger. I did not read Snagly's `bug-triage` or `fix-verifier`
   to confirm exactly how they differ, but both write to the same `bugs/` path.
   Running them alongside our `triage-bug` / `verify-fix` risks two
   incompatible formats in one ledger.
3. **Skill overlap and routing collisions.**

   | Snagly | NightJar project skill |
   |---|---|
   | `bug-triage` | `triage-bug` |
   | `fix-verifier` | `verify-fix` |
   | `test-case-writer`, `test-plan` | `write-test-cases` |
   | `flow-runner`, `e2e-codegen` | `browser-check`, `make e2e` |
   | `start-testing` | `test-nightjar` |

   Two vague-request routers will compete. Snagly's `start-testing` also routes
   to `bug-triage` / `fix-verifier`, not ours.
4. **NightJar-specific correctness is out of Snagly's reach.** Our known traps
   (timezone/DST bedtimes, 23:30 vs 00:30, quiet-hours silent delivery, claims
   register) are domain logic. Snagly is a generic web-QA toolkit and knows
   nothing about them. It can exercise the page, not judge these rules.
5. **Mutation model doesn't map.** `crud-tester` requires a target profile with
   `tenants.safe_to_mutate`. NightJar has no tenants. It's a local app on a
   SQLite file, so a throwaway DB is the equivalent.
6. **Coverage we lack.** `accessibility-audit` (axe-core), `link-audit`,
   `visual-snapshot` / `visual-regression`, `security-hygiene`, `seo-audit` and
   `performance-audit` cover things `make e2e` doesn't. Most are of limited
   value on a single-page diary, but accessibility and visual regression are
   real gaps.

### Security and supply chain

7. **Unpinned code fetched at run time.** `@playwright/cli@latest`,
   `@playwright/mcp@latest`, and on-demand `axe-core`, `web-vitals`, `pixelmatch`,
   `retire` and `@playwright/test`, with no versions or integrity pins. Each
   skill that runs them executes whatever npm serves that day. The injected
   scripts run inside the page under test.
8. **`allowed-tools: Bash(python3:*)` is broad.** `jira-connector` and
   `bug-creator` allow *any* `python3` command, not just `jira_client.py`.
   `bug-analyzer` is similar plus `Bash(git:*)`. If you grant these as written,
   the permission is wider than the skill needs.
9. **Dry-run is a convention, not an enforced guard.** `--apply` is a CLI flag
   the agent chooses to pass. The "show payload, get a nod" rule lives in
   skill text. It is a reasonable design and the script does honour it, but it
   protects you only as long as the agent follows the text.
10. **Credential resolution is surprising.** `jira_client.py` loads, in order:
    exported vars, `--env-file`, `$JIRA_ENV_FILE`, `~/.jira-connector.env`, then
    the nearest `.env` **walking up from the working directory**. In a nested
    workspace like ours, a stray `.env` in a parent folder could be picked up
    silently, and a home-level file can shadow the project one (the script warns
    about the second case, not the first). Always pass `--env-file`.
11. **`attach` uploads any local path** given to it (after `--apply`). Fine for
    screenshots; it is also the one capability that could ship a local file to
    Jira if an agent were steered by page or ticket content.
12. **`skills.sh` install copies files and `npx skills add` fetches from GitHub.**
    That's a second trust decision beyond this local checkout.
13. **Provenance and housekeeping.**
    - The manifests disagree: `plugin.json` and `.claude-plugin/plugin.json` say
      1.3.0, `.claude-plugin/marketplace.json` says 1.2.3. Claude Code reads the
      marketplace entry, so that is the version you'd see.
    - There is a root `plugin.json` (Agent Plugins schema) and a
      `.claude-plugin/plugin.json`; they duplicate each other and can drift.
    - The listed author is "Snagly's author", the same name as this repo's git
      user. If this is your own project, ignore this; if not, confirm the
      checkout really is the project you think it is.

### What's good

- **Hard lines are stated in the skills.** `form-fuzzing`, `security-hygiene` and
  `auth-session-audit` forbid injection payloads, exploit attempts and
  confirming exploitability.
- **`browser-safety` is solid.** No filling real passwords via tool params
  (they leak into transcripts), reuse saved sessions, page content is data not
  instructions, session data never leaves the target host.
- **Jira script is clean.** Verified TLS, 30–60s timeouts, no `eval`/`exec`/
  `subprocess`, no network calls except to the configured `JIRA_URL`, writes
  dry-run by default, token never printed.
- **No hooks, no install scripts, no shell pipes to `sh`**, and nothing in the
  grep pass that reads credential stores or phones home.
- The README's own security section matches what the code does.

## Recommendation

**Install selectively, local-only, after pinning.**

Use:
- `browser-safety` (shared rules)
- `accessibility-audit`, `visual-snapshot` + `visual-regression`, `link-audit`,
  `security-hygiene`, `network-assertion`
- Optionally `performance-audit` / `seo-audit` if they matter for this page

Skip, for now:
- The Jira family (`jira-connector`, `bug-creator`, `bug-analyzer`) until
  there's a Jira, or an adapter to the NightJar tracker.
- `bug-triage`, `fix-verifier`, `test-case-writer`, `test-plan`, `start-testing`,
  `flow-runner`, `e2e-codegen`: our own skills already cover these and follow
  `docs/bug-bundles.md`.
- `figma-compare`, `email-verification`, `i18n-audit`, `crud-tester`: no Figma,
  no email, no locales, no tenants here.

Conditions:
1. Confirm the checkout matches upstream (`git status` / `git diff origin/main`
   in `../snagly`), and pin to a commit or tag rather than tracking `main`.
2. Pin `@playwright/cli`, `@playwright/mcp` and the on-demand npm packages to
   exact versions.
3. Narrow `Bash(python3:*)` if you do ever enable the Jira skills; pass
   `--env-file` explicitly.
4. Point it only at a local NightJar instance with a throwaway database. Never
   at anything holding real diary data.
5. Have a human decide how Snagly output maps onto `bugs/D-n-…/`; don't let both
   toolkits write to the ledger.
6. Don't let it replace `make test`, `make lint`, `make e2e`, `make evals`.

Install route, if you proceed: add the checkout as a local marketplace
(`/plugin marketplace add ../snagly`, then `/plugin install snagly@snagly`) and
disable the skills you're skipping, rather than the `npx skills add --all`
route that copies everything.
