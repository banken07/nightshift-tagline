"""Nightshift Tagline Contest entry.

Writes one tagline to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(falling back to ``/output/entry.txt`` when the variable is unset).

Standard library only. Deterministic: the same tagline every run.
No network, no git history, nothing read from outside this repo.
"""

import os
import sys

TAGLINE = (
    "Nightshift counts every real x402 agent payment on-chain "
    "\u2014 and publishes its own corrections."
)

MIN_CHARS = 1
MAX_CHARS = 100


def resolve_output_dir() -> str:
    """Return the directory entry.txt must be written to.

    ``MAKEFUN_OUTPUT_DIR`` wins when set to a non-empty value; a value
    that is only whitespace is treated as unset so a stray env var can
    never redirect the output to a relative or empty path.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    stripped = raw.strip()
    if stripped:
        return os.path.expanduser(stripped)
    return "/output"


def main() -> int:
    if not MIN_CHARS <= len(TAGLINE) <= MAX_CHARS:
        raise ValueError(
            f"tagline is {len(TAGLINE)} characters; "
            f"the gate requires {MIN_CHARS}-{MAX_CHARS}"
        )
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TAGLINE + "\n")
    # Read back what was written and confirm the gate still holds for
    # the exact bytes on disk (trailing newline excluded: it is a line
    # terminator, not part of the tagline).
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read().rstrip("\n")
    if written != TAGLINE or not MIN_CHARS <= len(written) <= MAX_CHARS:
        raise ValueError("written entry.txt does not match the tagline")
    return 0


if __name__ == "__main__":
    sys.exit(main())
