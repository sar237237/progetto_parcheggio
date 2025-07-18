from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import Utilizzatore
from app import db  # Assicurati di avere accesso all'istanza del database
import json

class ChangePassword12(Resource):
    @jwt_required()
    def put(self):
        # Parsing del nuovo nickname dalla richiesta
        parser = reqparse.RequestParser()
        parser.add_argument('passw', type=str, required=True, help='Il nuovo nickname è obbligatorio')
        args = parser.parse_args()

        new_passw = args['passw']

        # Ottieni l'identità dell'utente dal token JWT
        identity = json.loads(get_jwt_identity())
        user_id = identity["id"]

        # Trova l'utente nel database
        utilizzatore = Utilizzatore.query.get(user_id)
        if not utilizzatore:
            return {"message": "Utente non trovato"}, 404

        # Cambia il nickname
        utilizzatore.passw = new_passw
        db.session.commit()

        return {"message": "Nickname aggiornato con successo", "passw": utilizzatore.passw}, 200
