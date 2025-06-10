from app import db
from datetime import datetime

class Gestore(db.Model):
    __tablename__ = 'gestori'

    ID = db.Column(db.Integer, primary_key=True, nullable=False)
    nome = db.Column(db.String(50))
    cogn = db.Column(db.String(50))
    email = db.Column(db.String(50), unique=True, nullable=False)
    rag_soc = db.Column(db.String(50))
    p_iva = db.Column(db.String(20))
    cod_fis = db.Column(db.String(20))
    nick = db.Column(db.String(20))
    ind = db.Column(db.String(20))
    cap = db.Column(db.String(20))
    citta = db.Column(db.String(20))
    passw = db.Column(db.String(40))  

class Utilizzatore(db.Model):
    __tablename__ = 'utilizzatori'
    ID = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    cogn = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    passw = db.Column(db.String(128), nullable=False)
    targa = db.Column(db.String(20), nullable=False)
    tip_auto = db.Column(db.String(20), nullable=False)  # suv, utilitaria
    ch_gest = db.Column(db.String(50))
    ind = db.Column(db.String(100), nullable=False)
    cap = db.Column(db.String(10), nullable=False)
    citta = db.Column(db.String(50), nullable=False)
    