"""Print one three-word production outage alert with a parenthetical reason."""

import os

ALERT = "Status Page Smiling"
REASON = "prod is down, in a very reassuring font"


def build_line() -> str:
    """Assemble the alert, enforcing the form: three words, then a reason."""
    assert len(ALERT.split()) == 3, "alert must be exactly three words"
    line = f"{ALERT} ({REASON})"
    assert 1 <= len(line) <= 140, "entry must fit the 140-character gate"
    assert "\n" not in line, "entry must be a single line"
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
