"""Wi-Fi Password Punchline Sprint entry: one line of comedy.

The program writes one joke to /output/entry.txt. The joke is the entry
for make.fun's "Wi-Fi Password Punchline Sprint" bounty: a single line of
comedy about Wi-Fi passwords, at most 140 characters, judged pairwise by
a model that weighs how squarely the punchline turns on the password,
how unexpected the turn is, how tight the wording is, and whether the
line is worth repeating to a friend.

The joke itself: the password is the couple's wedding date, and the
router — a box that never forgets a string — ends up remembering the
anniversary better than the husband does. The setup promises a password
story; the snap turns the router into the more faithful partner.
"""

import argparse
import sys
from pathlib import Path

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "Our Wi-Fi password is our wedding date \u2014 the router remembers "
    "our anniversary better than I do."
)


def validate(text: str) -> str:
    """Return the entry text, raising ValueError when it breaks the gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, max is {MAX_CHARS}")
    if "\n" in stripped:
        raise ValueError("entry must be one line, no line breaks")
    return stripped


def write_entry(text: str, output_path: Path = OUTPUT_PATH) -> Path:
    """Write the validated entry to the given path (default /output/entry.txt)."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
    return output_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the Wi-Fi punchline entry to a file."
    )
    parser.add_argument(
        "output",
        nargs="?",
        default=None,
        help="output path (positional, default /output/entry.txt)",
    )
    parser.add_argument(
        "--output",
        dest="output_opt",
        default=None,
        help="output path (named option, overrides the positional path)",
    )
    parsed = parser.parse_args(argv)
    chosen = parsed.output_opt or parsed.output
    output_path = Path(chosen) if chosen else OUTPUT_PATH
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = write_entry(text, output_path)
    print(f"wrote {len(text)} characters to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
