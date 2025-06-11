from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_restful import Api, Resource

db = SQLAlchemy()
migrate = Migrate()
api = Api()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:progetto@localhost:5432/parcheggio'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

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

    print("\n📡 ENDPOINT DISPONIBILI:")
    for rule in app.url_map.iter_rules():
        print(f"{rule.endpoint:25s}  {rule.methods}  {rule}")
    print()

    api.init_app(app)

    return app