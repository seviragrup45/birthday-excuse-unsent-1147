import os

ENTRY = (
    'Your card has been in my glovebox since March. '
    'It says "sorry this is late." I planned ahead.'
)


def main():
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
