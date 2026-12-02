"""Sell Sunscreen to a Vampire — make.fun bounty entry.

Writes exactly one line to /output/entry.txt: a single line that sells
sunscreen to a vampire.

Deterministic: no clock, no randomness, no environment reads.
Python 3.13 standard library only.
"""

from pathlib import Path

ENTRY = (
    "Vlad RSVP'd yes to a noon beach wedding, so his best man slathered "
    "SPF 100 down his neck and grinned: 'Relax \u2014 today the sun watches "
    "you dance instead of turning you to smoke.'"
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
