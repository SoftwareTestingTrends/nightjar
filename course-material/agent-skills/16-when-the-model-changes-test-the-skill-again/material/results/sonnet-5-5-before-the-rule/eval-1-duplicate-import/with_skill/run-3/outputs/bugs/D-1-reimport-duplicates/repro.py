"""D-1: importing the same CSV twice stores every night twice."""

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from nightjar.diary import Diary, parse_csv  # noqa: E402

text = (ROOT / "data" / "sample_nights.csv").read_text(encoding="utf-8-sig")
with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    diary.add_nights(parse_csv(text))
    first = len(diary.nights())
    diary.add_nights(parse_csv(text))
    second = len(diary.nights())

if second != first:
    print(f"BUG: {first} nights after first import, {second} after importing the same file again")
    sys.exit(1)
print(f"OK: re-import left {second} nights")
sys.exit(0)
