"""Write one loading screen tip for surviving everyday adult life.

The whole entry is a single sentence: a familiar household chore
(the laundry chair every adult quietly maintains) given one clean
turn, in the fake-helpful second-person voice of a loading screen.
"""

import os

TIP = (
    "Tip: Fold the laundry chair today; by Friday it achieves "
    "sentience and starts charging you rent."
)


def check(tip: str) -> None:
    """Guard the gate limits: one sentence, <= 25 words, <= 160 chars."""
    assert 1 <= len(tip.encode("utf-8")) <= 160, "tip length out of gate range"
    assert len(tip.split()) <= 25, "tip is over 25 words"
    assert tip.endswith(".") and tip.count(".") == 1, "tip must be one sentence"


def main() -> None:
    check(TIP)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TIP + "\n")
    except OSError:
        # Local runs may not be able to create /output; fall back to a
        # relative output folder so the tip can still be inspected.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TIP + "\n")


if __name__ == "__main__":
    main()
