import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my neighbor's goat chased me onto the roof of my car "
    "and my dad kept moving the ladder to get a better picture."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
