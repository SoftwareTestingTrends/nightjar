# Solutions: Get it working in a session first

## Easy: AC3 of S-114

AC3 says that during quiet hours, "the nudge is delivered silently (flag), not skipped".

**Two conditions**

1. A nudge inside the quiet hours is silent.
2. A nudge inside the quiet hours is still delivered.

**A test case for the first condition**

| Condition | Steps | Expected result |
|---|---|---|
| A nudge inside quiet hours is silent | Log 7 nights in Toronto with a bedtime of 23:00. Set quiet hours from 22:00 to 07:00. Open the home page. | The panel shows 22:15 and "Delivered silently (quiet hours)." |

**An open question**

Is a nudge at exactly 22:00 inside quiet hours that start at 22:00? The story doesn't say. The product owner should answer.

## Medium: remove the line about open questions

I haven't recorded the longer request without that line. My short request didn't have it either, so its result shows you what to look for. The agent guessed the answers to two of my four questions:

- **Q1:** which bedtime is in the middle when there's an even number of nights
- **Q4:** how the page shows 10 hours or more, or less than 1 hour

Neither guess was in the agent's reply. I found them inside the tests, as expected results. Go through your own four questions, and look for each one in the **Expected result** column. If a value isn't in the story, the agent guessed it.

## Hard: run it twice more

I scored one run of the longer request. It covered 11.5 of my 12 conditions. The half that it missed was part of R1, because it had no test case for a night that's logged for tonight.

Put your three runs next to each other in a table like this one:

| Condition | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| R1 | Half | | |
| R2 | Yes | | |

If a condition is missing from one run only, it may be chance. If all three runs miss it, the request doesn't ask for it clearly enough, and that's the line to change.

## Recap

- **Why did you write your list before you saw the agent's answer?** The agent's answer would have changed what you thought of. Then you couldn't use your list to check it.
- **My first result covered every condition. Why didn't I use it?** It was Python code, and a product owner can't review that. It also read the source code and guessed two answers.
- **How do you tell a guess from a requirement?** Look for the expected result in the story, or in a document that the story links to. If it isn't there, it's a guess.
