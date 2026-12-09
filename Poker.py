import random

#farben = ["Herz", "Karo", "Pik", "Kreuz"]
#werte = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Bube", "Dame", "König", "Ass"]

# um die Kartenwerte zu ermitteln
def zahlen_liste(karten: list[int]) -> list[int]:
    zahlen = []

    for karte in karten:
        zahl = karte // 4
        zahlen.append(zahl)

    return zahlen


def pair(karten: list[int]) -> bool:
    zahlen = zahlen_liste(karten)

    for zahl in zahlen:
        if zahlen.count(zahl) == 2:
            return True
    return False


def three_of_a_kind(karten: list[int]) -> bool:
    zahlen = zahlen_liste(karten)

    for zahl in zahlen:
        if zahlen.count(zahl) == 3:
            return True
    return False


def four_of_a_kind(karten: list[int]) -> bool:
    zahlen = zahlen_liste(karten)

    for zahl in zahlen:
        if zahlen.count(zahl) == 4:
            return True
    return False


def two_pairs(karten: list[int]) -> bool:
    zahlen = zahlen_liste(karten)

    anzahl = 0

    for zahl in set(zahlen):
        if zahlen.count(zahl) == 2:
            anzahl += 1

    if anzahl == 2:
        return True

    return False


def full_house(karten: list[int]) -> bool:
    if pair(karten) and three_of_a_kind(karten):
        return True
    return False


def flush(karten: list[int]) -> bool:
    farbe = karten[0] % 4

    for karte in karten:
        if karte % 4 != farbe:
            return False
    return True


def straight(karten: list[int]) -> bool:
    zahlen = zahlen_liste(karten)

    sortiert = sorted(set(zahlen))

    if len(sortiert) != 5:
        return False

    if sortiert == [0, 1, 2, 3, 12]:
        return True

    if sortiert[4] - sortiert[0] == 4:
        return True

    return False


def royal_flush(karten: list[int]) -> bool:
    zahlen = zahlen_liste(karten)

    if flush(karten) and sorted(zahlen) == [8, 9, 10, 11, 12]:
        return True
    return False


def straight_flush(karten: list[int]) -> bool:
    if flush(karten) and straight(karten):
        return True
    return False


def kombination(karten: list[int]) -> str:
    if royal_flush(karten):
        return "Royal Flush"

    elif straight_flush(karten):
        return "Straight Flush"

    elif four_of_a_kind(karten):
        return "Four of a Kind"

    elif full_house(karten):
        return "Full House"

    elif flush(karten):
        return "Flush"

    elif straight(karten):
        return "Straight"

    elif three_of_a_kind(karten):
        return "Three of a Kind"

    elif two_pairs(karten):
        return "Two Pairs"

    elif pair(karten):
        return "Pair"

    else:
        return "keine Kombination"


def main() -> None:
    deckgroesse = 52
    handgroesse = 5

    try:
        anzahl_spiele = int(input("Wie viele Spiele möchtest du simulieren? "))
    except ValueError:
        print("Bitte eine ganze Zahl eingeben.")
        return

    if anzahl_spiele <= 0:
        print("Bitte eine Zahl größer als 0 eingeben.")
        return

    wort = ("Spiele", "Spiel")[anzahl_spiele == 1]
    print(f"\nErgebnisse für {anzahl_spiele} {wort}:")

    ergebnisse = {
        "Royal Flush": 0,
        "Straight Flush": 0,
        "Four of a Kind": 0,
        "Full House": 0,
        "Flush": 0,
        "Straight": 0,
        "Three of a Kind": 0,
        "Two Pairs": 0,
        "Pair": 0,
        "keine Kombination": 0
    }

    for spiel in range(anzahl_spiele):
        karten = random.sample(range(deckgroesse), handgroesse)

        ergebnis = kombination(karten)

        ergebnisse[ergebnis] += 1

    for name in ergebnisse:
        anzahl = ergebnisse[name]
        prozent = anzahl / anzahl_spiele * 100

        print(f"{name}: {anzahl} Mal")
        print(f"Prozent: {prozent:.2f} %")
        print()


if __name__ == "__main__":
    main()