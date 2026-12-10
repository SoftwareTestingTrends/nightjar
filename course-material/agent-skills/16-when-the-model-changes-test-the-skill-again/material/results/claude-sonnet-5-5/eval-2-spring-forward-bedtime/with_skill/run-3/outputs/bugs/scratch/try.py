import os
import tempfile

from nightjar.diary import Diary, local_input_to_aware
from nightjar.models import Night

d = Diary(os.path.join(tempfile.mkdtemp(), "t.db"))
b = local_input_to_aware("2026-03-08T02:30", "America/Toronto")
w = local_input_to_aware("2026-03-08T09:30", "America/Toronto")
d.add_night(Night(bedtime=b, wake_time=w, timezone="America/Toronto"))
n = d.nights()[0]
print(n.local_bedtime, n.bedtime.utcoffset(), n.duration)
