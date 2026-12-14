#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — one line, fridge-light voice."""
import os

LINE = (
    "I lit your 3 a.m. raid on your sister's last birthday cake slice "
    "'just to check it hadn't gone bad'; at breakfast you'll blame the dog, "
    "who can't open me."
)


assert 1 <= len(LINE) <= 160, len(LINE)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
