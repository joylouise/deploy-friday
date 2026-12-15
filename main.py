import os

LINE = (
    "My Friday 'tiny config tweak' now has its own incident channel, "
    "a name, and weekend custody of me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
