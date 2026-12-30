import os

SENTENCE = (
    "Sorry I sailed past you waving at your stop like a castaway flagging "
    "a ship — I was admiring my new route number in the bakery window, "
    "cracked mirror and all, and by the time I remembered I was a bus, "
    "not a runway model, you were a fond memory in my rearview."
)


def main():
    assert len(SENTENCE) < 280, f"sentence too long: {len(SENTENCE)} chars"
    assert SENTENCE.endswith(".")
    assert sum(SENTENCE.count(c) for c in ".!?") == 1, "must be one sentence"
    print(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
