"""Write a house cat's formal resignation — citing three years of 3 a.m. alarm duty and doors opened to the wrong side of outside — to /output/entry.txt."""

import os

ENTRY = 'Dear Management, I resign: three years of 3 a.m. alarm duty, and you still open the door to the wrong side of outside.'


def main(output_path="/output/entry.txt"):
    assert ENTRY.strip(), "entry must not be empty"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
