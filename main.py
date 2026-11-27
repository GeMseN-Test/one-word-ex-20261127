"""One Word From Your Ex — entry program.

Writes exactly one word to /output/entry.txt: the word my ex would
use to describe me. One word, nothing else — no newline, no second
word, no explanation.

The word is "placebo": a fake cure. It looks like the real medicine,
does nothing at all, and the healing only starts the day you stop
taking it. The sting is the honesty — the entrant knows it, and the
ex knew it first.

Deterministic by design: every run writes the same seven bytes.
"""

from pathlib import Path

WORD = "placebo"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
