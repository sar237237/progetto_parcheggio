import { Component, OnInit, OnDestroy } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { AuthService } from '../../services/auth.service'; 
import { Router } from '@angular/router';
import { RouterModule } from '@angular/router';
import { HttpClientModule } from '@angular/common/http';

@Component({
  selector: 'app-login-page',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './login.html',
  styleUrls: ['./login.css']
})

export class LoginPage implements OnInit, OnDestroy {
  intervalId: any;

  email = '';
  password = '';  
  isLoggedIn = false;  
  rememberMe = true;
  showPassword = false;

  registeredUsers: { email: string; password: string }[] = [];

  lastAccessDate: string | null = null;
  errorMessage: string | null = null;
  
  constructor(
    private http: HttpClient,
    private authService: AuthService,
    private router: Router
  ) {}

  ngOnInit() {
    this.authService.restoreUserFromStorage();
    this.loadUsers();
  }

  ngOnDestroy(): void {
    if (this.intervalId) {
      clearInterval(this.intervalId);
    }
  }

  // Carica la lista utenti da AuthService 
  loadUsers() {
    this.registeredUsers = this.authService.getRegisteredUsers();
    if (this.registeredUsers.length === 0) {
      this.http.get<{email: string; password: string}[]>('assets/users.json').subscribe(users => {
        this.registeredUsers = users;
        this.authService.setRegisteredUsers(users);
      });
    }
  }

  // Forza il logout cancellando dati e resetta lo stato di login
  forceLogout() {
    this.isLoggedIn = false;
    this.clearLocalStorage();
    this.authService.clearUser();
    this.email = '';
    this.password = '';
    this.lastAccessDate = null;
  }

  // Metodo di login che chiama il servizio AuthService per autenticare
  login() {
    if (this.email && this.password) {
      this.authService.login(this.email, this.password);
    }
  }

  // Rimuove le informazioni di login salvate in localStorage
  clearLocalStorage() {
    localStorage.removeItem('login-email');
    localStorage.removeItem('login-password');
    localStorage.removeItem('last-login');
  }

  // Abilita o disabilita la visibilità della password nel campo input
  togglePasswordVisibility() {
    this.showPassword = !this.showPassword;
  }

  // Naviga alla pagina di registrazione manager
  switchToRegister() {
    this.router.navigate(['/register-manager']);
  }

  // Naviga alla pagina di login
  goLogin() {
    this.router.navigate(['/login']);
  }

  // Naviga alla pagina di recupero password
  goToForgotPassword() {
    this.router.navigate(['/forgot-password']);
  }
}