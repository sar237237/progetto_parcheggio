import { Component, OnInit, Inject, EventEmitter, Output, Renderer2, PLATFORM_ID, ViewChild, ElementRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { isPlatformBrowser } from '@angular/common';
import { AuthService } from '../../../services/auth.service'; 
import { Router } from '@angular/router';
import { FormsModule } from '@angular/forms'; 

@Component({
  selector: 'app-impostazioni-manager',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './impostazioni-manager.html',
  styleUrls: ['./impostazioni-manager.css']
})
export class ImpostazioniManager implements OnInit {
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

  // Flag per indicare se la registrazione è avvenuta con successo
  isRegistered = true;

  nomeGestore = '';
  cognomeGestore = '';
  nicknameGestore = '';

  immagineAggiunta = false;

  // Popup nickname
  showEditNickname = false;
  newNickname = '';
  nicknameInputFocused = false;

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
    this.loadManagerData();
    this.loadManagerIndirizzo();
    //this.loadManagerDatiFiscali();
    this.loadManagerEmail();  
    this.caricaImmagineProfilo();  
  }

  loadManagerData() {
    this.authService.getManagerNome().subscribe({
      next: (data) => {
        this.nomeGestore = data.nome;
      },
      error: (err) => {
        console.error('Errore nel recupero del nome del gestore', err);
      }
    });

    this.authService.getManagerCognome().subscribe({
      next: (data) => {
        this.cognomeGestore = data.cogn;
      },
      error: (err) => {
        console.error('Errore nel recupero del cognome del gestore', err);
      }
    });

    this.authService.getManagerNickname().subscribe({
      next: (data) => {
        this.nicknameGestore = data.nick;
      },
      error: (err) => {
        console.error('Errore nel recupero del nickname del gestore', err);
      }
    });
  }

  loadManagerIndirizzo() {
    this.authService.getManagerIndirizzo().subscribe({
      next: (data) => {
        this.via = data.indirizzo;
        this.citta = data.citta;
        this.cap = data.cap;
      },
      error: (err) => {
        console.error('Errore nel recupero indirizzo del gestore', err);
      }
    });
  }

  loadManagerDatiFiscali() {
    this.authService.getManagerDatiFiscali().subscribe({
      next: (data) => {
        this.codiceFiscale = data.codice_fiscale;
        this.ragioneSociale = data.ragione_sociale;
        this.piva = data.partita_iva;
      },
      error: (err) => {
        console.error('Errore nel recupero dati fiscali', err);
      }
    });
  }

  loadManagerEmail() {
    const managerData = this.authService.getCurrentManagerData();
    if (managerData && managerData.email) {
      this.email = managerData.email;
    } else {
      this.email = '';
    }
  }

  caricaImmagineProfilo() {
    this.authService.getManagerProfileImage().subscribe({
    next: (blob) => {
      const objectUrl = URL.createObjectURL(blob);
      this.profileImageUrl = objectUrl;
      this.immagineAggiunta = true;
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
    this.authService.clearManager();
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
    this.router.navigate(['/manager/impostazioni']);
  }

  goToParcheggi() {
    this.isImpostazioniActive = false;
    this.isParcheggiActive = true;
    this.router.navigate(['/manager/personal-area-manager']);
  }

  apriFilePicker() {
    this.fileInput.nativeElement.click();
  }

  salvaImmagine() {
    if (!this.selectedFile) return;

    this.authService.uploadManagerProfileImage(this.selectedFile).subscribe({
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

  // Apri popup nickname
  openEditNicknamePopup() {
    console.log('openEditNicknamePopup called');
    this.newNickname = this.nicknameGestore;
    this.showEditNickname = true;
  }

  // Chiudi popup nickname
  closeEditNicknamePopup() {
    this.showEditNickname = false;
    this.newNickname = '';
  }

  // Salva nickname nuovo (qui chiami il servizio)
  saveNewNickname() {
    const trimmed = this.newNickname.trim();
    if (!trimmed) return;

    this.authService.updateManagerNickname(trimmed).subscribe({
      next: () => {
        this.nicknameGestore = trimmed;
        this.message = 'Nickname aggiornato con successo!';
        this.closeEditNicknamePopup();
      },
      error: (err) => {
        console.error('Errore aggiornamento nickname', err);
        this.message = `Errore aggiornamento nickname: ${err.message || err}`;
      }
    });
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

    this.authService.updateManagerPassword(trimmed).subscribe({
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

  eliminaAccount() {
    if (confirm('Sei sicuro di voler eliminare il tuo account? Questa azione è irreversibile.')) {
      this.authService.deleteManagerAccount().subscribe({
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
}