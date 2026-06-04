while True:
    s = input("Kérek egy egyjegyű pozitív számot (0-9): ")
    if s.isdigit() and len(s) == 1 and s != "0":
        szam = int(s)
        break
    print("Hibas adat, probalja ujra!")

print("Az ellenőrzött bekérés sikeres!")

if szam % 2 == 0:
    print("A szám páros.")
else:
    print("A szám páratlan.")   