from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import Gestore
from app import db  # Assicurati di avere accesso all'istanza del database
import json

class ChangeNick(Resource):
    @jwt_required()
    def put(self):
        # Parsing del nuovo nickname dalla richiesta
        parser = reqparse.RequestParser()
        parser.add_argument('nick', type=str, required=True, help='Il nuovo nickname è obbligatorio')
        args = parser.parse_args()

        new_nick = args['nick']

        # Ottieni l'identità dell'utente dal token JWT
        identity = json.loads(get_jwt_identity())
        user_id = identity["id"]

        # Trova l'utente nel database
        gestore = Gestore.query.get(user_id)
        if not gestore:
            return {"message": "Utente non trovato"}, 404

        # Cambia il nickname
        gestore.nick = new_nick
        db.session.commit()

        return {"message": "Nickname aggiornato con successo", "nick": gestore.nick}, 200
