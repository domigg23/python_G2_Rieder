import unittest
from Poker import zahlen_liste, pair, flush, straight, kombination


class TestPoker(unittest.TestCase):

    def test_zahlen_liste(self) -> None:
        self.assertEqual(
            zahlen_liste([0, 1, 4, 8, 51]),
            [0, 0, 1, 2, 12]
        )

    def test_pair_mit_paar(self) -> None:
        self.assertTrue(pair([0, 1, 8, 16, 24]))

    def test_pair_ohne_paar(self) -> None:
        self.assertFalse(pair([0, 4, 8, 16, 24]))

    def test_flush_gleiche_farben(self) -> None:
        self.assertTrue(flush([0, 8, 16, 24, 32]))

    def test_flush_verschiedene_farben(self) -> None:
        self.assertFalse(flush([0, 8, 16, 24, 33]))

    def test_straight(self) -> None:
        self.assertTrue(straight([0, 5, 10, 15, 16]))

    def test_straight_ass_am_anfang(self) -> None:
        self.assertTrue(straight([0, 5, 10, 15, 48]))

    def test_keine_strasse(self) -> None:
        self.assertFalse(straight([0, 5, 10, 15, 24]))

    def test_kombination_royal_flush(self) -> None:
        self.assertEqual(
            kombination([32, 36, 40, 44, 48]),
            "Royal Flush"
        )

    def test_kombination_full_house(self) -> None:
        self.assertEqual(
            kombination([0, 1, 2, 4, 5]),
            "Full House"
        )