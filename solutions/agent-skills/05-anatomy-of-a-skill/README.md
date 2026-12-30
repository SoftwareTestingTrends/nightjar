# Solutions: Anatomy of a skill

## Easy: start the skill by name

I tried this with the broken skill from Part 5, and it still worked. This was the whole reply:

```text
[Export] Nights listed newest first instead of oldest first, when the diary has several nights
```

When you type a skill's name, the agent doesn't need to compare your request with the description. The skill starts even if the description is broken. That makes this a good way to test the steps, but it tells you nothing about the description.

## Medium: use your own areas

Here's an example for a shopping app. Only step 1 changes:

```markdown
1. Start with the area of the app in square brackets: [Search], [Basket], [Checkout] or [Account].
```

I also took out "such as", so the agent has a fixed list to choose from. Then it can't invent a new area for each bug. If some of your bugs don't fit, add `[Other]`, and tell the agent when to use it.

Run the validator after the change. The skill should still pass.

## Hard: count the characters in five titles

My recordings for this lesson have five titles for the same finding. Three of those sessions used the broken skill, but the steps in it were the same:

| Title | Characters | Sessions |
|---|---|---|
| `[Export] CSV lists nights newest first instead of oldest first when diary has several nights` | 92 | 4 |
| `[Export] Nights listed newest first instead of oldest first, when the diary has several nights` | 94 | 1 |

The limit is fewer than 90, so the agent didn't keep to it once. A shorter finding may give you a shorter title. The agent reads the limit, but it often gets an exact count wrong.

You can ask for a shorter limit, such as 80 characters, to leave some room. If the limit really matters, use a script that counts, as you do in "Scripts and references".

## Recap

- **Your skill works in a session. Why should you still run the validator?** A broken description doesn't always show in a session. Mine still wrote a normal title, although Claude Code had dropped its description.
- **What does the agent read before it decides to use a skill?** Only the name and the description.
- **Why does `webapp-testing` tell the agent to run the script and not read it?** The help text is about 13 lines, and the script has 105. The agent only needs to know how to use it.
