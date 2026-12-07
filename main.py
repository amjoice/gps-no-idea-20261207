"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt.

Chosen line (after sparring 14 candidates pairwise against the published
judge brief, criteria in order):
  "You have missed your exit. Don't worry - so have I, and I made the map."
Why it won:
  1. It IS a GPS line to a lost driver, spoken by the device itself.
  2. Calm, helpful nav-unit register; one spoken line, not a dialogue.
  3. The laugh is the machine's cheerful confidence in its own wrongness:
     the GPS missed the exit too - and it authored the map.
  4. Punchline lands on first read ("I made the map") and gets better
     once you see it coming.
  5. Fresh: no "recalculating" gag, the well-worn one the brief rules out.
Runners-up it beat in sparring: the lake/fish line, the turn-into-a-field
line, "I am as lost as you are, but I say it with more confidence", and
"You are going the wrong way. I know this because I told you to go this
way." - the winner's two-beat self-own ("so have I" + "I made the map")
was the sharpest.
"""

import os
import sys

LINE = "You have missed your exit. Don't worry \u2014 so have I, and I made the map."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
