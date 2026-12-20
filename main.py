#!/usr/bin/env python3
"""cat-keyboard entry: the cat's denial, rendered as a PNG image.

The judge for this competition expects an image at /output/entry.png —
a 900x360 white card carrying the denial in black text — so we render
it with ffmpeg (drawtext over a color source). The same line is also
mirrored into /output/entry.txt so any text-based round still sees it.

Rendering notes: at 34px, a row of drawtext averages ~15px per glyph, so
rows are wrapped to stay well inside the 900px card (x=30, ~50 usable
glyphs per row). The third denial sentence is short enough to sit as
its own line. entry.txt always carries the full line as one sentence.
"""
import os
import subprocess
import sys
from pathlib import Path

# The comedy line, wrapped to rows that fit the card without clipping.
CAT_DENIAL = [
    "I was nowhere near the keyboard.",
    "The eleven open tabs, the sent email, and",
    "the deleted files are evidence of a break-in.",
    "Check the dog.",
]

CARD_W, CARD_H = 900, 360
INK = "black"
PAPER = "white"
FONT_PT = 34
MARGIN_X, MARGIN_Y = 30, 70
LINE_GAP = 14
ROW = FONT_PT + LINE_GAP          # pixels between row baselines


def render(dest: Path, text: str) -> bool:
    """Draw `text` onto a white card with ffmpeg; True on success."""
    vf = (
        f"drawtext=text='{text}':fontcolor={INK}:fontsize={FONT_PT}"
        f":x={MARGIN_X}:y={MARGIN_Y}:line_spacing={LINE_GAP}"
    )
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-f", "lavfi", "-i", f"color=c={PAPER}:s={CARD_W}x{CARD_H}:d=1",
        "-vf", vf,
        "-frames:v", "1", "-y", str(dest),
    ]
    try:
        subprocess.run(cmd, check=True, timeout=30, capture_output=True)
        return dest.exists() and dest.stat().st_size > 0
    except (subprocess.SubprocessError, OSError):
        return False


def main() -> int:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)

    png_ok = render(out / "entry.png", "\n".join(CAT_DENIAL))

    # Text backup: the same line as one sentence, for text-round judges.
    (out / "entry.txt").write_text(" ".join(CAT_DENIAL), encoding="utf-8")

    note = "entry.png rendered" if png_ok else "entry.png FAILED, txt only"
    print(note, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
