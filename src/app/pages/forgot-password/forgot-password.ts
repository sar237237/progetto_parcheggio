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
  newPassword = '';
  confirmPassword = '';
  message = '';
  passwordResetStep = false;

  constructor(private authService: AuthService, private router: Router) {}

  // Metodo per la nuova password
  recoverPassword() {
    this.message = 'Inserisci la nuova password';
    this.passwordResetStep = true;
  }

  // Metodo per tornare alla pagina di login  
  goToLogin() {
    this.router.navigate(['/login']);
  }

  // Metodo per validare e resettare la password dell'utente
  resetPassword() {
    const password = this.newPassword;

    const hasMinLength = password.length >= 8;
    const hasUppercase = /[A-Z]/.test(password);
    const hasNumberOrSymbol = /[\d\W]/.test(password);

    if (!hasMinLength || !hasUppercase || !hasNumberOrSymbol) {
      this.message = 'La password deve avere almeno 8 caratteri, una lettera maiuscola e un numero o simbolo.';
      return;
    }

    if (this.newPassword !== this.confirmPassword) {
      this.message = 'Le password non coincidono.';
      return;
    }

    const users = this.authService.getRegisteredUsers();
    const index = users.findIndex(u => u.email === this.recoveryEmail);

    if (index !== -1) {
      users[index].password = this.newPassword;
    } else {
      users.push({ email: this.recoveryEmail, password: this.newPassword });
    }

    this.authService.setRegisteredUsers(users);

    this.message = 'Password aggiornata con successo! Ora puoi accedere.';
    this.passwordResetStep = false;
    this.recoveryEmail = '';
    this.newPassword = '';
    this.confirmPassword = '';
  }
}