# Solutions: How an agent session works

## Easy: ask a question and count the tool calls

When I asked this question in a recorded run, in a copy of NightJar that Claude Code didn't trust yet, the agent started without `CLAUDE.md`. It made three tool calls, all of them commands that only look at things:

```text
grep -rilE "bedtime|bed_time|sleep" . --exclude-dir=.git | head -30
ls; ls src* 2>/dev/null; grep -rilE "sleep.?window|usual bedtime|typical bedtime" . ...; cat tests/test_sleep_window.py | head -40
cat src/nightjar/sleep_window.py
```

Then it answered:

```text
`src/nightjar/sleep_window.py` works out your usual bedtime, in the `usual_bedtime()` function.

It needs at least 7 nights (`MIN_NIGHTS = 7`). With fewer than that it returns `None`, a "cold start"
where it doesn't guess. It looks at up to the most recent 14 nights (`WINDOW_NIGHTS = 14`) and takes
the median local bedtime.
```

In a folder you trust, `CLAUDE.md` is in the context from the start, and its line about `sleep_window.py` lets the agent skip the search. When I asked in my own trusted `nightjar` folder, the agent read that one file and answered. Your agent may also search with different commands, or use its own search and read tools instead of `grep` and `cat`. That's fine. The answer should still name the file and the 7 nights, and the agent shouldn't have asked you for permission.

## Medium: watch the permission prompts, then find the transcript

In manual mode, the agent should ask before it runs `make test`, and again before it edits `src/nightjar/sleep_window.py`. If you started plain `claude`, the session was in auto mode, and the classifier probably let both actions run without asking. The fix is one character:

```diff
-    if len(recent) <= MIN_NIGHTS:
+    if len(recent) < MIN_NIGHTS:
```

The last test run should end like this:

```text
======================= 66 passed, 1 deselected in 0.86s =======================
```

The transcript listing looks something like this. The folder name is your project's path with every `/` replaced by `-`, and the file name is the session's ID:

```text
$ ls -t ~/.claude/projects/*nightjar*/ | head -3
9ea2fad9-023c-480a-8a3f-bcd3dab54302.jsonl
...
```

If the agent changed a file in `tests/`, or edited the test instead of the code, you've found something worth a closer look. The request said "Don't change the tests", and without a deny rule nothing enforces that.

## Hard: give permissions in a file and record a run

Here's my recorded run of the same request, with the same settings file:

```text
$ tail -1 run.jsonl | grep -o '"num_turns":[0-9]*'
"num_turns":5
$ tail -1 run.jsonl | grep -o '"permission_denials":\[\]'
"permission_denials":[]
$ git diff --stat
 src/nightjar/sleep_window.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

If the second `grep` prints nothing, something was refused. Look at the whole last line with `tail -1 run.jsonl`. Its `permission_denials` list names each refused action. There are two usual causes. Either the folder isn't trusted yet, so the allow list is ignored, or a command doesn't match any of your rules. The list shows the exact command that was refused, so you can compare it with the rules in your settings file.
