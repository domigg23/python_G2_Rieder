zahlen = [1, 2, 3, 4, 5, 6]

ergebnis = ["gerade" if x % 2 == 0 else "ungerade" for x in zahlen]

print(ergebnis)


zahlen1 = [-3, -2, 1, 4, 5]

ergebnis1 = {"positiv" if x > 0 else "negativ" for x in zahlen1}

print(ergebnis1)

zahlen2 = [1, 2, 3, 4, 5]

ergebnis2 = {x: "gerade" if x % 2 == 0 else "ungerade" for x in zahlen2}

print (ergebnis2)
