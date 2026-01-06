import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import { AuthProvider, useAuth } from './contexts/AuthContext'
import Navbar from './components/Layout/Navbar'
import Footer from './components/Layout/Footer'
import Home from './pages/Home'
import StoryGenerator from './pages/StoryGenerator'
import Library from './pages/Library'
import Donations from './pages/Donations'
import About from './pages/About'
import Login from './pages/Login'
import Register from './pages/Register'
import StoryDetail from './pages/StoryDetail'
import Dashboard from './pages/Dashboard'
import ProtectedRoute from './components/ProtectedRoute'
import Loading from './components/Loading'

function AppRoutes() {
  const { loading } = useAuth()
  
  if (loading) {
    return <Loading />
  }
  
  return (
    <>
      <Navbar />
      <main className="flex-grow">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/generator" element={<StoryGenerator />} />
          <Route path="/library" element={<Library />} />
          <Route path="/library/:id" element={<StoryDetail />} />
          <Route path="/donations" element={<Donations />} />
          <Route path="/about" element={<About />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute adminOnly>
                <Dashboard />
              </ProtectedRoute>
            }
          />
        </Routes>
      </main>
      <Footer />
    </>
  )
}

function App() {
  return (
    <AuthProvider>
      <Router>
        <div className="min-h-screen flex flex-col bg-gray-50">
          <AppRoutes />
          <Toaster position="top-right" />
        </div>
      </Router>
    </AuthProvider>
  )
}

export default App
