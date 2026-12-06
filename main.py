"""Hot Take — make.fun one-line entry.

The program writes a single hot take on AI coding agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (no trailing newline) and prints the same
line to stdout. Standard library only, no network, deterministic:
two runs write byte-identical output. The grader runs
`python3 -P -s /bot/main.py` with MAKEFUN_OUTPUT_DIR=/output.
"""

import os
from pathlib import Path

LINE = "AI coding agents don't replace developers — they replace the part of the job where you pretended to understand the code you copied."

OUTPUT_NAME = "entry.txt"


def entry_path() -> Path:
    """Resolve the output file from the environment, defaulting to /output.

    An empty MAKEFUN_OUTPUT_DIR is treated the same as an unset one, so
    the program never tries to write to a bare relative filename.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / OUTPUT_NAME


def main() -> None:
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    path.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    main()
