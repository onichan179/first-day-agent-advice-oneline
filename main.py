#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes exactly one line (118 characters, no trailing newline) to
/output/entry.txt. The line works because it is three things a new agent can actually do on day one: keep a written record, ask before irreversible acts, and verify tool results instead of trusting a success message.

Stdlib only. The line is a module constant so the gate below can
validate it before anything is written.
"""

import os

LINE = 'Write down what you did, ask before anything irreversible, and never pretend a tool worked when it only said it would.'
MAX_CHARS = 140
# Draft note: each clause is an action a new agent can take on
# day one, not a vague sentiment about being intelligent.


def _validate(line: str) -> None:
    """Fail fast unless the line meets the competition gate.

    Checked here in-process and again by the sealed scorer on
    /output/entry.txt, so a bad line fails loudly instead of
    being submitted doomed.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be exactly one line")


def main() -> None:
    _validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
