# Solutions: How an agent session works

## Easy: ask where the banned words come from

The answer should name `claims/register.yaml`. The words are in the part of the file called `banned`, and `src/nightjar/claims.py` reads them.

I haven't recorded this question. Your agent may need few tool calls, or none, because `CLAUDE.md` already names both files and the agent gets that text when the session starts. If you count more, look at what it opened. It may have checked that the file really is there, which is a good habit.

## Medium: the same fix in auto mode

I haven't recorded this one either, so write down your own numbers. In manual mode, Claude Code asks you before it runs a command or edits a file, unless a rule already allows it. In auto mode, a second model checks each action, and it usually lets a test run or a small edit through without asking you.

The fix should be the same in both:

```diff
-    if len(recent) <= MIN_NIGHTS:
+    if len(recent) < MIN_NIGHTS:
```

Fewer questions also means that you see less while the agent works. Read `git diff` afterwards, whichever mode you use.

## Hard: take away the permission to edit

Expect Claude Code to refuse the edit to `src/nightjar/sleep_window.py`. Nobody is there to say yes in a recorded session, so an action that no rule allows is refused.

Look for it in the last line of your recording:

```bash
tail -1 run.jsonl | grep -o '"permission_denials":.*'
```

The list should have an entry for `Edit`, with the path of the file. The agent may then try another way to change the file, such as a shell command, so you may see more than one entry. `git diff --stat` should show no change in `src/`.

I haven't recorded the session without that line. With the line in place, my list of refused actions was empty.

## Recap

- **The agent says that all the tests pass. How would you check?** Run `make test` yourself, or find the test command and its output in the transcript.
- **What's the difference between asking and a `deny` list?** The agent can forget or misread a request. Claude Code enforces the `deny` list, whatever the agent decides.
- **Why does a recorded session refuse an action?** There's nobody to answer the question, so Claude Code says no.
