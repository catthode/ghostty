#!/usr/bin/env python3

from pathlib import Path


THEME = Path(__file__).parents[1] / "themes" / "Catthode"
REQUIRED_KEYS = {
    "background",
    "foreground",
    "cursor-color",
    "cursor-text",
    "selection-background",
    "selection-foreground",
    "split-divider-color",
}


def main() -> None:
    entries: dict[str, list[str]] = {}
    for line_number, raw_line in enumerate(THEME.read_text().splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise SystemExit(f"line {line_number}: expected key = value")
        key, value = (part.strip() for part in line.split("=", 1))
        entries.setdefault(key, []).append(value)

    missing = REQUIRED_KEYS - entries.keys()
    if missing:
        raise SystemExit(f"missing required keys: {', '.join(sorted(missing))}")

    palettes = entries.get("palette", [])
    indexes = {int(value.split("=", 1)[0]) for value in palettes}
    if indexes != set(range(16)):
        raise SystemExit("palette must define each ANSI index from 0 through 15")

    for key, values in entries.items():
        for value in values:
            color = value.split("=", 1)[-1] if key == "palette" else value
            if len(color) != 7 or not color.startswith("#"):
                raise SystemExit(f"{key}: expected a six-digit hex color")
            int(color[1:], 16)

    print("Catthode Ghostty theme is structurally valid")


if __name__ == "__main__":
    main()
