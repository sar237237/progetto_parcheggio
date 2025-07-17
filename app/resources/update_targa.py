from flask_restful import Resource, reqparse
from flask import request
from app.models.models import Utilizzatore, db
from flask_jwt_extended import jwt_required, get_jwt_identity

class TargaUpdate(Resource):
    @jwt_required()
    def put(self, id):
        # ✅ Ottieni l'ID dell'utente autenticato
        user_id = get_jwt_identity()

        if int(user_id) != int(id):
            return {"message": "Non autorizzato ad aggiornare questa targa"}, 403

        # ✅ Recupera l'utente dal DB
        user = Utilizzatore.query.get(user_id)
        if not user:
            return {"message": "Utente non trovato"}, 404

        # ✅ Estrai la nuova targa dal body della richiesta
        data = request.get_json()
        nuova_targa = data.get("targa")

        if not nuova_targa:
            return {"message": "La nuova targa è obbligatoria"}, 400

        # ✅ Aggiorna il campo
        user.targa = nuova_targa
        db.session.commit()

        return {"message": "Targa aggiornata con successo", "targa": user.targa}, 200
