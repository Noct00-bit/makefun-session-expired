"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the entry's one-line expired-session notice to ``entry.txt`` in
the output directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``).
The line stages the cruelest version of the notice: the system logs
you out "for your protection" two minutes before midnight, and the
threat it is protecting your data from is you — one field from done.
The setup borrows the security notice's own language, the turn names
the supposed attacker, and the punchline lands on the final words:
one field from done.

This version tightens the previous 11:58 p.m. line after blind
round 2 ranked it 377 of 5,390: inside the 500-seat final heat, but
far from the five paid places, so the padding ("the person
finishing your work") is traded for the concrete sting of being one
field from done.
"""

import os

LINE = (
    "Logged out to protect your data from you, at 11:58 p.m., "
    "one field from done."
)


def validate(line: str) -> str:
    """Return ``line`` if it passes the entry gate, else raise.

    The gate accepts UTF-8 text of 1 to 199 characters, not only
    whitespace, and the bounty asks for exactly one line, so guard
    both invariants here: a future edit that breaks either one fails
    loudly at build time instead of producing an invalid entry.
    Leading or trailing whitespace and control characters are also
    rejected: they spend gate characters without reaching the judge
    and could split the one line the judge is shown.
    """
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} characters, gate is 1-199")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("entry must be exactly one line, no control characters")
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(LINE) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
