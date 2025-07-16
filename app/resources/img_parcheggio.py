import os
import json
from flask_restful import Resource
from flask import send_from_directory, request
from flask_jwt_extended import jwt_required
from app.models.models import Parcheggio

UPLOAD_FOLDER = os.path.join(os.getcwd(), 'static', 'uploads')

class GetParcheggioImage(Resource):
    @jwt_required()
    def get(self, parcheggio_id):
        # Recupera il parcheggio dal database
        parcheggio = Parcheggio.query.get(parcheggio_id)
        if not parcheggio:
            return {"message": "Parcheggio non trovato"}, 404

        if not parcheggio.foto:
            return {"message": "Nessuna immagine associata al parcheggio"}, 404

        filename = os.path.basename(parcheggio.foto)  # evita path traversal

        full_path = os.path.join(UPLOAD_FOLDER, filename)
        if not os.path.exists(full_path):
            return {"message": "File immagine non trovato"}, 404

        return send_from_directory(UPLOAD_FOLDER, filename)
