from app import db
from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, CheckConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.postgresql import NUMERIC

class Gestore(db.Model):
    __tablename__ = 'Gestore'
    ID = db.Column('ID',db.Integer, primary_key=True)
    nome = db.Column(db.String(50))
    cogn = db.Column(db.String(50))
    email = db.Column(db.String(50), unique=True, nullable=False)
    rag_soc = db.Column(db.String(50))
    p_iva = db.Column(db.String(20))
    cod_fis = db.Column(db.String(20))
    nick = db.Column(db.String(15))
    ind = db.Column(db.String(60))
    cap = db.Column(db.String(5))
    citta = db.Column(db.String(40))
    passw = db.Column(db.String(40))  

class Utilizzatore(db.Model):
    __tablename__ = 'Utilizzatore'
    ID = db.Column('ID', db.Integer, primary_key=True)
    nome = db.Column(db.String(50))
    cogn = db.Column(db.String(50))
    email = db.Column(db.String(40), unique=True, nullable=False)
    passw = db.Column(db.String(40))
    targa = db.Column(db.String(10))
    tip_auto = db.Column(db.String(10))  # suv, utilitaria
    ch_gest = db.Column(db.String(50), ForeignKey('Gestore.email'))
    ind = db.Column(db.String(60))
    cap = db.Column(db.String(5))
    citta = db.Column(db.String(50))

    __table_args__ = (
        CheckConstraint("tip_auto IN ('suv', 'utilitaria')", name='veicolo'),
    )

class Borsellino(db.Model):
    __tablename__ = 'Borsellino'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_utilizz = db.Column(db.Integer, db.ForeignKey('Utilizzatore.ID'), nullable=False)
    saldo = db.Column(NUMERIC, nullable=False)

    #utilizzatore = db.relationship('Utilizzatore', back_populates='borsellini')
