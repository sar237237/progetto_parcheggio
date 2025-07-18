from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_restful import Api, Resource
from flask_jwt_extended import JWTManager
from flask_cors import CORS
import bcrypt

db = SQLAlchemy()
migrate = Migrate()
api = Api()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'supersegretissima'  # cambiala in produzione
    app.config['JWT_SECRET_KEY'] = 'jwt-supersegretissima'
    app.config["JWT_IDENTITY_CLAIM"] = "sub"  # per JWT
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:progetto@localhost:5432/parcheggio'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    jwt.init_app(app)

    
    #####DEFINIZIONI API#####

    # Import e registrazione delle risorse
    from app.resources.gestore import GestoreRegistrazione
    api.add_resource(GestoreRegistrazione, '/api/gestori')
    from app.resources.utilizzatore import UtilizzatoreRegistrazione
    api.add_resource(UtilizzatoreRegistrazione, "/api/utilizzatori")
    from app.resources.hash_tab import MigraPassword
    api.add_resource(MigraPassword, '/api/migra-passwords')

    # login
    from app.resources.login import Login
    api.add_resource(Login, "/api/login")
    
    #lista gestori città
    from app.resources.gest_città import ListaGestoriPerCitta
    api.add_resource(ListaGestoriPerCitta, "/api/listagest/<string:citta>")

    #lista città
    from app.resources.listacitta import ListaCittaGestori
    api.add_resource(ListaCittaGestori, "/api/elencocitta")

    #cambio password utilizzatore
    from app.resources.password_update import PasswordUpdate
    api.add_resource(PasswordUpdate, '/api/utilizzatori/<int:id>/password')
    
    #aggiunta modello auto
    from app.resources.new_auto import ModelloAutoUpdate  # se in un file separato
    api.add_resource(ModelloAutoUpdate, '/api/utilizzatori/<int:id>/modificaauto')
    
    #modifica targa
    from app.resources.new_targa import TargaUpdate1
    api.add_resource(TargaUpdate1, '/api/utilizzatori/<int:id>/targa')
    
    #modifica gestore: ID del utilizzatore, json body dell'email del nuovo gestore
    from app.resources.new_gestore import CambioGestore
    api.add_resource(CambioGestore, '/api/utilizzatori/<int:id>/gestore')

    #visualizza saldo borsellino
    from app.resources.saldo import SaldoBorsellino
    api.add_resource(SaldoBorsellino, '/api/borsellino/<int:id_utilizz>/balance')

    #ricarica borsellino
    from app.resources.ricarica import RicaricaBorsellino
    api.add_resource(RicaricaBorsellino, '/api/ricarica/<int:id_utilizz>/ricarica')
    
    from app.resources.parcheggio_id import ParcheggioById
    api.add_resource(ParcheggioById, '/api/getparcheggio/<int:id>')
    
    #creazione parcheggio
    from app.resources.new_parcheggio import ParcheggioRegistrazione
    api.add_resource(ParcheggioRegistrazione, '/api/newparcheggio')
    
    from app.resources.get_citta import GetCitta
    api.add_resource(GetCitta, '/api/citta')
     
    from app.resources.get_provincia import GetProvince
    api.add_resource(GetProvince, '/api/province')
     
    
    from app.resources.lista_parcheggi import ListaParcheggiGestore
    api.add_resource(ListaParcheggiGestore, '/api/listaparcheggi')

    from app.resources.img_parcheggio import GetParcheggioImage
    api.add_resource(GetParcheggioImage, '/api/<int:parcheggio_id>/foto')

    from app.resources.getnome_ut import GetNameUtilizzatore
    api.add_resource(GetNameUtilizzatore, '/api/getnomeut')

    from app.resources.getnick_ut import GetNikUtente
    api.add_resource(GetNikUtente, '/api/getnickut')

    from app.resources.getcogn_ut import GetCognomeUtilizzatore
    api.add_resource(GetCognomeUtilizzatore, '/api/getcognut')

    #cambio password gestore
    from app.resources.password_update_gestore import ChangePassword1
    api.add_resource(ChangePassword1, '/api/gestore/password')
    
    #cambio nickname gestore
    from app.resources.new_nikname import NiknameUpdate
    api.add_resource(NiknameUpdate, '/api/newnik')

    #cambio cognome gestore
    from app.resources.new_cognome import CognomeUpdate
    api.add_resource(CognomeUpdate, '/api/newcognome')

    from app.resources.getemail import GetEmailUtilizzatore
    api.add_resource(GetEmailUtilizzatore, '/api/getemail')

    from app.resources.get_indirizzo import GetIndirizzo
    api.add_resource(GetIndirizzo, '/api/getindirizzo')  

    from app.resources.get_datifiscali import GetDatiFiscaliGestore
    api.add_resource(GetDatiFiscaliGestore, '/api/datifiscali')

    
    #cambio nome gestore
    from app.resources.new_nome import NameUpdate
    api.add_resource(NameUpdate, '/api/newname')

    #get name
    from app.resources.getname import GetName
    api.add_resource(GetName, '/api/getname')

    #get cognome
    from app.resources.getcognome import GetCognome
    api.add_resource(GetCognome, '/api/getcogn')

    #getnick 
    from app.resources.getnick import GetNik
    api.add_resource(GetNik, '/api/getnick')

    from app.resources.update_auto import MacchinaUpdate
    api.add_resource(MacchinaUpdate, '/api/cambiaauto')

    from app.resources.getresources import GetMyProfileImage
    api.add_resource(GetMyProfileImage, '/api/image')

    from app.resources.upload import UploadImage
    api.add_resource(UploadImage, '/api/uploads')

    from app.resources.upload_ut import UploadUtilizzatoreImage
    api.add_resource(UploadUtilizzatoreImage, '/api/uploadsut')
    
    from app.resources.getauto import Getautoe
    api.add_resource(Getautoe, '/api/getauto')

    from app.resources.gettarga import Gettarga
    api.add_resource(Gettarga, '/api/gettarga')

    from app.resources.get_img import GetMyProfileImageUT
    api.add_resource(GetMyProfileImageUT, '/api/getimgut')
    
    from app.resources.update_targa import TargaUpdate
    api.add_resource(TargaUpdate, '/api/targaupdate')
    
    from app.resources.password_update_ut import ChangePassword12
    api.add_resource(ChangePassword12, '/api/updatepasswordut')

    #lista utilizzatori
    from app.resources.lista_utilizzatori import ListaUtilizzatoriGestore
    api.add_resource(ListaUtilizzatoriGestore, '/api/gestore/<string:email>/listutilizzatori')

    #cancellazione parcheggio
    from app.resources.cancella_parcheggio import CancellaParcheggio
    api.add_resource(CancellaParcheggio, '/api/parcheggio/<int:id>')

    #modifica parcheggio
    from app.resources.modifica_parcheggio import GestoreParcheggio
    api.add_resource(GestoreParcheggio, '/api/modificaparcheggio/<int:id>')

    #nuova prenotazione
    from app.resources.new_prenotazione import NuovaPrenotazione
    api.add_resource(NuovaPrenotazione, '/api/newprenotazione')

    #cancella prenotazione
    from app.resources.delete_prenotazione import CancellaPrenotazione
    api.add_resource(CancellaPrenotazione, '/api/deleteprenotazione/<int:id>')

    from app.resources.delete_gestore import CancellaGestore
    api.add_resource(CancellaGestore, '/api/cancellagestore/<int:id>')
    
    
    from app.resources.cancella_ut import CancellaUtilizzatore
    api.add_resource(CancellaUtilizzatore, '/api/cancellautilizzatore/<int:id>')

    #modifica prenotazione
    from app.resources.modifica_prenotazione import ModificaParcheggioPrenotazione
    api.add_resource(ModificaParcheggioPrenotazione, '/api/prenotazione/<int:id>/modifica')

    from app.resources.change_nick import ChangeNick
    api.add_resource(ChangeNick, '/api/cambionick')

    ###### FINE API

    cors = CORS(app, resources={r"/api/*": {"origins": "*"}})
    api.init_app(app)
    return app