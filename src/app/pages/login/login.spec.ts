import { ComponentFixture, TestBed } from '@angular/core/testing';
import { LoginPageManager } from './login-page-manager';

describe('LoginPageManager', () => {
  let component: LoginPageManager;
  let fixture: ComponentFixture<LoginPageManager>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [LoginPageManager]
    })
    .compileComponents();

    fixture = TestBed.createComponent(LoginPageManager);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
