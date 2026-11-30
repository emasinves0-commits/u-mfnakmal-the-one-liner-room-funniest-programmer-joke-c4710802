"""Entry program: write one programmer joke to entry.txt.

make.fun bounty "The One-Liner Room: Funniest Programmer Joke"
(u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802).
The program writes a single original one-line programmer joke to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only, no network, deterministic, exits 0.
The grader runs this in a bare Python image, so no third-party imports.
"""

import os

# The joke is 99 characters, pure ASCII, inside the 1-140 gate.
MAX_CHARS = 140
JOKE = (
    "I told Claude to make no mistakes, and it took me seriously: "
    "it hasn't written a single line since."
)


def validate_entry(text):
    """Mirror the sealed gate: UTF-8 text of 1-140 chars, not only whitespace."""
    if not isinstance(text, str) or not text.strip():
        raise SystemExit("entry is empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if not text.isascii():
        raise SystemExit("entry is not ASCII")
    text.encode("utf-8")
    return text


def entry_path():
    """Resolve the grader's output path: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    text = validate_entry(JOKE)
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
