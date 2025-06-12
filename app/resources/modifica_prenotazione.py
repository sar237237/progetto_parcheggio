from flask_restful import Resource, reqparse
from decimal import Decimal
from datetime import date
from app.models.models import db, Prenotazione, Parcheggio, Borsellino

class ModificaParcheggioPrenotazione(Resource):
    def patch(self, id):
        parser = reqparse.RequestParser()
        parser.add_argument("nuovo_parcheggio_id", type=int, required=True, location='json')

        args = parser.parse_args()

        prenotazione = Prenotazione.query.get(id)
        if not prenotazione:
            return {"message": "Prenotazione non trovata"}, 404

        if prenotazione.stato == "cancellata":
            return {"message": "Impossibile modificare una prenotazione cancellata"}, 400

        nuovo_parcheggio = Parcheggio.query.get(args["nuovo_parcheggio_id"])
        if not nuovo_parcheggio:
            return {"message": "Parcheggio non trovato"}, 404

        borsellino = Borsellino.query.filter_by(id_utilizz=prenotazione.id_utente).first()
        if not borsellino:
            return {"message": "Borsellino non trovato"}, 404

        nuova_tariffa = nuovo_parcheggio.tariffa or Decimal("0.0")
        vecchia_tariffa = prenotazione.tot_speo or Decimal("0.0")

        differenza = nuova_tariffa - vecchia_tariffa
        saldo_attuale = borsellino.saldo or Decimal("0.0")

        if differenza > 0 and saldo_attuale < differenza:
            return {
                "message": "Saldo insufficiente. Ricarica necessaria",
                "saldo_attuale": float(saldo_attuale),
                "costo_aggiornato": float(nuova_tariffa),
                "differenza_mancante": float(differenza - saldo_attuale)
            }, 400

        try:
            # Aggiorna prenotazione
            prenotazione.id_parch = nuovo_parcheggio.ID
            prenotazione.tot_speo = nuova_tariffa
            prenotazione.stato = "modificata"
            prenotazione.data_mod = date.today()

            # Aggiorna saldo borsellino
            borsellino.saldo = saldo_attuale - differenza

            db.session.commit()

            return {
                "message": "Prenotazione aggiornata con successo",
                "nuovo_parcheggio_id": nuovo_parcheggio.ID,
                "nuovo_importo": float(nuova_tariffa),
                "saldo_aggiornato": float(borsellino.saldo)
            }, 200

        except Exception as e:
            db.session.rollback()
            return {"error": str(e)}, 500
