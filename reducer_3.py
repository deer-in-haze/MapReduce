import sys

dabartinis_sudetinis_raktas = None
bendras_siuntu_skaicius = 0
bendras_klientu_skaicius = 0

for eilute in sys.stdin:
    eilute = eilute.strip()

    if eilute == "":
        continue

    sudetinis_raktas, reiksmiu_dalis = eilute.split("\t")
    siuntu_skaicius_tekstas, sustojimo_klientu_skaicius_tekstas = reiksmiu_dalis.split(",")

    try:
        siuntu_skaicius = int(float(siuntu_skaicius_tekstas))
    except ValueError:
        siuntu_skaicius = 0

    try:
        sustojimo_klientu_skaicius = int(float(sustojimo_klientu_skaicius_tekstas))
    except ValueError:
        sustojimo_klientu_skaicius = 0

    if dabartinis_sudetinis_raktas == sudetinis_raktas:
        bendras_siuntu_skaicius += siuntu_skaicius
        bendras_klientu_skaicius += sustojimo_klientu_skaicius
    else:
        if dabartinis_sudetinis_raktas is not None:
            geografine_zona, sustojimo_savaites_diena = dabartinis_sudetinis_raktas.split("|")
            print(f"{geografine_zona}\t{sustojimo_savaites_diena}\t{bendras_siuntu_skaicius}\t{bendras_klientu_skaicius}")

        dabartinis_sudetinis_raktas = sudetinis_raktas
        bendras_siuntu_skaicius = siuntu_skaicius
        bendras_klientu_skaicius = sustojimo_klientu_skaicius

if dabartinis_sudetinis_raktas is not None:
    geografine_zona, sustojimo_savaites_diena = dabartinis_sudetinis_raktas.split("|", 1)
    print(f"{geografine_zona}\t{sustojimo_savaites_diena}\t{bendras_siuntu_skaicius}\t{bendras_klientu_skaicius}")