from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Utilizzatore
import json

class CancellaUtilizzatore(Resource):
    @jwt_required()
    def delete(self, id):
        try:
            # ✅ Recupera i dati dal token JWT
            identity = json.loads(get_jwt_identity())
            user_id = identity.get("id")
            user_role = identity.get("role")

            # ✅ Verifica ruolo
            if user_role != "utilizzatore":
                return {"message": "Accesso negato: non sei un utilizzatore"}, 403

            # ✅ Verifica che l'utente stia cancellando sé stesso
            if int(user_id) != int(id):
                return {"message": "Non puoi cancellare un altro utilizzatore"}, 403

            # ✅ Recupera dal database
            utilizzatore = Utilizzatore.query.get(id)
            if not utilizzatore:
                return {"message": "Utilizzatore non trovato"}, 404

            # ✅ Elimina e salva
            db.session.delete(utilizzatore)
            db.session.commit()

            return {"message": "Utilizzatore cancellato con successo"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": f"Errore durante la cancellazione: {str(e)}"}, 500
