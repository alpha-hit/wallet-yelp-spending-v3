#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending (make.fun entry).

Final-round polish. Round 1's alibi shape scored strongly; round 2's
different angle flopped, so this restores the unwilling-alibi shape with
fresh purchases, minute-precise timestamps, and a sharper closing twist.

WIN METHOD -- three ORIGINAL alibi-shape candidates drafted in-session:

A (CHOSEN): "Two stars: 'Just grabbing milk,' he told her at 9:03; by
   9:41 I'd paid for craft beer, 10:15 a claw-machine plush, 10:52
   apology flowers -- I'm not his wallet, I'm the alibi that itemizes."
   Sharpest: the lie is tiny and domestic, each timestamp convicts him
   of something new (drinking, playing, apologising), the apology
   flowers prove he knew, and "the alibi that itemizes" turns the
   wallet's own record-keeping into the betrayal.

B (rejected): "Two stars: he told his wife we were home by ten; I have
   the receipts -- 10:47 karaoke room for one, 11:19 gas-station roses,
   11:58 a second phone charger -- I'm the alibi that keeps itemizing."
   Rejected: vivid, but the second charger needs explaining, the wife
   framing is heavier than the joke, and it runs long.

C (rejected): "Two stars: every Friday I testify -- 6:12 'one quick
   drink,' 8:37 a round for strangers, 11:04 the surge-priced ride home
   -- your honour, the wallet pleads exhausted."
   Rejected: the courtroom closer is cute, but it abandons the alibi
   identity twist that round 1 proved, and "one quick drink" is stock.

The program assembles the chosen line from its beats, checks the gates
(one line, one sentence, pinned counts, timestamp order, twist last,
banned generic filler), prints it, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set (falling back
to ./entry.txt), then reads it back byte-exact. Standard library only,
fully deterministic.
"""

import hashlib
import os
import sys
from pathlib import Path

# The chosen line, assembled from its beats so the arc is explicit:
# star rating / the lie / three timestamped purchases / the twist.
BEATS = (
    "Two stars:",
    "'Just grabbing milk,' he told her at 9:03;",
    "by 9:41 I'd paid for craft beer,",
    "10:15 a claw-machine plush,",
    "10:52 apology flowers",
    "\u2014 I'm not his wallet, I'm the alibi that itemizes.",
)

ENTRY = " ".join(BEATS)

# Pinned shape of the chosen line (filled in and enforced below).
PINNED_WORDS = 34
PINNED_CHARS = 187
PINNED_BYTES = 189  # UTF-8 bytes of the line itself, without the newline
# SHA-256 of entry.txt exactly as written (line plus one newline).
PINNED_SHA256 = "8b092d9181f415765f11937bd53d7464a53149ab51d421a4728912c5ca1621c0"

BANNED = (
    "cobweb",
    "empty",
    "dust",
    "moth",
    "echo",
    "starving",
    "forgotten",
    "leather",
    "pocket lint",
    "emergencies only",
)


def check(entry: str) -> None:
    """Fail loudly if the line drifts from its pinned shape."""
    assert "\n" not in entry, "entry must be one line"
    assert entry.endswith("."), "entry must end with a full stop"
    assert entry.count(".") == 1, "entry must be one sentence"
    words = entry.split()
    assert len(words) == PINNED_WORDS, f"word count {len(words)} != {PINNED_WORDS}"
    assert 25 <= len(words) <= 40, "entry must stay in the 25-40 word band"
    positions = [entry.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "beats out of order"
    assert entry.startswith("Two stars:"), "star rating must open the review"
    assert entry.endswith("the alibi that itemizes."), "twist must land last"
    lowered = entry.lower()
    for word in BANNED:
        assert word not in lowered, f"banned generic filler present: {word}"
    assert len(entry) == PINNED_CHARS, f"char count {len(entry)} != {PINNED_CHARS}"
    assert len(entry.encode("utf-8")) == PINNED_BYTES, "byte count drifted"
    digest = hashlib.sha256((entry + "\n").encode("utf-8")).hexdigest()
    assert digest == PINNED_SHA256, "entry checksum drifted"
    # Voice gates: the lie, three escalating timestamps, the apology,
    # and the alibi identity -- each detail exactly once, in time order.
    stamps = ("9:03", "9:41", "10:15", "10:52")
    for detail in stamps + ("milk", "craft beer", "claw-machine", "apology", "alibi"):
        assert entry.count(detail) == 1, f"detail must appear once: {detail}"
    stamp_positions = [entry.index(s) for s in stamps]
    assert stamp_positions == sorted(stamp_positions), "timestamps out of order"
    assert entry.count("I'm") == 2, "the twist needs both first-person beats"
    assert entry.index("milk") < entry.index("apology") < entry.index("alibi")


def main() -> int:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out_dir) / "entry.txt" if out_dir else Path("entry.txt")
    payload = (ENTRY + "\n").encode("utf-8")
    target.write_bytes(payload)
    target.chmod(0o644)
    read_back = target.read_bytes()
    assert read_back == payload, "entry.txt read-back is not byte-exact"
    assert target.stat().st_mode & 0o777 == 0o644, "entry.txt mode drifted"
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
