# r2 entry: writes the 'k' excuse to the grader output file.
from pathlib import Path
import os
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text("Your three paragraphs deserved a reply in the same spirit, so I gave you the director's cut: one letter, no deleted scenes, and honestly the k has better pacing than paragraph two.", encoding="utf-8")
# The excuse above is the whole entry: one line, the punchline lands at the end.
