import { Component, EventEmitter, Output, Renderer2, OnInit } from '@angular/core';
import { Router } from '@angular/router';
import { Inject, PLATFORM_ID } from '@angular/core';
import { isPlatformBrowser } from '@angular/common';
import { CommonModule } from '@angular/common';
import { AuthService } from '../../../services/auth.service';
import { FormsModule } from '@angular/forms';

interface Parcheggio {
  prov: any;
  id: number;
  ind: string;
  cap: string;
  citta: string;
  par_standard: number;
  par_coperto: number;
  tariffa: string;
  tip_auto: string;
  foto: string;
}

@Component({
  selector: 'app-personal-area-manager',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './personal-area-manager.html',
  styleUrls: ['./personal-area-manager.css']
})
export class PersonalAreaManager implements OnInit {
  @Output() toggleLogin = new EventEmitter<void>();
  activeTab: 'login' | 'register' = 'login';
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

  isImpostazioniActive = false;  
  isParcheggiActive = false;

  parcheggi: Parcheggio[] = [];

  filtroIndirizzo: string = '';
  parcheggiFiltrati: Parcheggio[] = [];

  parcheggioSelezionato: Parcheggio | null = null;

  isPrenotazioniActive = true;

  constructor(private router: Router, private renderer: Renderer2, @Inject(PLATFORM_ID) private platformId: Object,
    private authService: AuthService) {
      if (isPlatformBrowser(this.platformId)) {
        // this.currentTheme = document.body.classList.contains('dark-theme') ? 'night' : 'day';
        }
      }

  ngOnInit() {
    this.isRegistered = true;
    this.loadManagerData();
    this.loadParcheggiGestore();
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
    this.isImpostazioniActive = true;
    this.isParcheggiActive = false;
    this.router.navigate(['/manager/impostazioni']);
  }

  goToParcheggi() {
    this.isImpostazioniActive = false;
    this.isParcheggiActive = true;
    this.router.navigate(['/manager/personal-area-user']); 
  }

  aggiungiParcheggio(): void {
    this.router.navigate(['/manager/creazione-parcheggio']);
  }

  loadParcheggiGestore() {
    this.authService.getParcheggiGestore().subscribe({
      next: (response) => {
        this.parcheggi = response.parcheggi;
        this.parcheggiFiltrati = [...this.parcheggi];
      },
      error: (err) => {
        console.error('Errore nel recupero dei parcheggi:', err);
      }
    });
  }

  filtraParcheggi() {
    const filtro = this.filtroIndirizzo.trim().toLowerCase();
    if (!filtro) {
      this.parcheggiFiltrati = [...this.parcheggi];
      return;
    }

    this.parcheggiFiltrati = this.parcheggi.filter(p =>
      p.ind.toLowerCase().includes(filtro) || 
      p.citta.toLowerCase().includes(filtro) || 
      p.prov.toLowerCase().includes(filtro) || 
      p.cap.includes(filtro)
    );
  }

  selezionaParcheggio(parcheggio: Parcheggio) {
    this.parcheggioSelezionato = parcheggio;
  }

  vaiAModificaParcheggio(parcheggio: any) {
    this.router.navigate(['/manager/creazione-parcheggio'], {
      state: { parcheggio }
    });
  }
}