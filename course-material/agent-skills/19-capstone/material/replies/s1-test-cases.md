I wrote 27 test cases for S-117 to `docs/test-cases/S-117.md`, and the checker passed with no failures.

The cases per acceptance criterion:

| Criterion | Cases |
|---|---|
| AC1 (button and filename) | 4 |
| AC2 (header and columns) | 3 |
| AC3 (ISO times with offsets) | 5 |
| AC4 (oldest-first order) | 3 |
| AC5 (notes and CSV quoting) | 4 |
| AC6 (round trip) | 4 |
| Edge (empty diary) | 2 |
| Non-functional (1,000 nights) | 2 |

The checker's last line was `13 passed, 0 failed`.

I wrote these from the story and BR-07 only, and I did not run any of the cases.

The 9 open questions each have a proposed answer, and Product decides all of them:

1. **Timezone column:** it could hold an IANA name or an offset. I proposed the IANA name.
2. **Zero offset:** `+00:00` or `Z`. I proposed `+00:00`.
3. **Note N6 (`=1+1`):** a spreadsheet may run it as a formula. I proposed exporting it exactly as entered, per AC5.
4. **Encoding:** whether to add a byte-order mark. I proposed UTF-8 with none.
5. **Line endings:** CRLF or LF, and whether there is a final line break. I proposed CRLF with a final line break.
6. **Ana's "current zone":** browser or profile. I proposed the profile zone.
7. **2-second timing:** where the clock starts and stops. I proposed click to download served, on a laptop-class machine running locally.
8. **Repeated hour on fall-back night:** a bedtime like 01:30 on 1 Nov has two possible offsets. I proposed exporting the recorded one.
9. **Parent requirement:** BR-07 is about a wind-down routine and never mentions export. I proposed linking S-117 to a data-ownership requirement, or adding one.

My first attempt to write the file failed, so I rewrote it with the Write tool.
