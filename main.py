"""Write one passive-aggressive coffee machine note to /output/entry.txt."""

from pathlib import Path

NOTE = (
    "Dear Two-Drops, thank you for leaving just enough coffee to prove "
    "you were here, but not enough to share — a masterclass in teamwork."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()
