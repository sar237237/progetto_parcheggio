import { Injectable, isDevMode } from '@angular/core'; 
import { BehaviorSubject } from 'rxjs';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { RegisterPageManager } from '../pages/manager/register-page-manager/register-page-manager';
import { RegisterPageUser } from '../pages/user/register-page-user/register-page-user';
import { PersonalAreaManager } from '../pages/manager/personal-area-manager/personal-area-manager';
import { PersonalAreaUser } from '../pages/user/personal-area-user/personal-area-user';

@Injectable({
  providedIn: 'root'  
})

export class AuthService {  
  private emailSource = new BehaviorSubject<string | null>(null);
  private lastAccessSource = new BehaviorSubject<string | null>(null);

  currentEmail$ = this.emailSource.asObservable();
  lastAccessDate$ = this.lastAccessSource.asObservable();

  private registeredUsersKey = 'registeredUsers';

  private baseURL = "/login"

  constructor(private http: HttpClient, private router: Router) {
    this.restoreUserFromStorage();
  }

  get isLoggedIn(): boolean {
    return !!localStorage.getItem('userEmail');;
  }

  get currentEmail(): string | null {
    return this.emailSource.value;
  }

  setUser(email: string, lastAccess: string) {
    this.emailSource.next(email);
    this.lastAccessSource.next(lastAccess);

    localStorage.setItem('userEmail', email);
    localStorage.setItem('lastAccess', lastAccess);
  }

  clearUser() {
    this.emailSource.next(null);
    this.lastAccessSource.next(null);

    localStorage.removeItem('userEmail');
    localStorage.removeItem('lastAccess');
    localStorage.removeItem('user');  
    localStorage.removeItem('userType');
  }

  restoreUserFromStorage() {
    if (typeof window !== 'undefined' && window.localStorage) {
      const email = localStorage.getItem('userEmail');
      const lastAccess = localStorage.getItem('lastAccess');

      if (email && lastAccess) {
        this.emailSource.next(email);
        this.lastAccessSource.next(lastAccess);
      }
    }
  }

  getRegisteredUsers(): { email: string; password: string }[] {
    const usersJson = localStorage.getItem(this.registeredUsersKey);
    if (usersJson) {
      try {
        return JSON.parse(usersJson);
      } catch {
        return [];
      }
    }
    return [];
  }

  setRegisteredUsers(users: { email: string; password: string }[]) {
    localStorage.setItem(this.registeredUsersKey, JSON.stringify(users));
  }

  getUserType(): 'user' | 'manager' | null {
    return localStorage.getItem('userType') as 'user' | 'manager' | null;
  }
 
  login(email: string, password: string): void {
    isDevMode();
    this.http.post<any>(isDevMode() ? 'http://localhost:5001/login' : '/api/login', { email, password }).subscribe(
      response => {
        if (response.status === 'success') {
          // Salva dati utente nel localStorage
          localStorage.setItem('userEmail', email);
          localStorage.setItem('lastAccess', new Date().toISOString());
          localStorage.setItem('user', JSON.stringify(response));
          localStorage.setItem('userType', response.role === 'gestore' ? 'manager' : 'user');

          // Aggiorna lo stato nell'app
          this.emailSource.next(email);
          this.lastAccessSource.next(new Date().toISOString());

          // Reindirizzamento in base al ruolo
          if (response.role === 'gestore') {
            this.router.navigate(['../pages/user/register-page-user/register-page-user']);
          } else if (response.role === 'utilizzatore') {
            this.router.navigate(['../pages/user/register-page-user/register-page-user']);
          } else {
            alert('Ruolo non riconosciuto');
          }
        } else {
          alert('Errore nel login');
        }
      },
      error => {
        alert('Login fallito: ' + (error.error?.message || error.message));
      }
    );
  }
}