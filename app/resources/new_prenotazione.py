from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Prenotazione, Borsellino
from datetime import datetime
import json
from decimal import Decimal

class NuovaPrenotazione(Resource):
    @jwt_required()
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('date', type=str, required=True, help="Data richiesta in formato YYYY-MM-DD")
        parser.add_argument('fasc_oraria', type=str, required=True)
        parser.add_argument('id_parch', type=int, required=True)
        parser.add_argument('num_posto', type=str, required=True)
        parser.add_argument('tot_speo', type=float, required=True)
        parser.add_argument('stato', type=str, required=True, choices=('attiva', 'modificata', 'cancellata'))
        parser.add_argument('data_mod', type=str, required=False)
        args = parser.parse_args()

        # 🔐 Estrai id utilizzatore dal token JWT
        identity_raw = get_jwt_identity()
        try:
            identity = json.loads(identity_raw) if isinstance(identity_raw, str) else identity_raw
            id_utente = identity.get("id")
        except Exception:
            return {'error': 'Token non valido'}, 400

        if not id_utente:
            return {'error': 'ID utilizzatore non trovato nel token'}, 400

        # 📅 Converte le date
        try:
            data_prenotazione = datetime.strptime(args['date'], '%Y-%m-%d').date()
            data_mod = datetime.strptime(args['data_mod'], '%Y-%m-%d').date() if args['data_mod'] else None
        except ValueError:
            return {'error': 'Formato data non valido, usa YYYY-MM-DD'}, 400

        # 💰 Recupera il borsellino
        borsellino = Borsellino.query.filter_by(id_utilizz=id_utente).first()
        if not borsellino:
            return {'error': 'Borsellino non trovato'}, 404

        importo = Decimal(str(args['tot_speo']))
        if borsellino.saldo < importo:
            return {'error': 'Saldo insufficiente'}, 402

        # ✅ Crea la prenotazione
        nuova_prenotazione = Prenotazione(
            date=data_prenotazione,
            fasc_oraria=args['fasc_oraria'],
            id_utente=id_utente,
            id_parch=args['id_parch'],
            num_posto=args['num_posto'],
            tot_speo=importo,
            stato=args['stato'],
            data_mod=data_mod
        )

        try:
            # 💸 Scala il saldo
            borsellino.saldo -= importo

            db.session.add(nuova_prenotazione)
            db.session.commit()
            return {
                'message': 'Prenotazione creata con successo',
                'id': nuova_prenotazione.ID,
                'nuovo_saldo': float(borsellino.saldo)
            }, 201
        except Exception as e:
            db.session.rollback()
            return {'error': str(e)}, 500
