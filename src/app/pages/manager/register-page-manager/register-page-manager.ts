import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { AuthService } from '../../../services/auth.service';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

@Component({
  selector: 'app-register-page-manager',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './register-page-manager.html',
  styleUrls: ['./register-page-manager.css']
})
export class RegisterPageManager implements OnInit {
  // Variabili del form di registrazione
  nome = '';
  cognome = '';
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
  showNicknameInfo = false;
  showViaInfo = false;

  // Variabili per mostrare/nascondere le password
  showPassword = false;
  showConfirmPassword = false; 

  // Flag per indicare se la registrazione è avvenuta con successo
  isRegistered = false;

  // Variabili per validare i criteri della password
  isLengthValid = false;
  hasNumberOrSymbol = false;
  hasUppercase = false; 

  // Lista degli utenti registrati
  registeredUsers: { email: string; password: string }[] = [];

  constructor(private authService: AuthService, private router: Router) {}

  // Al caricamento del componente carica la lista degli utenti registrati
  ngOnInit() {
    this.loadUsers();
  }

  // Carica gli utenti registrati dal servizio AuthService
  loadUsers() {
    this.registeredUsers = this.authService.getRegisteredUsers();
  }

  // Controlla i criteri di sicurezza della password
  validatePassword(password: string) {
    this.isLengthValid = password.length >= 8;
    this.hasNumberOrSymbol = /[\d\W]/.test(password); 
    this.hasUppercase = /[A-Z]/.test(password);
  }

  // Funzione chiamata per registrare un nuovo manager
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

    if (this.password.length < 8) {
      alert('La password deve contenere almeno 8 caratteri');
      return;
    }

    // Prepara i dati da inviare al backend
    const managerData = {
      nome: this.nome,
      cogn: this.cognome,
      email: this.email,
      rag_soc: this.ragioneSociale,
      p_iva: this.piva,
      cod_fis: this.codiceFiscale,
      nick: this.nickname,
      ind: 'Via Roma',
      cap: '00000', // se vuoi, rendilo un campo input
      citta: this.citta, // idem, se serve
      passw: this.password
    };

    // Chiamata API per registrazione gestore
    this.authService.registerManager(managerData).subscribe({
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

  // Pulisce i dati e ritorna alla pagina di login
  logout() {
    this.authService.clearUser();
    this.isRegistered = false;
    this.email = '';
    this.password = '';
    this.confirmPassword = '';
    this.router.navigate(['/login']);
  }

  // Torna indietro alla pagina di registrazione principale
  goBack() {
    this.router.navigate(['/register']);
  }
}