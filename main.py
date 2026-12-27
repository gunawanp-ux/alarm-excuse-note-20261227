"""Dear Boss, I Rang Three Times — the alarm clock's excuse note."""

import os

ENTRY = (
    "Dear boss, I rang at 6:00, 6:09 and 6:18; he negotiated like a "
    "hostage, promised me weekends, and I, a $12 bedside clock, was not "
    "trained for this."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} characters -> {path})")


if __name__ == "__main__":
    main()
