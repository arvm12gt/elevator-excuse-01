import os

LINE = (
    "I stopped between 4 and 5: Mrs. Alvarez held my doors 212 mornings "
    "so Biscuit, her cat, could board like a tenant; today he rode alone, "
    "and she finally waited."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
