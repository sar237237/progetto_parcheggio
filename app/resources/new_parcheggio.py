from flask_restful import Resource, reqparse
from app.models.models import db, Parcheggio
from decimal import Decimal

class ParcheggioRegistrazione(Resource):
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('ind', type=str, required=True, help="Indirizzo richiesto")
        parser.add_argument('cap', type=str, required=True, help="CAP richiesto")
        parser.add_argument('citta', type=str, required=True, help="Città richiesta")
        parser.add_argument('num_posti', type=int, required=True)
        parser.add_argument('par_coperto', type=bool, required=True)
        parser.add_argument('foto', type=str, required=False, default='')
        parser.add_argument('tariffa', type=float, required=True)
        parser.add_argument('id_gestore', type=int, required=True)
        parser.add_argument('tip_auto', type=str, choices=('suv', 'utilitaria'), required=True)

        args = parser.parse_args()

        # Costruzione oggetto parcheggio
        nuovo_parcheggio = Parcheggio(
            ind=args['ind'],
            cap=args['cap'],
            citta=args['citta'],
            num_posti=args['num_posti'],
            par_coperto=args['par_coperto'],
            foto=args['foto'],
            tariffa=Decimal(str(args['tariffa'])),  # per coerenza con il tipo NUMERIC
            id_gestore=args['id_gestore'],
            tip_auto=args['tip_auto']
        )

        db.session.add(nuovo_parcheggio)
        db.session.commit()

        return {
            "message": "Parcheggio registrato con successo",
            "id": nuovo_parcheggio.ID
        }, 201
