"""Three-step rescue for a pot of rice with a scorched bottom.

The whole trick is restraint: never stir the damage upward, vent the
smoke before it re-condenses on the good grains, and lift the clean
layer out sideways so the crust stays where it belongs.
"""

from pathlib import Path

STEPS = (
    "1. Heat off, never stir. Crack lid 2 min: smoky steam escapes "
    "instead of soaking back in.",
    "2. Spoon pale top rice sideways into a warm bowl; stop at tan "
    "grains, leave crust untouched.",
    "3. Cover 5 min, fluff once with a fork; white-bread slice on "
    "top 2 min absorbs lingering smoke.",
)


def rescue_text() -> str:
    # Exactly three numbered steps, sized for the 280-character cap.
    text = "\n".join(STEPS)
    assert len(STEPS) == 3
    assert len(text) <= 280, len(text)
    return text


def main() -> None:
    text = rescue_text()
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
