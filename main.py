"""Write the one-line entry for The Funniest One-Line Text From Your Cat at 3 A.M."""

from pathlib import Path

# Two-beat status text: the catch, the shoe, then the cat walks away
# from its own case. See SELECTION.md for the scored shortlist.
ENTRY = (
    "good news: i caught the moth. "
    "bad news: it's in your shoe, and i've lost interest in the case."
)


def main() -> None:
    # Gate: exactly one line of 1-120 characters, not only white space.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
