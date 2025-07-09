# app/resources/file.py

import os
from flask_restful import Resource
from flask import send_from_directory
from app.models.models import Gestore

UPLOAD_FOLDER = 'uploads'  # cartella dove hai salvato i file

class GetImageByGestoreID(Resource):
    def get(self, gestore_id):
        gestore = Gestore.query.get(gestore_id)

        if not gestore:
            return {"message": "Gestore non trovato"}, 404

        if not gestore.img_path:
            return {"message": "Nessuna immagine trovata per questo gestore"}, 404

        filename = os.path.basename(gestore.img_path)  # sicurezza: evita path traversal

        return send_from_directory(UPLOAD_FOLDER, filename)
