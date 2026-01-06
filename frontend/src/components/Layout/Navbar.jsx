import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../../contexts/AuthContext'
import { FaBook, FaHome, FaMagic, FaHeart, FaUser, FaSignOutAlt, FaSignInAlt } from 'react-icons/fa'

export default function Navbar() {
  const { user, logout, isAuthenticated, loading } = useAuth()
  const navigate = useNavigate()
  
  // Afficher la navbar même pendant le chargement, mais avec un état par défaut
  // Ne pas bloquer le rendu si loading reste true

  const handleLogout = () => {
    logout()
    navigate('/')
  }

  return (
    <nav className="bg-primary-blue shadow-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          <Link to="/" className="flex items-center space-x-2">
            <FaBook className="text-2xl text-primary-orange" />
            <span className="text-xl font-bold text-gray-800">ImaginaStory</span>
          </Link>

          <div className="hidden md:flex items-center space-x-6">
            <Link
              to="/"
              className="flex items-center space-x-1 text-gray-700 hover:text-primary-orange transition"
            >
              <FaHome />
              <span>Accueil</span>
            </Link>
            <Link
              to="/generator"
              className="flex items-center space-x-1 text-gray-700 hover:text-primary-orange transition"
            >
              <FaMagic />
              <span>Générer</span>
            </Link>
            <Link
              to="/library"
              className="flex items-center space-x-1 text-gray-700 hover:text-primary-orange transition"
            >
              <FaBook />
              <span>Bibliothèque</span>
            </Link>
            <Link
              to="/donations"
              className="flex items-center space-x-1 text-gray-700 hover:text-primary-orange transition"
            >
              <FaHeart />
              <span>Dons</span>
            </Link>
            <Link
              to="/about"
              className="text-gray-700 hover:text-primary-orange transition"
            >
              À propos
            </Link>
          </div>

          <div className="flex items-center space-x-4">
            {isAuthenticated ? (
              <>
                <Link
                  to="/library"
                  className="flex items-center space-x-1 text-gray-700 hover:text-primary-orange transition"
                >
                  <FaUser />
                  <span className="hidden md:inline">{user?.username}</span>
                </Link>
                {user?.is_staff && (
                  <Link
                    to="/dashboard"
                    className="text-gray-700 hover:text-primary-orange transition"
                  >
                    Dashboard
                  </Link>
                )}
                <button
                  onClick={handleLogout}
                  className="flex items-center space-x-1 text-gray-700 hover:text-primary-orange transition"
                >
                  <FaSignOutAlt />
                  <span className="hidden md:inline">Déconnexion</span>
                </button>
              </>
            ) : (
              <Link
                to="/login"
                className="flex items-center space-x-1 bg-primary-orange text-white px-4 py-2 rounded-lg hover:bg-opacity-90 transition"
              >
                <FaSignInAlt />
                <span>Connexion</span>
              </Link>
            )}
          </div>
        </div>
      </div>
    </nav>
  )
}

