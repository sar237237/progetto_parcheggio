from flask import Flask
from flask_restful import Api
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from flask_migrate import Migrate
from resource_o.gestore import GestoreRegistrazione

app = Flask(__name__)
api = Api(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:progetto@localhost:5432/parcheggio'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)  # ⬅️ Attiva Flask-Migrate
api = Api(app)

#aggiungere endpoint
api.add_resource(GestoreRegistrazione, '/gestore')

try:
    with app.app_context():
        with db.engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("✅ Connessione al database riuscita!")
except Exception as e:
    print("❌ Errore di connessione:", e)