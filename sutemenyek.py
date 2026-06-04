# sutemenyek.py

class Sutemeny:
    def __init__(self, nev: str, tipus: str, ar: int):
        self.nev = nev
        self.tipus = tipus
        self.ar = ar


sutemenyek = []

with open("cuki.txt", "r", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        if sor:
            nev, tipus, ar = sor.split(";")
            sutemenyek.append(Sutemeny(nev, tipus, int(ar)))

print(f"d) feladat:")
print(f"A cuki.txt-ben osszesen {len(sutemenyek)} sutemeny talalhato.")

vegyes_osszeg = 0
for s in sutemenyek:
    if s.tipus == "vegyes":
        vegyes_osszeg += s.ar

print()
print("e) feladat:")
print(f"A vegyes sutemenyek ara osszesen {vegyes_osszeg} Ft.")

with open("akciosTortak.txt", "w", encoding="utf-8") as f:
    for s in sutemenyek:
        if s.ar < 10000:
            uj_ar = round(s.ar * 0.9)
            f.write(f"{s.nev};{s.tipus};{uj_ar}\n")

print()
print("f) feladat: fajlbairas")