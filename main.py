"""Entry program: the text your dog would send you.

A full incident report — sound heard, sound investigated, sound barked at —
followed by a treat requisition for bravery. The sound was the fridge. The
program writes that report to entry.txt in the output directory.
"""

import os

REPORT = (
    "Quick update: I heard a sound, investigated the sound, barked at the "
    "sound, and now I need a treat for my bravery. The sound was the fridge."
)


def file_report() -> None:
    assert 1 <= len(REPORT) <= 160, "the report must fit the one-line limit"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as doc:
        doc.write(REPORT + "\n")


if __name__ == "__main__":
    file_report()
