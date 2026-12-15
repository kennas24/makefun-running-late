"""Print a one-line excuse for running late in the morning.

The alarm did its job perfectly; the delay came afterwards,
from an entirely unnecessary internal debate about trusting it.
"""

# The committee reached no decision, which was the decision.
COMMITTEE_MINUTES = (
    "My alarm went off on time; I just held a full committee meeting "
    "about whether to believe it."
)


def main() -> None:
    """Write the committee minutes to standard output, exactly once."""
    print(COMMITTEE_MINUTES)


if __name__ == "__main__":
    main()
