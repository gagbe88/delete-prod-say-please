#!/usr/bin/env python3
"""Write the contest entry line to /output/entry.txt, falling back to output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Please accept my sincere apologies for the state of production. I checked twice, "
    "which is how I know the delete was thorough. Warmest regards, and thank you for "
    "your patience."
)


def main() -> None:
    for candidate in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(ENTRY, encoding="utf-8")
            print(f"wrote {candidate}")
            break
        except OSError as error:
            print(f"could not write {candidate}: {error}")

    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
