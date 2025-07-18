from flask_restful import Resource
from flask import request
from app.models.models import db, Utilizzatore

class TargaUpdate1(Resource):
    def put(self, id):
        if not request.is_json:
            return {"message": "Content-Type must be application/json"}, 400
        
        data = request.get_json()
        nuova_targa = data.get("targa")

        if not nuova_targa:
            return {"message": "La targa è obbligatoria"}, 400

        utente = Utilizzatore.query.get(id)
        if not utente:
            return {"message": "Utilizzatore non trovato"}, 404

        utente.targa = nuova_targa
        db.session.commit()

        return {"message": f"Targa aggiornata a '{nuova_targa.upper()}'"}, 200