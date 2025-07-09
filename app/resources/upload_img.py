from flask_restful import Resource
from flask import request
import os
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'uploads'

class UploadFile(Resource):
    def post(self):
        if 'file' not in request.files:
            return {'message': 'Nessun file nella richiesta'}, 400

        file = request.files['file']
        if file.filename == '':
            return {'message': 'Nessun file selezionato'}, 400

        filename = secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)

        return {'message': 'File caricato con successo', 'filename': filename}, 201
