"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the entry's one-line expired-session notice to ``entry.txt`` in
the output directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``).
The line stages the cruelest version of the notice: the session dies
mid-exam, but the exam timer does not. The setup is an ordinary
login-screen moment, the turn is the clock that refuses to pause with
you, and the punchline lands on the final words — the timer stayed
logged in.
"""

import os

LINE = "Your session expired mid-exam; the timer, however, stayed logged in."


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
