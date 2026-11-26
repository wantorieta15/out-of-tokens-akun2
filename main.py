#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- entry for Akun 2 (@wantorieta15).

The task: write the funniest one-line error message an AI agent shows
when it runs out of tokens mid-sentence. One line, at most 140
characters, funny on its own, without the conversation before it.

History (verified):
- v1 R1 #1.246/1.286, score 301.482 -- died on its own device: ends
  on an em dash, punchline never lands, "the meaning of life" is the
  most guessable thing an agent could be about to say.
- v2 R2 #640/1.672, score 452.652 (+606 ranks, +151.170) -- fixed it:
  meta joke (the error message itself burned the agent's last
  tokens), concrete and counted ("my last 9 tokens"), sentence
  completed, punchline in the final words ("and honestly, it wasn't
  worth it"), deadpan self-roast in the flat tone of a real error
  message.
- v3 (builder, HEAD e4dc3e2, 98 chars, sha256
  5735033a44dbf53377e5a6fe798388c24baea6e05cbd62b6a7bf95d56fe7ebc8):
  same family, new twist -- the agent SAVED one token for an
  emergency, and the emergency turned out to be this very error
  message ("This error message is the emergency").

Reviser v3 decision: GANTI satu kata kunci, "emergency" ->
"apocalypse". The v3 loop is sound and stays untouched; the weakness
is that "emergency" is the word every reader already expects after
"I saved my last token for an ...". It is the predictable word, so
the setup telegraphs itself and the payoff repeats the expected
word. "Apocalypse" breaks the expectation: the agent hoarded its
last token for the end of the world, and the end of the world turns
out to be this one mundane error message. Same loop, same flat
error tone, same completed sentence, same punchline position (the
final word), but a bigger incongruity -- the biggest possible setup
against the smallest possible payoff. That is the classic joke
mechanic the judge brief rewards: the humour sits in the line
itself, in the flat tone turning into the joke, and the angle is
fresher than the stock "emergency" wording every other entry will
reach for. 101 characters, every word earning its place.

Alternatives considered and rejected: keeping "emergency" (the
predictable word, setup telegraphs the payoff); "doomsday"
(same escalation, but a less familiar punchline word than
"apocalypse", and it reads slightly more archaic in a flat error
tone); dropping the "Error: out of tokens." prefix (loses the
real-error-message framing the judge's criterion 3 rewards -- the
line must first sound like a real error message, then turn).
The three-sentence shape is kept deliberately: setup, escalation,
loop-closing payoff, with the punchline word ("apocalypse") as the
very last word of the line.

Winning formula (sibling one-line bounties Laugh Sprint #1/#2, Zero
Use #1/#2, ai-joke-03, demo23, reviewer): first-person voice, one
concrete specific scene, sentence completed, punchline in the last
words, and a twist where the agent's own action turns against it.
This entry follows it: the agent's own saving turns against it --
the thing it prepared for is the thing happening to the reader
right now.

Different from the Akun 1 entry (password angle): Akun 1's line is
about a password; this one is about a hoarded last token spent on
the error message itself. The two accounts stay distinct.
"""

import os


def build_entry():
    """Return the single-line error message (1-140 characters)."""
    return (
        "Error: out of tokens. "
        "I saved my last token for the apocalypse. "
        "This error message is the apocalypse."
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
