from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import Gestore, Utilizzatore  # Importa entrambi

class GetIndirizzo(Resource):
    @jwt_required()
    def get(self):
        # Il token contiene {"id": 5, "role": "gestore"}
        identity = get_jwt_identity()
        user_id = int(identity["id"])
        role = identity["role"]

        if role == "gestore":
            user = Gestore.query.get(user_id)
        elif role == "utilizzatore":
            user = Utilizzatore.query.get(user_id)
        else:
            return {"message": "Ruolo non riconosciuto"}, 400

        if not user:
            return {"message": "Utente non trovato"}, 404

        return {
            "id": user_id,
            "ruolo": role,
            "nome": user.nome,
            "indirizzo": user.indirizzo
        }, 200
