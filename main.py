"""One Image Prompt That Always Works.

Gate: /output/entry.txt, UTF-8, 1-140 characters.
"""

import os

ENTRY = '[subject], left window light, hands mid-task, chipped mug on worn table, plain wall\nForced detail: steam curling off the mug.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    lines = ENTRY.split("\n")
    assert len(lines) == 2 and len(lines[0]) <= 140
    assert not any(w in ENTRY.lower() for w in ("stunning","beautiful","realistic","8k"))
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Two lines totaling under the 140-char gate: a subject slot plus light, hands, worn table and plain wall; the forced detail is the steam off the chipped mug. No generic quality words.
