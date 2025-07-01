from flask_restful import Resource, reqparse
from flask import request
from app.models.models import Gestore, db
import bcrypt
from flask_jwt_extended import jwt_required, get_jwt_identity

class NiknameUpdate(Resource):
    @jwt_required()
    def put(self, id):
        # Ottieni l'ID dell'utente autenticato dal JWT
        user_id = get_jwt_identity()

        if user_id != id:
            return {"message": "Non autorizzato a modificare questa password"}, 403

        # Cerca l'utente nel DB
        user = Gestore.query.get(user_id)
        if not user:
            return {"message": "Utente non trovato"}, 404

        # Prendi i dati dal body
        data = request.get_json()
        nikname = data.get("nik_old")
        new_nik = data.get("nik_new")

        # Imposta e salva la nuova password (viene hashata automaticamente)
        user.nik= new_nik
        db.session.commit()

        return {"message": "Password aggiornata con successo"}, 200
