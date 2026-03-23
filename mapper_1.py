import sys
from lauku_apdorojimas import istraukti_laukus_is_iraso

for eilute in sys.stdin:
    eilute = eilute.strip()

    zodynas = istraukti_laukus_is_iraso(eilute)

    marsrutas = zodynas.get("marsrutas", "")
    siuntu_skaicius_tekstas = zodynas.get("siuntu skaicius", "0")
    svoris_tekstas = zodynas.get("svoris", "0")

    if marsrutas == "":
        continue

    print(f"{marsrutas}\t{siuntu_skaicius_tekstas},{svoris_tekstas}")