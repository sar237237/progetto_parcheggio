from flask_restful import Resource, reqparse
from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Parcheggio
from flask_jwt_extended import get_jwt_identity
from werkzeug.utils import secure_filename
from decimal import Decimal
import json
import os

UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

class ParcheggioRegistrazione(Resource):
    @jwt_required()
    def post(self):
        # Inizializza il parser per i campi testuali
        parser = reqparse.RequestParser()
        parser.add_argument('ind', type=str, required=True, location='form')
        parser.add_argument('cap', type=str, required=True, location='form')
        parser.add_argument('citta', type=str, required=True, location='form')
        parser.add_argument('par_standard', type=int, required=True, location='form')
        parser.add_argument('par_coperto', type=int, required=True, location='form')  # booleano in stringa: "true"/"false"
        parser.add_argument('tar_standard', type=str, required=True, location='form')  # poi convertiamo a Decimal
        parser.add_argument('prov', type=str, required=True, location='form')  # poi convertiamo a Decimal
        parser.add_argument('tar_coperto', type=str, required=True, location='form')  # poi convertiamo a Decimal
        parser.add_argument('tip_auto', type=str, choices=('suv', 'utilitaria'), required=True, location='form')

        args = parser.parse_args()

        
        identity_raw = get_jwt_identity()

    # Sempre prova a decodificare, anche se è già dict il risultato non si rompe
        try:
            identity = json.loads(identity_raw)
        except (TypeError, json.JSONDecodeError):
            identity = identity_raw  # Già un dict

        # Ora usa il .get
        if not isinstance(identity, dict):
            return {"error": "Token malformato"}, 400

        id_gestore = identity.get("id")
        if not id_gestore:
            return {"error": "Id gestore mancante nel token"}, 400

        

        
        # Gestione immagine (form-data con campo "foto")
        foto_file = request.files.get('foto')
        foto_path = ''
        if foto_file:
            filename = secure_filename(foto_file.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            foto_file.save(filepath)
            foto_path = f"/{filepath}"

        # Creazione e salvataggio del parcheggio
        nuovo_parcheggio = Parcheggio(
            ind=args['ind'],
            cap=args['cap'],
            citta=args['citta'],
            par_coperto=args['par_coperto'],
            par_standard=args['par_standard'],
            foto=foto_path,
            prov=args['prov'],
            id_gestore=id_gestore,
            tip_auto=args['tip_auto'],
            tar_standard=args['tar_standard'],
            tar_coperto =args['tar_coperto']
        )

        db.session.add(nuovo_parcheggio)
        db.session.commit()

        return {"message": "Parcheggio registrato con successo", "id": nuovo_parcheggio.ID}, 201
