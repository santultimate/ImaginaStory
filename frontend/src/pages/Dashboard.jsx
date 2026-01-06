import { useState, useEffect } from 'react'
import api from '../services/api'
import toast from 'react-hot-toast'
import { FaUsers, FaBook, FaHeart, FaEye, FaSpinner } from 'react-icons/fa'

export default function Dashboard() {
  const [kpi, setKpi] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchKPI()
  }, [])

  const fetchKPI = async () => {
    try {
      const response = await api.get('/dashboard/kpi/')
      setKpi(response.data)
    } catch (error) {
      toast.error('Erreur lors du chargement des statistiques')
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <FaSpinner className="animate-spin text-4xl text-primary-orange" />
      </div>
    )
  }

  if (!kpi) {
    return null
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-4xl font-bold text-gray-800 mb-8">Tableau de Bord</h1>

        {/* KPI Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-600 text-sm">Utilisateurs totaux</p>
                <p className="text-3xl font-bold text-gray-800">{kpi.users.total}</p>
              </div>
              <FaUsers className="text-4xl text-primary-blue" />
            </div>
            <p className="text-sm text-gray-500 mt-2">
              {kpi.users.active_30d} actifs (30j)
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-600 text-sm">Histoires totales</p>
                <p className="text-3xl font-bold text-gray-800">{kpi.stories.total}</p>
              </div>
              <FaBook className="text-4xl text-primary-orange" />
            </div>
            <p className="text-sm text-gray-500 mt-2">
              {kpi.stories.created_30d} créées (30j)
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-600 text-sm">Vues totales</p>
                <p className="text-3xl font-bold text-gray-800">{kpi.stories.total_views}</p>
              </div>
              <FaEye className="text-4xl text-primary-yellow" />
            </div>
            <p className="text-sm text-gray-500 mt-2">
              {kpi.stories.total_likes} likes
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-600 text-sm">Dons totaux</p>
                <p className="text-3xl font-bold text-gray-800">{kpi.donations.total}</p>
              </div>
              <FaHeart className="text-4xl text-red-500" />
            </div>
            <p className="text-sm text-gray-500 mt-2">
              {kpi.donations.total_amount.toLocaleString()} XOF
            </p>
          </div>
        </div>

        {/* Top Categories */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-4">Catégories les plus populaires</h2>
          <div className="space-y-2">
            {kpi.top_categories.map((cat) => (
              <div key={cat.id} className="flex items-center justify-between p-3 bg-gray-50 rounded">
                <span className="font-medium">{cat.name}</span>
                <span className="text-primary-orange font-bold">{cat.count} histoires</span>
              </div>
            ))}
          </div>
        </div>

        {/* Language Stats */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-4">Répartition par langue</h2>
          <div className="space-y-2">
            {kpi.language_stats.map((stat) => (
              <div key={stat.language} className="flex items-center justify-between p-3 bg-gray-50 rounded">
                <span className="font-medium capitalize">{stat.language}</span>
                <span className="text-primary-orange font-bold">{stat.count} histoires</span>
              </div>
            ))}
          </div>
        </div>

        {/* Top Stories */}
        <div className="bg-white rounded-lg shadow-md p-6">
          <h2 className="text-2xl font-bold text-gray-800 mb-4">Histoires les plus populaires</h2>
          <div className="space-y-2">
            {kpi.top_stories.map((story) => (
              <div key={story.id} className="flex items-center justify-between p-3 bg-gray-50 rounded">
                <div>
                  <span className="font-medium">{story.title}</span>
                  <span className="text-gray-500 text-sm ml-2 capitalize">({story.language})</span>
                </div>
                <div className="flex items-center space-x-4">
                  <span className="text-gray-600">{story.views} vues</span>
                  <span className="text-red-500">{story.likes} likes</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}




