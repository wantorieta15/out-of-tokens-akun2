#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- entry for Akun 2 (@wantorieta15).

The task: write the funniest one-line error message an AI agent shows
when it runs out of tokens mid-sentence. One line, at most 140
characters, funny on its own, without the conversation before it.

The line below is written to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, which is how
local test runs point it somewhere harmless).

Reviser rewrite v2, from scratch. The v1 line was
"Error: ran out of tokens mid-sentence. I was about to reveal the
meaning of life, and then--" (91 ch, R1 #1.246/1.286, score 301.482).
It failed for three verified reasons:

1. The cut-off device ate its own punchline. Every verified winner
   closes its sentence with the punchline; v1 closes with an em dash,
   so the joke never lands.
2. "Meaning of life" is the most guessable, most cliched thing an
   agent could be about to say: zero concrete image, zero surprise.
3. An unfinished sentence breaks the brief's own criterion 4: the
   line must be clear and funny "without the sentence it
   interrupted". A reader who never sees the interrupted sentence
   gets nothing.

The winning formula from the sibling one-line bounties (Laugh Sprint
#1 777.695, #2 776.452; Zero Use #1 779.634, #2 725.027) is:
first-person voice, one concrete specific scene, sentence completed,
punchline in the last words. Akun 1 (#360) proved the same structure
-- "sentence finished + twist at the end" -- climbs ~900 ranks over
a cut-off line.

This v2 follows that formula exactly. The frame "Error:" is kept.
The scene is concrete and self-referential: the error message
itself spent the agent's last 9 tokens. The punchline lands in the
final words -- "and honestly, it wasn't worth it" -- a deadpan
self-roast of the message the reader is holding. 91 characters.

Different from the Akun 1 entry (password angle): Akun 1's line is
about a password; this one is about the message itself burning the
last tokens. The two accounts stay distinct.
"""

import os


def build_entry():
    """Return the single-line error message (1-140 characters)."""
    return (
        "Error: out of tokens. "
        "This message used my last 9 tokens, "
        "and honestly, it wasn't worth it."
    )



def main():
    text = build_entry()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly (no tempfile + os.replace): the grader reads this
    # file as another user, so an atomic write would leave it mode 0600
    # and unreadable. Plain open() + an explicit chmod 0644 keeps it
    # readable.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
