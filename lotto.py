import random


def lottoziehung():
    zahlen = list(range(1, 46))
    anzahl = 45

    for i in range(6):
        zufall = random.randrange(anzahl)

        gezogen = zahlen[zufall]

        zahlen[zufall] = zahlen[anzahl - 1]
        zahlen[anzahl - 1] = gezogen

        anzahl = anzahl - 1

    gezogene_zahlen = zahlen[39:45]

    return gezogene_zahlen


def statistik(gezogene_zahlen, zaehler):

    for zahl in gezogene_zahlen:

        zaehler[zahl] = zaehler[zahl] + 1


zaehler = {}

for zahl in range(1, 46):
    zaehler[zahl] = 0

anzahl_ziehungen = int(input("Wie viele Ziehungen sollen durchgeführt werden? "))
for i in range(anzahl_ziehungen):

    gezogene_zahlen = lottoziehung()

    print("Gezogene Zahlen:", gezogene_zahlen)

    statistik(gezogene_zahlen, zaehler)


print("Statistik:")
print(zaehler)