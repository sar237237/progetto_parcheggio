from flask_restful import Resource, reqparse, request
from app.models.models import db, Parcheggio

class GestoreParcheggio(Resource):
    def put(self, id):
        # Aggiornamento COMPLETO, tutti i campi obbligatori
        parcheggio = Parcheggio.query.get(id)
        if not parcheggio:
            return {"message": "Parcheggio non trovato"}, 404

        parser = reqparse.RequestParser()
        parser.add_argument("ind", type=str, required=True)
        parser.add_argument("cap", type=str, required=True)
        parser.add_argument("citta", type=str, required=True)
        parser.add_argument("num_posti", type=int, required=True)
        parser.add_argument("par_coperto", type=bool, required=True)
        parser.add_argument("foto", type=str, required=True)
        parser.add_argument("tariffa", type=float, required=True)
        parser.add_argument("id_gestore", type=int, required=True)
        parser.add_argument("tip_auto", type=str, choices=["suv", "utilitaria"], required=True)
        args = parser.parse_args()

        try:
            parcheggio.ind = args["ind"]
            parcheggio.cap = args["cap"]
            parcheggio.citta = args["citta"]
            parcheggio.num_posti = args["num_posti"]
            parcheggio.par_coperto = args["par_coperto"]
            parcheggio.foto = args["foto"]
            parcheggio.tariffa = args["tariffa"]
            parcheggio.id_gestore = args["id_gestore"]
            parcheggio.tip_auto = args["tip_auto"]

            db.session.commit()
            return {"message": "Parcheggio aggiornato con successo"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": str(e)}, 500

    def patch(self, id):
        # Aggiornamento PARZIALE
        parcheggio = Parcheggio.query.get(id)
        if not parcheggio:
            return {"message": "Parcheggio non trovato"}, 404

        data = request.get_json()

        try:
            if "ind" in data:
                parcheggio.ind = data["ind"]
            if "cap" in data:
                parcheggio.cap = data["cap"]
            if "citta" in data:
                parcheggio.citta = data["citta"]
            if "num_posti" in data:
                parcheggio.num_posti = data["num_posti"]
            if "par_coperto" in data:
                parcheggio.par_coperto = data["par_coperto"]
            if "foto" in data:
                parcheggio.foto = data["foto"]
            if "tariffa" in data:
                parcheggio.tariffa = data["tariffa"]
            if "id_gestore" in data:
                parcheggio.id_gestore = data["id_gestore"]
            if "tip_auto" in data:
                if data["tip_auto"] not in ["suv", "utilitaria"]:
                    return {"error": "Valore non valido per tip_auto"}, 400
                parcheggio.tip_auto = data["tip_auto"]

            db.session.commit()
            return {"message": "Parcheggio aggiornato con successo"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": str(e)}, 500
from flask_restful import Resource, reqparse, request
from app.models.models import db, Parcheggio

class GestoreParcheggio(Resource):
    def put(self, id):
        # Aggiornamento COMPLETO, tutti i campi obbligatori
        parcheggio = Parcheggio.query.get(id)
        if not parcheggio:
            return {"message": "Parcheggio non trovato"}, 404

        parser = reqparse.RequestParser()
        parser.add_argument("ind", type=str, required=True)
        parser.add_argument("cap", type=str, required=True)
        parser.add_argument("citta", type=str, required=True)
        parser.add_argument("num_posti", type=int, required=True)
        parser.add_argument("par_coperto", type=bool, required=True)
        parser.add_argument("foto", type=str, required=True)
        parser.add_argument("tariffa", type=float, required=True)
        parser.add_argument("id_gestore", type=int, required=True)
        parser.add_argument("tip_auto", type=str, choices=["suv", "utilitaria"], required=True)
        args = parser.parse_args()

        try:
            parcheggio.ind = args["ind"]
            parcheggio.cap = args["cap"]
            parcheggio.citta = args["citta"]
            parcheggio.num_posti = args["num_posti"]
            parcheggio.par_coperto = args["par_coperto"]
            parcheggio.foto = args["foto"]
            parcheggio.tariffa = args["tariffa"]
            parcheggio.id_gestore = args["id_gestore"]
            parcheggio.tip_auto = args["tip_auto"]

            db.session.commit()
            return {"message": "Parcheggio aggiornato con successo"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": str(e)}, 500

    def patch(self, id):
        # Aggiornamento PARZIALE
        parcheggio = Parcheggio.query.get(id)
        if not parcheggio:
            return {"message": "Parcheggio non trovato"}, 404

        data = request.get_json()

        try:
            if "ind" in data:
                parcheggio.ind = data["ind"]
            if "cap" in data:
                parcheggio.cap = data["cap"]
            if "citta" in data:
                parcheggio.citta = data["citta"]
            if "num_posti" in data:
                parcheggio.num_posti = data["num_posti"]
            if "par_coperto" in data:
                parcheggio.par_coperto = data["par_coperto"]
            if "foto" in data:
                parcheggio.foto = data["foto"]
            if "tariffa" in data:
                parcheggio.tariffa = data["tariffa"]
            if "id_gestore" in data:
                parcheggio.id_gestore = data["id_gestore"]
            if "tip_auto" in data:
                if data["tip_auto"] not in ["suv", "utilitaria"]:
                    return {"error": "Valore non valido per tip_auto"}, 400
                parcheggio.tip_auto = data["tip_auto"]

            db.session.commit()
            return {"message": "Parcheggio aggiornato con successo"}, 200

        except Exception as e:
            db.session.rollback()
            return {"error": str(e)}, 500
