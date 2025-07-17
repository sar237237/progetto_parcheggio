from flask_restful import Resource, reqparse
from flask import request
from app.resources.utilizzatore import Utilizzatore
from app.models.models import Gestore, db, Utilizzatore
import bcrypt
from flask_jwt_extended import jwt_required, get_jwt_identity

class PasswordUpdate(Resource):
    @jwt_required()
    def put(self, id):
        # Ottieni l'ID dell'utente autenticato dal JWT
        user_id = get_jwt_identity()

        if user_id != id:
            return {"message": "Non autorizzato a modificare questa password"}, 403

        # Recupera l'utilizzatore dal DB
        user = Utilizzatore.query.get(user_id)
        if not user:
            return {"message": "Utente non trovato"}, 404

        # Estrai le password dal body della richiesta
        data = request.get_json()
        vecchia_password = data.get("vecchia_password")
        nuova_password = data.get("nuova_password")

        if not vecchia_password or not nuova_password:
            return {"message": "Entrambe le password sono obbligatorie"}, 400

    # Verifica che la vecchia password sia corretta
        if not user.check_password(vecchia_password):
            return {"message": "Vecchia password errata"}, 401

        # Aggiorna la password
        user.set_password(nuova_password)  # Presuppone che set_password faccia hash
        db.session.commit()

        return {"message": "Password aggiornata con successo"}, 200