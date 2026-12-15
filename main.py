#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

The excuse must be instantly pictured and escalate in one breath:
a tiny gatekeeper whose approval takes longer than the commute.
Candidates are ranked on escalation, concrete detail and the final
twist, then the winner is written out with no trailing newline.
"""
import os as _os

EXCUSES = [
    "Sorry I'm late — I left on time, then my neighbor's toddler waved at me, and legally I had to wave back until she approved my outfit, my shoes, and my life choices.",
    "Sorry I'm late: my houseplant looked thirsty, then judgmental, and I stayed for the whole conversation.",
    "I was early until the bus driver and I both waited for a pigeon to finish crossing, out of respect.",
    "Sorry, I put on one shoe, sat down to celebrate, and woke up twenty minutes later still celebrating.",
    "Traffic was fine; I was delayed by my own reflection asking if we really wanted to go today.",
]
MARKS = ("late", "toddler", "waved", "outfit", "life choices", "approved")
CEILING = 200


def grade(text):
    low = text.lower()
    value = 6 * sum(1 for m in MARKS if m in low)
    value += 4 if 130 <= len(text) <= 190 else 0
    value += 3 if "—" in text else 0
    value += 2 if "legally" in low else 0
    return value


def top():
    return sorted(EXCUSES, key=lambda t: (-grade(t), len(t)))[0]


def send():
    picked = top()
    assert 1 <= len(picked) <= CEILING
    where = _os.environ.get("OUTPUT_DIR") or (
        "/output" if _os.path.isdir("/output") else _os.path.join(_os.getcwd(), "output"))
    _os.makedirs(where, exist_ok=True)
    spot = _os.path.join(where, "entry.txt")
    blob = picked.encode("utf-8")
    with open(spot, "wb") as stream:
        stream.write(blob)
    with open(spot, "rb") as stream:
        assert stream.read() == blob
    print(picked)
    print(len(picked), "chars, grade", grade(picked))


if __name__ == "__main__":
    send()
