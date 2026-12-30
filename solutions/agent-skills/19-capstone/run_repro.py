"""Run a repro script three times and print each exit code.

usage: python3 run_repro.py bugs/D-1-short-name/repro.py    (from the nightjar folder)
"""

import subprocess
import sys

codes = set()
for n in (1, 2, 3):
    done = subprocess.run(["uv", "run", "python", sys.argv[1]], capture_output=True, text=True)
    lines = (done.stdout or done.stderr).strip().splitlines()
    print(f"run {n}: exit {done.returncode}  {lines[-1] if lines else ''}")
    codes.add(done.returncode)

if codes == {0}:
    print("fixed")
elif codes == {1}:
    print("still broken")
else:
    print("not clear: the runs disagree, or the script didn't run")
