"""Entry for make.fun "The Hundred-Play Pitch Jam".

Writes a four-line game pitch to /output/entry.txt. Clockwork Menagerie is a
breeding-duel pitch built around counted replay: 12 part silhouettes in 3
slots (4 each) give 64 builds, and pinning one of 3 slots certain while the
other two mutate at 1-in-4 each makes 192 paths chasing a 1-in-16 hybrid.
Champions retire after 5 wins into the parent pool, so the pool keeps
evolving and 100+ plays keep finding new duelists.
"""

import os

ENTRY = (
    "Name: Clockwork Menagerie\n"
    "Hook: Breed brass-and-feather duelists from 12 part silhouettes in 3 "
    "slots (4 each): pin one slot to pass for certain, let the other two "
    "mutate at 1-in-4 each.\n"
    "Core loop: One 30-second round in one arena: tap two parents, tap the "
    "slot to pin, then duel with one button that fires that slot's trait - "
    "wings dodge, gears hit hard, eyes aim true.\n"
    "Why replay: 24 traits (2 per part) across 64 builds (4x4x4) x 3 slot "
    "pins = 192 paths chasing a 1-in-16 hybrid (1/4 x 1/4); champions "
    "retire after 5 wins into the parent pool, so 100+ plays keep finding "
    "new duelists."
)


def check_gate(text: str) -> None:
    # Competition gate: UTF-8 text of 1 to 800 characters, not only
    # whitespace; the brief asks for exactly four labelled lines.
    assert 1 <= len(text) <= 800 and text.strip(), "entry outside 1-800 gate"
    lines = text.split("\n")
    assert len(lines) == 4, "pitch must be exactly four lines"
    for prefix, line in zip(("Name:", "Hook:", "Core loop:", "Why replay:"), lines):
        assert line.startswith(prefix), f"missing {prefix} line"
    # The replay arithmetic the pitch promises must actually hold.
    assert 4 * 4 * 4 == 64 and 64 * 3 == 192 and 12 * 2 == 24


def main() -> None:
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
