from flask_restful import Resource
from app.models.models import db, Parcheggio

class CancellaParcheggio(Resource):
    def delete(self, id):
        parcheggio = Parcheggio.query.get(id)

        if not parcheggio:
            return {"message": "Parcheggio non trovato"}, 404

        try:
            db.session.delete(parcheggio)
            db.session.commit()
            return {"message": "Parcheggio cancellato con successo"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": f"Errore durante la cancellazione: {str(e)}"}, 500
    
