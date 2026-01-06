import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'
import api from '../services/api'
import toast from 'react-hot-toast'
import { FaMagic, FaSpinner } from 'react-icons/fa'
import { logger } from '../utils/logger'

export default function StoryGenerator() {
  const { isAuthenticated } = useAuth()
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)
  const [formData, setFormData] = useState({
    theme: '',
    characters: '',
    moral: '',
    language: 'fr',
    story_type: 'story',
    age_range: '',
    category_id: null,
  })

  const handleSubmit = async (e) => {
    e.preventDefault()

    if (!isAuthenticated) {
      toast.error('Veuillez vous connecter pour générer une histoire')
      navigate('/login')
      return
    }

    // Validation des champs requis
    if (!formData.theme || !formData.theme.trim()) {
      toast.error('Veuillez remplir le thème de l\'histoire')
      return
    }

    if (!formData.characters || !formData.characters.trim()) {
      toast.error('Veuillez remplir les personnages de l\'histoire')
      return
    }

    setLoading(true)
    try {
      const response = await api.post('/stories/', formData)
      toast.success('Histoire générée avec succès!')
      navigate(`/library/${response.data.id}`)
    } catch (error) {
      logger.error('Erreur génération histoire:', error)
      logger.error('Détails de l\'erreur:', error.response?.data)
      
      let errorMessage = 'Erreur lors de la génération de l\'histoire. Veuillez réessayer.'
      
      if (error.response?.data) {
        // Erreur de validation du serializer
        if (error.response.data.error) {
          errorMessage = error.response.data.error
        } else if (error.response.data.detail) {
          errorMessage = error.response.data.detail
        } else if (typeof error.response.data === 'object') {
          // Format Django REST Framework pour les erreurs de validation
          const errors = Object.entries(error.response.data)
            .map(([field, messages]) => {
              const msg = Array.isArray(messages) ? messages.join(', ') : messages
              return `${field}: ${msg}`
            })
            .join('; ')
          if (errors) {
            errorMessage = errors
          }
        }
      } else if (error.message) {
        errorMessage = error.message
      }
      
      toast.error(errorMessage)
    } finally {
      setLoading(false)
    }
  }

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    })
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-blue to-primary-yellow py-12">
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-lg shadow-xl p-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-8 text-center flex items-center justify-center space-x-2">
            <FaMagic className="text-primary-orange" />
            <span>Générateur d'Histoires</span>
          </h1>

          <form onSubmit={handleSubmit} className="space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Type de contenu
              </label>
              <select
                name="story_type"
                value={formData.story_type}
                onChange={handleChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
              >
                <option value="story">Histoire</option>
                <option value="rhyme">Comptine</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Langue
              </label>
              <select
                name="language"
                value={formData.language}
                onChange={handleChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
              >
                <option value="fr">Français</option>
                <option value="en">English</option>
                <option value="bm">Bambara</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Thème de l'histoire
              </label>
              <input
                type="text"
                name="theme"
                value={formData.theme}
                onChange={handleChange}
                placeholder="Ex: Aventure dans la forêt, Amitié, Courage..."
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Personnages
              </label>
              <input
                type="text"
                name="characters"
                value={formData.characters}
                onChange={handleChange}
                placeholder="Ex: Un petit lapin, Une princesse courageuse..."
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Message/Morale
              </label>
              <input
                type="text"
                name="moral"
                value={formData.moral}
                onChange={handleChange}
                placeholder="Ex: L'importance de l'amitié, Le courage..."
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Tranche d'âge
              </label>
              <input
                type="text"
                name="age_range"
                value={formData.age_range}
                onChange={handleChange}
                placeholder="Ex: 3-5, 6-8, 9-12..."
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
              />
            </div>

            <button
              type="submit"
              disabled={loading}
              className="w-full bg-primary-orange text-white px-6 py-3 rounded-lg font-semibold hover:bg-opacity-90 transition flex items-center justify-center space-x-2 disabled:opacity-50"
            >
              {loading ? (
                <>
                  <FaSpinner className="animate-spin" />
                  <span>Génération en cours...</span>
                </>
              ) : (
                <>
                  <FaMagic />
                  <span>Générer l'histoire</span>
                </>
              )}
            </button>
          </form>
        </div>
      </div>
    </div>
  )
}




