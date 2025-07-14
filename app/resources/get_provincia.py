from flask_restful import Resource
from flask_jwt_extended import jwt_required
import json
import os

class GetProvince(Resource):
    @jwt_required()
    def get(self):
        try:
            # Ottieni il percorso assoluto del file province.json
            base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src/assets/data'))
            file_path = os.path.join(base_dir, 'province.json')

            with open(file_path, 'r', encoding='utf-8') as f:
                province = json.load(f)

        except Exception as e:
            return {"error": f"Errore nella lettura del file province.json: {str(e)}"}, 500

        # Formatta la risposta come array di oggetti con chiave "provincia"
        result = [{"provincia": p} for p in province]

        return {"province": result}, 200
