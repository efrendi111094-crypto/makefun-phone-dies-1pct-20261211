"""Phone Dies at 1%: One-Line Joke Contest.

A deterministic, standard-library-only program that writes a single
original one-liner to /output/entry.txt.

The joke is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. Its turn is a reversal of the
"last words" idea: the phone dies mid-text, so the speaker's final
message to the group chat is forever an unfinished fragment -- "ok
see y" -- with no goodbye at all, just vibes and a typo.
"""

import os

# The one-liner: setup (phone dies at 1% mid-text), reversal (the
# last words are an unfinished fragment), punchline (no goodbye, just
# vibes and a typo). Invented here; 1-140 characters per the gate.
LINE = (
    "My phone died at 1% mid-text, so my last words in the group "
    "chat will forever be 'ok see y' \u2014 no goodbye, just vibes "
    "and a typo."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = LINE
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars"
    assert text.strip(), "line must not be only whitespace"
    # One line, one joke: no line breaks and no trailing newline, so
    # the entry reads in a single breath and lands whole on its own.
    assert "\n" not in text, "line must be a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
