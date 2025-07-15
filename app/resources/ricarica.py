from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Borsellino
from decimal import Decimal
import json

class RicaricaBorsellino(Resource):
    @jwt_required()
    def post(self):
        # Parsing del corpo della richiesta
        parser = reqparse.RequestParser()
        parser.add_argument('importo', type=float, required=True, help="Importo della ricarica è richiesto.")
        args = parser.parse_args()

        # Validazione importo
        importo = args['importo']
        if importo <= 0:
            return {"message": "Importo non valido. Deve essere maggiore di 0."}, 400

        # Recupera l'ID utente dal token
        identity_raw = get_jwt_identity()
        try:
            identity = json.loads(identity_raw) if isinstance(identity_raw, str) else identity_raw
            id_utilizz = identity.get("id")
        except Exception:
            return {"error": "Token non valido"}, 400

        if not id_utilizz:
            return {"error": "Id utilizzatore mancante nel token"}, 400

        # Trova il borsellino
        borsellino = Borsellino.query.filter_by(id_utilizz=id_utilizz).first()
        if not borsellino:
            return {"message": "Borsellino non trovato"}, 404

        # Effettua la ricarica
        borsellino.saldo += Decimal(str(importo))
        db.session.commit()

        return {
            "message": "Ricarica effettuata",
            "userId": id_utilizz,
            "newBalance": float(borsellino.saldo)
        }, 200
