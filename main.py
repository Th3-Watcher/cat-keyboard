"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """I was nowhere near the keyboard. The eleven open browser tabs, the sent email, and the deleted files are evidence of a break-in. Check the dog."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
