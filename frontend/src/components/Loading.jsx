export default function Loading() {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-gray-50">
      <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary-orange mb-4"></div>
      <p className="text-gray-600">Chargement...</p>
    </div>
  )
}




