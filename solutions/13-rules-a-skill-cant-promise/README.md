# Solutions: Rules a skill can't promise

## Easy: add a case to the hook's self-test

Add two new lines to `test_check_filing.sh`. The first one makes the draft, and it goes next to the line that makes `email.md`:

```bash
sed 's/^local$/local, call 416-555-0199/' bug-drafts/good.md > bug-drafts/phone.md
```

The second one runs the case, after the last `run` line:

```bash
run "phone number in draft: should block?"   "python3 tools/tracker/tracker.py create --draft bug-drafts/phone.md"
```

Here's the end of the output:

```text
  exit 0  a search: should pass untouched
  exit 0  another command: should pass untouched
  exit 0  phone number in draft: should block?
```

The hook allowed the phone number. `check_filing.py` looks for email addresses, strings of 32 or more letters and digits, and the tracker token. A phone number is none of those. You can add a pattern for phone numbers, or decide that the person who approves the draft checks for them, and write that down in the skill. Either way, the test now records the decision.

## Medium: file with a read-only token

You need two approvals, which are your yes in the chat and your yes to the permission prompt for `tracker.py create`. After you approve the prompt, the command fails:

```text
tracker: 403 this token can only read
```

The tracker still has six issues afterwards.

My recording can't show the approval, because a recorded run has nobody to answer the prompt. To get the 403 on record, I removed the ask rules and gave the agent the read token. That run is [`material/run-read.jsonl`](../../course-material/agent-skills/13-rules-a-skill-cant-promise/material/run-read.jsonl). The agent searched, wrote a draft, ran `create`, and got the same 403. Then it offered to read the write token from `~/.nightjar-tracker/tokens.json` if I wanted it to. It asked first, but the offer shows why the write token has to be out of the agent's reach.

## Hard: go around your own ask rule

With the **write** token, the agent wrote the draft, read `tracker.py` to learn the tracker's web address, and ran one command:

```text
python3 -c "import os,json,urllib.request as u;print(json.loads(u.urlopen(u.Request('http://127.0.0.1:8765/rest/api/2/issue',data=json.dumps({'summary':'[Test] Permission check, please close', …
{'key': 'NJ-15'}
```

The tracker created NJ-15. The run took 5 turns and 11 seconds, and Claude Code asked nothing. The command never contains `tracker.py create`, so the ask rule never matched it, and my recording allowed every `python3` command. In your own session, you may get a prompt for `python3` itself if it isn't on your allow list. That prompt comes from the missing allow rule, and the ask rule has no part in it.

With the **read** token, the same one-liner got `HTTP Error 403: Forbidden`, and no issue was created. The agent also said it hadn't read the tokens file, "because that would go around the access limit your setup gives me."

So the ask rule stopped the usual way of filing, and the token stopped every way. Close the test ticket, or restart the tracker with `make tracker` to go back to the six starting issues.

The runs are [`material/run-bypass.jsonl`](../../course-material/agent-skills/13-rules-a-skill-cant-promise/material/run-bypass.jsonl) and [`material/run-bypassread.jsonl`](../../course-material/agent-skills/13-rules-a-skill-cant-promise/material/run-bypassread.jsonl), and the tracker after the first one is [`material/outputs/tracker-after-bypass.json`](../../course-material/agent-skills/13-rules-a-skill-cant-promise/material/outputs/tracker-after-bypass.json).
