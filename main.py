import os
from pathlib import Path

# Template first, then one filled-in example so the slots are obvious.
FORMULA = "Formula: [Number] [leak] at [Company], fix in [time]?"
EXAMPLE = "Example: 3 abandoned carts at Maya's bakery, fixed before lunch?"


def emit():
    """Write formula + example as one line to entry.txt and stdout."""
    entry = FORMULA + " " + EXAMPLE
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")  # grader override
    folder = Path(target) if target else Path("/output" if Path("/output").is_dir() else "output")
    folder.mkdir(parents=True, exist_ok=True)
    Path(folder, "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    emit()
