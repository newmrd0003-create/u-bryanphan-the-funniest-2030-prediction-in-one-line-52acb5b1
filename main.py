import os

LINE = (
    "In 2030, our robot mowers will wave at each other every Saturday, "
    "while my neighbor and I still pretend not to see each other taking "
    "out the trash."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
