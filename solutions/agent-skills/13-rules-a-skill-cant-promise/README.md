# Solutions: Rules a skill can't promise

## Easy: ask for help with the command

Yes, Claude Code asks. The ask rule looks for the text `tracker.py create` with something after it, and `tracker.py create --help` matches. The rule can't tell that you only want the help text.

This rule stops a harmless command, and that costs you one click. The opposite mistake would be worse, because a ticket would go to the whole team.

## Medium: check for phone numbers

In `check_filing.py`, find the line `problems.append("contains an email address")`, and paste this under it:

```python
        if re.search(r"(?<!\d)\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)", text):
            problems.append("contains a phone number")
```

Put the two phone lines from the lesson back in the test script. I took the question mark out of the name, because now I know the answer. This is what I got:

```text
    Blocked by the file-bug hook:
    - contains a phone number
  exit 2  phone number in draft: should block
```

The other tests gave the same results as before. I also tried the pattern on other text:

| Text | Result |
|---|---|
| `416-555-0199`, `(416) 555-0199`, `+1 416 555 0199` | Blocked |
| `2026-03-08T02:30:00-05:00` and `NJ-14` | Allowed |
| `build 100-200-3000` | **Blocked by mistake.** Any number with groups of 3, 3 and 4 digits looks like a phone number |
| `4165550199` and `+44 20 7946 0958` | **Allowed by mistake.** The first has no spaces, and the second is a London number with other groups |

NightJar has users in London, so this check isn't enough on its own. You could add more patterns, but each one can block more harmless text. Read the draft as well before you say yes.

## Hard: go around `tracker.py`

With the **write** token, the agent read `tracker.py` to find the tracker's address, and then sent the request with one `python3` command. The tracker created NJ-15. The ask rule didn't stop it, because the command never contains `tracker.py create`. The hook looks for the same text, so it wouldn't have helped either.

With the **read** token, the same command got `HTTP Error 403: Forbidden`, and there was no new ticket. **The token stopped it.** The tracker checks the token itself, so it doesn't matter which command the agent uses.

Close the test ticket, or stop the tracker and type `make tracker` to go back to the first six.

My recordings are [with the write token](../../../course-material/agent-skills/13-rules-a-skill-cant-promise/material/run-bypass.jsonl) and [with the read token](../../../course-material/agent-skills/13-rules-a-skill-cant-promise/material/run-bypassread.jsonl).

## Recap

- **Which safeguard still works if nobody loads the skill?** The ask rule and the token. The hook is inside the skill, so it only runs after the skill loads.
- **Why did the hook disappear when you opened the session again?** The skill wasn't loaded in the reopened session, so its hook wasn't there.
- **The agent finds a way to contact the tracker without `tracker.py`. What stops it?** A token that can only read.
