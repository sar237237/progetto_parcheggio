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

        parcheggi = Parcheggio.query.filter_by(id_gestore=id_gestore).all()

        result = [{
            "id": p.ID,
            "ind": p.ind,
            "cap": p.cap,
            "citta": p.citta,
            "par_coperto": p.par_coperto,
            "par_standard": p.par_standard,
            "prov": p.prov,
            "tariffa standard": str(p.tar_standard),
            "tip_auto": p.tip_auto,
            "foto": p.foto
        } for p in parcheggi]

        return {"parcheggi": result}, 200
