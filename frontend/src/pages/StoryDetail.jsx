import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import api from '../services/api'
import toast from 'react-hot-toast'
import { FaSpinner, FaHeart, FaDownload, FaPlay, FaVideo, FaMagic } from 'react-icons/fa'
import { useAuth } from '../contexts/AuthContext'
import { logger } from '../utils/logger'

export default function StoryDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const { isAuthenticated, user } = useAuth()
  const [story, setStory] = useState(null)
  const [loading, setLoading] = useState(true)
  const [audioPlaying, setAudioPlaying] = useState(false)
  const [generatingAnimation, setGeneratingAnimation] = useState(false)

  useEffect(() => {
    if (!id) {
      logger.error('StoryDetail: id manquant')
      navigate('/library')
      return
    }
    fetchStory()
    // Incrémenter les vues
    api.post(`/stories/${id}/increment_views/`).catch((error) => {
      logger.error('Erreur incrément vues:', error)
      // Ne pas bloquer si ça échoue
    })
  }, [id, navigate])

  const fetchStory = async () => {
    if (!id) {
      logger.error('fetchStory: id manquant')
      navigate('/library')
      return
    }
    
    setLoading(true)
    try {
      const response = await api.get(`/stories/${id}/`)
      setStory(response.data)
    } catch (error) {
      logger.error('Erreur fetchStory:', error)
      const errorMessage = error.response?.data?.detail || 
                          error.response?.data?.error || 
                          'Erreur lors du chargement de l\'histoire'
      toast.error(errorMessage)
      navigate('/library')
    } finally {
      setLoading(false)
    }
  }

  const handleLike = async () => {
    if (!isAuthenticated) {
      toast.error('Veuillez vous connecter pour aimer une histoire')
      return
    }

    try {
      await api.post(`/stories/${id}/like/`)
      fetchStory() // Rafraîchir pour mettre à jour le nombre de likes
    } catch (error) {
      toast.error('Erreur lors de l\'ajout du like')
    }
  }

  const handlePlayAudio = () => {
    if (story?.audio_url) {
      const audio = new Audio(story.audio_url)
      audio.play()
      setAudioPlaying(true)
      audio.onended = () => setAudioPlaying(false)
    }
  }

  const handleGenerateAnimation = async () => {
    if (!isAuthenticated) {
      toast.error('Veuillez vous connecter pour générer une animation')
      return
    }

    if (story.author?.id !== user?.id) {
      toast.error('Vous ne pouvez générer l\'animation que pour vos propres histoires')
      return
    }

    setGeneratingAnimation(true)
    try {
      const response = await api.post(`/stories/${id}/generate_animation/`, {
        duration: 10
      })
      toast.success('Animation générée avec succès!')
      fetchStory() // Rafraîchir pour afficher la vidéo
    } catch (error) {
      const errorMessage = error.response?.data?.error || 'Erreur lors de la génération de l\'animation'
      toast.error(errorMessage)
    } finally {
      setGeneratingAnimation(false)
    }
  }

  if (!id) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <p className="text-gray-600">ID d'histoire manquant</p>
      </div>
    )
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <FaSpinner className="animate-spin text-4xl text-primary-orange" />
      </div>
    )
  }

  if (!story) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <p className="text-gray-600">Histoire non trouvée</p>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-lg shadow-xl overflow-hidden">
          {story.illustration_url && (
            <img
              src={story.illustration_url}
              alt={story.title}
              className="w-full h-96 object-cover"
            />
          )}

          <div className="p-8">
            <div className="flex items-center justify-between mb-6">
              <h1 className="text-4xl font-bold text-gray-800">{story.title}</h1>
              <button
                onClick={handleLike}
                className={`flex items-center space-x-2 px-4 py-2 rounded-lg transition ${
                  story.is_liked
                    ? 'bg-red-100 text-red-600'
                    : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                }`}
              >
                <FaHeart className={story.is_liked ? 'fill-current' : ''} />
                <span>{story.likes_count}</span>
              </button>
            </div>

            <div className="flex items-center space-x-4 mb-6 text-sm text-gray-600">
              <span className="capitalize">Langue: {story.language}</span>
              <span>•</span>
              <span className="capitalize">Type: {story.story_type}</span>
              <span>•</span>
              <span>{story.views_count} vues</span>
            </div>

            {/* Vidéo animation si disponible */}
            {story.video_url && (
              <div className="mb-8">
                <h3 className="text-xl font-semibold text-gray-800 mb-4">Animation</h3>
                <video
                  src={story.video_url}
                  controls
                  className="w-full rounded-lg shadow-md"
                  style={{ maxHeight: '500px' }}
                >
                  Votre navigateur ne supporte pas la lecture de vidéos.
                </video>
              </div>
            )}

            <div className="prose max-w-none mb-8">
              <p className="text-gray-700 leading-relaxed whitespace-pre-line">
                {story.content}
              </p>
            </div>

            <div className="flex flex-wrap gap-4">
              {/* Bouton pour générer l'animation */}
              {isAuthenticated && story.author?.id === user?.id && !story.video_url && (
                <button
                  onClick={handleGenerateAnimation}
                  disabled={generatingAnimation}
                  className="flex items-center space-x-2 bg-purple-600 text-white px-6 py-3 rounded-lg hover:bg-opacity-90 transition disabled:opacity-50"
                >
                  {generatingAnimation ? (
                    <>
                      <FaSpinner className="animate-spin" />
                      <span>Génération...</span>
                    </>
                  ) : (
                    <>
                      <FaMagic />
                      <span>Générer l'animation (Sora)</span>
                    </>
                  )}
                </button>
              )}

              {story.audio_url && (
                <button
                  onClick={handlePlayAudio}
                  className="flex items-center space-x-2 bg-primary-blue text-white px-6 py-3 rounded-lg hover:bg-opacity-90 transition"
                >
                  <FaPlay />
                  <span>Écouter l'histoire</span>
                </button>
              )}

              {story.pdf_url && (
                <a
                  href={story.pdf_url}
                  download
                  className="flex items-center space-x-2 bg-primary-orange text-white px-6 py-3 rounded-lg hover:bg-opacity-90 transition"
                >
                  <FaDownload />
                  <span>Télécharger PDF</span>
                </a>
              )}

              {story.epub_url && (
                <a
                  href={story.epub_url}
                  download
                  className="flex items-center space-x-2 bg-primary-yellow text-gray-800 px-6 py-3 rounded-lg hover:bg-opacity-90 transition"
                >
                  <FaDownload />
                  <span>Télécharger ePub</span>
                </a>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

