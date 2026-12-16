"""Write the 3 A.M. cat text to the output directory."""

import os
from pathlib import Path

TEXT = (
    "3:04 a.m. The bathroom door is closed, so Gerald the fern stays "
    "with me. Open it slowly. He trusts me now."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
