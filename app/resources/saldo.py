from flask_restful import Resource
from flask import request
from app.models.models import db, Borsellino

class SaldoBorsellino(Resource):
    def get(self, id_utilizz):
        # Recupera il borsellino dell'utilizzatore
        borsellino = Borsellino.query.filter_by(id_utilizz=id_utilizz).first()

        if not borsellino:
            return {"message": "Borsellino non trovato"}, 404

        return {
            "userId": borsellino.id_utilizz,
            "balance": float(borsellino.saldo) #conversione per json
        }, 200