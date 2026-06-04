#!/usr/bin/env python3
import random


def jotermes(szam):
	return szam >= 5


def main():
	gyumolcsfak = ["almafa", "szilvafa", "eperfa", "körtefa", "barackfa", "cseresznyefa"]
	# bovitjuk a listat a diofaval a mar letezo lista vegehez
	gyumolcsfak.append("diófa")

	termesek = {}
	osszes = 0
	jo_db = 0

	for fa in gyumolcsfak:
		t = random.randint(1, 10)
		termesek[fa] = t
		print(f"{fa} - {t} db termés")
		osszes += t
		if jotermes(t):
			jo_db += 1

	atlag = osszes // len(gyumolcsfak)

	print(f"Összesen {osszes} db termés volt a kertben.")
	print(f"Átlagosan {atlag} db termés volt a fákon.")
	print(f"A kertben {jo_db} db fa volt, ami elegendő (jó) termést hozott.")


if __name__ == "__main__":
	main()

