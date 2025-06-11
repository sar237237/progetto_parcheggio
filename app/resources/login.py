from flask_restful import Resource, reqparse
from app.models.models import Gestore
from app.resources.utilizzatore import Utilizzatore
from app import db
from flask import request
class Login(Resource):
    def post(self):
        data = request.get_json()

        email = data.get("email")
        password = data.get("password")

        # Cerca nel modello Gestore
        gestore = Gestore.query.filter_by(email=email, passw=password).first()
        if gestore:
            return {
                "status": "success",
                "role": "gestore",
                "id": gestore.ID,  # o .id a seconda del nome nel model
                "email": gestore.email
            }, 200

        # Cerca nel modello Utilizzatore
        utilizzatore = Utilizzatore.query.filter_by(email=email, passw=password).first()
        if utilizzatore:
            return {
                "status": "success",
                "role": "utilizzatore",
                "id": utilizzatore.ID,
                "email": utilizzatore.email
            }, 200

        # Nessun utente trovato
        return {
            "status": "error",
            "message": "Email o password non validi."
        }, 401
