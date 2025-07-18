import { Component, OnInit, Inject, EventEmitter, Output, Renderer2, PLATFORM_ID, ViewChild, ElementRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { isPlatformBrowser } from '@angular/common';
import { AuthService } from '../../../services/auth.service'; 
import { Router } from '@angular/router';
import { FormsModule } from '@angular/forms'; 

@Component({
  selector: 'app-impostazioni-user',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './impostazioni-user.html',
  styleUrls: ['./impostazioni-user.css']
})
export class ImpostazioniUser implements OnInit {
  @ViewChild('fileInput') fileInput!: ElementRef<HTMLInputElement>;

  profileImageUrl: string | null = null;
  defaultImage = 'assets/immagine-gestore.svg';
  selectedFile: File | null = null;
  message = '';

  // Variabili del form di registrazione
  nome = '';
  cogn = '';
  citta = '';
  via = '';
  cap = '';
  codiceFiscale = '';
  piva = '';
  ragioneSociale = '';
  email = '';
  password = '';
  confirmPassword = '';
  nickname = '';
  tip_auto = '';
  targa = '';
  emailUtilizzatore = '';
  timestamp: number = Date.now()

  // Flag per indicare se la registrazione è avvenuta con successo
  isRegistered = true;

  nomeUtilizzatore = '';
  cognomeUtilizzatore = '';


  immagineAggiunta = false;

  // Popup Tipo Auto
  showEditCarType = false;
  newCarType = '';
  carTypeInputFocused = false;

  // Popup Targa
  showEditTarga = false;
  newTarga = '';
  targaInputFocused = false;

  carTypeUtilizzatore = '';  
  targaUtilizzatore = '';   

  // Popup password
  showEditPassword = false;
  newPassword = '';
  passwordInputFocused = false;

  isImpostazioniActive = true;  
  isParcheggiActive = false;

  offsetX: number = -75;
  offsetY: number = 0;
  zoomIn: number = 1;
  zoomOut: number = 1;

  showPassword: boolean = false;

  // Variabili per validare i criteri della password
  isLengthValid = false;
  hasNumberOrSymbol = false;
  hasUppercase = false;
  
  constructor(
    private authService: AuthService,
    private router: Router,
    @Inject(PLATFORM_ID) private platformId: Object
  ) {}

  ngOnInit() {
    this.isRegistered = true;
    this.loadUserData(); 
    this.caricaImmagineProfilo();  
     this.timestamp = Date.now(); 
  }

  loadUserData() {
    this.authService.getUserNome().subscribe({
      next: (data) => {
        this.nomeUtilizzatore = data.nome;
      },
      error: (err) => {
        console.error('Errore nel recupero del nome del user', err);
      }
    });

    this.authService.getUserCognome().subscribe({
      next: (data) => {
        this.cognomeUtilizzatore = data.cogn;
      },
      error: (err) => {
        console.error('Errore nel recupero del cognome del user', err);
      }
    });

    this.authService.getUserTipoAuto().subscribe({
      next: (data) => {
        this.tip_auto = data.tip_auto;
      },
      error: (err) => {
        console.error('Errore nel recupero del tipo auto dell\'utilizzatore', err);
      }
    });

    this.authService.getUserTarga().subscribe({
      next: (data) => {
        this.targa = data.targa;
      },
      error: (err) => {
        console.error('Errore nel recupero della targa dell\'utilizzatore', err);
      }
    });

    this.authService.getUserEmail().subscribe({
      next: (data) => {
        this.emailUtilizzatore = data.email;
      },
      error: (err) => {
        console.error('Errore nel recupero della email dell\'utilizzatore', err);
      }
    });
  }

  caricaImmagineProfilo() {
    this.authService.getUserProfileImage().subscribe({
    next: (blob) => {
      const objectUrl = URL.createObjectURL(blob);
      this.profileImageUrl = objectUrl;
      this.immagineAggiunta = true;
      this.timestamp = Date.now();
    },
    error: (err) => {
      //console.error('Errore caricamento immagine profilo', err);
      //this.message = `Errore caricamento immagine profilo: ${err.status} - ${err.message}`;
      this.profileImageUrl = null;
    }
  });
  }

  onFileSelected(event: Event) {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files[0]) {
      this.selectedFile = input.files[0];

      const reader = new FileReader();
      reader.onload = e => {
        this.profileImageUrl = reader.result as string;
        this.immagineAggiunta = true; 
        this.salvaImmagine();
      };
      reader.readAsDataURL(this.selectedFile);
    }
  }
  
  //Logout
  logout() {
    this.authService.clearUser();
    this.isRegistered = false;
    this.email = '';
    this.password = '';
    this.confirmPassword = '';
    this.nome = '';
    this.cogn = '';
    this.citta = '';
    this.via = '';
    this.cap = '';
    this.codiceFiscale = '';
    this.piva = '';
    this.ragioneSociale = '';
    this.nickname = '';
    this.router.navigate(['/login']);
  }

  goToImpostazioni() {
    this.isImpostazioniActive = true;
    this.isParcheggiActive = false;
    this.router.navigate(['/user/impostazioni']);
  }

  goToParcheggi() {
    this.isImpostazioniActive = false;
    this.isParcheggiActive = true;
    this.router.navigate(['/user/personal-area-user']);
  }

  apriFilePicker() {
    this.fileInput.nativeElement.click();
  }

  salvaImmagine() {
    if (!this.selectedFile) return;

    this.authService.uploadUserProfileImage(this.selectedFile).subscribe({
      next: (response) => {
        //this.message = 'Immagine profilo aggiornata con successo!';
        this.selectedFile = null;

        const userData = JSON.parse(localStorage.getItem('user') || '{}');
        userData.image = response.filename;
        localStorage.setItem('user', JSON.stringify(userData));

        //this.caricaImmagineProfilo(); 
      },
      error: (err) => {
        console.error('Errore upload immagine profilo', err);
        this.message = `Errore durante il salvataggio: ${err.status} - ${err.message}`;
      }
    });
  }

  eliminaAccount() {
    if (confirm('Sei sicuro di voler eliminare il tuo account? Questa azione è irreversibile.')) {
      this.authService.deleteUserAccount().subscribe({
        next: () => {
          alert('Account eliminato con successo.');
          this.logout(); 
        },
        error: (err) => {
          console.error('Errore eliminazione account', err);
          alert('Errore durante l\'eliminazione dell\'account. Riprova più tardi.');
        }
      });
    }
  }

  get combinedZoom(): number {
    return this.zoomIn / this.zoomOut;
  }

  validatePassword(password: string) {
    this.isLengthValid = password.length >= 8;
    this.hasNumberOrSymbol = /[\d\W]/.test(password); 
    this.hasUppercase = /[A-Z]/.test(password);
  }

  closePopupPassword() {
    this.showEditPassword = false;
    this.newPassword = '';
    this.confirmPassword = '';
  }

  // Apri popup password
  openEditPasswordPopup() {
    console.log('openEditPasswordPopup called');
    this.newPassword = '';
    this.showEditPassword = true;
  }

  // Chiudi popup password
  closeEditPasswordPopup() {
    this.showEditPassword = false;
    this.newPassword = '';
  }

  // Salva nuova password (simile)
  saveNewPassword() {
    const trimmed = this.newPassword.trim();
    if (!trimmed) return;

    this.authService.updateUserPassword(trimmed).subscribe({
      next: () => {
        this.message = 'Password aggiornata con successo!';
        this.closeEditPasswordPopup();
      },
      error: (err) => {
        console.error('Errore aggiornamento password', err);
        this.message = `Errore aggiornamento password: ${err.message || err}`;
      }
    });
  }

  // Apri popup nickname
  openEditCarTypePopup() {
    console.log('openEditCarTypePopup called');
    this.newCarType = this.carTypeUtilizzatore;
    this.showEditCarType = true;
  }

  // Chiudi popup nickname
  closeEditCarTypePopup() {
    this.showEditCarType = false;
    this.newCarType = '';
  }

  // Salva nickname nuovo (qui chiami il servizio)
  saveNewCarType() {
    const trimmed = this.newCarType.trim();
    if (!trimmed) return;

    this.authService.updateUserCarType(trimmed).subscribe({
      next: () => {
        this.carTypeUtilizzatore = trimmed;
        this.message = 'Tipo auto aggiornato con successo!';
        this.closeEditCarTypePopup();
      },
      error: (err) => {
        console.error('Errore aggiornamento tipo auto', err);
        this.message = `Errore aggiornamento tipo auto: ${err.message || err}`;
      }
    });
  }

  // Apri popup targa
  openEditTargaPopup() {
    console.log('openEditTargaPopup called');
    this.newTarga = this.targaUtilizzatore;
    this.showEditTarga = true;
  }

  // Chiudi popup targa
  closeEditTargaPopup() {
    this.showEditTarga = false;
    this.newTarga = '';
  }

  // Salva targa nuova (qui chiami il servizio)
  saveNewTarga() {
    const trimmed = this.newTarga.trim();
    if (!trimmed) return;

    this.authService.updateUserTarga(trimmed).subscribe({
      next: () => {
        this.targaUtilizzatore = trimmed;
        this.message = 'Targa aggiornata con successo!';
        this.closeEditTargaPopup();
      },
      error: (err) => {
        console.error('Errore aggiornamento targa', err);
        this.message = `Errore aggiornamento targa: ${err.message || err}`;
      }
    });
  }
}