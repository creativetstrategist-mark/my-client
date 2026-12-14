#!/usr/bin/env python3
"""Show where each beat of a script falls, as a share of its spoken words.

Input: a plain-text file. Line 1 is the hook. Each later non-empty line is one
BODY beat, in order (paste the Copy/ Text Overlay column, one row per line).
Remove "<br>" and on-screen-only text first if you want VO-only timing.

Usage:
    python3 beat_timing.py script.txt
    python3 beat_timing.py script.txt --offer 9   # mark beat 9 as the offer beat

Output: one line per beat with its start-end share of the words, so you can
compare a new winner with the timing maps in UNICORN-AD-STRUCTURE.md sections 5-6.

Words per second, measured on the winners: NK222 3.8, NK184 3.6, NK651 3.5,
NK168 3.8, NK284 3.3, and NK759 (whispered) 2.9.
"""
import argparse
import re


def count_words(text):
    return len(re.findall(r"[A-Za-z0-9'’]+", text))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--offer", type=int, default=None,
                    help="beat number where the offer is first pitched to the viewer")
    args = ap.parse_args()

    lines = [l.strip() for l in open(args.path, encoding="utf-8") if l.strip()]
    if not lines:
        raise SystemExit("empty file")
    hook, beats = lines[0], lines[1:]
    total = sum(count_words(l) for l in lines)
    hook_words = count_words(hook)
    print(f"total words: {total}  (about {total / 3.5:.0f} s of VO at 3.5 words/s; about {total / 2.9:.0f} s if whispered)")
    print(f"H    0-{100 * hook_words / total:3.0f}%  {hook[:80]}")
    pos = hook_words
    for i, beat in enumerate(beats, 1):
        start = pos
        pos += count_words(beat)
        flag = "  <- OFFER" if args.offer == i else ""
        print(f"B{i:<3}{100 * start / total:3.0f}-{100 * pos / total:3.0f}%  {beat[:80]}{flag}")


if __name__ == "__main__":
    main()
