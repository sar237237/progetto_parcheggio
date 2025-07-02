from app import db
from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, CheckConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.postgresql import NUMERIC
import bcrypt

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
    _passw = db.Column('passw', db.String(100))
    img_path = db.Column(db.String(255))   

    @property
    def passw(self):
        return self._passw

    @passw.setter
    def passw(self, plain_password):
        hashed = bcrypt.hashpw(plain_password.encode('utf-8'), bcrypt.gensalt())
        self._passw = hashed.decode('utf-8')

    def check_password(self, plain_password):
        if not self._passw:
            return False
        return bcrypt.checkpw(plain_password.encode('utf-8'), self._passw.encode('utf-8'))

class Utilizzatore(db.Model):
    __tablename__ = 'Utilizzatore'
    ID = db.Column('ID', db.Integer, primary_key=True)
    nome = db.Column(db.String(50))
    cogn = db.Column(db.String(50))
    email = db.Column(db.String(40), unique=True, nullable=False)
    _passw = db.Column('passw', db.String(100))
    targa = db.Column(db.String(10))
    tip_auto = db.Column(db.String(10))  # suv, utilitaria
    ch_gest = db.Column(db.String(50), ForeignKey('Gestore.email'))
    ind = db.Column(db.String(60))
    cap = db.Column(db.String(5))
    citta = db.Column(db.String(50))

    __table_args__ = (
        CheckConstraint("tip_auto IN ('suv', 'utilitaria')", name='veicolo'),
    )

    @property
    def passw(self):
        return self._passw

    @passw.setter
    def passw(self, plain_password):
        hashed = bcrypt.hashpw(plain_password.encode('utf-8'), bcrypt.gensalt())
        self._passw = hashed.decode('utf-8')

    def check_password(self, plain_password):
        if not self._passw:
            return False
        return bcrypt.checkpw(plain_password.encode('utf-8'), self._passw.encode('utf-8'))

class Borsellino(db.Model):
    __tablename__ = 'Borsellino'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_utilizz = db.Column(db.Integer, db.ForeignKey('Utilizzatore.ID'), nullable=False)
    saldo = db.Column(NUMERIC, nullable=False)

    #utilizzatore = db.relationship('Utilizzatore', back_populates='borsellini')

class Parcheggio(db.Model):
    __tablename__ = 'Parcheggio'
    ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    ind = db.Column(db.String(60))
    cap = db.Column(db.String(5))
    citta = db.Column(db.String(50))
    num_posti = db.Column(db.Integer)
    par_coperto = db.Column(db.Boolean)
    foto = db.Column(db.Text)
    tariffa = db.Column(NUMERIC)
    id_gestore = db.Column(db.Integer, db.ForeignKey('Gestore.ID'), nullable=False)
    tip_auto = db.Column(db.String(20), nullable=False)

    # Relazione con Gestore
    #gestore = db.relationship('Gestore', back_populates='parcheggi')

    # Vincolo sul tipo di auto
    __table_args__ = (
        CheckConstraint(
            "tip_auto IN ('suv', 'utilitaria')",
            name='check_tip_auto'
        ),
    )

class Prenotazione(db.Model):
    __tablename__ = 'Prenotazione'

    ID = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    fasc_oraria = db.Column(db.String(20))
    id_utente = db.Column(db.Integer, db.ForeignKey('Utilizzatore.ID'), nullable=False)
    id_parch = db.Column(db.Integer, db.ForeignKey('Parcheggio.ID'), nullable=False)
    num_posto = db.Column(db.String(5))
    tot_speo = db.Column(db.Numeric)
    stato = db.Column(db.String(20), nullable=False)
    data_mod = db.Column(db.Date)
