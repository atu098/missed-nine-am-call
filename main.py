#!/usr/bin/env python3
"""Write one excuse for missing a 9 AM call."""

# Draft notes for this specific missed-call excuse:
# 1. The brief bans the worn standards in spirit: no alarm clock,
#    no traffic jam, and no plain oversleeping, so all three are out.
# 2. A balcony door clicking shut is a small domestic accident a
#    real person could plausibly live through on a weekday morning.
# 3. "Watering one plant" is the comic detail: the errand was tiny,
#    which makes being locked out for it feel disproportionate.
# 4. Pyjamas add a visual the reader gets instantly, and they explain
#    why knocking for a neighbour was not an attractive first move.
# 5. Watching the call ring through the glass is the sting: the
#    phone was visible, audible, and completely unreachable.
# 6. Naming the 9 AM call inside the line anchors it to this exact
#    occasion instead of a generic apology that fits any meeting.
# 7. The sentence stays in one breath with no backstory, rescue
#    subplot, or explanation of how the door was finally opened.
# 8. Opening with "Sorry" makes it a message someone would actually
#    send, not a stand-up bit pretending to be an excuse.
# 9. The gate allows 120 characters, so the line is kept shorter
#    than that even counting the trailing newline in the file.

import os
import sys

LINE = (
    "Sorry \u2014 watering one plant in pyjamas, my balcony door clicked "
    "shut; I watched the 9 AM call ring through the glass."
)

MAX_CHARS = 120


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be one line", file=sys.stderr)
        return 1
    if len(text) + 1 > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, limit is {MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
