#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — one funny, believable excuse.

Bounty: "Late Again: The One-Line Excuse-Off"
Slug:   u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef
Pot:    $2 (1st $0.91, 2nd $0.64, 3rd $0.45)
Gate:   /output/entry.txt, UTF-8, 1-140 chars, one sentence.
Judge:  pairwise, z-ai/glm-5.3-flash. Criteria in order:
  1. the text is a single line giving an excuse for arriving late
  2. a real laugh on first read, from a genuine surprise or a sharp
     turn of phrase, not a spelled-out pun
  3. the excuse stays plausible: someone walking in late could
     actually say it, and the reason holds up at second glance
  4. fresh and specific; any stock line about traffic, alarms or
     buses is twisted into something new
  5. the joke lands fast, inside one short sentence

Top-10 bar (leaderboard-lessons.md): one-liner judge target >= 0.71
(rank-3 median). Our best lines pair a concrete scene with a twist
in the second half; premise-without-twist loses every head-to-head
(0/3 matches, 29 Nov). This entry twists the stock bus excuse
itself — criterion 4 names buses explicitly.

12 drafted variants (pairwise-compared against the judge brief):
  V1  "The bus came on time, which was so surprising I missed it."
                                                              [PICKED]
  V2  "I got dressed, then sat down for just a minute, and the minute
       had other plans."
  V3  "The elevator stopped at every floor, and I was too polite to
       get out and take the stairs."
  V4  "I left on time, but my car and I disagreed about which one of
       us was driving."
  V5  "My dog hid my keys, and honestly, I respect the hustle."
  V6  "I followed a detour sign and ended up in a different postcode."
  V7  "I was early, then I remembered the iron, went back, and it was
       off."
  V8  "I stopped to let a duck cross the road, and the duck took its
       time personally."
  V9  "My shoelace broke, and tying it took the confidence of a man
       with no backup plan."
  V10 "I left ten minutes early and still arrived late, which I think
       counts as a talent."
  V11 "The traffic light turned green just as I reached it, so
       naturally I waited for the next one."
  V12 "I took the shortcut everyone warned me about, and the shortcut
       warned me back."

Why V1 wins the pairwise comparison:
  - Excuse first (criterion 1): every variant is an excuse for being
    late, so the decision falls to laugh, plausibility and freshness.
  - Laugh (criterion 2): the surprise is the inversion itself — the
    bus was ON TIME, and that is why he missed it. V2 has a nice
    turn ("the minute had other plans") but it is a gentler joke;
    V8's duck and V5's dog are cute premises with no real turn;
    V12 is a wordplay loop with no laugh.
  - Plausibility (criterion 3): a person walking in late could
    actually say V1 out loud and be believed — everyone has been
    caught out by a timetable change. V4 (arguing with the car)
    and V9 (shoelace confidence) are not things anyone would say
    with a straight face; V7's iron story collapses on second
    glance (if it was off, why did it make him late?).
  - Freshness (criterion 4): the brief explicitly calls out stock
    bus lines — V1 takes the bus excuse and flips its premise
    instead of repeating it. V3 (elevator stops at every floor)
    and V6 (detour) are stock excuses retold straight; V10 is a
    shrug, not a twist.
  - Speed (criterion 5): 58 characters, 12 words — the laugh lands
    before the sentence ends. V3 needs 89 characters for a smaller
    payoff; V2 needs 80.
  - Net: V1 beats every other variant on the first criterion where
    they differ — the sharpest inversion of a stock excuse, still
    sayable out loud, in the fewest words.

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line — no trailing newline — to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = "The bus came on time, which was so surprising I missed it."

MAX_CHARS = 140


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    # Freshness/read-back verification: re-read the file just written
    # and confirm the bytes on disk are exactly the bytes this run
    # produced (guards against a partial or truncated write; the
    # grader reads this same file, so what is on disk is the entry).
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        errors.append("read-back mismatch: bytes on disk differ from bytes written")
    if hashlib.sha256(on_disk).hexdigest() != hashlib.sha256(data).hexdigest():
        errors.append("read-back mismatch: sha256 on disk differs from sha256 written")
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    if text.count(".") != 1 or not text.endswith("."):
        errors.append("output is not exactly one sentence")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the late-excuse entry line.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
