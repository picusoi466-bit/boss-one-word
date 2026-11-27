"""One word for the boss: writes one word to /output/entry.txt."""

import os

LINE = "Micromanager"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
assert len(LINE.split()) == 1 and len(LINE) <= 30, "entry must be one word, max 30 chars"
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
