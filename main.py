import os

ENTRY = (
    "I remembered at 11:47 p.m., typed HAPPY BIRTHDAY!!! "
    "and fell asleep admiring how thoughtful it looked unsent."
)


def main():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
