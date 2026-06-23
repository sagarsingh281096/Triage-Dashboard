/**
 * useMessage Hook
 * 
 * Fetches a single message by ID.
 * Manages loading, error, and data states.
 */

import { useState, useEffect } from 'react'
import { messageApi } from '../api/messageApi'

export const useMessage = (messageId) => {
  const [message, setMessage] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    if (!messageId) {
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
        setError(result.error.message || 'Failed to fetch message')
      }
      setLoading(false)
    }

    fetchMessage()
  }, [messageId])

  return {
    message,
    loading,
    error,
  }
}

export default useMessage
