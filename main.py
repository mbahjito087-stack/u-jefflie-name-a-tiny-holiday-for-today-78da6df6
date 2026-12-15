#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — name + one-line celebration, <=140 chars.

Design targets from the brief: charm and originality first, a memorable
name, a celebration anyone can actually do today, zero filler. The winner
turns an everyday non-event (the first sip of a warm drink) into a small
ceremony with a concrete, doable ritual attached.
Deterministic, standard library only, no network.
"""

# Candidates considered; the winner pairs the most memorable name with the
# most doable-today ritual, and spends no characters on filler.
CANDIDATES = [
    "National Almost Day: celebrate by nearly starting the thing, then making tea about it.",
    "First-Sip Day: hold your first warm drink in both hands, face a window, and toast nobody in particular — quietly, like it matters.",
    "Pocket Treasure Day: put one small found thing in your pocket and decide it is lucky until bedtime.",
]

LINE = CANDIDATES[1]
LIMIT = 140


def main() -> None:
    assert "\n" not in LINE, "must be a single line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars exceeds {LIMIT}"
    print(LINE)


if __name__ == "__main__":
    main()
