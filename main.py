#!/usr/bin/env python3
"""Entry program for make.fun: The Router's Alibi.

Writes the chosen one-line alibi to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Gate: UTF-8 text, 1-140
characters, not whitespace-only. The alibi is one line,
111 characters — kept inside the 140-character gate.
Output is deterministic, no trailing newline.

Bounty brief: the Wi-Fi router gives its alibi for the dropped
connection. The line works because it does what a good alibi does —
it names another suspect (the microwave, a classic 2.4 GHz
interferer), admits something small (rebooting) to sound honest,
and ends by redirecting the blame to the band, not the router.

Structure: three short sentences, each doing one job — denial,
concession, redirection — in a single line, 111 characters.
"""
import os
import sys

ENTRY = ("I didn't drop the connection \u2014 your microwave did. "
         "I was rebooting, not hiding. "
         "Blame the 2.4 GHz band, not me.")


def main():
    text = ENTRY
    # Gate validation before writing (1-140 chars, not whitespace-only).
    if not 1 <= len(text) <= 140:
        sys.exit("entry length %d outside 1-140" % len(text))
    if not text.strip():
        sys.exit("entry is whitespace-only")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
