import { Link } from 'react-router-dom'
import { FaBook, FaHeart } from 'react-icons/fa'

export default function Footer() {
  return (
    <footer className="bg-gray-800 text-white mt-auto">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div>
            <div className="flex items-center space-x-2 mb-4">
              <FaBook className="text-2xl text-primary-orange" />
              <span className="text-xl font-bold">ImaginaStory</span>
            </div>
            <p className="text-gray-400">
              Créer des histoires magiques pour enfants avec l'intelligence artificielle.
            </p>
          </div>

          <div>
            <h3 className="text-lg font-semibold mb-4">Liens rapides</h3>
            <ul className="space-y-2">
              <li>
                <Link to="/generator" className="text-gray-400 hover:text-primary-orange transition">
                  Générer une histoire
                </Link>
              </li>
              <li>
                <Link to="/library" className="text-gray-400 hover:text-primary-orange transition">
                  Bibliothèque
                </Link>
              </li>
              <li>
                <Link to="/donations" className="text-gray-400 hover:text-primary-orange transition">
                  Faire un don
                </Link>
              </li>
              <li>
                <Link to="/about" className="text-gray-400 hover:text-primary-orange transition">
                  À propos
                </Link>
              </li>
            </ul>
          </div>

          <div>
            <h3 className="text-lg font-semibold mb-4">Support</h3>
            <p className="text-gray-400 mb-4">
              Votre soutien nous aide à créer plus d'histoires magiques!
            </p>
            <Link
              to="/donations"
              className="inline-flex items-center space-x-2 bg-primary-orange px-4 py-2 rounded-lg hover:bg-opacity-90 transition"
            >
              <FaHeart />
              <span>Faire un don</span>
            </Link>
          </div>
        </div>

        <div className="border-t border-gray-700 mt-8 pt-8 text-center text-gray-400">
          <p>&copy; 2024 ImaginaStory. Tous droits réservés.</p>
        </div>
      </div>
    </footer>
  )
}




