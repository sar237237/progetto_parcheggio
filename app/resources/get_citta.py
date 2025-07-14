from flask_restful import Resource
from flask_jwt_extended import jwt_required
from flask import request
import os
import json

class GetCitta(Resource):
    @jwt_required()
    def get(self):
        provincia_richiesta = request.args.get('provincia')
        if not provincia_richiesta:
            return {"error": "Parametro 'provincia' mancante"}, 400

        file_path = os.path.join(os.path.dirname(__file__), '../../src/assets/data/comuni.json')

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                comuni_data = json.load(f)

            for item in comuni_data:
                if item['provincia'].lower() == provincia_richiesta.lower():
                    return {"comuni": item['comuni']}, 200

            return {"error": "Provincia non trovata"}, 404

        except FileNotFoundError:
            return {"error": "File comuni.json non trovato"}, 500
        except Exception as e:
            return {"error": str(e)}, 500
