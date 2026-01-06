import { Link } from 'react-router-dom'
import { FaMagic, FaBook, FaHeart, FaStar } from 'react-icons/fa'

export default function Home() {
  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="bg-gradient-to-br from-primary-blue via-primary-yellow to-primary-orange py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h1 className="text-5xl md:text-6xl font-bold text-gray-800 mb-6">
            Bienvenue sur ImaginaStory
          </h1>
          <p className="text-xl text-gray-700 mb-8 max-w-2xl mx-auto">
            Créez des histoires et comptines magiques pour vos enfants avec l'intelligence artificielle.
            Personnalisez chaque histoire selon vos préférences et découvrez un monde de créativité.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link
              to="/generator"
              className="bg-primary-orange text-white px-8 py-4 rounded-lg text-lg font-semibold hover:bg-opacity-90 transition flex items-center justify-center space-x-2"
            >
              <FaMagic />
              <span>Générer une histoire</span>
            </Link>
            <Link
              to="/library"
              className="bg-white text-primary-orange px-8 py-4 rounded-lg text-lg font-semibold hover:bg-gray-100 transition flex items-center justify-center space-x-2"
            >
              <FaBook />
              <span>Voir la bibliothèque</span>
            </Link>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-4xl font-bold text-center text-gray-800 mb-12">
            Fonctionnalités
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center p-6 rounded-lg bg-primary-blue bg-opacity-20">
              <FaMagic className="text-5xl text-primary-orange mx-auto mb-4" />
              <h3 className="text-2xl font-semibold mb-3">Génération IA</h3>
              <p className="text-gray-600">
                Créez des histoires personnalisées en quelques clics grâce à l'intelligence artificielle.
              </p>
            </div>

            <div className="text-center p-6 rounded-lg bg-primary-yellow bg-opacity-20">
              <FaBook className="text-5xl text-primary-orange mx-auto mb-4" />
              <h3 className="text-2xl font-semibold mb-3">Multilingue</h3>
              <p className="text-gray-600">
                Histoires disponibles en français, anglais et bambara pour tous les enfants.
              </p>
            </div>

            <div className="text-center p-6 rounded-lg bg-primary-orange bg-opacity-20">
              <FaStar className="text-5xl text-primary-blue mx-auto mb-4" />
              <h3 className="text-2xl font-semibold mb-3">Éducatif</h3>
              <p className="text-gray-600">
                Histoires classées par catégories éducatives pour apprendre en s'amusant.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-gradient-to-r from-primary-blue to-primary-yellow">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-4xl font-bold text-gray-800 mb-6">
            Soutenez ImaginaStory
          </h2>
          <p className="text-xl text-gray-700 mb-8">
            Votre soutien nous aide à créer plus d'histoires magiques et à améliorer la plateforme.
            Chaque don compte, même le plus petit!
          </p>
          <Link
            to="/donations"
            className="inline-flex items-center space-x-2 bg-primary-orange text-white px-8 py-4 rounded-lg text-lg font-semibold hover:bg-opacity-90 transition"
          >
            <FaHeart />
            <span>Faire un don</span>
          </Link>
        </div>
      </section>
    </div>
  )
}




