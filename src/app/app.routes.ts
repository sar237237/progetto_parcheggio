import { Routes } from '@angular/router';
import { Component } from '@angular/core';
import { HomeComponent } from './pages/home/home';
import { LoginPage } from './pages/login/login';
import { AuthGuard } from './services/auth.guard';
import { RegisterPageManager } from './pages/manager/register-page-manager/register-page-manager';
import { RegisterPageUser } from './pages/user/register-page-user/register-page-user';
import { PersonalAreaManager } from './pages/manager/personal-area-manager/personal-area-manager';
import { PersonalAreaUser } from './pages/user/personal-area-user/personal-area-user';
import { RegisterSelectionPage } from './pages/register-selection-page/register-selection-page';
import { ForgotPassword } from './pages/forgot-password/forgot-password';
import { ImpostazioniManager } from './pages/manager/impostazioni-manager/impostazioni-manager';
import { ImpostazioniUser } from './pages/user/impostazioni-user/impostazioni-user';
import { CreazioneParcheggio } from './pages/manager/creazione-parcheggio/creazione-parcheggio';

const InlineHomeComponent = Component({
  selector: 'app-inline-home',
  standalone: true,
  template: `<h1>Benvenuto nella Home!</h1>`
})(class {});

export const routes: Routes = [
  { path: '', component: LoginPage },
  { path: 'login', component: LoginPage },
  { path: 'register-manager', component: RegisterPageManager },
  { path: 'register-user', component: RegisterPageUser },
  { path: 'manager/personal-area-manager', component: PersonalAreaManager, canActivate: [AuthGuard] },
  { path: 'personal-area-user', component: PersonalAreaUser, canActivate: [AuthGuard] },
  { path: 'manager/impostazioni', component: ImpostazioniManager, canActivate: [AuthGuard] },
  { path: 'impostazioni', component: ImpostazioniUser, canActivate: [AuthGuard] },
  { path: 'manager/creazione-parcheggio', component: CreazioneParcheggio, canActivate: [AuthGuard] },
  { path: 'register', component: RegisterSelectionPage },
  { path: 'forgot-password', component: ForgotPassword },
  { path: '**', redirectTo: 'login' }
];