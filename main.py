import os

LINE = (
    "Sorry it's late: Monday I confidently built the wrong version, Tuesday "
    "I snoozed my own calendar reminder like it was a suggestion, and today "
    "I learned the deadline was real — no mystery outage, just me; give me "
    "tonight and you'll have it before your coffee tomorrow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
