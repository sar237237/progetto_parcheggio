import os
from flask import request
from flask_restful import Resource
from werkzeug.utils import secure_filename
from app.models.models import Gestore, db  # Assicurati di importare correttamente
from flask_jwt_extended import jwt_required, get_jwt_identity


UPLOAD_FOLDER = 'uploads'

class UploadImage(Resource):
    @jwt_required()
    def post(self):
        if 'image' not in request.files:
            return {"message": "Nessun file ricevuto"}, 400

        file = request.files['image']
        if file.filename == '':
            return {"message": "Nessun file selezionato"}, 400

        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)

        # Crea cartella se non esiste
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(filepath)


        # Aggiorna il DB: richiede che l'ID sia fornito come form-data
        gestore_id = request.form.get('ID')
        gestore = Gestore.query.get(gestore_id)

        if not gestore:
            return {"message": "Utente non trovato"}, 404

        gestore.img_path = filepath  # salva il path nel db
        db.session.commit()

        return {
            "message": "Immagine caricata",
            "file_path": filepath
        }, 200
