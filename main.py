"""Grandma's Funniest One-Liner — make.fun entry."""

import os

ENTRY = "I made lasagna for 12 again. There are 3 of you. Bring containers — and bring that nice nurse from church."


def check_entry(text):
    # Construction note: the joke lands in three beats — overcooking,
    # the tiny headcount, then the nurse reveal as the real motive.
    assert text == ENTRY
    assert len(text) <= 120
    return True


def main():
    check_entry(ENTRY)
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
