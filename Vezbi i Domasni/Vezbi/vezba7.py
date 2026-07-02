oceni = []
broj = int(input("kolku ocenki ke vnesete? "))
for ocenka in range(broj):
    ocenka = int(input(f"vnesi ocenka: "))
    oceni.append(ocenka)
zbir = 0
for ocenka in oceni:
    zbir += ocenka
prosek = zbir / len(oceni)
broj_petki = 0
broj_cetvorki = 0
for ocenka in oceni:
    if ocenka == 5:
        broj_petki += 1
    elif ocenka == 4:
        broj_cetvorki += 1
print("site ocenki:", oceni)
print("prosek:", prosek)
print("vkupno 5ki:", broj_petki)
print("vkupno 4ki:", broj_cetvorki)