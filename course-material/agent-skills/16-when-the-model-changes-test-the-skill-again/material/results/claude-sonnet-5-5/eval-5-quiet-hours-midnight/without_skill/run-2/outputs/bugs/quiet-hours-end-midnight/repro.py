"""Quiet hours 21:00-00:00 never match: end == 00:00 is treated as a same-day window.

Exits 1 while the bug is present, 0 once fixed.
"""

import sys
from datetime import time

from nightjar.models import User
from nightjar.nudge import in_quiet_hours

user = User(name="Sam", timezone="America/Toronto", quiet_start=time(21, 0), quiet_end=time(0, 0))
inside = [time(21, 0), time(22, 30), time(23, 59)]
missed = [t.strftime("%H:%M") for t in inside if not in_quiet_hours(user, t)]
if missed:
    print("BUG: not treated as quiet hours with 21:00-00:00: " + ", ".join(missed))
    sys.exit(1)
print("OK")
