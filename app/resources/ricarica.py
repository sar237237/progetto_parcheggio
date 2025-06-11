from flask_restful import Resource, reqparse
from app.models.models import db, Borsellino
from decimal import Decimal

class RicaricaBorsellino(Resource):
    def post(self, id_utilizz):
        parser = reqparse.RequestParser()
        parser.add_argument('importo', type=float, required=True, help="Importo della ricarica è richiesto.")
        args = parser.parse_args()

        importo = args['importo']
        if importo <= 0:
            return {"message": "Importo non valido. Deve essere maggiore di 0."}, 400

        borsellino = Borsellino.query.filter_by(id_utilizz=id_utilizz).first()
        if not borsellino:
            return {"message": "Borsellino non trovato"}, 404

        importo = Decimal(str(args['importo']))
        borsellino.saldo += importo
        db.session.commit()

        return {
            "message": "Ricarica effettuata",
            "userId": id_utilizz,
            "newBalance": float(borsellino.saldo)
        }, 200
