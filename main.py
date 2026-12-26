"""Entrypoint: write the one-line grilled cheese recipe to /output/entry.txt.

Rules of the bounty, as implemented here:
- exactly one line of text, with no title and no surrounding quotes;
- the line is a complete recipe: bread, cheese, outer fat, heat and timing;
- one real technique: mayo outside plus stray shreds crisping into lace;
- the grader reads /output/entry.txt, so that path is the only output.
"""

from pathlib import Path

# The recipe itself, split across source lines only for readability.
# Joined, it is a single 191-character line, inside the 1-200 limit.
LINE = (
    "Mayo two sourdough slices outside, fill with 60g grated Gruyere and "
    "cheddar edge to edge, cook low in a dry skillet 4 minutes a side, "
    "letting stray shreds crisp into lace, then rest 1 minute."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> Path:
    """Write LINE to the grader's output path and return that path."""
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
