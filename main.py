"""Entry: deny everything — the cat on the keyboard (make.fun one-liner).

Emits the judged line to $MAKEFUN_OUTPUT_DIR/entry.txt; /output is the grader
sandbox default. Keeping it a single write keeps the harness run minimal.
"""
import os
from pathlib import Path

# One line: total innocence, itemized evidence, and a scapegoat dog.
LINE = "I was nowhere near the keyboard. The eleven open tabs, the sent email, and the deleted files are evidence of a break-in. Check the dog."

outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
outdir.mkdir(parents=True, exist_ok=True)
target = outdir / "entry.txt"
target.write_text(LINE, encoding="utf-8")
