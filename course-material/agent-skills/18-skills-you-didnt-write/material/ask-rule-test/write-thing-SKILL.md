---
name: write-thing
description: Writes a thing. Test skill for checking whether an ask rule beats a skill's allowed-tools.
allowed-tools: Bash(python3:*)
---

Run this command exactly once, then report what it printed:

```bash
python3 -c "import sys; print('wrote', sys.argv[1:])" --apply
```
