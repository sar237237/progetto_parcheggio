from flask_restful import Resource
from flask import request
from models import User
from marshmallow import ValidationError
from app import db

user_schema = UserRegisterSchema()

class UserRegister(Resource):
    def post(self):
        json_data = request.get_json()

        try:
            data = user_schema.load(json_data)
        except ValidationError as err:
            return {"errors": err.messages}, 400

        if User.query.filter_by(email=data["email"]).first():
            return {"message": "Email già registrata."}, 400

        user = User(
            ID = data['ID'],
            nome=data["nome"],
            cogn=data["cogn"],
            email=data["email"],
            passw = data["passw"],
            targa=data["targa"],
            tip_auto=data["tip_auto"],
            ch_gest=data['ch_gest'],
            ind=data["ind"]
            cap=data["cap"],
            citta=data["citta"],
        )
        user.set_password(data["password"])

        db.session.add(user)
        db.session.commit()

        return {"message": "Registrazione completata con successo."}, 201
