# Writes one fixed two-sentence one-star review of Earth, filed by a disappointed alien tourist, to entry.txt.
import os
import sys
from pathlib import Path

REVIEW = "The sleeping platform sagged in the middle and the room hummed all night, so I slept upright in the corridor. I have slept in cargo holds with more hospitality, and I will not be back."

def main() -> None:
    if len(sys.argv) > 1:
        output_dir = Path(sys.argv[1])
    else:
        output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
