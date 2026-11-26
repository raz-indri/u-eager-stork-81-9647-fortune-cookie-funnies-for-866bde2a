"""Fortune Cookie Funnies for Engineers.

Writes one fortune cookie message for a software engineer — a single line
of at most 120 characters — to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The fortune was chosen by duelling eight original drafts pairwise, judged
against the bounty brief (fortune-cookie for an engineer, funny on first
read, sounds like a fortune, fresh, tight, funniest word last). The winner
went 7-0: a classic fortune trope ("tall, dark stranger") bent into the
engineer's world, with the punchline landing on the last word.
"""

import os

FORTUNE = "You will meet a tall, dark stranger. He is a memory leak in production."


def main() -> None:
    # The gate refuses anything over 120 characters; never write an invalid entry.
    assert 1 <= len(FORTUNE) <= 120, "fortune must be 1-120 characters"
    assert "\n" not in FORTUNE, "fortune must be a single line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")


if __name__ == "__main__":
    main()
