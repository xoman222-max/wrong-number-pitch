"""Wrong Number — entry program for make.fun's The Hundred-Play Pitch Jam.

Writes the four-line game pitch to /output/entry.txt (the path the
grader reads), and prints it to stdout for the run log.

The pitch is a fixed, hand-written text: the entry is the pitch itself,
so the program is deterministic — every run writes byte-identical output.
"""

import os

PITCH = (
    "Name: Wrong Number\n"
    "Hook: You answer a phone that rings with calls meant for strangers "
    "in other years, and every answer you give rewrites their town.\n"
    "Core loop: The phone rings, a stranger gives you thirty seconds of "
    "their crisis \u2014 a wedding, a heist, a goodbye \u2014 and you pick "
    "one of three replies before the line cuts out.\n"
    "Why replay: Each run draws from 200 strangers, so no two towns end "
    "the same, and one caller keeps ringing back across runs, remembering "
    "what you told her last time.\n"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate checks /output/entry.txt is UTF-8 text of 1-800 characters.
    text = PITCH
    assert 1 <= len(text) <= 800, f"pitch is {len(text)} chars, must be 1-800"
    assert len(text.split()) <= 120, "pitch is over 120 words"
    assert len(text.strip().split("\n")) == 4, "pitch must be exactly 4 lines"

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Atomic write: write to a temp file in the same directory, then
    # replace, so a reader never sees a half-written pitch. Read the
    # result back and verify it byte-for-byte before reporting success.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as f:
        assert f.read() == text, "entry.txt does not match the pitch"
    print(text, end="")


if __name__ == "__main__":
    main()
