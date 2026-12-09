"""make.fun entry: four words, one room, the line you regret.

Writes a single line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, <= 140 characters, one line, not blank.
Brief: direct speech said out loud at work and immediately regretted; sayable
in a room; no real names, companies or identifying details; at most one
sentence of context before the line.

Criteria (ranked): on subject; the room is visible (who, what just happened,
what the speaker wanted); regret legible from the line; sounds said, not
written; shorter wins ties.

Candidates drafted (pass 1):
 1. Retirement cake, whole team round the table: "Finally, he's actually leaving."
 2. All-hands, layoffs just announced, "any questions?": "So who's left, then?"
 3. Client call, mute assumed on: "She's never going to pay."
 4. CFO's last budget slide: "Wait, that's our bonus?"
 5. Leaving card going round, boss in earshot: "Who's paying for the cake?"
 6. Interview debrief, door not quite shut: "Yeah, no, never."
 7. At his leaving lunch, with him still at the table: "Who gets his chair?"
 8. Promotion announced, not mine, everyone clapping: "Oh. Her? Really?"
Pick: 7 - the room, the moment and the want all sit inside four words.
"""
import os

# Pass 2: "mid-speech" shows what had just happened; "So" gives it the said-aloud lurch.
# Pass 3 (review): context reads as a full clause; the line itself is unchanged.
TEXT = 'At his leaving lunch, while he was still mid-speech: "So who gets his chair?"'
LIMIT = 140


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
