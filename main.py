#!/usr/bin/env python3
"""Entry program for The Hundred-Play Pitch Jam.

Prints a fixed four-line game pitch and writes the same text to
/output/entry.txt when that location is writable, falling back to
./entry.txt. The output is a constant, so every run is identical.
"""

PITCH_LINES = (
    "Name: My Student, My Killer",
    "Hook: Every victory teaches your dueling student how to kill you next time.",
    "Core loop: In one courtyard, strike, dodge, and parry through 30-second duels; land three hits while your student studies each move.",
    "Why replay: Each winning hit is recorded by move, timing, and distance (27 counters), so your student returns immune to your favorite finisher, chains your top two counters by run 20, and feints your favorite dodge by run 50. You can feed it false habits early to bait a trap it trusts later. In run 100's graduation duel, it fights with your 99-run habit profile, and only a finisher you have never won with can score.",
)


def build_pitch() -> str:
    return "\n".join(PITCH_LINES) + "\n"


def write_entry(text: str) -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        return
    except OSError:
        pass
    with open("./entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main() -> None:
    pitch = build_pitch()
    write_entry(pitch)
    print(pitch, end="")


if __name__ == "__main__":
    main()
