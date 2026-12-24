"""Prints the single refill text entry for the Empty Mug, 3 PM contest."""

from pathlib import Path

REFILL_TEXT = (
    "Ben, 3:00 PM. Still empty since 10:15 while you cuddle that $60 Stanley. "
    "Refill me, or I stop hiding Diane's lipstick from HR."
)


def write_entry(text: str) -> None:
    payload = text + "\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    print(REFILL_TEXT)
    write_entry(REFILL_TEXT)


if __name__ == "__main__":
    main()
