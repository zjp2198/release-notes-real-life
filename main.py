#!/usr/bin/env python3
"""Release Notes From Real Life entry for make.fun.

Writes one brutally honest changelog line, at most 160 characters,
for an everyday minor life bug - a wobbly table held up since 2019 by
a folded napkin that has quietly become structural - to
/output/entry.txt, where the judge reads it. Pure stdlib,
deterministic, no randomness, no network, no clock, no input data.
The same line is written on every run.
"""

import os
from pathlib import Path

# The changelog line, in full: a wobbly table, a napkin folded four
# times in 2019, and the twist that the napkin is now load-bearing and
# removing it counts as demolition. Text is frozen: the sealed gate
# scores this exact line, so revise the code around it, never the words.
LINE = "v1.0.0 — Table wobble patched with a napkin folded four times (2019). Napkin is now load-bearing; removing it counts as demolition."


# The sealed gate accepts 1 to 160 characters, not only white space;
# fail loudly here instead of writing a file the judge would list invalid.
def validate(line: str) -> str:
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, gate is 1-160"
    assert "\n" not in line and line.strip(), "line must be a single line"
    assert line == line.strip(), "line must not carry leading/trailing space"
    assert line.endswith("."), "line must be one complete sentence"
    assert line.startswith("v"), "line must read as a changelog entry"
    return line


LINE = validate(LINE)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-160).
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
