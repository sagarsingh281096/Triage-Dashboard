/**
 * DashboardPage
 * 
 * Main dashboard showing all messages with search and filters.
 */

import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import {
  MessageSearch,
  MessageFilters,
  MessageList,
  MessageDetails,
} from '../components/messages'
import { PageContainer } from '../components/layout/PageContainer'
import { useMessages } from '../hooks/useMessages'

export const DashboardPage = () => {
  const navigate = useNavigate()
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState(null)
  const [selectedMessageId, setSelectedMessageId] = useState(null)

  // Fetch messages with status filter
  const { messages, loading, error, refetch } = useMessages(statusFilter)

  // Filter messages by search term
  const filteredMessages = messages.filter((msg) => {
    const searchLower = searchTerm.toLowerCase()
    return (
      msg.customer_name.toLowerCase().includes(searchLower) ||
      msg.email.toLowerCase().includes(searchLower) ||
      msg.text.toLowerCase().includes(searchLower)
    )
  })

  const handleMessageUpdated = () => {
    refetch()
  }

  const handleMessageDeleted = () => {
    setSelectedMessageId(null)
    refetch()
  }

  return (
    <div className="flex h-screen flex-col md:flex-row">
      {/* Left: Message List */}
      <div className="w-full md:w-1/3 border-r border-border bg-background overflow-auto flex flex-col">
        <PageContainer title="Messages" subtitle={`${filteredMessages.length} message(s)`}>
          <div className="space-y-4">
            {/* Search and Filters */}
            <div className="space-y-3">
              <MessageSearch onSearch={setSearchTerm} />
              <MessageFilters status={statusFilter} onStatusChange={setStatusFilter} />
            </div>

            {/* Message List */}
            <MessageList
              messages={filteredMessages}
              selectedId={selectedMessageId}
              onSelectMessage={setSelectedMessageId}
              loading={loading}
              error={error}
            />
          </div>
        </PageContainer>
      </div>

      {/* Right: Message Details */}
      <div className="hidden md:flex w-2/3 bg-background flex-col overflow-auto">
        <div className="flex-1 p-6">
          <MessageDetails
            messageId={selectedMessageId}
            onMessageUpdated={handleMessageUpdated}
            onMessageDeleted={handleMessageDeleted}
          />
        </div>
      </div>

      {/* Mobile: Details Modal */}
      {selectedMessageId && window.innerWidth < 768 && (
        <div className="fixed inset-0 z-50 bg-black/50 flex items-end md:hidden">
          <div className="w-full bg-background rounded-t-2xl max-h-[80vh] overflow-auto">
            <div className="p-6 border-b border-border flex items-center justify-between">
              <h2 className="text-lg font-semibold text-text-primary">Message Details</h2>
              <button
                onClick={() => setSelectedMessageId(null)}
                className="text-text-secondary hover:text-text-primary"
              >
                ✕
              </button>
            </div>
            <div className="p-6">
              <MessageDetails
                messageId={selectedMessageId}
                onMessageUpdated={handleMessageUpdated}
                onMessageDeleted={handleMessageDeleted}
              />
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default DashboardPage
