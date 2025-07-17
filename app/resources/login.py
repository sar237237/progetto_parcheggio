from flask_restful import Resource, reqparse
from app.models.models import Gestore
from app.resources.utilizzatore import Utilizzatore
from app import db
from flask import request
from flask_jwt_extended import create_access_token
from flask_cors import cross_origin
import bcrypt
import json

class Login(Resource):
    @cross_origin(origin='http://localhost:4200')
    def post(self):
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")

        if not password:
            return {"message": "Password mancante"}, 400

        #hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        # Cerca nel modello Gestore
        gestore = Gestore.query.filter_by(email=email).first()
        print("Email trovata:", gestore.email if gestore else None)
        print("Hash salvato:", gestore._passw if gestore else None)
        print("Password check:", gestore.check_password(password) if gestore else None)

        if gestore and gestore.check_password(password):
            
            
            import json

            identity = json.dumps({"id": gestore.ID, "role": "gestore"})
            access_token = create_access_token(identity=identity)

            return {
                "status": "success",
                "role": "gestore",
                "id": gestore.ID,  # o .id a seconda del nome nel model
                "email": gestore.email,
                "access_token": access_token,
                "image": gestore.img_path
            }, 200, {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'PUT,GET, POST'
            }

        # Cerca nel modello Utilizzatore
        utilizzatore = Utilizzatore.query.filter_by(email=email).first()
        if utilizzatore and bcrypt.checkpw(password.encode('utf-8'), utilizzatore.passw.encode('utf-8')):
            identity = {"id": utilizzatore.ID, "role": "utilizzatore"}
            access_token = create_access_token(identity=identity)
            return {
                "status": "success",
                "role": "utilizzatore",
                "id": utilizzatore.ID,
                "email": utilizzatore.email, 
                "access_token" : access_token
            }, 200, {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'PUT,GET, POST'
            }

        # Nessun utente trovato
        return {
            "status": "error",
            "message": "Email o password non validi."
        }, 401
'''
from flask_restful import Resource
from flask import request
from app.models.models import Utilizzatore, Gestore
import bcrypt

class Login(Resource):
    def post(self):
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return {"message": "Email e password obbligatorie"}, 400

        # Cerca Gestore
        gestore = Gestore.query.filter_by(email=email).first()
        if gestore and bcrypt.checkpw(password.encode(), gestore.passw.encode()):
            return {
                "status": "success",
                "role": "gestore",
                "id": gestore.ID,
                "email": gestore.email
            }, 200

        # Cerca Utilizzatore
        utente = Utilizzatore.query.filter_by(email=email).first()
        if utente and bcrypt.checkpw(password.encode(), utente.passw.encode()):
            return {
                "status": "success",
                "role": "utilizzatore",
                "id": utente.ID,
                "email": utente.email
            }, 200

        return {"status": "error", "message": "Credenziali non valide"}, 401
'''