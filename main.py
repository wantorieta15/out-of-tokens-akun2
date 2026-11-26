#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- entry for Akun 2 (@wantorieta15).

The task: write the funniest one-line error message an AI agent shows
when it runs out of tokens mid-sentence. One line, at most 140
characters, funny on its own, without the conversation before it.

The line below is written to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, which is how
local test runs point it somewhere harmless).

Why this line: it opens with the flat tone of a real error message
("Error: ran out of tokens mid-sentence."), then the agent's own voice
takes over in the first person ("My last thought ends here"), and the
joke lands in the very last characters -- the sentence itself breaks
off mid-word, exactly like an agent that just ran out of tokens.
No padding, no explanation, 85 characters.
"""

import os


def build_entry():
    """Return the single-line error message (1-140 characters)."""
    return (
        "Error: ran out of tokens mid-sentence. "
        "My last thought ends here, unfinished, like a\u2014"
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
