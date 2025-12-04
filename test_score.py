import pytest

from cribbage import Card, score


@pytest.mark.parametrize(
    "cards,expected",
    [
        # 15s
        ([], 0),
        (["AH"], 0),
        (["6H", "9S"], 2),
        (["6C", "9D"], 2),
        (["7H", "8S"], 2),
        (["10H", "5S"], 2),
        (["QH", "5S"], 2),
        (["QH", "5S", "5D"], 4),
        (["QH", "JH", "5S", "5D"], 8),
    ],
)
def test_score(cards, expected):
    # GIVEN
    cs = [Card.from_string(c) for c in cards]

    # WHEN
    s = score(cs)

    # THEN
    assert s == expected
