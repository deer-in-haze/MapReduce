import sys
from lauku_apdorojimas import istraukti_laukus_is_iraso


for eilute in sys.stdin:
    eilute = eilute.strip()

    if eilute == "":
        continue

    zodynas = istraukti_laukus_is_iraso(eilute)

    geografine_zona = zodynas.get("geografine zona", "")
    sustojimo_savaites_diena = zodynas.get("sustojimo savaites diena", "")
    siuntu_skaicius_tekstas = zodynas.get("siuntu skaicius", "0")
    sustojimo_klientu_skaicius_tekstas = zodynas.get("Sustojimo klientu skaicius", "0")

    if geografine_zona == "" or sustojimo_savaites_diena == "":
        continue

    sudetinis_raktas = f"{geografine_zona}|{sustojimo_savaites_diena}"

    print(f"{sudetinis_raktas}\t{siuntu_skaicius_tekstas},{sustojimo_klientu_skaicius_tekstas}")