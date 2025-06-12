import { Component } from '@angular/core';
import { RouterModule, Router } from '@angular/router';

@Component({
  selector: 'app-register-selection-page',
  standalone: true,
  imports: [RouterModule],
  templateUrl: './register-selection-page.html',
  styleUrls: ['./register-selection-page.css']
})
export class RegisterSelectionPage {
  constructor(private router: Router) {}

  goToUserRegister() {
    this.router.navigate(['/register-user']);
  }

  goToManagerRegister() {
    this.router.navigate(['/register-manager']);
  }
}
