import sys

dabartinis_marsrutas = None
geografiniu_zonu_kiekiai = {}

for eilute in sys.stdin:
    eilute = eilute.strip()

    if eilute == "":
        continue

    marsrutas, geografine_zona = eilute.split("\t")

    if dabartinis_marsrutas == marsrutas:

        if geografine_zona in geografiniu_zonu_kiekiai:
            geografiniu_zonu_kiekiai[geografine_zona] += 1
        else:
            geografiniu_zonu_kiekiai[geografine_zona] = 1

    else:
        if dabartinis_marsrutas is not None:

            rezultatu_sarasas = []

            for zona in sorted(geografiniu_zonu_kiekiai.keys()):
                kiekis = geografiniu_zonu_kiekiai[zona]
                rezultatu_sarasas.append(f"{zona}:{kiekis}")

            print(f"{dabartinis_marsrutas}\t{', '.join(rezultatu_sarasas)}")

        dabartinis_marsrutas = marsrutas
        geografiniu_zonu_kiekiai = {}

        geografiniu_zonu_kiekiai[geografine_zona] = 1


if dabartinis_marsrutas is not None:

    rezultatu_sarasas = []

    for zona in sorted(geografiniu_zonu_kiekiai.keys()):
        kiekis = geografiniu_zonu_kiekiai[zona]
        rezultatu_sarasas.append(f"{zona}:{kiekis}")

    print(f"{dabartinis_marsrutas}\t{', '.join(rezultatu_sarasas)}")