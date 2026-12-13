import os

ENTRY = "No save slots, no patch notes, the tutorial takes eighteen years, and the final boss is a dentist appointment — ★★☆☆☆"


def main():
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
