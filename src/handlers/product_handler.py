from src.utils import leggi_prodotti, scrivi_prodotti, prossimo_id


def ottieni_tutti():
    return leggi_prodotti()


def crea_prodotto(nome, quantita, categoria):
    prodotti = leggi_prodotti()

    nuovo = {
        "id": prossimo_id(prodotti),
        "nome": nome,
        "quantita": quantita,
        "categoria": categoria
    }

    prodotti.append(nuovo)
    scrivi_prodotti(prodotti)

    return nuovo


def modifica_prodotto(id_prodotto, dati):
    prodotti = leggi_prodotti()

    for prodotto in prodotti:
        if prodotto["id"] == id_prodotto:

            if "nome" in dati:
                prodotto["nome"] = dati["nome"]

            if "quantita" in dati:
                prodotto["quantita"] = int(dati["quantita"])

            if "categoria" in dati:
                prodotto["categoria"] = dati["categoria"]

            scrivi_prodotti(prodotti)

            return prodotto

    return None


def elimina_prodotto(id_prodotto):
    prodotti = leggi_prodotti()

    nuovi_prodotti = []

    for p in prodotti:
        if p["id"] != id_prodotto:
            nuovi_prodotti.append(p)

    if len(nuovi_prodotti) == len(prodotti):
        return False

    scrivi_prodotti(nuovi_prodotti)

    return True


def totale(categoria):
    prodotti = leggi_prodotti()

    totale_quantita = 0

    for prodotto in prodotti:
        if prodotto["categoria"].lower() == categoria.lower():
            totale_quantita += prodotto["quantita"]

    return totale_quantita