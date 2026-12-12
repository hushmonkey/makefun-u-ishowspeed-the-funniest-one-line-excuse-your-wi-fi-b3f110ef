#!/usr/bin/env python3
import os

TEXT = "Your cat sat on my vents for warmth. I am now a router-shaped radiator. Signal pending."
LIMIT = 200


def main() -> None:
    text = TEXT.strip()
    if not text or len(text) > LIMIT:
        raise ValueError(f"entry length {len(text)} outside gate 1..{LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
