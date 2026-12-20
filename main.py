"""Toddler's One-Line Negotiation — make.fun entry.

Writes one funny line a toddler says while negotiating vegetables
with a parent to entry.txt in MAKEFUN_OUTPUT_DIR (fallback ./output/).
Gate: UTF-8 text of 1 to 120 characters, not only whitespace.
"""

import os
from pathlib import Path

LINE = "I'll eat three broccolis if they're wearing ranch, Mama, but naked broccoli is yucky."
GATE_CHARS = 120
# Keep a safety margin of at least 5 under the gate, counted both ways.
MAX_CHARS = GATE_CHARS - 5
MAX_BYTES = GATE_CHARS - 5


def main() -> None:
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must stay truly one line"
    assert len(LINE) <= MAX_CHARS, f"too many characters: {len(LINE)} > {MAX_CHARS}"
    assert len(LINE.encode("utf-8")) <= MAX_BYTES, (
        f"too many bytes: {len(LINE.encode('utf-8'))} > {MAX_BYTES}"
    )

    # An empty MAKEFUN_OUTPUT_DIR must fall back too, not resolve to ".".
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
