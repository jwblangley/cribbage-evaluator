import itertools

SUITES = [
    "H",
    "C",
    "D",
    "S",
]

RANKS = [
    "A",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10",
    "J",
    "Q",
    "K",
]


class Card:
    def __init__(self, suite: str, rank: str):
        assert suite in SUITES
        assert rank in RANKS

        self.suite = suite
        self.rank = rank

    @staticmethod
    def from_string(s: str):
        return Card(s[-1], s[:-1])

    def __repr__(self):
        return self.rank + self.suite

    def __eq__(self, other) -> bool:
        if not isinstance(other, Card):
            return False

        return self.rank == other.rank and self.suite == other.suite

    def __hash__(self) -> int:
        return hash(str(self))

    @property
    def value(self) -> int:
        match self.rank:
            case "A":
                return 1
            case "J" | "Q" | "K":
                return 10
            case _:
                return int(self.rank)


def score(cards: list[Card]) -> int:
    assert len(set(cards)) == len(cards), "Hand must not contain duplicate cards"

    if len(cards) == 0:
        return 0

    total = 0
    all_combos = list(
        itertools.chain.from_iterable(
            itertools.combinations(cards, r) for r in range(1, len(cards) + 1)
        )
    )

    # Sum of 31
    if sum(c.value for c in cards) == 31:
        total += 2

    # fifteens
    total += 2 * len(
        [fifteens for fifteens in all_combos if sum(c.value for c in fifteens) == 15]
    )

    # pairs
    # could evaluate only 2 card combos, but we have already permutated all combos
    total += 2 * len(
        [
            pairs
            for pairs in all_combos
            if len(pairs) == 2 and pairs[0].rank == pairs[1].rank
        ]
    )

    # TODO: runs
    # TODO: flush
    # TODO: jack in the box?

    return total


CARDS = set(Card(s, r) for s, r in itertools.product(SUITES, RANKS))
assert len(CARDS) == 52

if __name__ == "__main__":
    print(CARDS)
