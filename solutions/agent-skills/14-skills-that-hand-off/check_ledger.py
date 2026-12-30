"""Check that every status in bugs/ledger.md is one that docs/bug-bundles.md allows.

usage: python3 check_ledger.py    (from the nightjar folder)
"""

import re
import sys
from pathlib import Path

contract = Path("docs/bug-bundles.md").read_text()
line = re.search(r"Status is one of:(.*?)\.", contract, re.S).group(1)
allowed = re.findall(r"`([^`]+)`", line)

bad = 0
for row in Path("bugs/ledger.md").read_text().splitlines():
    cells = [cell.strip() for cell in row.strip("|").split("|")]
    if re.fullmatch(r"D-\d+", cells[0]) and cells[2] not in allowed:
        print(f"FAIL  {cells[0]}: status '{cells[2]}' isn't one of: {', '.join(allowed)}")
        bad += 1
print(f"{bad} problem(s) found")
sys.exit(1 if bad else 0)
