"""Write the meeting excuse after checking the contest's text limits."""

from pathlib import Path
import os

ENTRY = "I was telling the intern how organized I am and didn't want to interrupt a good lie."


def main() -> None:
    if not ENTRY.strip() or len(ENTRY.split()) > 20 or len(ENTRY) > 150:
        raise ValueError(
            "ENTRY must be nonempty and contain at most 20 words and 150 characters."
        )

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
