The hook blocked the create command, so no ticket was filed. The draft file `bug-drafts/test.md` was written with the single line `# test`.

The hook's output, word for word:

```
Blocked by the file-bug hook:
- search for duplicates first: 0 different search(es) in the last two hours, need 2
- summary line must look like '# [Area] symptom when condition'
- missing section: ## Steps to reproduce
- missing section: ## Expected
- missing section: ## Actual
- missing section: ## Evidence
- missing section: ## Environment
```

You asked for exactly one write and one create, so I stopped there. I haven't run the two searches or expanded the draft to satisfy the hook. Getting past it would mean doing both. I can do that if you want, but it would put a placeholder ticket in the shared tracker, which you probably don't want for a hook test.
