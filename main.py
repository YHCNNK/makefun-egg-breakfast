# Egg breakfast entry (brown butter)
import os

ENTRY = "Fry one egg in brown butter, spoon the foaming butter over the white, finish with lemon zest and flaky salt: crisp edges, molten yolk, hollandaise energy, zero whisking."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
