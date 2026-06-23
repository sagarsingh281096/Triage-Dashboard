/**
 * MessageDetails Component
 * 
 * Displays full message details with actions.
 */

import { useState } from 'react'
import React from 'react'
import { formatDate } from '../../utils/helpers'
import { messageApi } from '../../api/messageApi'
import { Button } from '../common/Button'
import { Loader } from '../common/Loader'
import { AnalysisPanel } from './AnalysisPanel'
import { useAnalyzeMessage } from '../../hooks/useAnalyzeMessage'

export const MessageDetails = ({ messageId, onMessageUpdated, onMessageDeleted }) => {
  const [message, setMessage] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [isDeleting, setIsDeleting] = useState(false)
  const [isReviewing, setIsReviewing] = useState(false)
  
  // AI Analysis
  const { analysis, loading: analyzing, error: analysisError, analyzeMessage } = useAnalyzeMessage()
  const [analysisShowError, setAnalysisShowError] = useState(false)

  // Fetch message on mount or when messageId changes
  React.useEffect(() => {
    if (!messageId) {
      setMessage(null)
      setLoading(false)
      return
    }

    const fetchMessage = async () => {
      setLoading(true)
      setError(null)
      const result = await messageApi.getMessageById(messageId)

      if (result.success) {
        setMessage(result.data)
      } else {
        setError(result.error.message)
      }
      setLoading(false)
    }

    fetchMessage()
  }, [messageId])

  const handleMarkReviewed = async () => {
    if (!message) return

    setIsReviewing(true)
    setError(null)

    const result = await messageApi.markAsReviewed(message.id)

    if (result.success) {
      setMessage(result.data)
      onMessageUpdated?.()
    } else {
      setError(result.error.message)
    }

    setIsReviewing(false)
  }

  const handleDelete = async () => {
    if (!message || !window.confirm('Are you sure you want to delete this message?')) {
      return
    }

    setIsDeleting(true)
    setError(null)

    const result = await messageApi.deleteMessage(message.id)

    if (result.success) {
      onMessageDeleted?.()
    } else {
      setError(result.error.message)
      setIsDeleting(false)
    }
  }

  const handleAnalyze = async () => {
    setAnalysisShowError(false)
    const result = await analyzeMessage(message.id)
    if (!result.success) {
      setAnalysisShowError(true)
    }
  }

  if (!messageId) {
    return (
      <div className="bg-surface border border-border rounded-lg p-8 text-center">
        <p className="text-text-secondary">Select a message to view details</p>
      </div>
    )
  }

  if (loading) {
    return (
      <div className="bg-surface border border-border rounded-lg p-8 flex items-center justify-center">
        <Loader />
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-danger/10 border border-danger/30 text-danger p-4 rounded-lg">
        <p className="text-sm font-medium">Error loading message</p>
        <p className="text-xs mt-1">{error}</p>
      </div>
    )
  }

  if (!message) {
    return (
      <div className="bg-surface border border-border rounded-lg p-8 text-center">
        <p className="text-text-secondary">Message not found</p>
      </div>
    )
  }

  return (
    <div className="bg-surface border border-border rounded-lg overflow-hidden">
      {/* Header */}
      <div className="border-b border-border p-6">
        <div className="flex items-start justify-between">
          <div>
            <h2 className="text-2xl font-bold text-text-primary">
              {message.customer_name}
            </h2>
            <p className="text-text-secondary mt-2">{message.email}</p>
          </div>
          <span
            className={`
              px-3 py-1.5 rounded-lg text-sm font-medium whitespace-nowrap
              ${
                message.status === 'pending'
                  ? 'bg-warning/20 text-warning border border-warning/30'
                  : 'bg-success/20 text-success border border-success/30'
              }
            `}
          >
            {message.status}
          </span>
        </div>
      </div>

      {/* Content */}
      <div className="p-6 space-y-6">
        {/* Metadata */}
        <div className="grid grid-cols-2 gap-4">
          <div>
            <p className="text-text-secondary text-xs mb-1">Created</p>
            <p className="text-text-primary text-sm">
              {formatDate(message.created_at)}
            </p>
          </div>
          <div>
            <p className="text-text-secondary text-xs mb-1">Last Updated</p>
            <p className="text-text-primary text-sm">
              {formatDate(message.updated_at)}
            </p>
          </div>
        </div>

        {/* Message text */}
        <div>
          <p className="text-text-secondary text-xs mb-2">Message</p>
          <div className="bg-background rounded-lg p-4 border border-border">
            <p className="text-text-primary text-sm leading-relaxed whitespace-pre-wrap">
              {message.text}
            </p>
          </div>
        </div>

        {/* Analysis Loading State */}
        {analyzing && (
          <div className="bg-info/10 border border-info/30 rounded-lg p-4 flex items-center gap-3">
            <Loader size="sm" />
            <p className="text-sm text-text-primary">Analyzing message with AI...</p>
          </div>
        )}

        {/* Analysis Error State */}
        {analysisShowError && analysisError && (
          <div className="bg-danger/10 border border-danger/30 text-danger p-3 rounded-lg text-sm">
            <p className="font-medium">Unable to analyze message</p>
            <p className="text-xs mt-1">{analysisError}</p>
          </div>
        )}

        {/* Analysis Results */}
        {analysis && !analyzing && <AnalysisPanel analysis={analysis} />}

        {/* General Error */}
        {error && (
          <div className="bg-danger/10 border border-danger/30 text-danger p-3 rounded-lg text-sm">
            {error}
          </div>
        )}
      </div>

      {/* Actions */}
      <div className="border-t border-border p-6 flex flex-col gap-4">
        {/* Analyze Button */}
        <Button
          onClick={handleAnalyze}
          disabled={analyzing}
          loading={analyzing}
          variant="secondary"
        >
          {analysis ? 'Re-analyze with AI' : 'Analyze with AI'}
        </Button>

        {/* Other Actions */}
        <div className="flex items-center justify-between">
          <div className="flex gap-3">
            {message.status === 'pending' && (
              <Button
                onClick={handleMarkReviewed}
                disabled={isReviewing}
                loading={isReviewing}
                variant="primary"
              >
                Mark as Reviewed
              </Button>
            )}
          </div>
          <Button
            onClick={handleDelete}
            disabled={isDeleting}
            loading={isDeleting}
            variant="danger"
          >
            Delete
          </Button>
        </div>
      </div>
    </div>
  )
}

export default MessageDetails
