"""Three-ingredient home recipe entry for make.fun."""

from pathlib import Path

RECIPE = (
    "Brown butter in a hot pan, fry eggs until the edges turn lacy, "
    "spoon it all over warm rice — tastes like a bistro, costs like breakfast."
)


def output_path() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    target = output_path()
    target.write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
