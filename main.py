# One-line excuse for a missed 9 AM call.
# The setup sounds like a normal apology; the last word carries the joke.
import os

LINE = "Sorry I missed the 9 AM call: my toddler hid my phone in a shoe, then wore the shoe."


def main():
    # Gate check, mirrored locally: one line, 1 to 120 characters.
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    # The grader reads this exact path; keep the text to a single line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
