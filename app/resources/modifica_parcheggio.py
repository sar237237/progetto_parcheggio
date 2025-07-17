from flask_restful import Resource, reqparse, request
from app.models.models import db, Parcheggio
from flask_jwt_extended import jwt_required, get_jwt_identity


class GestoreParcheggio(Resource):
    @jwt_required()
    def put(self, id):
        # Aggiornamento COMPLETO, tutti i campi obbligatori
        parcheggio = Parcheggio.query.get(id)
        if not parcheggio:
            return {"message": "Parcheggio non trovato"}, 404

            # Autorizzazione: solo il proprietario può modificare
        id_utente = get_jwt_identity()
        if parcheggio.id_gestore != id_utente:
            return {"message": "Non autorizzato"}, 403

        try:
            form = request.form

            parcheggio.ind = form["ind"]
            parcheggio.cap = form["cap"]
            parcheggio.citta = form["citta"]
            parcheggio.prov = form["prov"]
            parcheggio.par_standard = int(form["par_standard"])
            parcheggio.par_coperto = int(form["par_coperto"])
            parcheggio.tar_standard = float(form["tar_standard"])
            parcheggio.tar_coperto = float(form["tar_coperto"])
            parcheggio.foto = form.get("foto")
            parcheggio.tip_auto = form["tip_auto"]

            db.session.commit()
            return {"message": "Parcheggio aggiornato con successo"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": f"Errore durante l'aggiornamento: {str(e)}"}, 500

@jwt_required()
def patch(self, id):
    parcheggio = Parcheggio.query.get(id)
    if not parcheggio:
        return {"message": "Parcheggio non trovato"}, 404

    id_utente = get_jwt_identity()
    if parcheggio.id_gestore != id_utente:
        return {"message": "Non autorizzato"}, 403

    data = request.get_json()
    if not data:
        return {"message": "Nessun dato fornito"}, 400

    try:
        if "ind" in data:
            parcheggio.ind = data["ind"]
        if "cap" in data:
            parcheggio.cap = data["cap"]
        if "citta" in data:
            parcheggio.citta = data["citta"]
        if "prov" in data:
            parcheggio.prov = data["prov"]
        if "par_standard" in data:
            parcheggio.par_standard = data["par_standard"]
        if "par_coperto" in data:
            parcheggio.par_coperto = data["par_coperto"]
        if "tar_standard" in data:
            parcheggio.tar_standard = data["tar_standard"]
        if "tar_coperto" in data:
            parcheggio.tar_coperto = data["tar_coperto"]
        if "foto" in data:
            parcheggio.foto = data["foto"]
        if "tip_auto" in data:
            if data["tip_auto"] not in ["suv", "utilitaria"]:
                return {"error": "Valore non valido per tip_auto"}, 400
            parcheggio.tip_auto = data["tip_auto"]

        db.session.commit()
        return {"message": "Parcheggio aggiornato con successo"}, 200

    except Exception as e:
        db.session.rollback()
        return {"error": f"Errore durante aggiornamento: {str(e)}"}, 500