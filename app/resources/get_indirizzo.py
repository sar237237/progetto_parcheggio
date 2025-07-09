from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
import json
from app.models.models import Gestore, Utilizzatore  # Importa entrambi

class GetIndirizzo(Resource):
    @jwt_required()
    def get(self):
        identity = json.loads(get_jwt_identity())
        user_id = identity["id"]             # ✅ prendi l'id
        role = identity["role"]              # ✅ prendi il ruolo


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
            "indirizzo": user.ind, 
            "cap": user.cap,
            "citta": user.citta
        }, 200
