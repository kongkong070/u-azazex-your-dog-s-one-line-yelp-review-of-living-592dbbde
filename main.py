#!/usr/bin/env python3
"""Write the dog's one-line Yelp review of living with its owner.

The review is built from the three beats the brief asks for, kept in
the dog's own floor-level reasoning: the star rating up front, one
exact household complaint (the five snoozed alarms and the puddle he
then acts shocked by), and the specific thing the dog keeps coming
back for (its towel warming on the radiator, and the apology that
arrives before his coffee). One line, at most 199 characters.
"""

import os
import shutil

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 Five alarms, five snoozes \u2014 I held it "
    "through four \u2014 then he acts shocked by the puddle at the door. "
    "Docked one. Four stay for my towel on the radiator and his "
    "pre-coffee apology."
)


def clear_children(directory):
    """Empty a directory without removing the directory itself.

    The grader bind-mounts /output, so removing the directory would
    fail with EBUSY; only its children are cleared.
    """
    os.makedirs(directory, exist_ok=True)
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    assert "\n" not in REVIEW
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    clear_children(output_dir)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
