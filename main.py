"""Entry for make.fun u-pad1221-the-one-percent-excuse-81abf91a.

Writes exactly one line to the output directory: the excuse a laptop
gives as it dies at one percent battery. Standard library only,
no network, deterministic: both runs write the same bytes.
"""
import os

LINE = "I kept your 47 tabs alive on one percent out of spite. You're welcome — now watch me die dramatically."

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
