import { Component, OnInit, Inject, EventEmitter, Output, Renderer2, PLATFORM_ID, ViewChild, ElementRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { isPlatformBrowser } from '@angular/common';
import { AuthService } from '../../../services/auth.service'; 
import { Router } from '@angular/router';

@Component({
  selector: 'app-impostazioni-manager',
  standalone: true,
  imports: [CommonModule],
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

  constructor(
    private authService: AuthService,
    private router: Router,
    @Inject(PLATFORM_ID) private platformId: Object
  ) {}

  ngOnInit() {
    this.isRegistered = true;
    this.loadManagerData();

    /*const managerData = this.authService.getCurrentManagerData();
    console.log('managerData:', managerData);
    
    if (managerData && managerData.image) {
      this.caricaImmagineProfilo();
    } else {
      console.warn('Immagine non disponibile, salta caricamento');
      this.message = 'Nessuna immagine trovata';
      this.profileImageUrl = this.defaultImage;
    }

    if (managerData) {
      this.nomeGestore = managerData.nome || '';
      this.cognomeGestore = managerData.cognome || '';
      this.nicknameGestore = managerData.nickname || '';
      this.nickname = managerData.nickname || '';
      this.nome = managerData.nome || '';
      this.cogn = managerData.cognome || '';
      this.via = managerData.via || '';
      this.citta = managerData.citta || '';
      this.cap = managerData.cap || '';
      this.codiceFiscale = managerData.codiceFiscale || '';
      this.ragioneSociale = managerData.ragioneSociale || '';
      this.piva = managerData.piva || '';
      this.email = managerData.email || '';
      this.password = '********';
    }*/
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

  caricaImmagineProfilo() {
    this.authService.getManagerProfileImage().subscribe({
    next: (blob) => {
      const objectUrl = URL.createObjectURL(blob);
      this.profileImageUrl = objectUrl;
      this.immagineAggiunta = true;
    },
    error: (err) => {
      console.error('Errore caricamento immagine profilo', err);
      this.message = `Errore caricamento immagine profilo: ${err.status} - ${err.message}`;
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
    this.router.navigate(['/manager/impostazioni']);
  }

  goToParcheggi() {
    this.router.navigate(['/manager/personal-area-manager']); 
  }

  apriFilePicker() {
    this.fileInput.nativeElement.click();
  }

  salvaImmagine() {
    if (!this.selectedFile) return;

    this.authService.uploadManagerProfileImage(this.selectedFile).subscribe({
      next: () => {
        this.message = 'Immagine profilo aggiornata con successo!';
        this.selectedFile = null;
        this.caricaImmagineProfilo(); 
      },
      error: (err) => {
        console.error('Errore upload immagine profilo', err);
        this.message = `Errore durante il salvataggio: ${err.status} - ${err.message}`;
      }
    });
  }
}