import { createContext, useContext, useState, useEffect, useCallback } from 'react'
import api from '../services/api'
import toast from 'react-hot-toast'
import { logger } from '../utils/logger'

const AuthContext = createContext()

export const useAuth = () => {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)
  const [token, setToken] = useState(() => {
    if (typeof window !== 'undefined') {
      const storedToken = localStorage.getItem('token')
      logger.log('🔍 AuthProvider - Initial token:', storedToken ? 'exists' : 'none')
      return storedToken
    }
    return null
  })

  useEffect(() => {
    let cancelled = false
    
    const fetchUser = async () => {
      logger.log('🔍 fetchUser appelé - token:', token ? 'exists' : 'none')
      if (!token) {
        logger.log('✅ Pas de token - setting loading à false')
        if (!cancelled) setLoading(false)
        return
      }

      try {
        const response = await api.get('/auth/profile/')
        if (!cancelled) {
          setUser(response.data)
        }
      } catch (error) {
        if (cancelled) return
        
        // Vérifier si c'est une erreur réseau
        const isNetworkError = !error.response || error.code === 'ERR_NETWORK' || error.code === 'ECONNREFUSED'
        
        if (!isNetworkError) {
          // Erreur autre que réseau (401, 403, etc.)
          if (error.response?.status === 401) {
            // Token invalide ou expiré
            setToken(null)
            setUser(null)
            if (typeof window !== 'undefined') {
              localStorage.removeItem('token')
            }
          } else {
            logger.error('Error fetching user:', error)
          }
        }
        // Pour les erreurs réseau, on ne fait rien (backend peut être down)
      } finally {
        // Toujours mettre loading à false, même en cas d'erreur
        if (!cancelled) {
          logger.log('✅ fetchUser finally - setting loading à false')
          setLoading(false)
        } else {
          logger.log('⚠️ fetchUser cancelled - ne pas mettre loading à false')
        }
      }
    }

    // Timeout de sécurité - ne jamais rester en loading plus de 10 secondes
    const timeoutId = setTimeout(() => {
      if (!cancelled) {
        logger.warn('Auth loading timeout - setting loading to false')
        setLoading(false)
      }
    }, 10000)

    fetchUser()

    return () => {
      cancelled = true
      clearTimeout(timeoutId)
    }
  }, [token])

  const login = async (username, password) => {
    try {
      const response = await api.post('/auth/login/', { username, password })
      const { token: newToken, user: userData } = response.data
      setToken(newToken)
      setUser(userData)
      if (typeof window !== 'undefined') {
        localStorage.setItem('token', newToken)
      }
      toast.success('Connexion réussie!')
      return { success: true }
    } catch (error) {
      const message = error.response?.data?.error || 'Erreur de connexion'
      toast.error(message)
      return { success: false, error: message }
    }
  }

  const register = async (userData) => {
    try {
      const response = await api.post('/auth/register/', userData)
      const { token: newToken, user: newUser } = response.data
      setToken(newToken)
      setUser(newUser)
      if (typeof window !== 'undefined') {
        localStorage.setItem('token', newToken)
      }
      toast.success('Inscription réussie!')
      return { success: true }
    } catch (error) {
      const message = error.response?.data?.error || 'Erreur d\'inscription'
      toast.error(message)
      return { success: false, error: message }
    }
  }

  const logout = () => {
    setToken(null)
    setUser(null)
    if (typeof window !== 'undefined') {
      localStorage.removeItem('token')
    }
    toast.success('Déconnexion réussie!')
  }

  const value = {
    user,
    loading,
    login,
    register,
    logout,
    isAuthenticated: !!user,
    isAdmin: user?.is_staff || false,
  }

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}
