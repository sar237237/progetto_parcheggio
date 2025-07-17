import { Component, OnInit } from '@angular/core';
import { RouterModule, Router, NavigationEnd } from '@angular/router';
import { HeaderComponent } from './shared/header/header';
import { FooterComponent } from './shared/footer/footer';
import { NgIf } from '@angular/common';
import { AuthService } from './services/auth.service';
import { MatButtonToggleModule } from '@angular/material/button-toggle';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterModule, HeaderComponent, /* FooterComponent, */ NgIf, MatButtonToggleModule],
  templateUrl: './app.html',
  styleUrls: ['./app.css']
})

export class App implements OnInit {
  title = 'parking';
  showPersonalArea = false;
  isHomePage = false;
  showHeader = true;

  constructor(private authService: AuthService, private router: Router) {}

  ngOnInit(): void {
    this.authService.restoreUserFromStorage(); 

    this.router.events.subscribe(event => {
      if (event instanceof NavigationEnd) {
        const url = event.urlAfterRedirects;
        console.log("Current URL:", url); 
        this.isHomePage = (url === '/' || url === '');
        this.showHeader = !(
          url.startsWith('/manager') ||
          url.startsWith('/personal-area-user') ||
          url.startsWith('/impostazioni')
        );
      }
    });
  }

  togglePersonalArea() {
    this.showPersonalArea = !this.showPersonalArea;
  }
}
