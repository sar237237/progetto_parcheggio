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
  
  constructor(private router: Router, private authService: AuthService, private renderer: Renderer2, @Inject(PLATFORM_ID) private platformId: Object) {
  if (isPlatformBrowser(this.platformId)) {
     // this.currentTheme = document.body.classList.contains('dark-theme') ? 'night' : 'day';
     }
    }

  goHome() {
    console.log('Navigazione home...');
    this.router.navigate(['/']);
  }

  goToLogin() {
    if (this.authService.isLoggedIn) {
      const userType = this.authService.getUserType(); 
      if (userType === 'user') {
        this.router.navigate(['/user']);
      } else if (userType === 'manager') {
        this.router.navigate(['/manager']);
      }
    } else {
      this.router.navigate(['/login']);
    }
  }

  goToRegisterUser() {
    this.router.navigate(['/register-user']);
  }

  goToRegisterManager() {
    this.router.navigate(['/register-manager']);
  }

  goToRegisterSelection() {
    this.router.navigate(['/register']);
  }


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

  onSelect(tab: 'login' | 'register') {
    this.activeTab = tab;
    if (tab === 'login') {
      this.goToLogin();
    } else if (tab === 'register') {
      this.goToRegisterSelection();
    }
  }

  setTheme(theme: 'day' | 'night') {
    this.currentTheme = theme;
    const body = document.body;
    if (theme === 'day') {
      this.renderer.removeClass(body, 'dark-theme');
    } else {
      this.renderer.addClass(body, 'dark-theme');
    }
  }
}
