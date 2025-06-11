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
    

    # Import e registrazione delle risorse
    from app.resources.gestore import GestoreRegistrazione
    api.add_resource(GestoreRegistrazione, '/gestori')
    from app.resources.utilizzatore import UtilizzatoreRegistrazione
    api.add_resource(UtilizzatoreRegistrazione, "/utilizzatori")
    # login
    from app.resources.login import Login
    api.add_resource(Login, "/login")

    print("\n📡 ENDPOINT DISPONIBILI:")
    for rule in app.url_map.iter_rules():
        print(f"{rule.endpoint:25s}  {rule.methods}  {rule}")
    print()

    api.init_app(app)

    return app