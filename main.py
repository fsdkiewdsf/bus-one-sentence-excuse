import os

SENTENCE = (
    "Sorry I sailed past you waving at your stop — I was admiring my new "
    "route number in the bakery window, cracked mirror and all, and by the "
    "time I remembered I was a bus, you were just a fond memory in my rearview."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
