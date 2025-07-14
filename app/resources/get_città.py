
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import db, Parcheggio
import json

class ListaParcheggiGestore(Resource):
    @jwt_required()
    def get(self):
        identity_raw = get_jwt_identity()

        try:
            identity = json.loads(identity_raw) if isinstance(identity_raw, str) else identity_raw
            id_gestore = identity.get("id")
        except Exception:
            return {"error": "Token non valido"}, 400

        if not id_gestore:
            return {"error": "Id gestore mancante nel token"}, 400

        province = Parcheggio.query.filter_by(id_gestore=id_gestore).all()

        result = [{
            "provincia": p.prov
        } for p in province]

        return {"province": result}, 200
