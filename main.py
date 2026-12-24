"""One egg, upgraded: a single-sentence breakfast recipe.

The whole trick is brown butter. It foams, it bastes the white,
and it gives a plain fried egg the richness of hollandaise
without a whisk, a bowl, or a second pan to wash.
"""

from pathlib import Path

# The entry itself: 169 characters, under the 180-character limit.
RECIPE = (
    "Fry one egg in brown butter, spoon the foaming butter over the white, "
    "finish with lemon zest and flaky salt: crisp edges, molten yolk, "
    "hollandaise energy, zero whisking."
)


def save_copy(text):
    """Mirror the recipe to /output/entry.txt when that folder is writable."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        # Read-only sandbox: printing below is still the deliverable.
        pass


def serve():
    # Print first so the entry shows even if the copy cannot be saved.
    print(RECIPE)
    save_copy(RECIPE)


if __name__ == "__main__":
    serve()
