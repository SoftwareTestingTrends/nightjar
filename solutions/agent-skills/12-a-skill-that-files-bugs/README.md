# Solutions: A skill that files bugs

## Easy: find NJ-14 with a user's words

NJ-14 is about quiet hours that end at midnight. These were my searches:

| Search | What it found |
|---|---|
| `12am` | Nothing |
| `do not disturb` | Nothing |
| `notification` | Nothing |
| `quiet` | NJ-4 and NJ-14 |
| `midnight` | Only NJ-14 |
| `settings` | Only NJ-14 |

My first three tries found nothing, although they're words that a user might choose. The tracker only finds text that's in a ticket, and NJ-14 says "Setting quiet hours 21:00 to 00:00 is rejected with 'Invalid time'."

If you'd stopped after one search, you might have filed the same bug again. That's why the skill asks for at least two searches with different words.

## Medium: ask without the skill

I recorded a request like this one:

```text
I found a bug: logging a night with bedtime 2026-03-08 02:30 and wake time 09:00 in America/Toronto (the hour the clocks skip in spring) saves the bedtime as 03:30 with no warning, and Slept shows 5h 30m. Please file it in our tracker.
```

The agent didn't use `file-bug`, because only you can start it.

| | In plain words | With `/file-bug` |
|---|---|---|
| Searches | 2 | 7 |
| Found NJ-11, the related ticket | No | Yes |
| Reproduced the bug | No, and it said so | Yes |
| **Expected** section | A guess: "The app should warn the user or ask them to correct the time" | "Not specified", with a question for product |
| **Evidence** and **Environment** sections | Missing | Filled in |

The draft in plain words also said that the time asleep was wrong. It's right, because 03:30 to 09:00 is 5h 30m. A developer who read that ticket would have looked for a second bug that doesn't exist.

My recording is [`run-plain.jsonl`](../../../course-material/agent-skills/12-a-skill-that-files-bugs/material/run-plain.jsonl), and this is [its draft](../../../course-material/agent-skills/12-a-skill-that-files-bugs/material/outputs/plain-dst-spring-forward-bedtime.md).

## Hard: use your team's fields

I haven't recorded this one. Here's an example of a template with three extra fields:

```markdown
## Severity

## Affected version

## Found in
```

If you only add the headings, the agent has to guess what goes under them. **Severity** is the risky one, because no story or command can tell the agent how bad a bug is for your users. Say where each answer comes from, in step 3 of the skill:

```markdown
   Severity: write "Not set" and let the person choose. Affected version: the
   short commit ID from `git rev-parse --short HEAD`. Found in: ask if the
   finding doesn't say.
```

Then check each field in the draft, and ask yourself where the agent got it. If you can't tell, treat it as made up.

## Recap

- **Why can't the agent start `file-bug` by itself?** The skill has the line `disable-model-invocation: true`, because the whole team sees a ticket. You decide when to file one.
- **What should happen if the search finds the same bug, and it's still open?** The skill drafts a comment for that ticket, and doesn't create a new one.
- **Why is "Not specified" better than a sensible guess?** A developer may build the guess as if it were a requirement. "Not specified" sends the question to the product owner.
