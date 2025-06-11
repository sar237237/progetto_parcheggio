from flask_restful import Resource
from app.models.models import db, Gestore, Utilizzatore
from urllib.parse import unquote

class ListaUtilizzatoriGestore(Resource):
    def get(self, email):
        email = unquote(email)
        gestore = Gestore.query.get(email)
        if not gestore:
            return {"message": "Gestore non trovato"}, 404

        utilizzatori = Utilizzatore.query.filter_by(ch_gest=email).all()
        result = [{
            "id": u.ID,
            "nome": u.nome,
            "cognome": u.cognome,
            "email": u.email
        } for u in utilizzatori]

        return {"utilizzatori": result}, 200
