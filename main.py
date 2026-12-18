"""Out-of-office auto-reply from the cat, for /output/entry.txt.

Management is asleep on the warm laundry and taking no questions.
Urgent matters are handled by the treat bag, twice shaken.
"""

from pathlib import Path

AUTO_REPLY = (
    "Out of office until Monday: I am asleep on the warm laundry. "
    "For urgent matters, shake the treat bag twice and wait by the bowl "
    "like everyone else. — Management (the cat)"
)


def main():
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(AUTO_REPLY, encoding="utf-8")


if __name__ == "__main__":
    main()
