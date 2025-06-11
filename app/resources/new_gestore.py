from flask_restful import Resource
from flask import request
from app.models.models import db, Utilizzatore, Gestore  # Adatta al tuo progetto

class CambioGestore(Resource):
    def put(self, id):
        if not request.is_json:
            return {"message": "Content-Type must be application/json"}, 400

        data = request.get_json()
        email_gestore = data.get("email_gestore")

        if not email_gestore:
            return {"message": "Email del nuovo gestore obbligatoria"}, 400

        # Verifica che il gestore esista
        gestore = Gestore.query.filter_by(email=email_gestore).first()
        if not gestore:
            return {"message": "Gestore non trovato"}, 404

        # Verifica che l'utilizzatore esista
        utilizzatore = Utilizzatore.query.get(id)
        if not utilizzatore:
            return {"message": "Utilizzatore non trovato"}, 404

        utilizzatore.ch_gest = email_gestore
        db.session.commit()

        return {"message": f"Gestore aggiornato con successo a '{email_gestore}'"}, 200
