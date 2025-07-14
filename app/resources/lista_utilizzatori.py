from flask_restful import Resource
from app.models.models import db, Gestore, Utilizzatore
from urllib.parse import unquote

class ListaUtilizzatoriGestore(Resource):
    def get(self, email):
        email = unquote(email)
        gestore = Gestore.query.filter_by(email=email).first()
        if not gestore:
            return {"message": "Gestore non trovato"}, 404

        utilizzatori = Utilizzatore.query.filter_by(ch_gest=email).all()
        result = [{
            "id": u.ID,
            "nome": u.nome,
            "cogn": u.cogn,
            "email": u.email,
            "auto": u.tip_auto,
            "targa": u.targa
        } for u in utilizzatori]

        return {"utilizzatori": result}, 200
