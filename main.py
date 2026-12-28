import os
from pathlib import Path

MESSAGE = "I let my 3-year-old set it while I was on a 7-minute call; now it's a dinosaur noise only he can reproduce."


def main() -> None:
    if not (1 <= len(MESSAGE) <= 140) or "\n" in MESSAGE or "\r" in MESSAGE:
        raise ValueError("MESSAGE must be one line between 1 and 140 characters")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir)
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
