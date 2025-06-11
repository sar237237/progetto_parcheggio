from flask_restful import Resource
from flask import request
from app.models.models import db, Utilizzatore

class ModelloAutoUpdate(Resource):
    def put(self, id):
        if not request.is_json:
            return {"message": "Content-Type must be application/json"}, 400

        data = request.get_json()
        nuova_auto = data.get("tip_auto")

        if nuova_auto not in ["suv", "utilitaria"]:
            return {"message": "Modello auto non valido. Usa 'suv' o 'utilitaria'"}, 400

        utente = Utilizzatore.query.get(id)
        if not utente:
            return {"message": "Utilizzatore non trovato"}, 404

        utente.tip_auto = nuova_auto
        db.session.commit()

        return {"message": f"Modello auto aggiornato a '{nuova_auto}'"}, 200
