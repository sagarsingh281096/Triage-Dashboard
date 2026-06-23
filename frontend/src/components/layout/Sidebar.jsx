/**
 * Sidebar Component
 * 
 * Navigation sidebar for the application.
 */

import { useState } from 'react'
import { Link, useLocation } from 'react-router-dom'

export const Sidebar = () => {
  const location = useLocation()
  const [isOpen, setIsOpen] = useState(true)

  const isActive = (path) => location.pathname === path

  const menuItems = [
    { label: 'Dashboard', path: '/', icon: '📊' },
    { label: 'Messages', path: '/messages', icon: '💬' },
  ]

  return (
    <>
      {/* Toggle button for mobile */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="md:hidden fixed bottom-6 right-6 z-50 bg-primary text-white p-3 rounded-lg shadow-lg"
      >
        ☰
      </button>

      {/* Sidebar */}
      <aside
        className={`
          fixed md:static left-0 top-0 z-40 md:z-0
          h-screen md:h-auto
          bg-surface border-r border-border
          transition-transform duration-200
          ${isOpen ? 'translate-x-0' : '-translate-x-full md:translate-x-0'}
          w-64 md:w-auto
        `}
      >
        <div className="p-6 h-full flex flex-col">
          {/* Menu items */}
          <nav className="space-y-2 flex-1">
            {menuItems.map((item) => (
              <Link
                key={item.path}
                to={item.path}
                onClick={() => setIsOpen(false)}
                className={`
                  flex items-center space-x-3 px-4 py-3 rounded-lg
                  transition-all duration-200
                  ${
                    isActive(item.path)
                      ? 'bg-primary/20 text-primary'
                      : 'text-text-secondary hover:bg-surface-light hover:text-text-primary'
                  }
                `}
              >
                <span className="text-xl">{item.icon}</span>
                <span className="font-medium">{item.label}</span>
              </Link>
            ))}
          </nav>

          {/* Footer info */}
          <div className="border-t border-border pt-4 text-text-secondary text-sm">
            <p className="text-xs">v1.0.0</p>
            <p className="text-xs mt-2">© 2026 Support Team</p>
          </div>
        </div>
      </aside>

      {/* Overlay for mobile */}
      {isOpen && (
        <div
          className="md:hidden fixed inset-0 bg-black/50 z-30"
          onClick={() => setIsOpen(false)}
        ></div>
      )}
    </>
  )
}

export default Sidebar
