from flask_restful import Resource
from app.models.models import db, Gestore, Utilizzatore, Prenotazione
from urllib.parse import unquote

class ListaParcheggiGestore(Resource):
    def get(self, email):
        email = unquote(email)
        gestore = Gestore.query.filter_by(email=email).first()
        if not gestore:
            return {"message": "Gestore non trovato"}, 404

        
        utilizzatori = Utilizzatore.query.filter_by(ch_gest=email).all()
        result_1 = [{
            "id": u.ID,
            "nome": u.nome,
            "cogn": u.cogn,
            "nick": u.nick,
            "auto": u.tip_auto
        } for u in utilizzatori]
        
        prenotazione = Prenotazione.query.filter_by(ch_gest = email).all()
        
        result_2 = [{
            "orario": u.fasc_oraria,
            "data": u.date,
            "posto": u.num_posto
        } for u in prenotazione]
        
        return {"utilizzatori": result_2}, 200
