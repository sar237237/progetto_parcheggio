import { Component, EventEmitter, Output, Renderer2, OnInit, ViewChild, ElementRef } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { Inject, PLATFORM_ID, isDevMode } from '@angular/core';
import { isPlatformBrowser } from '@angular/common';
import { CommonModule } from '@angular/common';
import { AuthService } from '../../../services/auth.service';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';

interface ComuneData {
  provincia: string;
  comuni: string[];
}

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
  selector: 'app-creazione-parcheggio',
  standalone: true,
  imports: [CommonModule, FormsModule],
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

  provinceList: string[] = [];
  selectedProvincia: string = '';
  cittaList: string[] = [];
  selectedCitta: string = '';

  comuniPerProvincia: ComuneData[] = [];

  numPostiStandard: number = 0;
  numPostiCoperti: number = 0;

  civico: string = '';

  isEditMode = false;        
  parcheggioId!: number;

  parcheggioSelezionato: Parcheggio | null = null;

  indirizzoCompleto: string = '';

  constructor(private router: Router, private renderer: Renderer2, @Inject(PLATFORM_ID) private platformId: Object,
    private authService: AuthService, private http: HttpClient, private route: ActivatedRoute) {
      if (isPlatformBrowser(this.platformId)) {
        // this.currentTheme = document.body.classList.contains('dark-theme') ? 'night' : 'day';
        }
      }

  ngOnInit() {
    this.isRegistered = true;
    this.loadManagerData();
    this.loadProvince();
    this.loadComuni(); 

    const state = history.state?.parcheggio;
    if (state?.id) {
      this.isEditMode = true;
      this.parcheggioId = state.id; 
      this.indirizzoCompleto = state.ind;
      this.cap = state.cap;
      this.selectedCitta = state.citta;
      this.selectedProvincia = state.prov;
      this.numPostiStandard = state.par_standard;
      this.numPostiCoperti = state.par_coperto;
      this.activeTab = state.tip_auto;
      this.caricaImmagineProtetta(state.id);
    }

    this.route.queryParams.subscribe(params => {
      const id = +params['id'];  
      if (id) {
        this.parcheggioId = id;
        this.isEditMode = true;
        this.caricaDatiParcheggio(id);
        this.caricaImmagineProtetta(id);
      }
    });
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
    if (!this.selectedFile) {
      alert("Seleziona un'immagine");
      return;
    }

    const formData = new FormData();

    const numStandard = +(document.querySelector('.parking-column-standard .riga1 .parking-input') as HTMLInputElement).value || 0;
    const numCoperti = +(document.querySelector('.parking-column-parking .riga2 .parking-input') as HTMLInputElement).value || 0;

    const fasceStandard = Array.from(document.querySelectorAll('.parking-column-standard .fascia-riga')).map((riga: any) => ({
      attiva: riga.querySelector('input[type="checkbox"]').checked,
      prezzo: riga.querySelector('input[type="number"]').value
    }));
    const tariffaStandard = fasceStandard.find(f => f.attiva && f.prezzo !== '')?.prezzo || '0';

    const fasceCoperte = Array.from(document.querySelectorAll('.parking-column-parking .fascia-riga')).map((riga: any) => ({
      attiva: riga.querySelector('input[type="checkbox"]').checked,
      prezzo: riga.querySelector('input[type="number"]').value
    }));
    const tariffaCoperto = fasceCoperte.find(f => f.attiva && f.prezzo !== '')?.prezzo || '0';

    formData.append('ind', this.indirizzoCompleto);

    formData.append('cap', this.cap);
    formData.append('citta', this.selectedCitta || this.citta);
    formData.append('prov', this.selectedProvincia);
    formData.append('par_standard', numStandard.toString());
    formData.append('par_coperto', numCoperti.toString());  // deve essere un int, non boolean!
    formData.append('tar_standard', tariffaStandard);
    formData.append('tar_coperto', tariffaCoperto);
    formData.append('tip_auto', this.activeTab);
    formData.append('foto', this.selectedFile);

    this.authService.createParcheggio(formData).subscribe({
      next: res => {
        console.log('Parcheggio registrato', res);
        alert("Parcheggio creato con successo");
        this.router.navigate(['/manager/personal-area-manager']);
      },
      error: err => {
        console.error('Errore registrazione parcheggio', err);
        alert("Errore nella registrazione del parcheggio");
      }
    });
  }

  selectVehicleType(type: 'suv' | 'utilitaria') {
    this.activeTab = type;
  }

  loadProvince() {
    this.http.get<string[]>('assets/data/province.json').subscribe({
      next: (data) => {
        this.provinceList = data;
      },
      error: (err) => {
        console.error('Errore caricamento province', err);
      }
    });
  }

  loadComuni() {
    this.http.get<ComuneData[]>('assets/data/comuni.json').subscribe({
      next: (data) => {
        this.comuniPerProvincia = data;
      },
      error: (err) => {
        console.error('Errore caricamento comuni', err);
      }
    });
  }

  onProvinciaChange() {
    const provincia = this.selectedProvincia;
    const trovata = this.comuniPerProvincia.find(c => c.provincia === provincia);
    this.cittaList = trovata ? trovata.comuni : [];
    this.selectedCitta = '';
  }

  caricaDatiParcheggio(id: number) {
    this.authService.getParcheggioById(id).subscribe({
      next: (parcheggio) => {
        this.indirizzoCompleto = parcheggio.indirizzoCompleto;
        this.cap = parcheggio.cap;
        this.selectedCitta = parcheggio.citta;
        this.selectedProvincia = parcheggio.provincia;
        this.numPostiStandard = parcheggio.par_standard;
        this.numPostiCoperti = parcheggio.par_coperto;
        this.activeTab = parcheggio.tip_auto;
        
        if (parcheggio.foto) {
          if (parcheggio.foto.startsWith('http') || parcheggio.foto.startsWith('data:')) {
            this.profileImageUrl = parcheggio.foto;
          } else {
            this.caricaImmagineProtetta(parcheggio.id);
          }
        } else {
          this.profileImageUrl = null;
        }
      },
      error: (err) => {
        console.error('Errore nel caricamento dati del parcheggio', err);
      }
    });
  }

  salvaParcheggio() {
    this.isEditMode ? this.modificaParcheggio()
                    : this.aggiungiParcheggio();
  }

  modificaParcheggio() {
    const formData = new FormData();

    formData.append('ind', this.indirizzoCompleto);
    formData.append('cap',  this.cap);
    formData.append('citta', this.selectedCitta || this.citta);
    formData.append('prov',  this.selectedProvincia);
    formData.append('par_standard',  this.numPostiStandard.toString());
    formData.append('par_coperto',   this.numPostiCoperti.toString());
    formData.append('tar_standard',  this.getTariffaStandard());
    formData.append('tar_coperto',   this.getTariffaCoperto());
    formData.append('tip_auto',      this.activeTab);

    if (this.selectedFile) {
      formData.append('foto', this.selectedFile);
    }

    this.authService.updateParcheggio(this.parcheggioId, formData)
      .subscribe({
        next: () => {
          alert('Parcheggio aggiornato con successo');
          this.router.navigate(['/manager/personal-area-manager']);
        },
        error: err => console.error('Errore update parcheggio', err)
      });
  }

  getTariffaStandard(): string {
    const fasceStandard = Array.from(document.querySelectorAll('.parking-column-standard .fascia-riga')).map((riga: any) => ({
      attiva: riga.querySelector('input[type="checkbox"]').checked,
      prezzo: riga.querySelector('input[type="number"]').value
    }));
    return fasceStandard.find(f => f.attiva && f.prezzo !== '')?.prezzo || '0';
  }

  getTariffaCoperto(): string {
    const fasceCoperte = Array.from(document.querySelectorAll('.parking-column-parking .fascia-riga')).map((riga: any) => ({
      attiva: riga.querySelector('input[type="checkbox"]').checked,
      prezzo: riga.querySelector('input[type="number"]').value
    }));
    return fasceCoperte.find(f => f.attiva && f.prezzo !== '')?.prezzo || '0';
  }

  caricaImmagineProtetta(id: number) {
    const token = localStorage.getItem('access_token');
    const url = `http://localhost:5001/api/${id}/foto`;

    const headers = {
      Authorization: `Bearer ${token}`
    };

    this.http.get(url, { headers, responseType: 'blob' }).subscribe({
      next: blob => {
        const reader = new FileReader();
        reader.onload = () => {
          this.profileImageUrl = reader.result as string;
        };
        reader.readAsDataURL(blob);
      },
      error: err => {
        console.error('Errore nel caricamento immagine protetta', err);
      }
    });
  }

  selezionaParcheggio(parcheggio: Parcheggio) {
    this.parcheggioSelezionato = parcheggio;
  }
}