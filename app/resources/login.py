from flask_restful import Resource
from flask import request
from flask_jwt_extended import create_access_token
from flask_cors import cross_origin
from app.models.models import Gestore
from app.resources.utilizzatore import Utilizzatore
import bcrypt
import json

class Login(Resource):
    @cross_origin(origin='http://localhost:4200')
    def post(self):
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return {"message": "Email e password sono obbligatorie"}, 400

        # --- GESTORE ---
        gestore = Gestore.query.filter_by(email=email).first()
        if gestore and bcrypt.checkpw(password.encode('utf-8'), gestore.passw.encode('utf-8')):
            identity = json.dumps({"id": gestore.ID, "role": "gestore"})
            access_token = create_access_token(identity=identity)
            return {
                "status": "success",
                "role": "gestore",
                "id": gestore.ID,
                "email": gestore.email,
                "access_token": access_token,
                "image": gestore.img_path
            }, 200

        # --- UTILIZZATORE ---
        utilizzatore = Utilizzatore.query.filter_by(email=email).first()
        if utilizzatore and bcrypt.checkpw(password.encode('utf-8'), utilizzatore.passw.encode('utf-8')):
            identity = json.dumps({"id": utilizzatore.ID, "role": "utilizzatore"})
            access_token = create_access_token(identity=identity)
            return {
                "status": "success",
                "role": "utilizzatore",
                "id": utilizzatore.ID,
                "email": utilizzatore.email,
                "access_token": access_token
            }, 200

        # --- FALLBACK ---
        return {
            "status": "error",
            "message": "Email o password non validi."
        }, 401
