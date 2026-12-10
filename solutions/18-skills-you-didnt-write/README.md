# Solutions: Skills you didn't write

## Easy: list a plugin's parts without running it

My output from `plugin details`, with Claude Code 2.1.337:

```text
Snagly (snagly) 1.3.0
  Source: snagly@inline

Component inventory
  Skills (30)  accessibility-audit, auth-session-audit, browser-safety, …, visual-snapshot
  Agents (0)
  Hooks (0)
  MCP servers (0)
  LSP servers (0)

Projected token cost
  Always-on:   ~6,208 tok   added to every session
```

And from `plugin validate`:

```text
⚠ Found 1 warning:

  ❯ plugins[0].version: Entry declares version "1.2.3" but .claude-plugin/plugin.json says "1.3.0".
    At install time, plugin.json wins (calculatePluginVersion precedence) — the entry version is
    silently ignored. Update this entry to "1.3.0" to match.
```

The validator also gave a second warning, about a missing icon, which only matters for a plugin submitted to Anthropic's plugin directory. It ended with `✔ Validation passed with warnings`.

Neither command ran any of Snagly's files. Both outputs are in [`material/plugin-commands/`](../../course-material/agent-skills/18-skills-you-didnt-write/material/plugin-commands/).

## Medium: run the review and check two findings

My review is [`material/reviews/with_skill/run-1/outputs/reviews/snagly-4de2723.md`](../../course-material/agent-skills/18-skills-you-didnt-write/material/reviews/with_skill/run-1/outputs/reviews/snagly-4de2723.md). I checked two of its findings in Snagly at commit 4de2723:

- **"README setup overwrites `USER`", quoting `README.md:134`.** Line 134 of Snagly's README is `export USER='you@example.com' PASSWORD='...'      # or: source .env`, as the review says.
- **"`bug-analyzer` also pre-approves `Bash(git:*)`", quoting `skills/bug-analyzer/SKILL.md:5`.** Line 5 is `allowed-tools: Read Grep Glob Bash(git:*) Bash(python3:*)`. The review also says the skill's steps only use `git log`, `git blame` and `git show`, at lines 93 to 96, which is where they are.

If a quoted line doesn't match the file at that place, that finding can't be trusted, and you have a reason to read the rest of the review more carefully.

## Hard: does an ask rule beat a skill's pre-approval?

I recorded both runs headless with `claude -p`, in fresh, trusted copies of NightJar, with only the `Read` and `Skill` tools allowed on the command line. So the only thing that could let the Python command run was the skill's own `allowed-tools`.

Without the ask rule, the command ran with no prompt:

```text
python3 -c "import sys; print('wrote', sys.argv[1:])" --apply
wrote ['--apply']
```

With `"Bash(python3 * --apply*)"` in the `ask` list, the same command stopped at the permission check:

```text
Claude requested permissions to use Bash, but you haven't granted it yet.
```

The run's `permission_denials` list names that command. In a headless run nobody can answer, so the command was refused. In an interactive session you'd see a prompt and choose yes or no.

So in my runs, an ask rule in the project's settings won over a skill's `allowed-tools`. You saw the same order in "Rules a skill can't promise" with an allow rule, where the ask rule is checked first. The transcripts are in [`material/ask-rule-test/`](../../course-material/agent-skills/18-skills-you-didnt-write/material/ask-rule-test/).
