from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from app.models.models import Gestore
from app import db
import json

class ChangePassword(Resource):
    @jwt_required()
    def put(self):
        # Parsing dei parametri
        parser = reqparse.RequestParser()
        parser.add_argument('old_password', type=str, required=True, help='La vecchia password è obbligatoria')
        parser.add_argument('new_password', type=str, required=True, help='La nuova password è obbligatoria')
        args = parser.parse_args()

        old_password = args['old_password']
        new_password = args['new_password']

        # Ottieni l'identità dell'utente dal token JWT
        identity = json.loads(get_jwt_identity())
        user_id = identity["id"]

        # Trova l'utente nel database
        gestore = Gestore.query.get(user_id)
        if not gestore:
            return {"message": "Utente non trovato"}, 404

        # Verifica la vecchia password
        if not check_password_hash(gestore.password, old_password):
            return {"message": "Vecchia password errata"}, 401

        # Imposta la nuova password hashata
        gestore.password = generate_password_hash(new_password)
        db.session.commit()

        return {"message": "Password aggiornata con successo"}, 200
