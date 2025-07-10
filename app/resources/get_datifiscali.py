from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.models import Gestore
import json

class GetDatiFiscaliGestore(Resource):
    @jwt_required()
    def get(self):
        identity = json.loads(get_jwt_identity())
        user_id = identity["id"]

        gestore = Gestore.query.get(user_id)

        if not gestore:
            return {"message": "Utente non trovato"}, 404

        return {
            "id": gestore.ID,
            "codice_fiscale": gestore.cod_fis,
            "partita_iva": gestore.p_iva,
            "ragione_sociale": gestore.rag_soc
        }, 200
