import { ComponentFixture, TestBed } from '@angular/core/testing';

import { PersonalAreaManager } from './personal-area-manager';

describe('PersonalAreaManager', () => {
  let component: PersonalAreaManager;
  let fixture: ComponentFixture<PersonalAreaManager>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [PersonalAreaManager]
    })
    .compileComponents();

    fixture = TestBed.createComponent(PersonalAreaManager);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
