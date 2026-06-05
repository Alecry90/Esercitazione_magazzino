from flask import Blueprint, request, jsonify

from src.handlers.product_handler import (
    ottieni_tutti,
    crea_prodotto,
    modifica_prodotto,
    elimina_prodotto,
    totale
)

prodotti_bp = Blueprint(
    "prodotti",
    __name__,
    url_prefix="/prodotti"
)


@prodotti_bp.route("/prodotti", methods=["GET"])
def get_prodotti():
    try:
        return jsonify(ottieni_tutti()), 200

    except Exception as e:
        return jsonify({"errore": str(e)}), 500


@prodotti_bp.route("", methods=["POST"])
def aggiungi_prodotto():
    try:
        dati = request.get_json()

        for campo in ["nome", "quantita", "categoria"]:
            if campo not in dati:
                return jsonify({
                    "errore": f"Campo {campo} mancante"
                }), 400

        nuovo = crea_prodotto(
            dati["nome"],
            int(dati["quantita"]),
            dati["categoria"]
        )

        return jsonify(nuovo), 201

    except ValueError:
        return jsonify({
            "errore": "Il campo quantita deve essere un intero"
        }), 400

    except Exception as e:
        return jsonify({"errore": str(e)}), 500


@prodotti_bp.route("/<int:id_prodotto>", methods=["PUT"])
def aggiorna_prodotto(id_prodotto):
    try:
        dati = request.get_json()

        prodotto = modifica_prodotto(id_prodotto, dati)

        if prodotto is None:
            return jsonify({
                "errore": f"Prodotto con id {id_prodotto} non trovato"
            }), 404

        return jsonify(prodotto), 200

    except ValueError:
        return jsonify({
            "errore": "Il campo quantita deve essere un intero"
        }), 400

    except Exception as e:
        return jsonify({"errore": str(e)}), 500


@prodotti_bp.route("/<int:id_prodotto>", methods=["DELETE"])
def cancella_prodotto(id_prodotto):
    try:
        if not elimina_prodotto(id_prodotto):
            return jsonify({
                "errore": f"Prodotto con id {id_prodotto} non trovato"
            }), 404

        return jsonify({
            "messaggio": "Prodotto eliminato"
        }), 200

    except Exception as e:
        return jsonify({"errore": str(e)}), 500


@prodotti_bp.route("/totale/<categoria>", methods=["GET"])
def get_totale(categoria):
    try:
        return jsonify({
            "categoria": categoria,
            "totale_quantita": totale(categoria)
        }), 200

    except Exception as e:
        return jsonify({
            "errore": str(e)
        }), 500