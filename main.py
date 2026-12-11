"""Write the 3-ingredient home recipe that tastes expensive.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one recipe line of 136 characters to <output>/entry.txt
with no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Gnocchi, brown butter, sage: fry the sage in the butter until crisp, "
    "toss the gnocchi, shower flaky salt. A $30 plate from three things."
)

# The sealed gate accepts 1 to 160 characters. Fail loudly here rather
# than shipping a line the gate would refuse. The line is 136 characters:
# three ingredients (gnocchi, brown butter, sage), one trick (fry the sage
# in the butter until crisp), and a fine-dining result.
if not 1 <= len(LINE) <= 160:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-160")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
