'''from flask import Flask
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
bcrypt.init_app(app)
jwt.init_app(app)

#definizione delle api
#api gestore registrazione
from app.resources.gestore import GestoreRegistrazione
api.add_resource(GestoreRegistrazione, '/gestori')
#api utilizzatore registrazione
from app.resources.users import UserRegister
api.add_resource(UserRegister, "/register")

print("\n📡 ENDPOINT DISPONIBILI:")
for rule in app.url_map.iter_rules():
    print(f"{rule.endpoint:25s}  {rule.methods}  {rule}")
print()

if __name__ == '__main__':
    app.run(debug=True)
    '''

from app import create_app
#from app.models import User

app = create_app()

if __name__ == "__main__":
    app.run(port=5001, debug=True)
