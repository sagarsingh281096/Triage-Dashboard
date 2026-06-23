/**
 * MessageCard Component
 * 
 * Individual message card displayed in the list.
 */

import { formatDate, truncateText } from '../../utils/helpers'

export const MessageCard = ({ message, isSelected, onClick }) => {
  const getStatusBadge = (status) => {
    const colors = {
      pending: 'bg-warning/20 text-warning border border-warning/30',
      reviewed: 'bg-success/20 text-success border border-success/30',
    }
    return colors[status] || 'bg-gray-500/20 text-gray-400'
  }

  return (
    <div
      onClick={onClick}
      className={`
        p-4 rounded-lg cursor-pointer
        transition-all duration-200
        border
        ${
          isSelected
            ? 'bg-primary/10 border-primary/50 shadow-medium'
            : 'bg-surface border-border hover:bg-surface-light hover:border-primary/30'
        }
      `}
    >
      {/* Header */}
      <div className="flex items-start justify-between mb-3">
        <div className="flex-1">
          <h3 className="text-text-primary font-semibold text-sm">
            {message.customer_name}
          </h3>
          <p className="text-text-secondary text-xs mt-1">{message.email}</p>
        </div>
        <span className={`px-2.5 py-1 rounded text-xs font-medium whitespace-nowrap ml-2 ${getStatusBadge(message.status)}`}>
          {message.status}
        </span>
      </div>

      {/* Message preview */}
      <p className="text-text-secondary text-sm mb-3 line-clamp-2">
        {truncateText(message.text, 120)}
      </p>

      {/* Footer */}
      <div className="flex items-center justify-between">
        <span className="text-text-tertiary text-xs">
          {formatDate(message.created_at)}
        </span>
      </div>
    </div>
  )
}

export default MessageCard
