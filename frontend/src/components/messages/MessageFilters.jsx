/**
 * MessageFilters Component
 * 
 * Filters for messages (status, and extensible for future filters).
 */

export const MessageFilters = ({ status, onStatusChange }) => {
  const statuses = [
    { value: null, label: 'All Messages' },
    { value: 'pending', label: 'Pending' },
    { value: 'reviewed', label: 'Reviewed' },
  ]

  return (
    <div className="flex items-center space-x-3">
      <span className="text-text-secondary text-sm">Filter:</span>
      <div className="flex flex-wrap gap-2">
        {statuses.map((s) => (
          <button
            key={s.value}
            onClick={() => onStatusChange(s.value)}
            className={`
              px-4 py-2 rounded-lg text-sm font-medium
              transition-all duration-200
              ${
                status === s.value
                  ? 'bg-primary text-white'
                  : 'bg-surface text-text-secondary hover:bg-surface-light hover:text-text-primary border border-border'
              }
            `}
          >
            {s.label}
          </button>
        ))}
      </div>
    </div>
  )
}

export default MessageFilters
