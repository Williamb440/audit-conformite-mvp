/**
 * Service API pour communiquer avec le backend FastAPI.
 * Gère l'authentification et les requêtes HTTP.
 */

import axios, { AxiosInstance, AxiosError } from 'axios';

// URL de base de l'API (sera configurée via variable d'environnement)
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:80';

// Instance Axios configurée
const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Intercepteur pour ajouter le token JWT à chaque requête
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Intercepteur pour gérer les erreurs d'authentification
apiClient.interceptors.response.use(
  (response) => response,
  (error: AxiosError) => {
    if (error.response?.status === 401) {
      // Token expiré ou invalide : déconnecter l'utilisateur
      localStorage.removeItem('access_token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Types TypeScript pour les données échangées
export interface UserRegister {
  email: string;
  password: string;
}

export interface UserLogin {
  email: string;
  password: string;
}

export interface User {
  id: number;
  email: string;
  remaining_credits: number;
  signup_date: string;
  is_active: boolean;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface CreditBalance {
  remaining_credits: number;
  is_trial_active: boolean;
  days_remaining_in_trial: number | null;
}

// Fonctions API pour l'authentification et la gestion des utilisateurs

/**
 * Inscription d'un nouvel utilisateur
 */
export const registerUser = async (data: UserRegister): Promise<TokenResponse> => {
  const response = await apiClient.post<TokenResponse>('/api/users/register', data);
  return response.data;
};

/**
 * Connexion d'un utilisateur existant
 */
export const loginUser = async (data: UserLogin): Promise<TokenResponse> => {
  const response = await apiClient.post<TokenResponse>('/api/users/login', data);
  return response.data;
};

/**
 * Récupérer les informations de l'utilisateur connecté
 */
export const getCurrentUser = async (): Promise<User> => {
  const response = await apiClient.get<User>('/api/users/me');
  return response.data;
};

/**
 * Récupérer le solde de crédits de l'utilisateur
 */
export const getCreditBalance = async (): Promise<CreditBalance> => {
  const response = await apiClient.get<CreditBalance>('/api/users/credits');
  return response.data;
};

export default apiClient;
