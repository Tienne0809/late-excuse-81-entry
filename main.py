"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry — my toddler hid my left shoe in the rice cooker "
    "and ransomed the right one for half a banana."
)


def main() -> None:
    # Gate guard: exactly one line, 1-120 characters, never blank.
    assert "\n" not in LINE and 1 <= len(LINE) <= 120 and LINE.strip()
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
