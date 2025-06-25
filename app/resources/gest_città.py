from flask_restful import Resource
from app.models.models import Gestore
from app import db

class ListaGestoriPerCitta(Resource):
    def get(self, citta):
        # Recupera i gestori dalla città specificata (case-insensitive)
        gestori = Gestore.query.filter(Gestore.citta.ilike(citta)).all()

        if not gestori:
            return {'message': f'Nessun gestore trovato per la città "{citta}"'}, 404

        # Costruisci la lista dei gestori da restituire
        lista = []
        for g in gestori:
            lista.append({
                'nome': g.nome,
                'cogn': g.cogn,
                'email': g.email,
                'rag_soc': g.rag_soc,
                'p_iva': g.p_iva,
                'cod_fis': g.cod_fis,
                'nick': g.nick,
                'ind': g.ind,
                'cap': g.cap,
                'citta': g.citta
            })

        return {'gestori': lista}, 200
