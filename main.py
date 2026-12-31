"""Write the bus's one-sentence excuse to /output/entry.txt.

Selected from 64 candidates scored in CANDIDATES.md against the judge's
rubric: bus voice first, then comic personality, a turn that lands inside
the line, one specific everyday detail, and exactly one sentence.
"""

import os

EXCUSE = (
    "I saw you waving at your stop, but you looked ready to feed me a "
    "crumpled twenty for a two-dollar fare and ask three transfer "
    "questions, so I panicked."
)


def check(sentence: str) -> str:
    """Fail loudly rather than ship an entry the gate would refuse."""
    if not 1 <= len(sentence) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(sentence)}")
    enders = sum(sentence.count(mark) for mark in ".!?")
    if enders != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in sentence or sentence != sentence.strip():
        raise ValueError("entry must be a single clean line")
    if "waving at your stop" not in sentence:
        raise ValueError("entry must name the waving rider at their stop")
    return sentence


def main() -> None:
    text = check(EXCUSE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    except OSError:
        # Local runs without a writable /output still produce the entry
        # beside the program; the grader's /output path is tried first.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"{len(text)} characters")


if __name__ == "__main__":
    main()
