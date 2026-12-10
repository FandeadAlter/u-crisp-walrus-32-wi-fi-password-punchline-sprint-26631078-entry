"""Print one original Wi-Fi password joke and save it as the entry."""

import os

LINE = (
    "Our Wi-Fi password is still my ex's birthday because I love my "
    "partner, just not enough to reconnect the printer."
)


def main() -> None:
    print(LINE)
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            break
        except OSError:
            continue


if __name__ == "__main__":
    main()
