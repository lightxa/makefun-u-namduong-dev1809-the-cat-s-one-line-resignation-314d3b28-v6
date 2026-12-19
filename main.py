"""Cat one line resignation entry."""

from pathlib import Path

ENTRY = (
    "Dear Management, I resign: you lured me into the carrier with tuna, "
    "then rebranded betrayal as a wellness visit; trust stayed at the vet."
)


def validate(entry: str) -> None:
    if len(entry.split()) > 25 or len(entry) > 200 or "\n" in entry:
        raise ValueError("Resignation must be one line, at most 25 words and 200 characters")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY.split()), len(ENTRY))


if __name__ == "__main__":
    main()
