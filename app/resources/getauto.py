from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import Utilizzatore
import json

class Getautoe(Resource):
    @jwt_required()
    def get(self):
        # Ottieni l'ID dell'utente dal token JWT
        identity = json.loads(get_jwt_identity())
        user_id = identity["id"]

        # Recupera l'utente dal database
        utilizzatore = Utilizzatore.query.get(user_id)

        if not utilizzatore:
            return {"message": "Utente non trovato"}, 404

        return {"tip_auto": utilizzatore.tip_auto}, 200
