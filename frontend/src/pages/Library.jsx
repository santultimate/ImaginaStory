import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import api from '../services/api'
import toast from 'react-hot-toast'
import { FaBook, FaFilter, FaSearch, FaSpinner } from 'react-icons/fa'

export default function Library() {
  const [stories, setStories] = useState([])
  const [loading, setLoading] = useState(true)
  const [filters, setFilters] = useState({
    language: '',
    story_type: '',
    search: '',
  })

  useEffect(() => {
    fetchStories()
  }, [filters])

  const fetchStories = async () => {
    setLoading(true)
    try {
      const params = {}
      if (filters.language) params.language = filters.language
      if (filters.story_type) params.story_type = filters.story_type
      if (filters.search) params.search = filters.search

      const response = await api.get('/stories/', { params })
      // Gérer la pagination (si activée) ou les données directes
      const storiesData = response.data.results || (Array.isArray(response.data) ? response.data : [])
      setStories(storiesData)
    } catch (error) {
      const errorMessage = error.response?.data?.detail || 
                          error.response?.data?.error || 
                          'Erreur lors du chargement des histoires'
      toast.error(errorMessage)
      setStories([]) // S'assurer que stories est un tableau vide en cas d'erreur
    } finally {
      setLoading(false)
    }
  }

  const handleFilterChange = (e) => {
    setFilters({
      ...filters,
      [e.target.name]: e.target.value,
    })
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-4xl font-bold text-gray-800 mb-8 flex items-center space-x-2">
          <FaBook className="text-primary-orange" />
          <span>Bibliothèque</span>
        </h1>

        {/* Filters */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-8">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="relative">
              <FaSearch className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" />
              <input
                type="text"
                name="search"
                value={filters.search}
                onChange={handleFilterChange}
                placeholder="Rechercher..."
                className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
              />
            </div>

            <select
              name="language"
              value={filters.language}
              onChange={handleFilterChange}
              className="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
            >
              <option value="">Toutes les langues</option>
              <option value="fr">Français</option>
              <option value="en">English</option>
              <option value="bm">Bambara</option>
            </select>

            <select
              name="story_type"
              value={filters.story_type}
              onChange={handleFilterChange}
              className="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
            >
              <option value="">Tous les types</option>
              <option value="story">Histoire</option>
              <option value="rhyme">Comptine</option>
            </select>

            <button
              onClick={() => setFilters({ language: '', story_type: '', search: '' })}
              className="px-4 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition"
            >
              Réinitialiser
            </button>
          </div>
        </div>

        {/* Stories Grid */}
        {loading ? (
          <div className="flex justify-center items-center py-20">
            <FaSpinner className="animate-spin text-4xl text-primary-orange" />
          </div>
        ) : stories.length === 0 ? (
          <div className="text-center py-20">
            <p className="text-gray-600 text-xl">Aucune histoire trouvée.</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {stories.map((story) => (
              <Link
                key={story.id}
                to={`/library/${story.id}`}
                className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition"
              >
                {story.illustration_url && (
                  <img
                    src={story.illustration_url}
                    alt={story.title}
                    className="w-full h-48 object-cover"
                  />
                )}
                <div className="p-6">
                  <h3 className="text-xl font-semibold text-gray-800 mb-2">{story.title}</h3>
                  <p className="text-gray-600 text-sm mb-4 line-clamp-3">{story.content}</p>
                  <div className="flex items-center justify-between text-sm text-gray-500">
                    <span className="capitalize">{story.language}</span>
                    <span>{story.views_count} vues</span>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}




