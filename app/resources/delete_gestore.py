from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Gestore
import json

class CancellaGestore(Resource):
    @jwt_required()
    def delete(self, id):
        try:
            # ✅ Recupera l'identità dal token
            identity = json.loads(get_jwt_identity())
            user_id = identity.get("id")
            user_role = identity.get("role")

            # ✅ Verifica ruolo (opzionale ma consigliato)
            if user_role != "gestore":
                return {"message": "Accesso negato: non sei un gestore"}, 403

            # ✅ Verifica che il gestore stia cancellando sé stesso
            if int(user_id) != int(id):
                return {"message": "Non puoi cancellare un altro gestore"}, 403

            # ✅ Trova il gestore nel database
            gestore = Gestore.query.get(id)
            if not gestore:
                return {"message": "Gestore non trovato"}, 404

            # ✅ Elimina e conferma
            db.session.delete(gestore)
            db.session.commit()
            return {"message": "Gestore cancellato con successo"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": f"Errore durante la cancellazione: {str(e)}"}, 500
