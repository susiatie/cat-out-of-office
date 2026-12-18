# Cat out-of-office auto-reply, one line for /output/entry.txt.
# Management is asleep and will not be taking questions.
import os

REPLY = (
    "Out of office until Monday: I am asleep on the warm laundry. "
    "For urgent matters, shake the treat bag twice and wait by the bowl "
    "like everyone else. — Management (the cat)"
)


def deliver(text):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    deliver(REPLY)
