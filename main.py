"""One Egg, One Seriously Upgraded Breakfast entry."""

ENTRY = (
    "Fry one egg in brown butter, spoon the foaming butter over the white, "
    "finish with lemon zest and flaky salt: crisp edges, molten yolk, "
    "hollandaise energy, zero whisking."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
