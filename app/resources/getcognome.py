from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import Gestore

class GetCognome(Resource):
    @jwt_required()
    def get(self):
        # Ottieni l'ID dell'utente dal token JWT
        user_id = int(get_jwt_identity())

        # Recupera l'utente dal database
        gestore = Gestore.query.get(user_id)

        if not gestore:
            return {"message": "Utente non trovato"}, 404

        return {"nome": gestore.cogn}, 200
