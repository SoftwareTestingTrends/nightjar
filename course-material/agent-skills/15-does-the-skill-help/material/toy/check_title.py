"""Grade one bug title against the team's format.

usage: python3 check_title.py <evals.json> <eval-id> <title-file> <grading.json>
"""

import json
import sys

evals, eval_id, title_file, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
case = next(e for e in json.load(open(evals))["evals"] if e["id"] == eval_id)
title = open(title_file).read().strip()
checks = []


def check(text, passed, evidence):
    checks.append({"text": text, "passed": bool(passed), "evidence": evidence})


check(f"Starts with {case['area']}", title.startswith(case["area"]), title[:20])
check('Says "X instead of Y"', " instead of " in title, title)
check("Is under 90 characters", len(title) < 90, f"{len(title)} characters")
banned = [w for w in ("broken", "doesn't work", "issue") if w in title.lower()]
check(
    'Has none of "broken", "doesn\'t work" or "issue"',
    not banned,
    ", ".join(banned) or "none found",
)
check("Is one line", "\n" not in title, f"{len(title.splitlines())} line(s)")
passed = sum(c["passed"] for c in checks)
json.dump(
    {
        "expectations": checks,
        "summary": {
            "passed": passed,
            "failed": len(checks) - passed,
            "total": len(checks),
            "pass_rate": round(passed / len(checks), 2),
        },
    },
    open(out, "w"),
    indent=2,
)
print(f"{passed} of {len(checks)} checks passed: {title}")
