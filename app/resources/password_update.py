from flask_restful import Resource, reqparse
from flask import request
from app.resources.utilizzatore import Utilizzatore
from app.models.models import Gestore, db, Utilizzatore
import bcrypt
from flask_jwt_extended import jwt_required, get_jwt_identity

class PasswordUpdate(Resource):
    @jwt_required()
    def put(self, id):
        """if not request.is_json:
            return {"message": "Content-Type must be application/json"}, 400
        
        data = request.get_json()
        vecchia_password = data.get("vecchia_password")
        nuova_password = data.get("nuova_password")

        if not vecchia_password or not nuova_password:
            return {"message": "Entrambe le password sono obbligatorie"}, 400

        # Cerca l'utilizzatore
        utilizzatore = Utilizzatore.query.get(id)
        if not utilizzatore:
            return {"message": "Utilizzatore non trovato"}, 404

        # Controlla la vecchia password
        if utilizzatore.passw != vecchia_password:
           return {"message": "Vecchia password errata"}, 401

       # Verifica la vecchia password
        if not bcrypt.checkpw(vecchia_password.encode('utf-8'), utilizzatore.passw.encode('utf-8')):
            return {"message": "Vecchia password errata"}, 401

        # Aggiorna con la nuova password (hashata)
        nuova_password_hash = bcrypt.hashpw(nuova_password.encode('utf-8'), bcrypt.gensalt())
        utilizzatore.passw = nuova_password_hash.decode('utf-8')

        db.session.commit()
        """
        # Ottieni l'ID dell'utente autenticato dal JWT
        user_id = get_jwt_identity()

        # Cerca l'utente nel DB
        user = Utilizzatore.query.get(user_id)
        if not user:
            return {"message": "Utente non trovato"}, 404

        # Prendi i dati dal body
        data = request.get_json()
        vecchia_password = data.get("vecchia_password")
        nuova_password = data.get("nuova_password")

        if not vecchia_password or not nuova_password:
            return {"message": "Entrambe le password sono obbligatorie"}, 400

        # Verifica la vecchia password
        if not user.check_password(vecchia_password):
            return {"message": "Vecchia password errata"}, 401

        # Imposta e salva la nuova password (viene hashata automaticamente)
        user.passw = nuova_password
        db.session.commit()

        return {"message": "Password aggiornata con successo"}, 200
