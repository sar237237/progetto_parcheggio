from flask_restful import Resource
from app.models.models import Parcheggio

class ParcheggioById(Resource):
    def get(self, id_parch):
        parcheggio = Parcheggio.query.filter_by(ID=id_parch).first()

        if not parcheggio:
            return {"error": "Parcheggio non trovato"}, 404

        return {
            "id": parcheggio.ID,
            "ind": parcheggio.ind,
            "cap": parcheggio.cap,
            "citta": parcheggio.citta,
            "par_coperto": parcheggio.par_coperto,
            "par_standard": parcheggio.par_standard,
            "tariffa_standard": str(parcheggio.tar_standard),
            "tip_auto": parcheggio.tip_auto,
            "foto": parcheggio.foto
        }, 200
