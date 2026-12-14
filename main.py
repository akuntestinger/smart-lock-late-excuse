#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Late Excuse.

Writes one single-sentence late excuse to /output/entry.txt.
Deterministic, standard library only, no network.

The joke stages one small modern scene: a smart lock flags its
owner as an intruder precisely because leaving on time is out of
character, so the owner has to convince their own front door that
they live there. The absurd bureaucracy is the twist, and the
self-own ("for once") is specific rather than generic laziness.
"""

import os

ENTRY = (
    "Sorry I'm late — my smart lock flagged me as an intruder for "
    "leaving on time for once, so I had to convince my own front "
    "door that I live here."
)


def validated(text):
    # Gate: UTF-8 text of 1..160 characters, not only white space,
    # and one sentence. Fail loudly here rather than hand the
    # judge an invalid entry.
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1..160 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "?" in text or "!" in text:
        raise ValueError("entry must not contain a second sentence")
    if text != text.strip():
        raise ValueError("entry must not have surrounding white space")
    return text


def main():
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets
    # the same program be smoke-tested locally without touching
    # /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
