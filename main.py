"""Loading Screen Gold: a tip in 200 characters.

Writes one sharp, funny loading-screen tip for stressed developers and
AI coding agents to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, pure Python 3.13 standard library, no network.
"""

import os

TIP = (
    "Tip: The progress bar has sat at 99% for eleven minutes, "
    "not because it is stuck, but because it is deciding whether "
    "to admit the last 1% is a lie."
)


def main() -> None:
    # Self-check the contract before writing: 1-200 chars, one sentence.
    text = TIP.strip()
    assert 1 <= len(text) <= 200, "tip must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "tip must be one sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
