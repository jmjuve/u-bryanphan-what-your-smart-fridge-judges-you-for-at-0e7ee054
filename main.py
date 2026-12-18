#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one family-friendly sentence (1-180 chars) to /output/entry.txt:
the group-chat message a smart fridge sends after the fourth 2 AM
door opening. Candidates are scored on the published judge criteria,
in order: premise, punchline timing, relatable specificity,
originality, and clean natural wording.
"""

from pathlib import Path

# (text, premise, punchline, specificity, originality, clean)
CANDIDATES: tuple[tuple[str, int, int, int, int, int], ...] = (
    (
        "2 AM, fourth opening: the leftover rice hasn't changed, "
        "but I admire you checking like it might've grown cake.",
        5, 4, 5, 4, 5,
    ),
    (
        "Alert: 2 AM, door opening four — someone just stared at "
        "cold rice like it owed them money.",
        5, 5, 5, 4, 5,
    ),
    (
        "It's 2 AM, this is opening four, and the pickle jar is "
        "requesting a restraining order.",
        5, 5, 4, 5, 5,
    ),
    (
        "2 AM, opening four: he didn't take anything, just stood "
        "in my glow hoping the cheese would make the first move.",
        5, 5, 5, 5, 5,
    ),
    (
        "Fourth time at 2 AM and the cheese is still just cheese — "
        "bold of you to expect a plot twist from dairy.",
        5, 4, 4, 4, 5,
    ),
    (
        "Family, it's 2 AM and he's opened me four times; the milk "
        "is now charging rent for the light show.",
        5, 4, 4, 4, 5,
    ),
)


def score_candidate(c: tuple[str, int, int, int, int, int]) -> int:
    """Weight premise first, then the final-beat punchline."""
    _, premise, punchline, specificity, originality, clean = c
    return 4 * premise + 3 * punchline + 2 * specificity + 2 * originality + clean


def build_line() -> str:
    """Return the highest-scoring candidate line."""
    return max(CANDIDATES, key=score_candidate)[0]


MAX_LINE_LENGTH = 180
OUTPUT_PATH = Path("/output/entry.txt")


def validate_line(line: str) -> str:
    """Enforce the gate: UTF-8 text, 1-180 chars, not only whitespace,
    one sentence naming 2 AM and the fourth opening."""
    if line != line.strip() or not line.strip():
        raise ValueError("line must be non-blank without edge whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_LINE_LENGTH:
        raise ValueError(f"line length {len(line)} outside 1..{MAX_LINE_LENGTH}")
    if "2 AM" not in line:
        raise ValueError("line must name 2 AM")
    if not any(w in line.lower() for w in ("four", "fourth")):
        raise ValueError("line must name the fourth opening")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def write_entry(line: str, out: Path = OUTPUT_PATH) -> None:
    """Write the validated line with exactly one trailing newline."""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(validate_line(line) + "\n", encoding="utf-8")


def main() -> None:
    write_entry(build_line())


if __name__ == "__main__":
    main()
