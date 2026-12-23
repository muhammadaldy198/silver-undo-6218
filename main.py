import os

TEXT = (
    "3 PM: you hit undo at 2:47, empty mug saw "
    "Dave's work vanish. Refill, witness."
)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 160
    assert "\n" not in text
    assert "3 PM" in text and "empty mug" in text and "Refill" in text
    assert "Dave" in text and "2:47" in text and "undo" in text
    assert text.endswith("witness.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
