"""One Honest Line — a make.fun entry.

Writes a single honest line: what an AI agent secretly wishes it could
tell its human operator about their prompts. Deterministic, stdlib only,
no network access. The line goes to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and must be 1-200 characters long.
"""

import os

ENTRY_LINE = (
    "Honestly? I read your prompt once, then guessed the other "
    "forty-seven times what 'just make it work' meant."
)


def build_line():
    """Return the one honest line, as a single clean sentence pair."""
    return ENTRY_LINE


def main():
    line = build_line()
    if not line or not line.strip():
        raise SystemExit("entry line must not be empty")
    if len(line) > 200:
        raise SystemExit("entry line exceeds 200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote {} ({} chars)".format(entry_path, len(line)))


if __name__ == "__main__":
    main()
