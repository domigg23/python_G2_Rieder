from Poker import zahlen_liste, pair, flush, straight, kombination


def test_zahlen_liste() -> None:
    assert zahlen_liste([0, 1, 4, 8, 51]) == [0, 0, 1, 2, 12]


def test_pair_mit_paar() -> None:
    assert pair([0, 1, 8, 16, 24]) is True


def test_pair_ohne_paar() -> None:
    assert pair([0, 4, 8, 16, 24]) is False


def test_flush_gleiche_farben() -> None:
    assert flush([0, 8, 16, 24, 32]) is True


def test_flush_verschiedene_farben() -> None:
    assert flush([0, 8, 16, 24, 33]) is False


def test_straight() -> None:
    assert straight([0, 5, 10, 15, 16]) is True


def test_straight_ass_am_anfang() -> None:
    assert straight([0, 5, 10, 15, 48]) is True


def test_keine_strasse() -> None:
    assert straight([0, 5, 10, 15, 24]) is False


def test_kombination_royal_flush() -> None:
    assert kombination([32, 36, 40, 44, 48]) == "Royal Flush"


def test_kombination_full_house() -> None:
    assert kombination([0, 1, 2, 4, 5]) == "Full House"