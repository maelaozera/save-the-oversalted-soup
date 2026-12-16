"""Save the Oversalted Soup: writes the rescue plan to /output/entry.txt."""

import os

LINES = [
    "1. Ladle 3 cups broth into a jug; freeze it later for cooking rice; nothing wasted.",
    "2. Replace with 3 cups just-boiled water, plus 1 small-diced potato, 1 cup frozen peas-or-corn, 1/2 cup small unsalted pasta.",
    "3. Simmer gently, uncovered, 10 minutes, stirring twice, until potato and pasta are just-tender.",
    "4. Taste. Still harsh? Swap another full cup broth for hot water, simmer 2 minutes, taste again.",
    "5. Off heat, stir in juice of 1/2 lemon, 1 teaspoon sugar, 1 tablespoon extra-virgin olive oil, freshly-chopped soft-leafed herbs.",
    "6. Serve over plain bread.",
    "Why it works: only dilution genuinely lowers salt; unsalted bulk spreads the remainder thinner, while acid, sugar and fat soften its harsh, lingering edge.",
]


def main():
    text = "\n".join(LINES) + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        target = "./entry.txt"
    try:
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
