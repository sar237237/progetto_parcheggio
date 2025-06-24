from flask_restful import Resource, reqparse
from app.models.models import Gestore
from app import db
from flask import request
import bcrypt

class GestoreRegistrazione(Resource):
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('nome', type=str, required=True, help="L'email è obbligatoria")
        parser.add_argument('cogn', type=str, required=True, help="La password è obbligatoria")
        parser.add_argument('email', type=str, required=True, help="Il nome è obbligatorio")
        parser.add_argument('rag_soc', type=str, required=True, help="L'email è obbligatoria")
        parser.add_argument('p_iva', type=str, required=True, help="La password è obbligatoria")
        parser.add_argument('cod_fis', type=str, required=True, help="Il nome è obbligatorio")
        parser.add_argument('nick', type=str, required=True, help="L'email è obbligatoria")
        parser.add_argument('ind', type=str, required=True, help="La password è obbligatoria")
        parser.add_argument('cap', type=str, required=True, help="Il nome è obbligatorio")
        parser.add_argument('citta', type=str, required=True, help="L'email è obbligatoria")
        parser.add_argument('passw', type=str, required=True, help="La password è obbligatoria")
        args = parser.parse_args()

        # Verifica se l'email è già registrata
        if Gestore.query.filter_by(email=args['email']).first():
            return {'message': 'Email già registrata'}, 400

        #hashed_password = bcrypt.hashpw(args['passw'].encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        nuovo_gestore = Gestore(
            nome=args['nome'],
            cogn = args['cogn'],
            email=args['email'],
            rag_soc = args['rag_soc'],
            p_iva = args['p_iva'],
            cod_fis = args['cod_fis'],
            nick = args['nick'],
            ind = args['ind'],
            cap = args['cap'],
            citta = args['citta'],
            passw = args['passw']

            #password=args['password']  # 🔒 meglio se hashata
        )

        db.session.add(nuovo_gestore)
        db.session.commit()

        return {'message': 'Gestore registrato con successo'}, 201