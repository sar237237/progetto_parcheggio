from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Gestore, Utilizzatore, Prenotazione
import json

class ListaPrenotazioniGestore(Resource):
    @jwt_required()
    def get(self):
        identity_raw = get_jwt_identity()

        try:
            identity = json.loads(identity_raw) if isinstance(identity_raw, str) else identity_raw
            email = identity.get("email")
        except Exception:
            return {"error": "Token non valido"}, 400

        if not email:
            return {"error": "Email gestore mancante nel token"}, 400

        gestore = Gestore.query.filter_by(email=email).first()
        if not gestore:
            return {"message": "Gestore non trovato"}, 404

        # Lista prenotazioni associate al gestore
        prenotazioni = Prenotazione.query.filter_by(ch_gest=email).all()

        result = [{
            "id_prenotazione": p.ID,
            "data": p.date,
            "orario": p.fasc_oraria,
            "num_posto": p.num_posto,
            "stato": p.stato,  # se esiste
            "totale": p.tot_speo  # se esiste
        } for p in prenotazioni]

        return {"prenotazioni": result}, 200
