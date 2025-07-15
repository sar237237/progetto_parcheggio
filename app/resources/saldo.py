from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Borsellino
import json

class SaldoBorsellino(Resource):
    @jwt_required()
    def get(self):
        identity_raw = get_jwt_identity()

        try:
            identity = json.loads(identity_raw) if isinstance(identity_raw, str) else identity_raw
            id_utilizz = identity.get("id")
        except Exception:
            return {"error": "Token non valido"}, 400

        if not id_utilizz:
            return {"error": "Id utilizzatore mancante nel token"}, 400

        # Recupera il borsellino associato
        borsellino = Borsellino.query.filter_by(id_utilizz=id_utilizz).first()

        if not borsellino:
            return {"message": "Borsellino non trovato"}, 404

        return {
            "userId": borsellino.id_utilizz,
            "balance": float(borsellino.saldo)
        }, 200
