export interface LoginResponse {
  status: string;
  role: 'gestore' | 'utilizzatore' | string;
  token?: string;
  id?: number;
  email?: string;
}