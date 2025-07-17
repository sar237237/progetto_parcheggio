# app/resources/file.py

import os
import json
from flask_restful import Resource
from flask import send_from_directory
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import Utilizzatore

#UPLOAD_FOLDER = 'uploads'  # cartella in cui salvi le immagini
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
class GetMyProfileImageUT(Resource):
    @jwt_required()
    def get(self):
        # Recupera l'ID dell'utente autenticato dal token JWT
        identity = json.loads(get_jwt_identity())
        user_id = identity["id"]

        # Cerca il gestore nel database
        utilizzatore = Utilizzatore.query.get(user_id)
        if not utilizzatore:
            return {"message": "Gestore non trovato"}, 404

        if not utilizzatore.img_path:
            return {"message": "Nessuna immagine trovata"}, 404

        filename = os.path.basename(utilizzatore.img_path)  # evita path traversal

        # Verifica che il file esista fisicamente
        full_path = os.path.join(UPLOAD_FOLDER, filename)
        if not os.path.exists(full_path):
            return {"message": "File immagine non trovato"}, 404

        return send_from_directory(UPLOAD_FOLDER, filename)
    