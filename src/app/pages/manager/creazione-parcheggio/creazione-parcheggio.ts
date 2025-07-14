import { Component, EventEmitter, Output, Renderer2, OnInit, ViewChild, ElementRef } from '@angular/core';
import { Router } from '@angular/router';
import { Inject, PLATFORM_ID } from '@angular/core';
import { isPlatformBrowser } from '@angular/common';
import { CommonModule } from '@angular/common';
import { AuthService } from '../../../services/auth.service';

@Component({
  selector: 'app-personal-area-manager',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './creazione-parcheggio.html',
  styleUrls: ['./creazione-parcheggio.css']
})
export class CreazioneParcheggio implements OnInit {
  @ViewChild('fileInput') fileInput!: ElementRef<HTMLInputElement>;
  @Output() toggleLogin = new EventEmitter<void>();
  activeTab: 'suv' | 'utilitaria' = 'suv';
  currentTheme: 'day' | 'night' = 'day';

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

  profileImageUrl: string | null = null;
  selectedFile: File | null = null;

  constructor(private router: Router, private renderer: Renderer2, @Inject(PLATFORM_ID) private platformId: Object,
    private authService: AuthService) {
      if (isPlatformBrowser(this.platformId)) {
        // this.currentTheme = document.body.classList.contains('dark-theme') ? 'night' : 'day';
        }
      }

  ngOnInit() {
    this.isRegistered = true;
    this.loadManagerData();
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

  // Cambia il tema dell'app aggiungendo o rimuovendo la classe 'dark-theme' al body
  toggleTheme() {
    const body = document.body;
    if (body.classList.contains('dark-theme')) {
      this.renderer.removeClass(body, 'dark-theme');
      console.log('Tema chiaro attivo');
    } else {
      this.renderer.addClass(body, 'dark-theme');
      console.log('Tema scuro attivo');
    }
  }

  /* Imposta direttamente il tema (day o night) e aggiorna la classe sul body
  setTheme(theme: 'day' | 'night') {
    this.currentTheme = theme;
    const body = document.body;
    if (theme === 'day') {
      this.renderer.removeClass(body, 'dark-theme');
      this.renderer.addClass(body, 'light-theme');
    } else {
      this.renderer.removeClass(body, 'light-theme');
      this.renderer.addClass(body, 'dark-theme');
    }
  } */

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

  onFileSelected(event: Event) {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files.length > 0) {
      this.selectedFile = input.files[0];

      const reader = new FileReader();
      reader.onload = () => {
        this.profileImageUrl = reader.result as string;
      };
      reader.readAsDataURL(this.selectedFile);

      // this.salvaImmagine();
    }
  }

  salvaImmagine() {
    if (!this.selectedFile) return;

    this.authService.uploadParcheggioImage(this.selectedFile).subscribe({
      next: () => {
        console.log('Immagine parcheggio salvata con successo');
      },
      error: (err) => {
        console.error('Errore salvataggio immagine parcheggio', err);
      }
    });
  }

  aggiungiParcheggio(): void {
    console.log('Aggiungi Parcheggio cliccato');
    this.salvaImmagine();
  }

  selectVehicleType(type: 'suv' | 'utilitaria') {
    this.activeTab = type;
  }
}