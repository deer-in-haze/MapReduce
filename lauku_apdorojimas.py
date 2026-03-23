def istraukti_laukus_is_iraso(iraso_tekstas):
    lauku_zodynas = {}

    iraso_tekstas = iraso_tekstas.strip()

    if iraso_tekstas.startswith("{{"):
        iraso_tekstas = iraso_tekstas[2:]

    if iraso_tekstas.endswith("}}"):
        iraso_tekstas = iraso_tekstas[:-2]

    lauku_dalys = iraso_tekstas.split("}{")

    for lauko_dalis in lauku_dalys:
        if "=" in lauko_dalis:
            lauko_pavadinimas, lauko_reiksme = lauko_dalis.split("=", 1)

            lauko_pavadinimas = lauko_pavadinimas.strip()
            lauko_reiksme = lauko_reiksme.strip()

            lauko_pavadinimas = lauko_pavadinimas.replace("{", "").replace("}", "")
            lauko_reiksme = lauko_reiksme.replace("{", "").replace("}", "")

            lauko_pavadinimas = lauko_pavadinimas.replace("\n", "").replace("\r", "")
            lauko_reiksme = lauko_reiksme.replace("\n", "").replace("\r", "")

            lauku_zodynas[lauko_pavadinimas] = lauko_reiksme

    return lauku_zodynas