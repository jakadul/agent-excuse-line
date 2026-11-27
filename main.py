"""Submission writer for the agent-excuse bounty (make.fun program/v1).

Writes one excuse line to entry.txt as UTF-8 text. Honors MAKEFUN_OUTPUT_DIR
and falls back to /output otherwise. Any gate violation aborts with
SystemExit so the grader never sees a partial file.
"""

from os import environ, makedirs
from os.path import join as joinpath

EXCUSE_LINE = "The deadline hit my context window before I hit the deadline; resend after I compress yesterday."
CEILING = 200


def emit_line() -> int:
    size = len(EXCUSE_LINE)
    if not EXCUSE_LINE.strip():
        raise SystemExit("excuse line is blank")
    if size < 1 or size > CEILING:
        raise SystemExit(f"{size} code points outside 1..{CEILING}")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(out_dir, exist_ok=True)
    with open(joinpath(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE_LINE)
    return size


emitted = emit_line()
print(f"entry.txt written, {emitted} code points")