PERCORSO = "data/products.csv"

def leggi_prodotti():
    prodotti = []

    try:
        with open(PERCORSO, "r", encoding="utf-8") as f:
            righe = f.readlines()

        for riga in righe[1:]:
            riga = riga.strip()

            if not riga:
                continue

            parti = riga.split(",")

            prodotti.append({
                "id": int(parti[0]),
                "nome": parti[1],
                "quantita": int(parti[2]),
                "categoria": parti[3]
            })

    except FileNotFoundError:
        pass

    return prodotti


def scrivi_prodotti(prodotti):
    with open(PERCORSO, "w", encoding="utf-8") as f:
        f.write("id,nome,quantita,categoria\n")

        for p in prodotti:
            f.write(
                str(p["id"]) + "," +
                p["nome"] + "," +
                str(p["quantita"]) + "," +
                p["categoria"] + "\n"
            )


def prossimo_id(prodotti):
    if len(prodotti) == 0:
        return 1

    massimo = prodotti[0]["id"]

    for p in prodotti:
        if p["id"] > massimo:
            massimo = p["id"]

    return massimo + 1