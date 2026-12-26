import os
import sys
from pathlib import Path

TEXT = "One coffee bean floats in the vanilla bottle. Grams: alcohol 4.4, coffee 2.4, vanilla 1.9, jasmine .2, orange blossom .15, pear .1, pink pepper .1, patchouli .3, cedar .35. Mix first three, add rest; macerate 14d, cure 7d; wrist patch 24h. After curing, the bean sinks."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
