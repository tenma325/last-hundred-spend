"""What You'd Do With Your Last $100.

Written for the make.fun bounty 'What You'd Do With Your
Last $100' (u-quick-wren-74): a single line of at most 280
characters saying exactly what the entrant would spend
their last $100 on and why, with no vague good intentions
and no second line to hide behind.

The spend here is deliberately unglamorous and itemised:
staple food for a month, one bus pass, and a small kept
remainder for laundry. That concreteness is the point the
brief rewards - a judge should be able to picture every
dollar leaving the wallet and know where it went.

The reason given is practical rather than sentimental:
food, transport and a clean shirt are the three inputs
that keep a person able to earn again. The line argues
that the last $100 is not a lottery ticket or a treat,
it is the fuel for producing the next $100.

The closing turn sharpens that contrast: a fed, mobile,
clean-shirted person can recover, while a hungry and
stranded one cannot, so the boring spend is actually
the only spend that gives the money a way back.

Nothing in the line is decorative: the $11 remainder is
small enough to be believable as what is truly left after
food and transport, and naming it proves the arithmetic
was done instead of a round hundred being waved around.
"""

from pathlib import Path

ENTRY = (
    "My last $100 goes to a month of rice, eggs and frozen spinach, one bus "
    "pass, and the $11 left kept for laundry, because a fed, mobile, "
    "clean-shirted me can earn the next $100, but a hungry stranded one cannot."
)


def last_hundred_holds(line: str) -> bool:
    """Check the entry is one standalone line about the last $100.

    The line must stay a single line, name the amount, and
    keep its spend concrete - food, a bus pass and laundry -
    rather than drifting into a vague promise to be careful.
    """
    return (
        "\n" not in line
        and "last $100" in line
        and "bus pass" in line
        and "laundry" in line
        and line.endswith(".")
    )


def itemised_spend_count(line: str) -> int:
    """Count the itemised spends named in the line.

    Rice, eggs, frozen spinach, the bus pass and the kept
    $11 for laundry are the five concrete purchases that
    separate this plan from a generic saving intention,
    so the helper tallies all of them.
    """
    items = ("rice", "eggs", "frozen spinach", "bus pass", "$11")
    return sum(1 for item in items if item in line)


def main() -> None:
    assert itemised_spend_count(ENTRY) == 5, "the spend must stay itemised"
    assert last_hundred_holds(ENTRY), "one standalone line naming the last $100"
    assert len(ENTRY) <= 280, "the line must fit the 280 character gate"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
