/**
 * App.jsx
 * 
 * Main application component with routing.
 */

import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { Navbar } from './components/layout/Navbar'
import { Sidebar } from './components/layout/Sidebar'
import { DashboardPage } from './pages/DashboardPage'
import './styles/globals.css'

function App() {
  return (
    <Router>
      <div className="flex flex-col h-screen bg-background">
        {/* Navbar */}
        <Navbar title="Support Triage Dashboard" />

        {/* Main content */}
        <div className="flex flex-1 overflow-hidden">
          {/* Sidebar */}
          <Sidebar />

          {/* Routes */}
          <Routes>
            <Route path="/" element={<DashboardPage />} />
            <Route path="/messages" element={<DashboardPage />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </div>
      </div>
    </Router>
  )
}

export default App
