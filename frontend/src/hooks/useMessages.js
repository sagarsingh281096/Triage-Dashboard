/**
 * useMessages Hook
 * 
 * Fetches all messages with optional status filter.
 * Manages loading, error, and data states.
 */

import { useState, useEffect } from 'react'
import { messageApi } from '../api/messageApi'

export const useMessages = (statusFilter = null) => {
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const fetchMessages = async () => {
    setLoading(true)
    setError(null)
    const result = await messageApi.getMessages(statusFilter)
    
    if (result.success) {
      setMessages(result.data)
    } else {
      setError(result.error.message || 'Failed to fetch messages')
    }
    setLoading(false)
  }

  useEffect(() => {
    fetchMessages()
  }, [statusFilter])

  const refetch = () => fetchMessages()

  return {
    messages,
    loading,
    error,
    refetch,
  }
}

export default useMessages
