# Solutions: Anatomy of a skill

## Easy: write the skill and validate it

Here's the file, at `.claude/skills/bug-title/SKILL.md`:

```markdown
---
name: bug-title
description: Writes a one-line bug title in the team's format from a finding. Use when someone asks for a bug title, a ticket title or a summary line for a defect they found.
---

# Write a bug title

1. Start with the area of the app in square brackets, such as [Diary], [Nudge] or [Export].
2. Say what happens, then what should happen, as "X instead of Y".
3. If the finding says when it happens, end with that, for example "when the diary has several nights".
4. Keep the title under 90 characters. Don't use the words "broken", "doesn't work" or "issue".
5. Reply with the title only.
```

And here's the validator's output:

```text
$ claude plugin validate .claude/skills
Validating components in: /Users/you/nightjar/.claude/skills

✔ Validation passed
```

Read the whole output, not only the last line. When I left out the closing line of dashes, the validator still ended with `✔ Validation passed with warnings`, and the warning above it said `No frontmatter block found`. That skill has no name and no description at all.

The validator also didn't complain when I put the skill in a folder called `bug-titles`, with `name: bug-title` inside. The Agent Skills standard says the two must match, so other agents may reject a skill like that.

## Medium: make it trigger, then check its rules

In my run with a different finding, the agent's first step was `Skill bug-title`, and its whole reply was:

```text
[Export] CSV lists nights newest first instead of oldest first when diary has several nights
```

```text
$ python3 -c "print(len('[Export] CSV lists nights newest first instead of oldest first when diary has several nights'))"
92
```

The title is 92 characters long, which is over the skill's limit of 90. The agent followed every other step. Your title will be different, and it may well be under 90. Either way, the count came from a script and not from reading the title. A rule that needs an exact count is a good candidate for a script inside the skill.

## Hard: break it and see what changes

```text
$ claude plugin validate .claude/skills
Validating skill: /Users/you/nightjar/.claude/skills/bug-title/SKILL.md

✘ Found 1 error:

  ❯ frontmatter: YAML frontmatter failed to parse: YAML Parse error: Unexpected EOF.
    At runtime this skill loads with empty metadata (all frontmatter fields silently dropped).

✘ Validation failed
```

With the broken skill, my recorded runs gave these results:

- When I asked for a bug title in my own words, the agent still loaded `bug-title` first and replied with a title in the team's format.
- When I asked for "the one-line summary for a ticket", it also loaded the skill, just as the working version did.
- When I typed `/bug-title` followed by the finding, the skill ran, and the reply was a title in the team's format.

The session looked normal in every case, even though the agent was no longer using the description you wrote. Only the validator showed that.
