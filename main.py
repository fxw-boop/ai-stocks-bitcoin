"""AI Stocks or Bitcoin: One Line, One Year Out.

One sharp line, at most 180 characters, calling which side wins the
next twelve months and why. Running this file writes the call to
/output/entry.txt for the make.fun judge.
"""

import os

CALL = (
    "AI stocks win the next 12 months: earnings can compound every "
    "quarter, while Bitcoin still needs a new buyer to believe "
    "harder than the last one."
)
LIMIT = 180
DESTINATION = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged if it fits the gate, else raise."""
    if not line.strip():
        raise ValueError("the call cannot be blank")
    if line.strip() != line:
        raise ValueError("trim the call before entering it")
    if len(line) > LIMIT:
        raise ValueError(f"{len(line)} characters exceeds the {LIMIT} gate")
    if "\n" in line:
        raise ValueError("the call must stay on one line")
    # The brief demands conviction: the line has to name a winner,
    # not sit on the fence between the two sides.
    if " win " not in line and " wins " not in line:
        raise ValueError("the call never says who wins")
    return line


def main() -> None:
    text = validate(CALL)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
