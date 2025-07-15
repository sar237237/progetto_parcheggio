from flask_restful import Resource, reqparse
from app.models.models import Utilizzatore
from app import db
from flask import request

class UtilizzatoreRegistrazione(Resource):
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('nome', type=str, required=True, help="L'email è obbligatoria")
        parser.add_argument('cogn', type=str, required=True, help="La password è obbligatoria")
        parser.add_argument('email', type=str, required=True, help="Il nome è obbligatorio")
        parser.add_argument('passw', type=str, required=True, help="La password è obbligatoria")
        # parser.add_argument('targa', type=str, required=True, help="L'email è obbligatoria")
        parser.add_argument('tip_auto', type=str, required=True, help="La password è obbligatoria")
        # parser.add_argument('ch_gest', type=str, required=True, help="Il nome è obbligatorio")
        # parser.add_argument('ind', type=str, required=True, help="La password è obbligatoria")
        # parser.add_argument('cap', type=str, required=True, help="Il nome è obbligatorio")
        # parser.add_argument('citta', type=str, required=True, help="L'email è obbligatoria")
        args = parser.parse_args()

        # Verifica se l'email è già registrata
        if Utilizzatore.query.filter_by(email=args['email']).first():
            return {'message': 'Email già registrata'}, 400

        nuovo_utilizzatore = Utilizzatore(
            nome=args['nome'],
            cogn = args['cogn'],
            email=args['email'],
            passw = args['passw'],
            # targa = args['targa'],
            tip_auto = args['tip_auto'],
            # ch_gest = args.get('ch_gest', False),
            # ind = args['ind'],
            # cap = args['cap'],
            # citta = args['citta']
        )

        db.session.add(nuovo_utilizzatore)
        db.session.commit()

        return {'message': 'Utilizzatore registrato con successo'}, 201