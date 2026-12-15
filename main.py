#!/usr/bin/env python3
"""One-line excuse for missing the 9 AM call."""

ENTRY = "Sorry, my toddler hid my phone in the rice cooker; I found it at 9:07 when the kitchen started smelling like popcorn."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
