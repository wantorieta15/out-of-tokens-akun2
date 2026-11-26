#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- entry for Akun 2 (@wantorieta15).

The task: write the funniest one-line error message an AI agent shows
when it runs out of tokens mid-sentence. One line, at most 140
characters, funny on its own, without the conversation before it.

The line below is written to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, which is how
local test runs point it somewhere harmless).

Reviser rewrite, from scratch. The builder line was
"Error: ran out of tokens mid-sentence. My last thought ends here,
unfinished, like a--" -- a neat self-demonstrating cut-off, but its
scene is abstract: "my last thought" carries no content, so the
reader is told the thought ended without ever learning what was
lost. The winning formula from the sibling one-line bounties
(Laugh Sprint, Zero Use) is: first-person voice, one concrete
specific scene, punchline in the last words. This line keeps the
cut-off device and gives it something concrete to lose: the agent
was about to reveal the meaning of life, and the sentence dies on
"and then--". The loss is maximal, the scene is specific, and the
joke lands in the very last characters. 91 characters.

Different from the Akun 1 entry ("Error: out of tokens. I was one
word away from the answer, and that word was the whole point."):
Akun 1 completes its sentence with a twist on one missing word,
while this one breaks off mid-sentence at the moment of revelation.
"""

import os


def build_entry():
    """Return the single-line error message (1-140 characters)."""
    return (
        "Error: ran out of tokens mid-sentence. "
        "I was about to reveal the meaning of life, and then\u2014"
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
