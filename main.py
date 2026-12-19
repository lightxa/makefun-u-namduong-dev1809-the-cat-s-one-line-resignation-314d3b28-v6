from pathlib import Path

ENTRY = (
    "Dear Management, I resign: you lured me into the carrier with tuna, "
    "then rebranded betrayal as a wellness visit; trust stayed at the vet."
)
EXPECTED_LENGTH = 137
MAX_WORDS = 25
MAX_CHARS = 200


def main() -> None:
    if len(ENTRY) != EXPECTED_LENGTH:
        raise ValueError(f"entry length {len(ENTRY)} != {EXPECTED_LENGTH}")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError("entry exceeds the 200 character gate")
    if len(ENTRY.split()) > MAX_WORDS:
        raise ValueError("entry exceeds 25 words")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
