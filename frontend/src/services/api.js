import axios from 'axios'
import { logger } from '../utils/logger'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000, // 30 secondes
  headers: {
    'Content-Type': 'application/json',
  },
})

// Intercepteur pour ajouter le token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Token ${token}`
  }
  return config
})

// Intercepteur pour gérer les erreurs globalement
api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Gérer les erreurs d'authentification
    if (error.response?.status === 401) {
      // Token invalide ou expiré
      localStorage.removeItem('token')
      // Rediriger vers login seulement si on n'est pas déjà sur la page de login
      if (window.location.pathname !== '/login' && window.location.pathname !== '/register') {
        window.location.href = '/login'
      }
    }
    
    // Gérer les erreurs réseau
    if (!error.response) {
      // Erreur réseau (backend non disponible)
      logger.error('Erreur réseau:', error.message)
    }
    
    return Promise.reject(error)
  }
)

export default api




