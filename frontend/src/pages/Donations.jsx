import { useState, useEffect } from 'react'
import api from '../services/api'
import toast from 'react-hot-toast'
import { FaHeart } from 'react-icons/fa'
import { useAuth } from '../contexts/AuthContext'
import { logger } from '../utils/logger'

// Charger Stripe seulement si la clé est configurée (lazy loading)
let stripePromise = null
let StripeElements = null
let CardElement = null
let useStripe = null
let useElements = null

try {
  const stripeKey = import.meta.env.VITE_STRIPE_PUBLIC_KEY || process.env.REACT_APP_STRIPE_PUBLIC_KEY
  if (stripeKey && stripeKey !== 'pk_test_...' && stripeKey.startsWith('pk_')) {
    // Charger Stripe de manière dynamique
    import('@stripe/stripe-js').then(({ loadStripe }) => {
      stripePromise = loadStripe(stripeKey)
    }).catch(() => {
      logger.warn('Stripe ne peut pas être chargé')
    })
    
    import('@stripe/react-stripe-js').then((stripeReact) => {
      StripeElements = stripeReact.Elements
      CardElement = stripeReact.CardElement
      useStripe = stripeReact.useStripe
      useElements = stripeReact.useElements
    }).catch(() => {
      logger.warn('Stripe React ne peut pas être chargé')
    })
  }
} catch (error) {
  logger.warn('Stripe non configuré:', error)
}

function DonationFormSimple() {
  const { isAuthenticated } = useAuth()
  const [loading, setLoading] = useState(false)
  const [formData, setFormData] = useState({
    amount: '',
    payment_method: 'orange_money',
    donor_name: '',
    donor_email: '',
    donor_message: '',
    phone_number: '',
  })

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)

    try {
      // Orange Money ou MTN Money seulement pour l'instant
      await api.post('/donations/', {
        ...formData,
        phone_number: formData.phone_number,
      })
      toast.success('Demande de paiement envoyée!')
      setFormData({
        amount: '',
        payment_method: 'orange_money',
        donor_name: '',
        donor_email: '',
        donor_message: '',
        phone_number: '',
      })
    } catch (error) {
      toast.error(error.response?.data?.error || 'Erreur lors du traitement du don')
    } finally {
      setLoading(false)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Montant (XOF)
        </label>
        <input
          type="number"
          value={formData.amount}
          onChange={(e) => setFormData({ ...formData, amount: e.target.value })}
          min="1"
          required
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
        />
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Méthode de paiement
        </label>
        <select
          value={formData.payment_method}
          onChange={(e) => setFormData({ ...formData, payment_method: e.target.value })}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
        >
          <option value="orange_money">Orange Money</option>
          <option value="mtn_money">MTN Money</option>
        </select>
        {stripePromise && (
          <p className="mt-2 text-sm text-gray-500">
            Les paiements par carte seront disponibles prochainement
          </p>
        )}
      </div>

      {(formData.payment_method === 'orange_money' || formData.payment_method === 'mtn_money') && (
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Numéro de téléphone
          </label>
          <input
            type="tel"
            value={formData.phone_number}
            onChange={(e) => setFormData({ ...formData, phone_number: e.target.value })}
            required
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
          />
        </div>
      )}

      {!isAuthenticated && (
        <>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Nom (optionnel)
            </label>
            <input
              type="text"
              value={formData.donor_name}
              onChange={(e) => setFormData({ ...formData, donor_name: e.target.value })}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Email (optionnel)
            </label>
            <input
              type="email"
              value={formData.donor_email}
              onChange={(e) => setFormData({ ...formData, donor_email: e.target.value })}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
            />
          </div>
        </>
      )}

      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Message (optionnel)
        </label>
        <textarea
          value={formData.donor_message}
          onChange={(e) => setFormData({ ...formData, donor_message: e.target.value })}
          rows={4}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-orange focus:border-transparent"
        />
      </div>

      <button
        type="submit"
        disabled={loading}
        className="w-full bg-primary-orange text-white px-6 py-3 rounded-lg font-semibold hover:bg-opacity-90 transition disabled:opacity-50"
      >
        {loading ? 'Traitement...' : 'Faire un don'}
      </button>
    </form>
  )
}

export default function Donations() {
  const [stats, setStats] = useState(null)

  useEffect(() => {
    api.get('/donations/stats/')
      .then((response) => {
        setStats(response.data)
      })
      .catch((error) => {
        logger.error('Erreur lors du chargement des stats:', error)
        // Ne pas bloquer le rendu si les stats échouent
      })
  }, [])

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-blue to-primary-yellow py-12">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-12">
          <FaHeart className="text-6xl text-primary-orange mx-auto mb-4" />
          <h1 className="text-4xl font-bold text-gray-800 mb-4">Faire un Don</h1>
          <p className="text-xl text-gray-700">
            Votre soutien nous aide à créer plus d'histoires magiques pour les enfants.
            Chaque don compte, même le plus petit!
          </p>
        </div>

        {stats && (
          <div className="bg-white rounded-lg shadow-md p-6 mb-8 text-center">
            <p className="text-gray-600 mb-2">
              <span className="font-bold text-primary-orange">{stats.total_donations}</span> dons
              reçus
            </p>
            <p className="text-2xl font-bold text-gray-800">
              {stats.total_amount.toLocaleString()} XOF
            </p>
          </div>
        )}

        <div className="bg-white rounded-lg shadow-xl p-8">
          <DonationFormSimple />
        </div>
      </div>
    </div>
  )
}

