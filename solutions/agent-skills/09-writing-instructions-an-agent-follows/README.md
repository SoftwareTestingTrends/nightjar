# Solutions: Writing instructions an agent follows

## Easy: rewrite the rule

```text
Use made-up people and dates in the test data. People outside our team read this document, and they mustn't see a real customer's sleep diary.
```

It says what to do instead, and it says who could be harmed. The agent can also use the reason for something that the rule doesn't name, such as a screenshot.

## Medium: delete the line about proposed answers

The proposed answers didn't disappear in my run. The document had 32 test cases and 8 open questions, and all 8 had a proposed answer. The output template has a **Proposed answer** column with an example in it, and that was enough.

One criterion got 7 test cases, which is over the limit of 5. I can't say that the missing line caused it, because one of my normal runs had 8.

My version without the line is [`B-without-proposal-line.md`](../../../course-material/agent-skills/09-writing-instructions-an-agent-follows/material/versions/B-without-proposal-line.md). I kept the line in the skill, because its reason helps the next person who edits it.

## Hard: a "Who reads this" section of your own

This example is for a weekly test report:

```markdown
## Who reads this, and why it matters

The release manager reads this on Friday afternoon and decides whether we release on Monday.

- Put anything that could stop the release in the first two lines. The release manager may read this on a phone between meetings.
- Name one person for each open problem. The release manager needs to know who to call.
- Leave out tests that passed as usual. The release manager can't act on them.
```

Check each of your rules in the same way. If you can't say how the rule helps the reader, you may not need it.

## Recap

- **What did the skill need to know before it could write a shorter document?** Who reads the document, and that they review it in one meeting.
- **Why should you check your reference list again?** A shorter document may have lost something important.
- **An instruction doesn't change the result. When would you keep it?** When it's short, and it tells a teammate or a less careful model what you expect. If it's long, take it out.
