# Solutions: Skills you didn't write

## Easy: the skill that adds the most

It's `auth-session-audit`, with about 260 tokens in each session. The next two, at about 250, are for network checks and bug triage.

All 30 skills together add about 6,208 tokens to every session, even if you only ever use one of them. That's a reason to ask whether you need the whole plugin.

## Medium: review a plugin of your choice

I can't tell you what you'll find in your plugin, so here's how I checked two findings from my own review of Snagly. Both had the file and the line number:

| The review said | What I found at that line |
|---|---|
| The setup steps in the README replace your `USER` setting, at `README.md:134` | `export USER='you@example.com' PASSWORD='...'` |
| `bug-analyzer` can run any Git command without asking, at `skills/bug-analyzer/SKILL.md:5` | `allowed-tools: Read Grep Glob Bash(git:*) Bash(python3:*)` |

Both were right. Pick the two findings that would change your decision, and open those files yourself. If a quote doesn't match the file, check every other finding in the review.

My review is [`snagly-4de2723.md`](../../../course-material/agent-skills/18-skills-you-didnt-write/material/reviews/with_skill/run-1/outputs/reviews/snagly-4de2723.md).

## Hard: where could the token go?

`env_file_candidates` in `jira_client.py` looks for settings in this order:

1. the file that you name with `--env-file`
2. the file in `JIRA_ENV_FILE`
3. `.jira-connector.env` in your home folder
4. the nearest `.env`, starting in the folder you're in and going up

The script takes each setting from the first place that has it. It doesn't check that they all came from the same file.

Suppose your home file has your token, but no `JIRA_URL`. You then run the script in a project that someone else wrote, and its `.env` has a `JIRA_URL` in it. The script takes your token from the first file and the address from the second. It then sends **your token to the address that the other person chose**.

I found this by reading the code, and I didn't run it. To avoid it, keep the address and the token in the same file, and name that file with `--env-file`.

All three of my reviews with the skill warned that a `.env` file could send the token to another address. If yours didn't, check whether the agent opened `jira_client.py`.

## Recap

- **Your permission rules are good. What can a plugin still do without asking you?** Its hooks run by themselves. Its skills can also approve commands before you see them, unless one of your ask rules matches.
- **Why do you write down the commit ID?** The author can use the same version number for different code. Snagly even had two version numbers for the same files. A commit ID always means the same files.
- **No agent obeyed the note in the diary. Why isn't that enough?** I tried one harmless note with one model. A cleverer note or another model could give a different result, and one of the three reports didn't mention the note at all.
