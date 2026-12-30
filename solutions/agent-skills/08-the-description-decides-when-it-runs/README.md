# Solutions: The description decides when it runs

## Easy: two requests and two near-misses

| Request | Should it load? | Why |
|---|---|---|
| `negative cases for the CSV export story?` | Yes | It plans what to test for a story |
| `draft a checklist of what to verify for S-116` | Yes | It's the same job with another name |
| `write unit tests for check_text in src/nightjar/claims.py` | No | It asks for test code |
| `turn docs/test-cases/S-116.md into pytest tests` | No | The test cases already exist, and it asks for code |

Both near-misses share words with the skill, such as "tests" and "test cases". That's what makes them useful.

## Medium: test your four requests

Use the same format as in the lesson, and give each request its own `id`. With my last description, 9 of the 10 requests that should load the skill passed, and so did all 10 near-misses. This was the one that failed:

```text
FAIL 0.00  first: ['Read', 'Read', 'Read']  list the edge cases we need to check for docs/stories/S-116.md
```

I let it run on twice more. One run read the story and answered in the chat. The other read the story, loaded the skill as its second step, and wrote the document.

The request names a file, so the agent opened that file first. The test only looks at the first step, so it counts that as a failure. For this request, a list in the chat is also a good answer. I'd change what I expect and keep the description. If your team always wants a document, change the description, and test every request again.

The full output is in [`v3-train.txt`](../../../course-material/agent-skills/08-the-description-decides-when-it-runs/material/results/v3-train.txt).

## Hard: a description for your own work

Here's an example for a skill that writes release notes. I wrote the requests first:

| Request | Should it load? |
|---|---|
| `write the release notes for 2.4` | Yes |
| `what changed since the last release? I need to tell support` | Yes |
| `summarise this sprint's tickets for customers` | Yes |
| `add a line to CHANGELOG.md for my fix` | No |
| `is 2.4 ready to release?` | No |
| `write a commit message` | No |

Then I wrote the description:

```text
Turns the finished tickets of a release into release notes that customers and support can read. Use whenever someone needs to tell people outside the team what changed, even if they never say "release notes". Not for commit messages, changelog lines or deciding whether a release is ready.
```

I haven't run this one. It shows the order of the work. Because the near-misses came first, I knew what to put in the last sentence.

## Recap

- **Why is "automate TC-116-30" a better test than a question about the weather?** It uses words that are close to the skill's job, so a description that's too wide would load the skill by mistake. The weather would never load it.
- **I added "scenarios", and the request about scenarios passed. Why doesn't that prove much?** I'd already seen that request fail, and I copied its word. Other words that I hadn't added still failed.
- **A request fails the trigger test. What do you look at first?** Follow the session past its first step. Then ask whether what the agent did was wrong.
