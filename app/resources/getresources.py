# app/resources/file.py

import os
from flask_restful import Resource
from flask import send_from_directory
from app.models.models import Gestore
from flask_jwt_extended import jwt_required, get_jwt_identity
import json
UPLOAD_FOLDER = 'uploads'  # cartella dove hai salvato i file

@jwt_required()
class GetImageByGestoreID(Resource):
    def get(self, gestore_id):
        identity = json.loads(get_jwt_identity())
        user_id = identity["id"]

        # Recupera l'utente dal database
        gestore = Gestore.query.get(user_id)
        if not gestore:
            return {"message": "Gestore non trovato"}, 404

        if not gestore.img_path:
            return {"message": "Nessuna immagine trovata per questo gestore"}, 404

        filename = os.path.basename(gestore.img_path)  # sicurezza: evita path traversal

        return send_from_directory(UPLOAD_FOLDER, filename)
