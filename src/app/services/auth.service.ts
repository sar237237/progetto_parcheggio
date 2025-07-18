import { Injectable, isDevMode } from '@angular/core'; 
import { BehaviorSubject, Observable } from 'rxjs';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { RegisterPageManager } from '../pages/manager/register-page-manager/register-page-manager';
import { RegisterPageUser } from '../pages/user/register-page-user/register-page-user';
import { PersonalAreaManager } from '../pages/manager/personal-area-manager/personal-area-manager';
import { PersonalAreaUser } from '../pages/user/personal-area-user/personal-area-user';
import { throwError } from 'rxjs';
import { HttpHeaders } from '@angular/common/http';

@Injectable({
  providedIn: 'root'  
})

export class AuthService {  
  private emailSource = new BehaviorSubject<string | null>(null);
  private lastAccessSource = new BehaviorSubject<string | null>(null);
  private baseUrl = 'http://localhost:5001/api';

  currentEmail$ = this.emailSource.asObservable();
  lastAccessDate$ = this.lastAccessSource.asObservable();

  private registeredUsersKey = 'registeredUsers';

  private baseURL = "/login"

  constructor(private http: HttpClient, private router: Router) {
    this.restoreUserFromStorage();
  }

  // Getter per verificare se l'utente è loggato
  get isLoggedIn(): boolean {
    return !!localStorage.getItem('userEmail');;
  }

  // Getter per recuperare l'email attuale memorizzata 
  get currentEmail(): string | null {
    return this.emailSource.value;
  }

  // Imposta l'utente loggato
  setUser(email: string, lastAccess: string) {
    this.emailSource.next(email);
    this.lastAccessSource.next(lastAccess);

    localStorage.setItem('userEmail', email);
    localStorage.setItem('lastAccess', lastAccess);
  }

  // Pulisce i dati utente
  clearUser() {
    this.emailSource.next(null);
    this.lastAccessSource.next(null);

    localStorage.removeItem('userEmail');
    localStorage.removeItem('lastAccess');
    localStorage.removeItem('user');  
    localStorage.removeItem('userType');
  }

  // Pulisce i dati gestore
  clearManager() {
    this.emailSource.next(null);
    this.lastAccessSource.next(null);

    localStorage.removeItem('userEmail');
    localStorage.removeItem('lastAccess');
    localStorage.removeItem('user');  
    localStorage.removeItem('userType');
  }

  // Ripristina dati utente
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

  // Recupera lista di utenti registrati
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

  // Salva lista utenti registrati
  setRegisteredUsers(users: { email: string; password: string }[]) {
    localStorage.setItem(this.registeredUsersKey, JSON.stringify(users));
  }

  // Recupera il tipo utente (user o manager)
  getUserType(): 'user' | 'manager' | null {
    return localStorage.getItem('userType') as 'user' | 'manager' | null;
  }
 
