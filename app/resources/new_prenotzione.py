from flask_restful import Resource, reqparse
from app.models.models import db, Prenotazione
from datetime import datetime

class NuovaPrenotazione(Resource):
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('date', type=str, required=True, help="Data richiesta in formato YYYY-MM-DD")
        parser.add_argument('fasc_oraria', type=str, required=True)
        parser.add_argument('id_utente', type=int, required=True)
        parser.add_argument('id_parch', type=int, required=True)
        parser.add_argument('num_posto', type=str, required=True)
        parser.add_argument('tot_speo', type=float, required=True)
        parser.add_argument('stato', type=str, required=True, choices=('attiva', 'modificata', 'cancellata'))
        parser.add_argument('data_mod', type=str, required=False)

        args = parser.parse_args()

        # Converti date da stringa a datetime.date
        try:
            data_prenotazione = datetime.strptime(args['date'], '%Y-%m-%d').date()
            data_mod = datetime.strptime(args['data_mod'], '%Y-%m-%d').date() if args['data_mod'] else None
        except ValueError:
            return {'error': 'Formato data non valido, usa YYYY-MM-DD'}, 400

        nuova_prenotazione = Prenotazione(
            date=data_prenotazione,
            fasc_oraria=args['fasc_oraria'],
            id_utente=args['id_utente'],
            id_parch=args['id_parch'],
            num_posto=args['num_posto'],
            tot_speo=args['tot_speo'],
            stato=args['stato'],
            data_mod=data_mod
        )

        try:
            db.session.add(nuova_prenotazione)
            db.session.commit()
            return {'message': 'Prenotazione creata con successo', 'id': nuova_prenotazione.ID}, 201
        except Exception as e:
            db.session.rollback()
            return {'error': str(e)}, 500
