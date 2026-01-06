import { FaBook, FaHeart, FaUsers } from 'react-icons/fa'

export default function About() {
  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-lg shadow-xl p-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-8 text-center">
            À propos d'ImaginaStory
          </h1>

          <div className="prose max-w-none">
            <p className="text-lg text-gray-700 mb-6">
              ImaginaStory est une plateforme innovante qui utilise l'intelligence artificielle
              pour créer des histoires et comptines personnalisées pour les enfants. Notre mission
              est de rendre l'éducation et la culture accessibles à tous, en proposant des contenus
              de qualité dans plusieurs langues, dont le bambara.
            </p>

            <h2 className="text-2xl font-semibold text-gray-800 mt-8 mb-4">
              Notre Mission
            </h2>
            <p className="text-gray-700 mb-6">
              Nous croyons que chaque enfant mérite d'avoir accès à des histoires qui l'inspirent,
              l'éduquent et l'amusent. En combinant la technologie de l'IA avec une approche
              éducative, nous créons des expériences uniques qui stimulent l'imagination et
              favorisent l'apprentissage.
            </p>

            <h2 className="text-2xl font-semibold text-gray-800 mt-8 mb-4">
              Nos Valeurs
            </h2>
            <ul className="list-disc list-inside text-gray-700 space-y-2 mb-6">
              <li>Accessibilité : Des histoires pour tous, dans plusieurs langues</li>
              <li>Éducation : Contenus adaptés et pédagogiques</li>
              <li>Innovation : Utilisation de l'IA pour créer des expériences uniques</li>
              <li>Culture : Promotion de la culture locale et des langues</li>
            </ul>

            <h2 className="text-2xl font-semibold text-gray-800 mt-8 mb-4">
              Contactez-nous
            </h2>
            <p className="text-gray-700">
              Pour toute question ou suggestion, n'hésitez pas à nous contacter. Votre feedback
              nous aide à améliorer la plateforme!
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}




