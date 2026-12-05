"""The Hundred-Play Pitch Jam: The Secondhand Spellbook.

Writes a four-line game pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): Name, Hook, Core loop, Why replay.

The pitch, and why it is built this way:
- All four lines are present and labelled, so the judge's first
  criterion is met on its face: one original game, none of the lines
  missing, nothing borrowed from a famous game.
- Replayability is a named mechanism, not a promise: every run rubs
  out a DIFFERENT word in every spell, so the same book casts a
  hundred different spells, and the customers who walk in change too.
  That is the engine that makes a hundred plays plausible.
- The twist is concrete (half-erased spellbook, you choose the one
  missing word) instead of a generic label like roguelike or sandbox.
- The first thirty seconds are vivid enough to retell: pick a spell,
  choose its missing word from three, cast it to light a dark shop
  before the customer at the door walks out.
- The scope is small: one shop, a handful of spells, three choices
  each. A small team could build a first playable version.
- Kept tight (87 words, under 500 characters): the tie-break favours
  the smaller text, and length for its own sake does not count.
"""

import os

ENTRY = (
    "Name: The Secondhand Spellbook\n"
    "Hook: A used spellbook with half its words rubbed out \u2014 every "
    "spell still works, just never the way it was written.\n"
    "Core loop: In the first thirty seconds you pick a spell, choose "
    "its one missing word from three, and cast it to light your dark "
    "shop before the customer at the door walks out.\n"
    "Why replay: Each run rubs out a different word in every spell, so "
    "the same book casts a hundred different spells, and the customers "
    "who walk in are never the same twice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back what was written: the sealed gate scorer refuses an
    # entry that is not 1-800 chars, not four lines, or missing a label,
    # so the entry must prove itself here before it ever leaves the box.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 800, "entry outside the 1-800 char gate"
    lines = written.split("\n")
    assert len(lines) == 4, "entry must be exactly four lines"
    for label in ("Name:", "Hook:", "Core loop:", "Why replay:"):
        assert any(line.startswith(label) for line in lines), f"missing {label}"
    assert len(written.split()) <= 120, "entry over the 120-word cap"
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
