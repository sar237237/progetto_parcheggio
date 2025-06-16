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

  recoverPassword() {
    const users = this.authService.getRegisteredUsers();
    const user = users.find(u => u.email === this.recoveryEmail);

    if (user) {
      this.message = 'Email trovata! Riceverai le istruzioni per il reset.';
    } else {
      this.message = 'Email non trovata. Riprova.';
    }
  }

  goToLogin() {
    this.router.navigate(['/login']);
  }
}
