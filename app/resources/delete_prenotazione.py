from flask_restful import Resource
from datetime import date
from decimal import Decimal
from app.models.models import db, Prenotazione, Borsellino

class CancellaPrenotazione(Resource):
    def delete(self, id):
        prenotazione = Prenotazione.query.get(id)

        if not prenotazione:
            return {"message": "Prenotazione non trovata"}, 404

        if prenotazione.stato == "cancellata":
            return {"message": "Prenotazione già cancellata"}, 400

        try:
            borsellino = Borsellino.query.filter_by(id_utilizz=prenotazione.id_utente).first()
            if not borsellino:
                return {"message": "Borsellino non trovato per l'utilizzatore"}, 404

            # Usa Decimal per coerenza con il tipo SQLAlchemy
            importo_rimborsato = prenotazione.tot_speo or Decimal("0.0")

            borsellino.saldo = (borsellino.saldo or Decimal("0.0")) + importo_rimborsato

            prenotazione.stato = "cancellata"
            prenotazione.data_mod = date.today()

            db.session.commit()

            return {
                "message": "Prenotazione cancellata e rimborso accreditato",
                "importo_rimborsato": float(importo_rimborsato),
                "nuovo_saldo": float(borsellino.saldo),
                "utente_id": prenotazione.id_utente
            }, 200

        except Exception as e:
            db.session.rollback()
            return {"error": str(e)}, 500
