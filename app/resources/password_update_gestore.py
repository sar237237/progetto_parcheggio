from flask_restful import Resource, reqparse
from flask import request
from app.resources.gestore import Gestore
from app.models.models import db, Gestore

class PasswordUpdateGestore(Resource):
    def put(self, id):
        if not request.is_json:
            return {"message": "Content-Type must be application/json"}, 400
        
        data = request.get_json()
        nuova_password = data.get("nuova_password")

        # Cerca l'utilizzatore
        gestore = Gestore.query.get(id)
        if not gestore:
            return {"message": "Utilizzatore non trovato"}, 404

        # Aggiorna la password
        gestore.passw = nuova_password
        db.session.commit()

        return {"message": "Password aggiornata con successo"}, 200
