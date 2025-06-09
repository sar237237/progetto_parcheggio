from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_restful import Api, Resource, reqparse
from sqlalchemy import text

# Inizializzazione
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:progetto@localhost:5432/parcheggio'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)
api = Api(app)

#definizione delle api
from app.resources.gestore import GestoreRegistrazione
api.add_resource(GestoreRegistrazione, '/gestori')
from app.resources.users import UserRegister
api.add_resource(UserRegister, "/api/register")

print("\n📡 ENDPOINT DISPONIBILI:")
for rule in app.url_map.iter_rules():
    print(f"{rule.endpoint:25s}  {rule.methods}  {rule}")
print()

if __name__ == '__main__':
    app.run(debug=True)