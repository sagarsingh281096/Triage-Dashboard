/**
 * Navbar Component
 * 
 * Top navigation bar for the application.
 */

import { useState } from 'react'

export const Navbar = ({ title = 'Support Triage Dashboard' }) => {
  return (
    <nav className="bg-surface border-b border-border sticky top-0 z-40">
      <div className="max-w-full px-6 py-4 flex items-center justify-between">
        <div className="flex items-center space-x-3">
          <div className="w-10 h-10 rounded-lg bg-primary/20 flex items-center justify-center">
            <span className="text-primary font-semibold text-lg">S</span>
          </div>
          <h1 className="text-text-primary font-semibold text-lg">{title}</h1>
        </div>
        
        <div className="flex items-center space-x-4">
          <div className="text-text-secondary text-sm">
            System is healthy
          </div>
          <div className="w-2 h-2 rounded-full bg-success animate-pulse"></div>
        </div>
      </div>
    </nav>
  )
}

export default Navbar
