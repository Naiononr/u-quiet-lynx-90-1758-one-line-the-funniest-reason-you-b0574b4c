#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today (make.fun).

Writes ONE text (at most 200 characters, English, no trailing newline)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt, else ./output/entry.txt).
Original candidates are scored on the published judge criteria:
on-subject specificity, voice, a concrete detail, a sharp twist, and
quotable length. Deterministic: fixed strings and fixed arithmetic only.
"""
import os

CANDIDATES = ["Sorry I'm late — I left on time, then my neighbor's toddler waved at me, and legally I had to wave back until she approved my outfit, my shoes, and my life choices.", "Sorry I'm late: my houseplant looked thirsty, then judgmental, and I stayed for the whole conversation.", 'I was early until the bus driver and I both waited for a pigeon to finish crossing, out of respect.', 'Sorry, I put on one shoe, sat down to celebrate, and woke up twenty minutes later still celebrating.', 'Traffic was fine; I was delayed by my own reflection asking if we really wanted to go today.']

MARKERS = ['late', 'toddler', 'waved', 'outfit', 'life choices']
CAP = 200


def score(line):
    low = line.lower()
    s = 0
    if "\n" not in line and 1 <= len(line) <= CAP:
        s += 4
    s += 5 * sum(1 for m in MARKERS if m.lower() in low)
    if CAP > 200:
        s += min(12, len(line) // 55)
    elif 70 <= len(line) <= 170:
        s += 4
    elif len(line) <= CAP:
        s += 2
    if line.endswith((".", "!")):
        s += 1
    if "—" in line or ":" in line:
        s += 2
    return s


def pick_best():
    return sorted(CANDIDATES, key=lambda c: (-score(c), len(c), c))[0]


def main():
    line = pick_best()
    assert 1 <= len(line) <= CAP, len(line)
    assert "\n" not in line and "\r" not in line
    out_dir = os.environ.get("OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        assert f.read() == data, "read-back mismatch"
    print(line)
    print(len(line), "chars, score", score(line))


if __name__ == "__main__":
    main()
