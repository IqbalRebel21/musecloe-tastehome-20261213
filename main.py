"""Write one home recipe line: a named dish and its one trick."""

import os

LINE = (
    "Dad's cast-iron cornbread: heat the skillet till it smokes, "
    "pour the batter into bacon fat so the edges fry lacy and "
    "crisp — we fight for the corners like inheritance."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
