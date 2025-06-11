from flask_restful import Resource, reqparse
from flask import request
from app.resources.gestore import Gestore
from app.models.models import db, Gestore

class PasswordUpdateGestore(Resource):
    def put(self, id):
        if not request.is_json:
            return {"message": "Content-Type must be application/json"}, 400
        
        data = request.get_json()
        vecchia_password = data.get("vecchia_password")
        nuova_password = data.get("nuova_password")

        if not vecchia_password or not nuova_password:
            return {"message": "Entrambe le password sono obbligatorie"}, 400

        # Cerca l'utilizzatore
        gestore = Gestore.query.get(id)
        if not gestore:
            return {"message": "Utilizzatore non trovato"}, 404

        # Controlla la vecchia password
        if gestore.passw != vecchia_password:
            return {"message": "Vecchia password errata"}, 401

        # Aggiorna la password
        gestore.passw = nuova_password
        db.session.commit()

        return {"message": "Password aggiornata con successo"}, 200
