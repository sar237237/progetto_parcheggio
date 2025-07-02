import { Component, EventEmitter, Output, Renderer2 } from '@angular/core';
import { Router } from '@angular/router';
import { RouterModule } from '@angular/router';
import { AuthService } from '../../services/auth.service';
import { Inject, PLATFORM_ID } from '@angular/core';
import { isPlatformBrowser } from '@angular/common';

@Component({
  selector: 'app-header',
  standalone: true,
  imports: [RouterModule],
  templateUrl: './header.html',
  styleUrls: ['./header.css']
})

export class HeaderComponent {
  @Output() toggleLogin = new EventEmitter<void>();
  activeTab: 'login' | 'register' = 'login';
  currentTheme: 'day' | 'night' = 'day'; 
  
  constructor(private router: Router, private authService: AuthService, private renderer: Renderer2, 
    @Inject(PLATFORM_ID) private platformId: Object) {
    if (isPlatformBrowser(this.platformId)) {
        const savedTheme = localStorage.getItem('theme') as 'day' | 'night' | null;
        this.currentTheme = savedTheme ?? 'day';
        this.setTheme(this.currentTheme);
      }
    }

  // Naviga alla home page
  goHome() {
    console.log('Navigazione home...');
    this.router.navigate(['/']);
  }

  // Naviga alla pagina di login
  goToLogin() {
    console.log('Navigazione a /login forzata');
    this.router.navigate(['/login']);
  }

  // Naviga alla pagina di registrazione user
  goToRegisterUser() {
    this.router.navigate(['/register-user']);
  }

  // Naviga alla pagina di registrazione manager
  goToRegisterManager() {
    this.router.navigate(['/register-manager']);
  }

  // Naviga alla pagina di scelta registrazione (user o manager)
  goToRegisterSelection() {
    this.router.navigate(['/register']);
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

  // Cambia il tab attivo (login o registrazione) e naviga di conseguenza
  onSelect(tab: 'login' | 'register') {
    this.activeTab = tab;
    console.log('Tab selezionato:', tab);
    if (tab === 'login') {
      this.goToLogin();
    } else if (tab === 'register') {
      this.goToRegisterSelection();
    }
  }

  // Imposta direttamente il tema (day o night) e aggiorna la classe sul body
  setTheme(theme: 'day' | 'night') {
    this.currentTheme = theme;
    localStorage.setItem('theme', theme); 
    const body = document.body;
    if (theme === 'day') {
      this.renderer.removeClass(body, 'dark-theme');
    } else {
      this.renderer.addClass(body, 'dark-theme');
    }
  }
}
