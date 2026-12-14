"""Emit the battery's last-words verdict to entry.txt."""

import os
import sys

# The battery gets one sentence of judgement, no more.
VERDICT = (
    "3% left, and you're doomscrolling strangers' arguments "
    "at full brightness. I didn't die for this. I'm dying during it."
)

# Both ceilings come straight from the kit: the gate caps characters,
# the brief caps words, so the script guards the pair before writing.
CHAR_CEILING = 200
WORD_CEILING = 25


def check_limits(text):
    """Refuse anything the gate or the brief would reject."""
    if not 1 <= len(text) <= CHAR_CEILING:
        raise SystemExit(f"character count {len(text)} outside 1..{CHAR_CEILING}")
    words = text.split()
    if len(words) > WORD_CEILING:
        raise SystemExit(f"word count {len(words)} over {WORD_CEILING}")
    return len(text), len(words)


def main():
    chars, words = check_limits(VERDICT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(VERDICT + "\n")
    print(f"wrote {target}: {chars} characters, {words} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
