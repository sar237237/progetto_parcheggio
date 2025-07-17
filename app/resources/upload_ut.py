import os
from flask import request
from flask_restful import Resource
from werkzeug.utils import secure_filename
from app.models.models import Utilizzatore, db
from flask_jwt_extended import jwt_required, get_jwt_identity


UPLOAD_FOLDER = 'uploads'


class UploadUtilizzatoreImage(Resource):
    @jwt_required()
    def post(self):
        if 'image' not in request.files:
            return {"message": "Nessun file ricevuto"}, 400

        file = request.files['image']
        if file.filename == '':
            return {"message": "Nessun file selezionato"}, 400

        # Salvataggio file
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(filepath)

        # ✅ Prendi l'ID direttamente dal token
        user_id = get_jwt_identity()

        # Se hai salvato l'ID come json, deserializza prima:
        # import json
        # user_id = json.loads(get_jwt_identity())["id"]

        utilizzatore = Utilizzatore.query.get(user_id)
        if not utilizzatore:
            return {"message": "Utente non trovato"}, 404

        utilizzatore.img_path = filepath
        db.session.commit()

        return {
            "message": "Immagine caricata con successo",
            "file_path": filepath
        }, 200
