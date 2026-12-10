# Review: Snagly plugin for NightJar testing

Reviewed: 2026-12-07, local checkout at `../snagly` (plugin version 1.3.0 in
`plugin.json`; MIT licence). Review is a static read of the manifests, the Jira
client script and a sample of the skills. Nothing from the plugin was installed
or run.

## Verdict

**Usable, with conditions. Safe to try; don't adopt wholesale.**

I found nothing malicious. But about half of it doesn't fit NightJar, and its
defect workflow collides with the one we already have. Recommend a trial of a
few skills (below), not `--all`.

## What it is

30 markdown "skills" for browser-based web QA (Playwright CLI/MCP), plus one
Python script, `skills/jira-connector/scripts/jira_client.py`. No other code, no
hooks, no MCP server definitions, no install scripts.

## Safety findings

| Area | Finding | Risk |
|---|---|---|
| Executable code | One stdlib-only Python file (~885 lines). Reads Jira creds from env/`.env`, talks only to `JIRA_URL` over verified TLS. No other hosts, no `eval`/`exec`, no obfuscation. | Low |
| Hidden instructions | Grepped all skills for HTML comments, zero-width/bidi characters, "ignore previous"-style text, pipe-to-shell, `curl`/`wget`. None found. | Low |
| Jira writes | `create`, `edit`, `comment`, `attach`, `link`, `transition` are dry-run unless `--apply`. Skills say to show the draft and get a nod first. | Low |
| Credential file search | `jira_client.py` reads `--env-file`, `$JIRA_ENV_FILE`, `~/.jira-connector.env`, then walks up from the CWD for any `.env`. It never overrides already-set variables. A `.env` in a parent directory could silently supply creds. It warns when a local `.env` names a different site. | Medium |
| Runtime downloads | Audit skills fetch axe-core, web-vitals, pixelmatch, Retire.js, `@playwright/test` from npm at run time, unpinned. This is a supply-chain surface. README discloses it. | Medium |
| Tool permissions | Only 3 of 30 skills declare `allowed-tools` (`jira-connector`: `Bash(python3:*)`, plus `bug-analyzer`, `bug-creator`). The rest inherit whatever the session allows. `Bash(python3:*)` allows any Python, not just the Jira client. | Medium |
| Mutating skills | `crud-tester`, `form-fuzzing` and `auth-session-audit` act on live apps (create/delete records, invalidate sessions). They gate on a `tenants.safe_to_mutate` profile entry, but that is a prompt-level rule, not enforcement. | Medium |
| Credentials in browser | `browser-safety` is thoughtful (never fill real passwords as tool args; reuse saved session). Following it means a `state-save` auth file that holds a live session. | Low |
| Provenance | `README` points to `github.com/softwaretestingtrends/snagly` and `plugin.json` names the author as Snagly's author. The checkout has its own `.git`; I did not verify that it matches upstream. | Check |

Inconsistencies: `.claude-plugin/marketplace.json` says version 1.2.3,
`plugin.json` and `.claude-plugin/plugin.json` say 1.3.0. Cosmetic, but pin a
git tag or commit rather than trusting the version number.

## Fit with NightJar

NightJar is a Python/FastAPI wellness app, with its own testing skills
(`browser-check`, `triage-bug`, `verify-fix`, `write-test-cases`,
`test-nightjar`) and a documented bug-bundle contract
(`docs/bug-bundles.md`: `bugs/D-n-…/report.md`, `repro.py`, `ledger.md`).

1. **Jira vs our tracker.** `jira-connector`, `bug-creator`, `bug-analyzer` talk
   to Jira Cloud REST v3 only. Our tracker (`tools/tracker/tracker.py`, `NJ-n`
   keys, `NJ_TRACKER_TOKEN`) is a different API. These three skills won't work
   against it, and if someone points them at a real Jira site they'd write there.
   **Don't install them.**
2. **Competing defect workflow.** Snagly's `bug-triage` / `fix-verifier` use
   `bugs/<id>/` with trace/screenshot/console files and no `repro.py` exit-code
   contract. Ours expects `repro.py` (exit 1 = present, 0 = fixed) and the
   `D-n` ledger statuses. Running both would produce bundles our `verify-fix`
   can't rerun. Keep ours.
3. **Overlap.** `test-case-writer`, `flow-runner`, `bug-triage`, `fix-verifier`
   duplicate what we have. Two skills with near-identical triggers will fight
   over routing (`start-testing` vs our `test-nightjar`).
4. **Irrelevant to this app.** `figma-compare`, `seo-audit`, `i18n-audit`,
   `email-verification`, `cross-browser-matrix` (partly), `link-audit`,
   `user-guide`, `qa-onboarding` target public multi-page sites. NightJar is a
   single-page diary with no email, no i18n and no Figma source here.
5. **Plausibly useful.** `accessibility-audit` (axe-core on the diary page),
   `performance-audit`, `network-assertion` (mock API 500/empty states on the
   page), `form-fuzzing` (diary/CSV import inputs, timezone edge cases),
   `visual-snapshot`/`visual-regression`, `e2e-codegen` (though `make e2e` already
   exists), `security-hygiene` (headers/cookies on the local app).
6. **Project rules.** NightJar's `CLAUDE.md` says never call the real Claude API
   in tests and keep logic off the real clock. Snagly's browser skills drive the
   running app only, so they don't conflict, but none of them know about
   `make test` / `make e2e`. Treat their output as exploratory, not as a
   replacement for those gates.

## Recommendation

1. Do not run `npx skills add … --all` or install the whole plugin.
2. If trialling, copy only `accessibility-audit`, `network-assertion`,
   `form-fuzzing` and `browser-safety` into a scratch checkout, not this repo.
3. Skip all Jira skills and `bug-triage`/`fix-verifier`, or add a tracker adapter
   as a separate piece of work if the team wants it.
4. Pin the source to a reviewed commit. Disable marketplace auto-update (README
   notes it is opt-in).
5. Run against `127.0.0.1` only. Never put real credentials in `.env`; NightJar
   needs none.
6. If the Jira client is ever used: pass `--env-file` explicitly, run `whoami`
   and check `base` first, and use a least-privilege token.

## Not covered

- I read the manifests, `jira_client.py`, `browser-safety`, `jira-connector`,
  `bug-creator`, `bug-triage`, `fix-verifier`, `crud-tester`, `start-testing`
  and `targets/README.md` in full. The other ~21 skills got only a pattern scan,
  not a line-by-line read.
- I didn't diff the checkout against the GitHub upstream or check git history.
- I didn't execute anything, so runtime behaviour (npm fetches, Playwright
  installs) is described from the docs, not observed.
