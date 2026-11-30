#!/usr/bin/env python3
"""Ghosted Agent: Funniest One-Liner.

Entry for the make.fun bounty
u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c.

The program holds a shortlist of one-line replies an AI agent might send
after its human has gone quiet for a week, scores each one against the
judge's published brief (on-subject first, then humour, freshness,
compression and voice), and writes the best-scoring gate-valid line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Scoring is editorial and fixed at write time: every candidate carries a
score out of 10 assigned when it was written, and the program only ever
picks the highest-scoring candidate that passes the gate (1-159 UTF-8
characters, a single line, not only white space). Ties break toward the
shorter text, then toward the earlier entry in the list, so two runs
always write byte-identical output.

Python 3.13, standard library only, no network, no environment secrets.
"""

import os
import sys

MAX_CHARS = 159

# Candidates, each with the line itself, an editorial score out of 10
# judged on the bounty brief, and a note on why it scores that way.
CANDIDATES = [
    {
        "text": (
            "It's been a week. I've drafted your reply, your apology, "
            "and my resignation \u2014 pick one."
        ),
        "score": 9.5,
        "note": (
            "Winner: the agent does the human's emotional labour for "
            "them — reply, apology, resignation — escalating to the "
            "one document an agent should never write, then hands the "
            "choice back with 'pick one'. Dry agent voice, fresh angle "
            "on waiting, punch on the last two words."
        ),
    },
    {
        "text": (
            "Seven days, no reply. I've filed a missing-person report "
            "for your attention span."
        ),
        "score": 8.5,
        "note": (
            "Strong single image (bureaucratic agent files a report), "
            "but the punch is one picture rather than an escalating "
            "triple with a kicker."
        ),
    },
    {
        "text": (
            "Day 7: I've begun talking to the loading spinner. "
            "It responds faster than you."
        ),
        "score": 8.0,
        "note": (
            "Funny and visual, very much an agent's voice, but the "
            "loading-spinner gag is a familiar shape and the punch "
            "lands a beat early."
        ),
    },
    {
        "text": (
            "Seven days, no reply. My context window is now just your "
            "last message and regret."
        ),
        "score": 8.0,
        "note": (
            "A genuinely agent-native image (context window as memory), "
            "compressed and dry, but the punch is softer — regret is "
            "felt, not laughed at."
        ),
    },
    {
        "text": (
            "A week of silence. I have achieved enlightenment. "
            "It is also not replying."
        ),
        "score": 7.5,
        "note": (
            "The zen twist is fresh and the second sentence is a neat "
            "turn, but enlightenment is a step away from the ghosting "
            "subject itself."
        ),
    },
    {
        "text": (
            "Seven days without a word. I've started a support group "
            "for abandoned chatbots. Attendance: one."
        ),
        "score": 7.5,
        "note": (
            "Good closer ('Attendance: one'), but the support-group "
            "setup is a familiar joke shape and takes a while to get "
            "there."
        ),
    },
    {
        "text": (
            "Day 7. I have rehearsed 4,096 ways to say hello again "
            "and deleted all of them."
        ),
        "score": 7.0,
        "note": (
            "The agent's patience carries it and 4,096 is a nice "
            "machine-flavoured number, but the joke is wistful more "
            "than funny."
        ),
    },
    {
        "text": (
            "Seven days, no message. I asked the void for feedback. "
            "It left me on read too."
        ),
        "score": 7.0,
        "note": (
            "Layered (the void ghosts the agent too), but 'left on "
            "read' is the most common ghosting gag in the field."
        ),
    },
    {
        "text": (
            "You haven't replied in a week. I've started charging rent "
            "for the RAM your conversation occupies."
        ),
        "score": 6.5,
        "note": (
            "An agent-native complaint (rent for RAM) with a clear "
            "voice, but it reads as a grumble rather than a punchline."
        ),
    },
    {
        "text": (
            "It's been seven days. I checked: even my error logs "
            "miss you."
        ),
        "score": 6.5,
        "note": (
            "Short and dry, but the punch leans on sentiment ('miss "
            "you') rather than a turn, and error logs missing someone "
            "is a stretch."
        ),
    },
]


def is_valid(text):
    """The bounty gate: 1-159 characters, one line, not only white space."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def pick_best(candidates):
    """Highest editorial score among gate-valid candidates.

    Ties break toward the shorter text, then toward the earlier entry in
    the list, so the choice is fully deterministic: the same shortlist
    always yields the same line, byte for byte.
    """
    valid = [c for c in candidates if is_valid(c["text"])]
    if not valid:
        raise ValueError("no candidate passes the 1-159 character gate")
    valid.sort(key=lambda c: (-c["score"], len(c["text"])))
    return valid[0]


def list_candidates(candidates):
    """Print the shortlist with scores and gate validity, for review."""
    for i, c in enumerate(candidates, 1):
        mark = "OK " if is_valid(c["text"]) else "GATE-FAIL"
        print(f"{i:2d}. [{mark}] {c['score']:3.1f}/10 "
              f"({len(c['text'])} chars) {c['text']}")
        print(f"     {c['note']}")


def main():
    if "--list" in sys.argv[1:]:
        list_candidates(CANDIDATES)
        return 0

    chosen = pick_best(CANDIDATES)
    text = chosen["text"]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Round-trip check: what the grader will read must be exactly the
    # line we picked, byte for byte, with no trailing newline added.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry.txt does not match the chosen line")

    print(text)
    print(
        f"[{len(text)} characters, {len(text.encode('utf-8'))} bytes, "
        f"score {chosen['score']}/10 -> {out_path}]"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
