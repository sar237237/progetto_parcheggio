import { Component, OnInit } from '@angular/core';
import { AuthService } from '../../../services/auth.service';
import { CommonModule } from '@angular/common';
import { Router, RouterLink } from '@angular/router';

@Component({
  selector: 'app-personal-area',
  standalone: true,
  imports: [CommonModule, /*RouterLink*/],
  templateUrl: './personal-area-manager.html',
  styleUrls: ['./personal-area-manager.css']
})

export class PersonalAreaManager implements OnInit {
  userEmail: string | null = null;

  constructor(private authService: AuthService, private router: Router) {}

  ngOnInit(): void {
    this.userEmail = this.authService.currentEmail;
  }

  logout() {
    this.authService.clearUser();
    this.router.navigate(['/login']);
  }
}
