import sys
from lauku_apdorojimas import istraukti_laukus_is_iraso


for eilute in sys.stdin:
    eilute = eilute.strip()

    zodynas = istraukti_laukus_is_iraso(eilute)

    marsrutas = zodynas.get("marsrutas", "")
    geografine_zona = zodynas.get("geografine zona", "")

    if marsrutas == "" or geografine_zona == "":
        continue

    print(f"{marsrutas}\t{geografine_zona}")