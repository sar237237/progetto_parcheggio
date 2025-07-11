from flask_restful import Resource, reqparse
from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Parcheggio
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
        parser.add_argument('num_posti', type=int, required=True, location='form')
        parser.add_argument('par_coperto', type=str, required=True, location='form')  # booleano in stringa: "true"/"false"
        parser.add_argument('tariffa', type=str, required=True, location='form')  # poi convertiamo a Decimal
        parser.add_argument('tip_auto', type=str, choices=('suv', 'utilitaria'), required=True, location='form')

        args = parser.parse_args()

        # Converti valori specifici
        par_coperto = args['par_coperto'].lower() == 'true'
        try:
            tariffa = Decimal(args['tariffa'])
        except:
            return {"error": "Tariffa non valida"}, 400

        


        import json

        identity_raw = get_jwt_identity()

        try:
            identity = json.loads(identity_raw) if isinstance(identity_raw, str) else identity_raw
            id_gestore = identity.get("id")
        except Exception:
            return {"error": "Token non valido"}, 400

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
            num_posti=args['num_posti'],
            par_coperto=par_coperto,
            foto=foto_path,
            tariffa=tariffa,
            id_gestore=id_gestore,
            tip_auto=args['tip_auto']
        )

        db.session.add(nuovo_parcheggio)
        db.session.commit()

        return {"message": "Parcheggio registrato con successo", "id": nuovo_parcheggio.ID}, 201
