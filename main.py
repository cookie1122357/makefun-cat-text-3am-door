"""Cat text entry: writes the cat's 3 A.M. text to /output/entry.txt."""

ENTRY = "I screamed at the closed hallway door. It remains closed. Please come witness this ongoing betrayal."
LIMIT = 120
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over limit {LIMIT}")


def run():
    # Final check before writing: cat voice, 100 of 120 characters.
    validate(ENTRY)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    run()
