import pytest

from cribbage import Card, score


@pytest.mark.parametrize(
    "cards,expected",
    [
        # fifteens
        ([], 0),
        (["AH"], 0),
        (["6H", "9S"], 2),
        (["6C", "9D"], 2),
        (["7H", "8S"], 2),
        (["10H", "5S"], 2),
        (["QH", "5S"], 2),
        # sum of 31
        (["JH", "QC", "9D", "2S"], 2),
        # pairs
        (["AH", "AC"], 2),
        (["2H", "2D"], 2),
        (["AH", "AC", "2H", "2D"], 4),
        (["AH", "AC", "AD"], 6),
        (["AH", "AC", "AD", "AS"], 12),
        # pairs and fifteens
        (["QH", "5S", "5D"], 6),
        (["QH", "JC", "5D", "5S"], 10),
        (["9H", "9C", "6D", "6S"], 12),
    ],
)
def test_score(cards, expected):
    # GIVEN
    cs = [Card.from_string(c) for c in cards]

    # WHEN
    s = score(cs)

    # THEN
    assert s == expected
