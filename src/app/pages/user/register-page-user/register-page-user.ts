import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { AuthService } from '../../../services/auth.service';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

@Component({
  selector: 'app-register-page-user',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './register-page-user.html',
  styleUrls: ['./register-page-user.css']
})
export class RegisterPageUser implements OnInit {
   // Variabili i dati di input dell'utente
  nome = '';
  cognome = '';
  email = '';
  password = '';
  confirmPassword = '';

  // Variabili per gestire la visualizzazione delle password
  showPassword = false;
  showConfirmPassword = false;

  // Stato della registrazione
  isRegistered = false;

  // Variabili per validazione password
  isLengthValid = false;
  hasNumberOrSymbol = false;
  hasUppercase = false;

  // Altri dati selezionati dall'utente
  selectedCarSize: 'utilitaria' | 'suv' | null = null;
  selectedCity: string = '';

  // Lista degli utenti registrati caricata dal servizio
  registeredUsers: { email: string; password: string }[] = [];

  cities: string[] = [];
  managers: { nick: string; email: string }[] = [];
  selectedManagerEmail: string = '';
  filteredCities: string[] = [];
  typingTimer: any;
  delay = 300;

  constructor(private authService: AuthService, private router: Router) {}

  // Metodo chiamato all'inizializzazione del componente
  ngOnInit() {
    this.loadUsers();
    this.authService.getCities().subscribe({
      next: data => this.cities = data.citta,
      error: err => console.error('Errore caricamento città', err)
    });
  }

  // Carica la lista degli utenti registrati dal servizio di autenticazione
  loadUsers() {
    this.registeredUsers = this.authService.getRegisteredUsers();
  }

  // Mostra/nasconde la password nel campo input
  togglePasswordVisibility() {
    this.showPassword = !this.showPassword;
  }

  // Mostra/nasconde la password di conferma
  toggleConfirmPasswordVisibility() {
    this.showConfirmPassword = !this.showConfirmPassword;
  }

  // Valida la password in base a criteri: lunghezza, presenza di numeri/simboli e lettere maiuscole
  validatePassword(password: string) {
    this.isLengthValid = password.length >= 8;
    this.hasNumberOrSymbol = /[\d\W]/.test(password);
    this.hasUppercase = /[A-Z]/.test(password);
  }

  // Funzione principale per gestire la registrazione dell'utente
  /*register() {
    if (!this.email || !this.password) {
      alert('Inserisci email e password');
      return;
    }

    this.validatePassword(this.password);

    if (!this.isLengthValid || !this.hasNumberOrSymbol || !this.hasUppercase) {
      alert('La password non rispetta tutti i criteri di sicurezza');
      return;
    }

    if (this.password !== this.confirmPassword) {
      alert('Le password non coincidono');
      return;
    }

    if (this.password.length < 8) {
      alert('La password deve contenere almeno 8 caratteri');
      return;
    }

    const emailExists = this.registeredUsers.some(u => u.email === this.email);
    if (emailExists) {
      alert('Questa email è già registrata');
      return;
    }

    const newUser = { email: this.email, password: this.password };
    this.registeredUsers.push(newUser);
    this.authService.setRegisteredUsers(this.registeredUsers);

    this.authService.setUser(this.email, new Date().toISOString());
    this.isRegistered = true;

    this.router.navigate(['/personal-area']);
  }*/

  register() {
    if (!this.email || !this.password) {
      alert('Inserisci email e password');
      return;
    }

    this.validatePassword(this.password);

    if (!this.isLengthValid || !this.hasNumberOrSymbol || !this.hasUppercase) {
      alert('La password non rispetta tutti i criteri di sicurezza');
      return;
    }

    if (this.password !== this.confirmPassword) {
      alert('Le password non coincidono');
      return;
    }

    if (!this.selectedManagerEmail) {
      alert('Seleziona un gestore.');
      return;
    }

    // Prepara i dati da inviare al backend
    const userData = {
      nome: this.nome,
      cogn: this.cognome,
      email: this.email,
      passw: this.password,
      targa: 'AA000AA', // eventualmente rendilo dinamico
      tip_auto: this.selectedCarSize || 'utilitaria',
      ch_gest: this.selectedManagerEmail, // <-- ✅ questa è la parte fondamentale
      ind: 'via fittizia 123',
      cap: '00000',
      citta: this.selectedCity || 'Roma'
    };

    // Chiama il servizio per la registrazione
    this.authService.registerUser(userData).subscribe({
      next: response => {
        alert('Registrazione completata con successo!');
        this.router.navigate(['/login']);
      },
      error: err => {
        if (err.status === 400 && err.error?.message === 'Email già registrata') {
          alert('Questa email è già registrata.');
        } else {
          alert('Errore nella registrazione: ' + (err.error?.message || err.message));
        }
      }
    });
  }

  // Naviga alla pagina di login
  goLogin() {
    this.router.navigate(['/login']);
  }

  // Resetta i dati utente e torna alla pagina login
  logout() {
    this.authService.clearUser();
    this.isRegistered = false;
    this.email = '';
    this.password = '';
    this.confirmPassword = '';
    this.nome = '';
    this.cognome = '';
    this.selectedCarSize = null;
    this.selectedCity = '';
    this.router.navigate(['/login']);
  }

  // Torna alla pagina di registrazione generica
  goBack() {
    this.router.navigate(['/register']);
  }

  onCitySelected(city: string) {
    this.selectedCity = city;
    this.filteredCities = []; // chiude autocomplete

    this.authService.getManagersByCity(city).subscribe({
      next: data => {
        if (data.gestori.length === 0) {
          alert('Nessun gestore disponibile per questa città.');
          this.managers = [];
        } else {
          this.managers = data.gestori.map(g => ({ nick: g.nick, email: g.email }));
        }
      },
      error: err => {
        console.error('Errore caricamento gestori', err);
        this.managers = [];
      }
    });
  }


  onCityInputChange() {
    clearTimeout(this.typingTimer);
    this.typingTimer = setTimeout(() => {
      if (this.selectedCity.length >= 2) {
        this.authService.getCities().subscribe({
          next: data => {
            this.filteredCities = data.citta.filter(c =>
              c.toLowerCase().includes(this.selectedCity.toLowerCase())
            );
          },
          error: err => console.error('Errore nel caricamento città', err)
        });
      }
    }, this.delay);
  }
}
