from flask_restful import Resource
from app.models.models import Gestore
from app import db

class ListaCittaGestori(Resource):
    def get(self):
        # Prendi solo i nomi delle città uniche, ordinati
        citta = db.session.query(Gestore.citta).distinct().order_by(Gestore.citta.asc()).all()

        # Converti da lista di tuple a lista semplice
        lista_citta = [r[0] for r in citta if r[0]]

        return {'citta': lista_citta}, 200
