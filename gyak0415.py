class Diak:
    def __init__(self, nev, osztaly, atlag):
        self.nev = nev
        self.osztaly = osztaly
        self.atlag = float(atlag)

diakok = []
with open("diak (1).txt", "r", encoding='utf-8') as fajl:
    for sor in fajl:
        adatok = sor.strip().split(';')
        if len(adatok) == 3:
            diakok.append(Diak(adatok[0], adatok[1], adatok[2]))

# Hány fős a csoport?
print(f"A csoport {len(diakok)} fős.")

# Mennyi a csoportátlag?
if diakok:
    osszeg = sum(d.atlag for d in diakok)
    atlag = osszeg / len(diakok)
    print(f"A csoport átlaga: {atlag:.2f}")
else:
    print("Nincs adat.")

# Ki a legjobb tanuló, és mennyi az átlaga?
if diakok:
    legjobb = max(diakok, key=lambda d: d.atlag)
    print(f"A legjobb tanuló: {legjobb.nev}, átlaga: {legjobb.atlag}")
else:
    print("Nincs adat.")

# 9-12-ig minden évfolyamról van tanuló?
evfolyamok = set()
for d in diakok:
    evfolyam = int(d.osztaly[:2])
    evfolyamok.add(evfolyam)

hiányzó = []
for ev in range(9, 13):
    if ev not in evfolyamok:
        hiányzó.append(str(ev))

if hiányzó:
    print(f"Hiányzó évfolyamok: {', '.join(hiányzó)}")
else:
    print("Minden évfolyamról (9-12) van tanuló.")