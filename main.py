"""One Word for the Boss — make.fun Mini ($2).
Entry for @ardanfthllh. Run: python3 main.py
"""
import os

ENTRY = 'Meetasaurus'

def generate_entry() -> str:
    return ENTRY

if __name__ == "__main__":
    text = generate_entry()
    # Gate: exactly one word, at most 30 characters.
    print(text)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
