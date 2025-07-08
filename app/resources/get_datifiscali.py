from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import Gestore

class GetDatiFiscaliGestore(Resource):
    @jwt_required()
    def get(self):
        identity = get_jwt_identity()       # 👈 restituisce un dizionario
        user_id = identity["id"]

        gestore = Gestore.query.get(user_id)

        if not gestore:
            return {"message": "Utente non trovato"}, 404

        return {
            "id": gestore.id,
            "codice_fiscale": gestore.codice_fiscale,
            "partita_iva": gestore.partita_iva,
            "ragione_sociale": gestore.ragione_sociale
        }, 200
