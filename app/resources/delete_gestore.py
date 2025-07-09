from flask_restful import Resource
from app.models.models import db, Gestore

class CancellaGestore(Resource):
    def delete(self, id):
        gestore = Gestore.query.get(id)

        if not gestore:
            return {"message": "gestore non trovato"}, 404

        try:
            db.session.delete(gestore)
            db.session.commit()
            return {"message": "gestore cancellato con successo"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": f"Errore durante la cancellazione: {str(e)}"}, 500
    