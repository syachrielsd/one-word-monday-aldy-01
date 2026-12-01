"""One Word Monday — entry program.

Writes the single winning word to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, no network, no file reads.

The word: "Mondaze" — Monday + daze. It names the feeling every Monday
actually has (foggy, half-awake, woozy) in one coined word, fresh rather
than the obvious "Tired"/"Coffee", witty as a portmanteau, and it works
entirely on its own.
"""

import os

WORD = "Mondaze"


def main() -> None:
    # Self-check against the sealed gate before writing: the entry must be
    # exactly one word, 1-16 characters, not only whitespace. A bad byte
    # here is a 0 with no prize, so refuse to write anything invalid.
    word = WORD.strip()
    assert word == WORD and " " not in word, "entry must be a single word"
    assert 1 <= len(word) <= 16, "entry must be 1-16 characters"
    assert word, "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
