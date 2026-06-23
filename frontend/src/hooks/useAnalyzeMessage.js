/**
 * useAnalyzeMessage Hook
 * 
 * Handles AI analysis of a message.
 * Manages loading, error, and result states.
 */

import { useState } from 'react'
import { messageApi } from '../api/messageApi'

export const useAnalyzeMessage = () => {
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const analyzeMessage = async (messageId) => {
    setLoading(true)
    setError(null)
    setAnalysis(null)

    const result = await messageApi.analyzeMessage(messageId)

    if (result.success) {
      setAnalysis(result.data)
    } else {
      setError(result.error?.message || 'Failed to analyze message')
    }

    setLoading(false)
    return result
  }

  const clearAnalysis = () => {
    setAnalysis(null)
    setError(null)
  }

  return {
    analysis,
    loading,
    error,
    analyzeMessage,
    clearAnalysis,
  }
}

export default useAnalyzeMessage
