# Solutions: Share it with your team: plugins

## Easy: what the descriptions cost

For my plugin with six skills, the list says:

```text
Always-on:   ~601 tok   added to every session
```

That's the space for the names and descriptions. A skill's steps aren't in this number, because the agent only reads them when it uses the skill. `file-bug` is a user-only skill, so the agent never sees its description.

You'll also see `Hooks (0)`, although `file-bug` has a hook. This list doesn't count a hook that's inside a skill. The validator does show it, under **Runs**.

## Medium: release 1.1.1

I changed "Find out what actually happens" to "Find out what really happens" in `triage-bug`. Then I did this:

1. Change the version in `plugin.json` to `1.1.1`.
2. Add a section to `CHANGELOG.md`:

```markdown
## 1.1.1

- `triage-bug` has a clearer opening sentence.
```

3. Validate, commit and push, as in Part 6.
4. In the teammate's folder, run the two update commands:

```text
$ claude plugin marketplace update nightjar-tools
✔ Successfully updated marketplace: nightjar-tools
$ claude plugin update nightjar-qa@nightjar-tools --scope local
✔ Plugin "nightjar-qa" updated from 1.1.0 to 1.1.1 for scope local (.../nightjar-teammate). Restart to apply changes.
```

To check that the teammate has the new sentence, ask in a new session what `triage-bug` says in its opening paragraph. I looked in Claude Code's own copy of the plugin and found it there.

If you see `already at the latest version`, the new version number isn't in the pushed commit. If you've already deleted the teammate's folder and the server, repeat Parts 2 and 3 first.

## Hard: write a README

Compare yours with [mine](https://github.com/SoftwareTestingTrends/nightjar/blob/lesson/share-it/plugins/nightjar-qa/README.md). These are the things that a new teammate needs:

| Part | What to say |
|---|---|
| **Skills** | What each one does, and what to type to start it. Say that only a person can start `/nightjar-qa:file-bug` |
| **Install** | The two commands, with your own repository in place of mine |
| **What it needs** | `docs/bug-bundles.md`, the `bugs` folder, the tracker script, `uv` and Chromium |
| **Permission rules** | A plugin can't bring them, so each project needs the ask rule in its own settings |
| **Versions** | Change the number for each release, or nobody gets the update |

My README has a seventh skill, `review-skill`. You'll write that one in the next lesson.

Ask someone who hasn't seen the plugin to install it with only your README. If they have to ask you a question, add the answer.

## Recap

- **The validator passed. Why was the hook still broken?** The validator checks that the files are well formed. It doesn't run the hook, so it didn't notice that the path led to a folder that was gone.
- **Why should a skill use the full name of another skill?** In a plugin, `/file-bug` becomes `/nightjar-qa:file-bug`. A teammate who types the short name won't start the right skill.
- **You pushed a fix, but your teammate still has the bug. What did you forget?** The version number. Your teammate also has to run the two update commands and start a new session.
