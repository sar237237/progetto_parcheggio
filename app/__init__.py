from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_restful import Api, Resource
from flask_cors import CORS

db = SQLAlchemy()
migrate = Migrate()
api = Api()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:progetto@localhost:5432/parcheggio'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    CORS(app)
    db.init_app(app)
    migrate.init_app(app, db)
    
    #####DEFINIZIONI API#####

    # Import e registrazione delle risorse
    from app.resources.gestore import GestoreRegistrazione
    api.add_resource(GestoreRegistrazione, '/gestori')
    from app.resources.utilizzatore import UtilizzatoreRegistrazione
    api.add_resource(UtilizzatoreRegistrazione, "/utilizzatori")
    
    # login
    from app.resources.login import Login
    api.add_resource(Login, "/login")
    
    #cambio password utilizzatore
    from app.resources.password_update import PasswordUpdate
    api.add_resource(PasswordUpdate, '/utilizzatori/<int:id>/password')
    
    #aggiunta modello auto
    from app.resources.new_auto import ModelloAutoUpdate  # se in un file separato
    api.add_resource(ModelloAutoUpdate, '/utilizzatori/<int:id>/modificaauto')
    
    #modifica targa
    from app.resources.new_targa import TargaUpdate
    api.add_resource(TargaUpdate, '/utilizzatori/<int:id>/targa')
    
    #modifica gestore: ID del utilizzatore, json body dell'email del nuovo gestore
    from app.resources.new_gestore import CambioGestore
    api.add_resource(CambioGestore, '/utilizzatori/<int:id>/gestore')

    #visualizza saldo borsellino
    from app.resources.saldo import SaldoBorsellino
    api.add_resource(SaldoBorsellino, '/borsellino/<int:id_utilizz>/balance')

    #ricarica borsellino
    from app.resources.ricarica import RicaricaBorsellino
    api.add_resource(RicaricaBorsellino, '/ricarica/<int:id_utilizz>/ricarica')

    #creazione parcheggio
    from app.resources.new_parcheggio import ParcheggioRegistrazione
    api.add_resource(ParcheggioRegistrazione, '/newparcheggio')

    #cambio password gestore
    from app.resources.password_update_gestore import PasswordUpdateGestore
    api.add_resource(PasswordUpdateGestore, '/gestore/<int:id>/password')
    
    #lista utilizzatori
    from app.resources.lista_utilizzatori import ListaUtilizzatoriGestore
    api.add_resource(ListaUtilizzatoriGestore, '/gestore/<string:email>/listutilizzatori')

    #cancellazione parcheggio
    from app.resources.cancella_parcheggio import CancellaParcheggio
    api.add_resource(CancellaParcheggio, '/parcheggio/<int:id>')

    #modifica parcheggio
    from app.resources.modifica_parcheggio import GestoreParcheggio
    api.add_resource(GestoreParcheggio, '/modificaparcheggio/<int:id>')

    #nuova prenotazione
    from app.resources.new_prenotzione import NuovaPrenotazione
    api.add_resource(NuovaPrenotazione, '/newprenotazione')

    #cancella prenotazione
    from app.resources.delete_prenotazione import CancellaPrenotazione
    api.add_resource(CancellaPrenotazione, '/deleteprenotazione/<int:id>')

    #modifica prenotazione
    from app.resources.modifica_prenotazione import ModificaParcheggioPrenotazione
    api.add_resource(ModificaParcheggioPrenotazione, '/prenotazione/<int:id>/modifica')

    ###### FINE API

    api.init_app(app)

    cors = CORS(app, resources={r"/*": {"origins": "*"}})

    return app