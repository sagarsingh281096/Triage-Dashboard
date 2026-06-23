/**
 * MessageSearch Component
 * 
 * Search bar for filtering messages by name, email, or text.
 */

import { useState } from 'react'

export const MessageSearch = ({ onSearch }) => {
  const [searchTerm, setSearchTerm] = useState('')

  const handleChange = (e) => {
    const value = e.target.value
    setSearchTerm(value)
    onSearch(value)
  }

  const handleClear = () => {
    setSearchTerm('')
    onSearch('')
  }

  return (
    <div className="relative">
      <input
        type="text"
        placeholder="Search by name, email, or message..."
        value={searchTerm}
        onChange={handleChange}
        className="
          w-full px-4 py-2 rounded-lg
          bg-surface border border-border
          text-text-primary placeholder-text-secondary
          focus:outline-none focus:border-primary/50 focus:ring-2 focus:ring-primary/20
          transition-all duration-200
        "
      />
      {searchTerm && (
        <button
          onClick={handleClear}
          className="absolute right-3 top-1/2 transform -translate-y-1/2 text-text-secondary hover:text-text-primary transition-colors"
        >
          ✕
        </button>
      )}
    </div>
  )
}

export default MessageSearch
