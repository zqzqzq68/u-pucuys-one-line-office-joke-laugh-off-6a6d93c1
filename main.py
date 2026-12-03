"""One-Line Office Joke Laugh-Off entry.

The program writes a single original one-line joke about office life to
/output/entry.txt, exactly as the program/v1 harness requires. The joke is
deterministic: the same line on every run, no network, no randomness.
"""

import os

JOKE = "Our team's 'quick sync' has lasted longer than most of our employees' probation periods."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Fail loudly instead of writing an entry the gate would reject: the
    # joke must be one line of 1 to 200 characters, not only white space.
    if not 1 <= len(JOKE) <= 200 or not JOKE.strip() or "\n" in JOKE:
        raise ValueError("joke violates the one-line, 1-200 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
