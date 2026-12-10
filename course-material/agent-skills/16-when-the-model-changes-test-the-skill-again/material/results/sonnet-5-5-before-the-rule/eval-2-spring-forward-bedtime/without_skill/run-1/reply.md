**This isn't a bug, so I haven't written a repro script.**

8 March 2026 is the spring-forward day in Toronto. At 02:00 EST the clocks jump straight to 03:00 EDT, so no clock in Toronto ever showed 02:30 that night.

I ran the diary's input path, `local_input_to_aware("2026-03-08T02:30", "America/Toronto")`, to see what it does:

- It builds a datetime for 02:30 with the Toronto zone attached. Python resolves that nonexistent time using the pre-jump offset, UTC−5.
- That gives 07:30 UTC, which the diary stores.
- 07:30 UTC is 03:30 EDT in Toronto, which is what the diary displays.

So the stored instant is the standard reading of "02:30", and showing it as 03:30 is correct. Nothing in `docs/` specifies different handling for a time that falls in the skipped hour.

There is one small usability gap, but I wouldn't call it a defect. The form accepts a time that doesn't exist and silently shows a different one. Two options if you want to close that gap:

- Reject the input with a message.
- Show a note such as "02:30 doesn't exist on this date; saved as 03:30."

That would be a feature request, not a bug with a repro that should flip from exit 1 to 0. I can file it in the tracker if you'd like.

I didn't change any files.