  // Metodo di login
  login(email: string, password: string): void {
    isDevMode();
    this.http.post<any>(!isDevMode() ? 'http://localhost:5001/api/login' : 'api/login', { email, password }).subscribe(
      response => {
        console.log(response)
        if (response.status === 'success') {
          // Salva dati utente nel localStorage
          const token = response.access_token;
          localStorage.setItem('access_token', token);
          localStorage.setItem('userEmail', email);
          localStorage.setItem('lastAccess', new Date().toISOString());
          
          const userType = response.role === 'gestore' ? 'manager' : 'user';
          localStorage.setItem('userType', response.role === 'gestore' ? 'manager' : 'user');

          const userData = { id: response.id, email: email, role: response.role, image: response.image, nickname: response.nick };
          localStorage.setItem('user', JSON.stringify(userData));

          // Aggiorna lo stato nell'app
          this.emailSource.next(email);
          this.lastAccessSource.next(new Date().toISOString());

          // Reindirizzamento in base al ruolo
          if (response.role === 'gestore') {
            this.router.navigate(['/manager/personal-area-manager']);
          } else if (response.role === 'utilizzatore') {
            this.router.navigate(['/personal-area-user']);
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

  // Metodo di registrazione per gli utilizzatori
  registerUser(userData: {
    nome: string;
    cogn: string;
    email: string;
    passw: string;
    targa: string;
    tip_auto: string;
    //ch_gest: string;
    //ind: string;
    //cap: string;
    //citta: string;
  }) {
    const url = !isDevMode() ? 'http://localhost:5001/api/utilizzatori' : '/api/utilizzatori';

    return this.http.post<any>(url, userData);
  }

  // Metodo di registrazione per i gestori
  registerManager(managerData: {
    nome: string;
    cogn: string;
    email: string;
    rag_soc: string;
    p_iva: string;
    cod_fis: string;
    nick: string;
    ind: string;
    cap: string;
    citta: string;
    passw: string;
  }) {
    const url = !isDevMode() ? 'http://localhost:5001/api/gestori' : '/api/gestori';

    return this.http.post<any>(url, managerData);
  }

  getCities() {
    const url = !isDevMode() ? 'http://localhost:5001/api/elencocitta' : '/api/elencocitta';
    return this.http.get<{ citta: string[] }>(url);
  }

  getManagersByCity(city: string) {
    const encodedCity = encodeURIComponent(city.trim());
    const url = `http://localhost:5001/api/listagest/${encodedCity}`;
    return this.http.get<{ gestori: any[] }>(url);
  }

  getToken(): string | null {
    return localStorage.getItem('access_token');
  }

  getCurrentManagerData(): any | null {
    const userJson = localStorage.getItem('user');
    if (!userJson) return null;
    try {
      const userData = JSON.parse(userJson);
      if (userData.role === 'gestore') {
        return userData;
      }
      return null;
    } catch {
      return null;
    }
  }
  
  getCurrentUserData(): any | null {
    const userJson = localStorage.getItem('user');
    if (!userJson) return null;
    try {
      const userData = JSON.parse(userJson);
      if (userData.role === 'utilizzatore' || userData.role === 'user') {
        return userData;
      }
      return null;
    } catch {
      return null;
    }
  }

  getManagerNome() {
    const url = !isDevMode() ? 'http://localhost:5001/api/getname' : '/api/getname';
    const token = this.getToken();

    const headers = token
      ? { headers: { Authorization: `Bearer ${token}` } }
      : {};

    return this.http.get<{ nome: string }>(url, headers);
  }

  getManagerCognome() {
    const url = !isDevMode() ? 'http://localhost:5001/api/getcogn' : '/api/getcogn';
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};

    return this.http.get<{ cogn: string }>(url, headers);
  }

  getManagerNickname() {
    /*const managerData = this.getCurrentManagerData();
    if (!managerData || !managerData.id) {
      return throwError(() => new Error('ID gestore non disponibile'));
    }*/

    const url = !isDevMode() ? `http://localhost:5001/api/getnick` : `/api/getnick`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    return this.http.get<{ nick: string }>(url, headers);
  }

  getManagerIndirizzo() {
    const url = !isDevMode() ? 'http://localhost:5001/api/getindirizzo' : '/api/getindirizzo';
    const token = this.getToken();
    let headers = new HttpHeaders();
    if (token) {
      headers = headers.set('Authorization', `Bearer ${token}`);
    }
    return this.http.get<{ indirizzo: string; citta: string; cap: string }>(url, { headers });
  }

  getManagerDatiFiscali() {
    const url = !isDevMode() ? 'http://localhost:5001/api/datifiscali' : '/api/datifiscali';
    const token = this.getToken();

    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};

    return this.http.get<{ codice_fiscale: string; ragione_sociale: string; partita_iva: string }>(url, headers);
  }

  getManagerProfileImage() {
    const managerData = this.getCurrentManagerData();
    const filename = managerData?.image;

    if (!filename) {
      return this.http.get('assets/immagine-gestore.svg', { responseType: 'blob' });
    }

    const url = !isDevMode() ? `http://localhost:5001/api/image` : `/api/image`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    return this.http.get(url, { ...headers, responseType: 'blob' });
  }

  getUserProfileImage() {
    const userData = this.getCurrentUserData();
    const filename = userData?.image;

    if (!filename) {
      return this.http.get('assets/immagine-gestore.svg', { responseType: 'blob' });
    }

    const url = !isDevMode() ? `http://localhost:5001/api/getimgut` : `/api/getimgut`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    return this.http.get(url, { ...headers, responseType: 'blob' });
  }

  uploadManagerProfileImage(file: File) {
    const url = !isDevMode() ? 'http://localhost:5001/api/uploads' : '/api/uploads';
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const formData = new FormData();
    formData.append('image', file);

    const managerData = this.getCurrentManagerData();
    if (managerData && managerData.id) {
      formData.append('ID', managerData.id.toString());
    } /*else {
      console.warn('ID gestore non disponibile');
    }*/

    //return this.http.post(url, formData, headers);
    return this.http.post<{ filename: string }>(url, formData, headers);
  }

  uploadUserProfileImage(file: File) {
    const url = isDevMode() ? 'http://localhost:5001/api/uploadsut' : '/api/uploadsut';
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const formData = new FormData();
    formData.append('image', file);

    const userData = this.getCurrentUserData();
    if (userData && userData.id) {
      formData.append('ID', userData.id.toString());
    } /*else {
      console.warn('ID gestore non disponibile');
    }*/

    //return this.http.post(url, formData, headers);
    return this.http.post<{ filename: string }>(url, formData, headers);
  }

  updateManagerNickname(newNickname: string) {
    /*const managerData = this.getCurrentManagerData();
    if (!managerData || !managerData.id) {
      console.error('ID gestore non disponibile');
      return throwError(() => new Error('ID gestore non disponibile'));
    }*/

    const url = !isDevMode() ? `http://localhost:5001/api/cambionick` : `/api/cambionick`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const body = { nick: newNickname };

    return this.http.put(url, body, headers);
  }

  updateManagerPassword(newPassword: string) {
    /*const managerData = this.getCurrentManagerData();
    if (!managerData?.id) {
      return throwError(() => new Error('ID gestore non disponibile'));
    }*/

    const url = isDevMode() ? `http://localhost:5001/api/gestore/password` : `/api/gestore/password`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const body = { passw: newPassword };

    return this.http.put(url, body, headers);
  }

  updateUserPassword(newPassword: string) {
    /*const managerData = this.getCurrentManagerData();
    if (!managerData?.id) {
      return throwError(() => new Error('ID gestore non disponibile'));
    }*/

    const url = isDevMode() ? `http://localhost:5001/api/updatepasswordut` : `/api/updatepasswordut`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const body = { passw: newPassword };

    return this.http.put(url, body, headers);
  }

  updateUserCarType(newCarType: string) {
    /*const managerData = this.getCurrentManagerData();
    if (!managerData?.id) {
      return throwError(() => new Error('ID gestore non disponibile'));
    }*/

    const url = isDevMode() ? `http://localhost:5001/api/gestore/password` : `/api/gestore/password`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const body = { tip_auto: newCarType };

    return this.http.put(url, body, headers);
  }

  updateUserTarga(newTarga: string) {
    /*const managerData = this.getCurrentManagerData();
    if (!managerData?.id) {
      return throwError(() => new Error('ID gestore non disponibile'));
    }*/

    const url = isDevMode() ? `http://localhost:5001/api/targaupdate` : `/api/targaupdate`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const body = { targa: newTarga };

    return this.http.put(url, body, headers);
  }

  //Elimina account del gestore
  deleteManagerAccount() {
    const managerData = this.getCurrentManagerData();
    if (!managerData || !managerData.id) {
      console.error('ID gestore non disponibile');
      return throwError(() => new Error('ID gestore non disponibile'));
    }

    const url = isDevMode() ? `http://localhost:5001/api/cancellagestore/${managerData.id}` : `/api/cancellagestore/${managerData.id}`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};

    return this.http.delete(url, headers);
  }

  deleteUserAccount() {
    const userData = this.getCurrentUserData();
    if (!userData || !userData.id) {
      console.error('ID utente non disponibile');
      return throwError(() => new Error('ID utente non disponibile'));
    }

    const url = isDevMode() ? `http://localhost:5001/api/cancellautilizzatore/${userData.id}` : `/api/cancellautilizzatore/${userData.id}`;
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};

    return this.http.delete(url, headers);
  }

  //Salvataggio immagine parcheggio
  uploadParcheggioImage(file: File) {
    const url = !isDevMode() ? 'http://localhost:5001/api/uploads-parcheggio' : '/api/uploads-parcheggio';
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const formData = new FormData();
    formData.append('image', file);

    const managerData = this.getCurrentManagerData();
    if (managerData && managerData.id) {
      formData.append('ID', managerData.id.toString());
    }

    return this.http.post<{ filename: string }>(url, formData, headers);
  }

  createParcheggio(formData: FormData) {
    const url = isDevMode() ? 'http://localhost:5001/api/newparcheggio' : '/api/newparcheggio';
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    
    return this.http.post(url, formData, headers);
  }

  getProvince(): Observable<{province: {provincia: string}[]}> {
    return this.http.get<{province: {provincia: string}[]}>(`${this.baseUrl}/province`);
  }

  getCitta(provincia: string): Observable<{citta: string[]}> {
    return this.http.get<{citta: string[]}>(`${this.baseUrl}/citta?provincia=${provincia}`);
  }

  getParcheggiGestore() {
    const token = this.getToken();
    console.log('Token inviato per lista parcheggi:', token);
  
    return this.http.get<any>('http://localhost:5001/api/listaparcheggi', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    });
  }

