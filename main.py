#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Three original candidates were drafted in-session:

A. CHOSEN, the elevator coup:
   "Sorry I'm late — the elevator stopped on floor 3 for a tenants'
   meeting, elected me treasurer by acclamation, and refused to move
   until I'd approved the 2027 plant-watering budget."
   Sharpest because the excuse escalates in three earned beats: a stuck
   elevator (relatable), an unwanted promotion (surprise), and a hostage
   negotiation over a plant-watering budget (absurdly specific closer).
   The narrator is not careless, just democratically detained, and every
   detail (floor 3, acclamation, 2027) is concrete rather than generic.

B. REJECTED, the Roomba strike:
   "Sorry I'm late — my Roomba unionized at 8:47, barricaded the hallway
   with 14 socks, and only let me pass after I agreed to weekends off
   and a name."
   Vivid and specific, but robot-uprising and union gags are well worn,
   and the sweet "a name" closer softens the punch instead of twisting it.

C. REJECTED, the GPS detour:
   "Sorry I'm late — my GPS rerouted me through my childhood, I stopped
   to warn 9-year-old me about the haircut, and she made me sign a
   non-disclosure agreement."
   A neat paradox, but time-travel excuses need the judge to accept a
   bigger premise, and the NDA punchline is a familiar corporate gag.

No cliches are used: no traffic, no alarm clock, no dog, no delayed
train. The program is deterministic and standard-library only. It prints
the one line and, when MAKEFUN_OUTPUT_DIR is set, writes it to entry.txt
there, then reads it back byte for byte.
"""

import hashlib
import os
import sys

ENTRY = (
    "Sorry I'm late — the elevator stopped on floor 3 for a tenants' "
    "meeting, elected me treasurer by acclamation, and refused to move "
    "until I'd approved the 2027 plant-watering budget."
)

# Pinned shape of the chosen line: 30 words, 180 characters, 182 UTF-8
# bytes (the em dash is three bytes), exactly one line and one sentence.
EXPECTED_WORDS = 30
EXPECTED_CHARS = 180
EXPECTED_BYTES = 182
EXPECTED_SHA256 = (
    "822a06d21348f1d83bbd40fa8dc569653cff67708d6458d0dd1a7298f3a10505"
)

# The three beats must arrive in this order, budget punchline last.
BEATS = (
    "Sorry I'm late",
    "the elevator stopped on floor 3",
    "elected me treasurer by acclamation",
    "refused to move",
    "approved the 2027 plant-watering budget.",
)

# Cliche excuses and generic filler stay out of the chosen line.
BANNED = (
    "traffic",
    "alarm",
    "dog ate",
    "train was delayed",
    "overslept",
    "sorry i'm late because",
    "as an ai",
    "unionized",
    "roomba",
    "childhood",
)


def check(entry):
    """Raise AssertionError unless the entry keeps its pinned shape."""
    assert "\n" not in entry and "\r" not in entry, "must be one line"
    assert entry == entry.strip(), "no stray surrounding whitespace"
    assert len(entry.split()) == EXPECTED_WORDS, "word count drifted"
    assert len(entry) == EXPECTED_CHARS, "character count drifted"
    assert len(entry.encode("utf-8")) == EXPECTED_BYTES, "byte count drifted"
    assert entry.count(" — ") == 1, "exactly one em-dash pivot"
    assert entry.count(".") == 1, "exactly one sentence, one full stop"
    assert entry.count(",") == 2, "two commas carry the three beats"
    assert entry.endswith("budget."), "punchline must come last"
    lowered = entry.lower()
    for phrase in BANNED:
        assert phrase not in lowered, "banned phrase present: " + phrase
    positions = [entry.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "beats out of order"
    assert len(set(positions)) == len(BEATS), "beats must be distinct"
    digest = hashlib.sha256((entry + "\n").encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, "entry checksum drifted"
    # Voice gates: the apology opens, the promotion reframes the delay,
    # and each concrete detail appears exactly once.
    assert entry.startswith("Sorry I'm late — the elevator stopped")
    for detail in ("floor 3", "treasurer", "acclamation", "2027",
                   "plant-watering budget"):
        assert entry.count(detail) == 1, "detail must appear once: " + detail


def main():
    check(ENTRY)
    payload = (ENTRY + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "wb") as handle:
            handle.write(payload)
        os.chmod(path, 0o644)
        with open(path, "rb") as handle:
            assert handle.read() == payload, "entry.txt read-back mismatch"
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
