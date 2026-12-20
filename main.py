"""Entry: the cat's keyboard denial, as PNG (image judge) + entry.txt (text judge)."""
import os
import subprocess
import sys
from pathlib import Path

LINES = [
    "I was nowhere near the keyboard.",
    "The eleven open tabs, the sent email, and the deleted files",
    "are evidence of a break-in. Check the dog.",
]

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)

# Two-line-at-a-time drawtext, stacked with line_spacing, on a white card.
text = "\n".join(LINES)
try:
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", "color=c=white:s=900x360:d=1",
            "-vf", f"drawtext=text='{text}':fontcolor=black:fontsize=34:"
                   "x=30:y=90:line_spacing=18",
            "-frames:v", "1", "-y", str(out / "entry.png"),
        ],
        check=True, timeout=30, capture_output=True,
    )
    wrote_png = (out / "entry.png").exists()
except Exception:
    wrote_png = False

# Always also write the text form: judges read entry.txt on text rounds.
(out / "entry.txt").write_text(" ".join(LINES), encoding="utf8")
print("png" if wrote_png else "txt", file=sys.stderr)