  getParcheggioById(id: number) {
    const token = this.getToken();
    return this.http.get<any>(`http://localhost:5001/api/parcheggio/${id}`, {
      headers: { Authorization: `Bearer ${token}` }
    });
  }

  updateParcheggio(id: number, formData: FormData) {
    const token = this.getToken();
    return this.http.put(
      `http://localhost:5001/api/modificaparcheggio/${id}`,
      formData,
      { headers: { Authorization: `Bearer ${token}` } }
    );
  }

  getUserNome() {
    const url = !isDevMode() ? 'http://localhost:5001/api/getnomeut' : '/api/getnomeut';
    const token = this.getToken();

    const headers = token
      ? { headers: { Authorization: `Bearer ${token}` } }
      : {};

    return this.http.get<{ nome: string }>(url, headers);
  }

  getUserCognome() {
    const url = !isDevMode() ? 'http://localhost:5001/api/getcognut' : '/api/getcognut';
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};

    return this.http.get<{ cogn: string }>(url, headers);
  }

  getUserTipoAuto() {
    const url = !isDevMode() ? 'http://localhost:5001/api/getauto' : '/api/getauto';
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};

    return this.http.get<{ tip_auto: string }>(url, headers);
  }

  getUserTarga() {
    const url = !isDevMode() ? 'http://localhost:5001/api/gettarga' : '/api/gettarga';
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};

    return this.http.get<{ targa: string }>(url, headers);
  }

  getUserEmail(){
    const url = !isDevMode() ? 'http://localhost:5001/api/getemail' : '/api/getemail';
    const token = this.getToken();
    const headers = token ? { headers: { Authorization: `Bearer ${token}` } } : {};

    return this.http.get<{ email: string }>(url, headers);
  }
}