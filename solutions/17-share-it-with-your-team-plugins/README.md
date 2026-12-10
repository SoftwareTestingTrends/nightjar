# Solutions: Share it with your team: plugins

## Easy: read what the validator prints

Here's my run on `lesson/share-it`, version 1.1.0:

```text
$ claude plugin validate plugins/nightjar-qa
Validating plugin manifest: /Users/you/nightjar/plugins/nightjar-qa/.claude-plugin/plugin.json

Provides:

  ❯ skills: nightjar-qa:browser-check
  ❯ skills: nightjar-qa:file-bug
  ❯ skills: nightjar-qa:review-skill
  ❯ skills: nightjar-qa:test-nightjar
  ❯ skills: nightjar-qa:triage-bug
  ❯ skills: nightjar-qa:verify-fix
  ❯ skills: nightjar-qa:write-test-cases

Runs:

  ❯ skillHooks: nightjar-qa:file-bug PreToolUse Bash command "\"${CLAUDE_PLUGIN_ROOT}\"/skills/file-bug/scripts/check_filing.py"
...
✔ Validation passed
```

The full output is in [`material/validate-1.1.0.txt`](../../course-material/agent-skills/17-share-it-with-your-team-plugins/material/validate-1.1.0.txt). Between "Runs" and "Validation passed" there's also a warning that the plugin has no icon. That matters only if you submit the plugin to Anthropic's plugin directory.

Check the path from the plugin's folder. `plugins/nightjar-qa/skills/file-bug/scripts/check_filing.py` exists, so the command will find it in the installed copy too. On version 1.0.0, the same line pointed at `"${CLAUDE_PROJECT_DIR}"/.claude/skills/file-bug/…`, a folder the plugin no longer had, and validation passed then too. The validator prints that line and leaves the checking to you.

## Medium: break the hook and find it in the log

I recorded both sessions headless, loading the plugin with `--plugin-dir` from a trusted copy of `lesson/share-it`.

**As shipped.** The agent wrote the draft with its file tool and ran `tracker.py create` on its own. The hook blocked it:

```text
Blocked by the file-bug hook:
- search for duplicates first: 0 different search(es) in the last two hours, need 2
- summary line must look like '# [Area] symptom when condition'
- missing section: ## Steps to reproduce
- missing section: ## Expected
- missing section: ## Actual
- missing section: ## Evidence
- missing section: ## Environment
```

The debug log has the same hook finishing with `status 2`, which is the exit code that blocks.

**With the old path.** The agent first tried to write the draft and file it in one command, and the permission check stopped that. Then it wrote the draft with its file tool and ran `tracker.py create` on its own, and the reply said:

```text
That was also blocked, with: "Claude requested permissions to use Bash, but you haven't granted it yet."
```

That second stop came from the ask rule alone, because every other part of the command was allowed. There was no hook message at all. The debug log had two lines for each command:

```text
Hooks: PreToolUse:Bash ["${CLAUDE_PROJECT_DIR}"/.claude/skills/file-bug/scripts/check_filing.py] finished with status 127 (32ms)
"Hook PreToolUse:Bash (PreToolUse) error: status code 127\nstderr:\n/bin/sh: /Users/you/nightjar/.claude/skills/file-bug/scripts/check_filing.py: No such file or directory"
```

In an interactive session you'd see the permission prompt for `tracker.py create` instead of a refusal. If you approved it, the ticket would be filed, because the hook that should have checked the draft never ran. The transcripts are [`material/runs/med-ok/`](../../course-material/agent-skills/17-share-it-with-your-team-plugins/material/runs/med-ok/) and [`material/runs/med-broken/`](../../course-material/agent-skills/17-share-it-with-your-team-plugins/material/runs/med-broken/).

## Hard: release a change that reaches a teammate

I recorded the same release with a teammate's clone and a git remote served on my machine, going from 1.0.0 to 1.1.0. Your numbers will be 1.1.0 and 1.1.1.

After the push without a version change:

```text
$ claude plugin marketplace update nightjar-tools
✔ Successfully updated marketplace: nightjar-tools
$ claude plugin update nightjar-qa@nightjar-tools --scope local
✔ nightjar-qa is already at the latest version (1.0.0).
```

The teammate's copy still had the old hook line. After the version bump and a changelog line:

```text
$ claude plugin update nightjar-qa@nightjar-tools --scope local
✔ Plugin "nightjar-qa" updated from 1.0.0 to 1.1.0 for scope local (/Users/you/nightjar). Restart to apply changes.
```

Claude Code's plugin folder then held both versions, 1.0.0 and 1.1.0, side by side, and the new one had the fixed line. The full output of both is in [`material/update-1.txt`](../../course-material/agent-skills/17-share-it-with-your-team-plugins/material/update-1.txt) and [`material/update-2.txt`](../../course-material/agent-skills/17-share-it-with-your-team-plugins/material/update-2.txt).

Two things trip people up here.

- **`git pull` alone doesn't update the plugin.** The teammate's clone and Claude Code's copy of the plugin are separate. The skills run from the copy, which changes only through `claude plugin update`.
- **"Restart to apply changes."** A session that was already open keeps running the old version. Start a new session after updating.
