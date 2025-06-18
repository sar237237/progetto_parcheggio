import { Component } from '@angular/core';
import { RouterModule, Router } from '@angular/router';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-register-selection-page',
  standalone: true,
  imports: [RouterModule, CommonModule],
  templateUrl: './register-selection-page.html',
  styleUrls: ['./register-selection-page.css']
})
export class RegisterSelectionPage {
  selectedOption: 'manager' | 'user' | null = null;

  constructor(private router: Router) {}

  // Metodo per impostare l'opzione selezionata in base all'input dell'utente
  selectOption(option: 'manager' | 'user') {
    this.selectedOption = option;
  }

  // Metodo chiamato per procedere alla pagina di registrazione corrispondente all'opzione selezionata
  prosegui() {
    if (this.selectedOption === 'manager') {
      this.router.navigate(['/register-manager']);
    } else if (this.selectedOption === 'user') {
      this.router.navigate(['/register-user']);
    }
  }
}
