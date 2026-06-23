/**
 * MessageList Component
 * 
 * Displays list of messages with selection.
 */

import { MessageCard } from './MessageCard'

export const MessageList = ({
  messages,
  selectedId,
  onSelectMessage,
  loading,
  error,
}) => {
  if (loading) {
    return (
      <div className="space-y-3">
        {[...Array(5)].map((_, i) => (
          <div
            key={i}
            className="h-24 bg-surface rounded-lg animate-pulse border border-border"
          ></div>
        ))}
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-danger/10 border border-danger/30 text-danger p-4 rounded-lg">
        <p className="text-sm font-medium">Error loading messages</p>
        <p className="text-xs mt-1">{error}</p>
      </div>
    )
  }

  if (!messages || messages.length === 0) {
    return (
      <div className="text-center py-12">
        <p className="text-text-secondary text-sm">No messages found</p>
        <p className="text-text-tertiary text-xs mt-1">
          Create your first support message or adjust filters
        </p>
      </div>
    )
  }

  return (
    <div className="space-y-2">
      {messages.map((message) => (
        <MessageCard
          key={message.id}
          message={message}
          isSelected={selectedId === message.id}
          onClick={() => onSelectMessage(message.id)}
        />
      ))}
    </div>
  )
}

export default MessageList
