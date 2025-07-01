import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule } from '@angular/router';
import { AuthService } from '../../services/auth.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-forgot-password',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './forgot-password.html',
  styleUrls: ['./forgot-password.css']
})
export class ForgotPassword {
  recoveryEmail = '';
  message = '';

  constructor(private authService: AuthService, private router: Router) {}

  // Metodo per invio link di ripristino
  sendRecoveryEmail() {
    if (!this.recoveryEmail) {
      this.message = 'Inserisci un indirizzo email valido.';
      return;
    }

    // Simulazione invio email - sarà gestito dal backend in futuro
    this.message = 'Se l’email è associata a un account, riceverai un link per il ripristino.';
    this.recoveryEmail = '';
  }

  // Metodo per tornare alla pagina di login  
  goToLogin() {
    this.router.navigate(['/login']);
  }
}