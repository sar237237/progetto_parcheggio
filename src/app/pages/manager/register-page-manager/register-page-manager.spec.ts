import { ComponentFixture, TestBed } from '@angular/core/testing';

import { RegisterPageManager } from './register-page-manager';

describe('RegisterPageManager', () => {
  let component: RegisterPageManager;
  let fixture: ComponentFixture<RegisterPageManager>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [RegisterPageManager]
    })
    .compileComponents();

    fixture = TestBed.createComponent(RegisterPageManager);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
