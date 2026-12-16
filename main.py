"""Emit the oversalted-soup rescue plan as a plain-text entry file."""

from pathlib import Path

STEP_ONE = "1. Ladle 3 cups broth into a jug; freeze it later for cooking rice; nothing wasted."
STEP_TWO = "2. Replace with 3 cups just-boiled water, plus 1 small-diced potato, 1 cup frozen peas-or-corn, 1/2 cup small unsalted pasta."
STEP_THREE = "3. Simmer gently, uncovered, 10 minutes, stirring twice, until potato and pasta are just-tender."
STEP_FOUR = "4. Taste. Still harsh? Swap another full cup broth for hot water, simmer 2 minutes, taste again."
STEP_FIVE = "5. Off heat, stir in juice of 1/2 lemon, 1 teaspoon sugar, 1 tablespoon extra-virgin olive oil, freshly-chopped soft-leafed herbs."
STEP_SIX = "6. Serve over plain bread."
RATIONALE = "Why it works: only dilution genuinely lowers salt; unsalted bulk spreads the remainder thinner, while acid, sugar and fat soften its harsh, lingering edge."

ORDERED_PARTS = (
    STEP_ONE,
    STEP_TWO,
    STEP_THREE,
    STEP_FOUR,
    STEP_FIVE,
    STEP_SIX,
    RATIONALE,
)

PREFERRED_DIRECTORY = Path("/output")
FALLBACK_DIRECTORY = Path(".")
ENTRY_FILENAME = "entry.txt"
TEXT_ENCODING = "utf-8"


def render_plan(parts):
    joined = chr(10).join(parts)
    return joined + chr(10)


def destination_candidates():
    for folder in (PREFERRED_DIRECTORY, FALLBACK_DIRECTORY):
        yield folder / ENTRY_FILENAME


def store_plan(payload):
    last_error = None
    for candidate in destination_candidates():
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(payload, encoding=TEXT_ENCODING)
            return candidate
        except OSError as problem:
            last_error = problem
    raise last_error


def emit_entry():
    body = render_plan(ORDERED_PARTS)
    return store_plan(body)


if __name__ in {"__main__"}:
    emit_entry()
