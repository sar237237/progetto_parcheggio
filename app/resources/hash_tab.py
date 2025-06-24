from flask_restful import Resource
from app.models.models import Utilizzatore, Gestore, db
import bcrypt

class MigraPassword(Resource):
    def get(self):
        # Migrazione Utilizzatori
        utenti = Utilizzatore.query.all()
        for utente in utenti:
            pw = utente.passw
            if pw and not pw.startswith('$2b$'):
                hashed = bcrypt.hashpw(pw.encode('utf-8'), bcrypt.gensalt())
                utente.passw = hashed.decode('utf-8')

        # Migrazione Gestori
        gestori = Gestore.query.all()
        for gestore in gestori:
            pw = gestore.passw
            if pw and not pw.startswith('$2b$'):
                hashed = bcrypt.hashpw(pw.encode('utf-8'), bcrypt.gensalt())
                gestore.passw = hashed.decode('utf-8')

        db.session.commit()
        return {"message": "Migrazione completata con successo."}, 200
