"""Write one AI coding agent's deadline excuse to the requested output directory.
The chosen line turns context compaction into one sharp, apologetic twist.
"""

import os
from pathlib import Path


LINE = "Sorry — my context window compacted the deadline into \"later\"."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 200:
    raise ValueError("The entry line must be at most 200 characters.")
if len(LINE.split()) > 30:
    raise ValueError("The entry line must be at most 30 words.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
