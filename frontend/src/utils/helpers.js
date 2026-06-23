/**
 * Utility functions for the frontend
 */

export const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  })
}

export const truncateText = (text, maxLength = 100) => {
  if (text.length <= maxLength) return text
  return text.substring(0, maxLength) + '...'
}

export const getStatusColor = (status) => {
  const colors = {
    pending: 'bg-warning/20 text-warning border border-warning/30',
    reviewed: 'bg-success/20 text-success border border-success/30',
  }
  return colors[status] || 'bg-gray-500/20 text-gray-400 border border-gray-500/30'
}

export const getStatusBadgeColor = (status) => {
  const colors = {
    pending: 'bg-warning text-white',
    reviewed: 'bg-success text-white',
  }
  return colors[status] || 'bg-gray-500 text-white'
}

export const highlightSearchText = (text, searchTerm) => {
  if (!searchTerm) return text
  const regex = new RegExp(`(${searchTerm})`, 'gi')
  return text.replace(regex, '<mark>$1</mark>')
}
