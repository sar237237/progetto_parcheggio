from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Parcheggio, Utilizzatore
import json

class ListaParcheggiUtilizzatore(Resource):
    @jwt_required()
    def get(self):
        identity_raw = get_jwt_identity()

        try:
            identity = json.loads(identity_raw) if isinstance(identity_raw, str) else identity_raw
            id_utilizzatore = identity.get("id")
        except Exception:
            return {"error": "Token non valido"}, 400

        if not id_utilizzatore:
            return {"error": "Id utilizzatore mancante nel token"}, 400

        # Trova il gestore collegato all'utilizzatore
        utilizzatore = Utilizzatore.query.get(id_utilizzatore)
        if not utilizzatore:
            return {"error": "Utilizzatore non trovato"}, 404

        id_gestore = utilizzatore.id_gestore
        if not id_gestore:
            return {"error": "Utilizzatore non collegato a un gestore"}, 400

        # Parcheggi del gestore collegato
        parcheggi = Parcheggio.query.filter_by(id_gestore=id_gestore).all()

        # Filtra per parcheggi disponibili (ipotizziamo che ci sia un campo come `disponibile=True`)
        parcheggi_disponibili = [p for p in parcheggi if p.disponibile]

        result = [{
            "id": p.ID,
            "ind": p.ind,
            "cap": p.cap,
            "citta": p.citta,
            "par_coperto": p.par_coperto,
            "par_standard": p.par_standard,
            "tariffa_standard": str(p.tar_standard),
            "tip_auto": p.tip_auto,
            "foto": p.foto
        } for p in parcheggi_disponibili]

        return {"parcheggi": result}, 200
