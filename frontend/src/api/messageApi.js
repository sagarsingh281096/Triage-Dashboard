/**
 * Message API Service
 * 
 * Abstracts all HTTP calls to backend.
 * Components never call axios directly.
 */

import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL

const apiClient = axios.create({
  baseURL: API_URL,
  timeout: 10000,
})

// Request interceptor
apiClient.interceptors.request.use(
  (config) => {
    // Add any headers here if needed
    return config
  },
  (error) => Promise.reject(error)
)

// Response interceptor
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    // Handle common errors
    if (error.response?.status === 404) {
      return Promise.reject({
        message: 'Resource not found',
        status: 404,
      })
    }
    if (error.response?.status === 400) {
      return Promise.reject({
        message: error.response.data.detail || 'Invalid request',
        status: 400,
      })
    }
    if (error.response?.status >= 500) {
      return Promise.reject({
        message: 'Server error. Please try again later.',
        status: error.response.status,
      })
    }
    return Promise.reject({
      message: error.message || 'Network error',
      status: error.response?.status || 0,
    })
  }
)

/**
 * Message API endpoints
 */
export const messageApi = {
  // Get all messages
  async getMessages(status = null) {
    try {
      const params = status ? { status } : {}
      const response = await apiClient.get('/messages', { params })
      return {
        success: true,
        data: response.data,
      }
    } catch (error) {
      return {
        success: false,
        error,
      }
    }
  },

  // Get single message
  async getMessageById(id) {
    try {
      const response = await apiClient.get(`/messages/${id}`)
      return {
        success: true,
        data: response.data,
      }
    } catch (error) {
      return {
        success: false,
        error,
      }
    }
  },

  // Create message
  async createMessage(payload) {
    try {
      const response = await apiClient.post('/messages', payload)
      return {
        success: true,
        data: response.data,
      }
    } catch (error) {
      return {
        success: false,
        error,
      }
    }
  },

  // Update message
  async updateMessage(id, payload) {
    try {
      const response = await apiClient.put(`/messages/${id}`, payload)
      return {
        success: true,
        data: response.data,
      }
    } catch (error) {
      return {
        success: false,
        error,
      }
    }
  },

  // Delete message
  async deleteMessage(id) {
    try {
      const response = await apiClient.delete(`/messages/${id}`)
      return {
        success: true,
        data: response.data,
      }
    } catch (error) {
      return {
        success: false,
        error,
      }
    }
  },

  // Mark message as reviewed
  async markAsReviewed(id) {
    try {
      const response = await apiClient.post(`/messages/${id}/review`)
      return {
        success: true,
        data: response.data,
      }
    } catch (error) {
      return {
        success: false,
        error,
      }
    }
  },

  // Analyze message with AI
  async analyzeMessage(id) {
    try {
      const response = await apiClient.post(`/messages/${id}/analyze`)
      return {
        success: true,
        data: response.data,
      }
    } catch (error) {
      return {
        success: false,
        error,
      }
    }
  },
}

export default messageApi
