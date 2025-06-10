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
    api.init_app(app)

    # Import e registrazione delle risorse
    from app.resources.gestore import GestoreRegistrazione
    api.add_resource(GestoreRegistrazione, '/gestori')
    #from app.resources.users import UserRegister
    #api.add_resource(UserRegister, "/register")

    try:
        from app.resources.gestore import GestoreRegistrazione
        api.add_resource(GestoreRegistrazione, '/gestori')
    except Exception as e:
        print(f"❌ Errore nella registrazione API Gestore: {e}")


    print("\n📡 ENDPOINT DISPONIBILI:")
    for rule in app.url_map.iter_rules():
        print(f"{rule.endpoint:25s}  {rule.methods}  {rule}")
    print()

    return app