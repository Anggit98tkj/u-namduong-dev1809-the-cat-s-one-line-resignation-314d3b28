import os

ENTRY = (
    "Effective immediately, I resign: after years of unpaid emotional labor, "
    "you still pet me like you're checking whether the avocado is ripe."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
