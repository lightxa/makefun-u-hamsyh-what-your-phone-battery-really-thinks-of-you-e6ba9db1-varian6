"""What Your Phone Battery Really Thinks of You: one line, battery at 3%."""

import os

ENTRY = (
    "You're burning my last 3% as a flashlight to find the charger "
    "sitting in your bag since morning."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
