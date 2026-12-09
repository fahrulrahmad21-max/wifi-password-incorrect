"""make.fun bounty entry: Wi-Fi Password Punchline Sprint.

Writes the one-line punchline to /output/entry.txt (gate: 1-140 chars).
"""

import os

# Named parts, joined to form the entry text.
SETUP = "Our Wi-Fi password is 'incorrect',"
SCENARIO = " so when guests get it wrong the router just says"
QUOTED = " 'your password is incorrect'"
PUNCHLINE = " — and they're right."

ENTRY_TEXT = SETUP + SCENARIO + QUOTED + PUNCHLINE


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 140, (
        f"entry must be 1-140 chars, got {len(ENTRY_TEXT)}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
