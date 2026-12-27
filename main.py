import os

ENTRY = (
    'After I texted Mom "I got the job in Berlin," she typed for '
    "fourteen minutes, then stopped \u2014 she was packing a suitcase of soup."
)


def main():
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
