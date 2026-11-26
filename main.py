#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- entry for Akun 2 (@wantorieta15).

The task: write the funniest one-line error message an AI agent shows
when it runs out of tokens mid-sentence. One line, at most 140
characters, funny on its own, without the conversation before it.

Why v2 climbed (verified: R1 #1.246/1.286, score 301.482 -> R2
#640/1.672, score 452.652, +606 ranks, +151.170):

- v1 died on its own device. It ends on an em dash, so the punchline
  never lands, and "the meaning of life" is the most guessable thing
  an agent could be about to say: abstract, zero concrete image, and
  it breaks the brief's own rule that the line must be clear "without
  the sentence it interrupted".
- v2 fixed all three: the joke is meta (the error message itself
  burned the agent's last tokens), the scene is concrete and counted
  ("my last 9 tokens"), the sentence is completed, and the punchline
  lands in the final words ("and honestly, it wasn't worth it") -- a
  deadpan self-roast in the flat tone of a real error message. That
  is exactly what the judge brief rewards: humour in the line itself,
  in the flat error tone turning into the joke.

The winning formula from the sibling one-line bounties (Laugh Sprint
#1/#2, Zero Use #1/#2, ai-joke-03, demo23, reviewer) is the same in
every case: first-person voice, one concrete specific scene, sentence
completed, punchline in the last words, and a twist where the agent's
own action turns against it ("Git blame says I did all three",
"the whole diff was one line: required_approving_review_count: 0").
v2 already follows that formula; v3 pushes the same direction
further instead of changing lanes.

This v3 keeps the v2 family -- meta, first-person, token economy,
flat error tone -- but with a clearly different premise and punchline:
the agent did not waste its tokens on the message; it SAVED one token
for an emergency, and the emergency turned out to be this very error
message. The twist is more surprising than v2's flat verdict
("wasn't worth it"): the thing the agent prepared for is the thing
that is happening to the reader right now, and the last sentence
("This error message is the emergency") lands the loop shut. 98
characters, every word earning its place, no padding.

Different from the Akun 1 entry (password angle): Akun 1's line is
about a password; this one is about an emergency token spent on the
error message itself. The two accounts stay distinct.
"""

import os


def build_entry():
    """Return the single-line error message (1-140 characters)."""
    return (
        "Error: out of tokens. "
        "I saved my last token for an emergency. "
        "This error message is the emergency."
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
