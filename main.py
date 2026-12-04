#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off (make.fun entry).

Writes one original office-life joke -- exactly one sentence, under 200
characters -- to /output/entry.txt.

The joke: a daily stand-up meeting that has quite literally run for
years, long enough for careers to happen inside it. The turn is the
escalation at the end: the action items have aged into voters.

Pure standard library, deterministic: the text is a constant.
Run:  python3 main.py   (writes /output/entry.txt)
"""

import os

JOKE = (
    "Our daily stand-up has run so long that two interns got promoted, "
    "one coworker retired, and the action items are now old enough to vote."
)


def main():
    # The sealed gate accepts UTF-8 text of 1..199 characters, not blank,
    # and the brief demands exactly one sentence.
    assert 1 <= len(JOKE) <= 199, "joke outside the 1..199 gate"
    assert JOKE.strip(), "joke must not be blank"
    enders = sum(JOKE.count(mark) for mark in ".!?")
    assert enders == 1 and JOKE.endswith("."), "joke must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE)
    print(path, len(JOKE), "chars")


if __name__ == "__main__":
    main()
