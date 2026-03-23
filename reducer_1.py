import sys

dabartinis_marsrutas = None
bendras_siuntu_skaicius = 0
bendras_svoris = 0.0

for eilute in sys.stdin:
    eilute = eilute.strip()

    marsrutas, reiksmiu_dalis = eilute.split("\t", 1)
    siuntu_skaicius_tekstas, svoris_tekstas = reiksmiu_dalis.split(",", 1)

    try:
        siuntu_skaicius = int(float(siuntu_skaicius_tekstas))
    except ValueError:
        siuntu_skaicius = 0

    try:
        svoris = float(svoris_tekstas)
    except ValueError:
        svoris = 0.0

    if dabartinis_marsrutas == marsrutas:
        bendras_siuntu_skaicius += siuntu_skaicius
        bendras_svoris += svoris

    else:
        if dabartinis_marsrutas is not None:
            print(f"{dabartinis_marsrutas}\t{bendras_siuntu_skaicius}\t{bendras_svoris:.2f}")

        dabartinis_marsrutas = marsrutas
        bendras_siuntu_skaicius = siuntu_skaicius
        bendras_svoris = svoris

if dabartinis_marsrutas is not None:
    print(f"{dabartinis_marsrutas}\t{bendras_siuntu_skaicius}\t{bendras_svoris:.2f}")