from pathlib import Path


ENTRY = "You hit snooze so often I thought it was my timecard, so I clocked out before your 9:00 meeting."

output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(ENTRY, encoding="utf-8")
