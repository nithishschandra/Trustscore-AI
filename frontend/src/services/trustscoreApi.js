import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Auth
export const login = async (credentials) => {
  const response = await api.post('/auth/login/', credentials)
  return response.data
}

export const register = async (userData) => {
  const response = await api.post('/trustscore/register/', userData)
  return response.data
}

// TrustScore
export const calculateComprehensiveScore = async (data) => {
  const response = await api.post('/trustscore/analyze/', data)
  return response.data
}

export const calculateProfileScore = async (data) => {
  const response = await api.post('/trustscore/score/profile/', data)
  return response.data
}

// Skills
export const extractSkills = async (text) => {
  const response = await api.post('/trustscore/skills/extract/', { text })
  return response.data
}

// AI Detection
export const detectAI = async (text) => {
  const response = await api.post('/trustscore/ai-detection/detect/', { text })
  return response.data
}

// Topics
export const analyzeTopics = async (text, claimed_domain) => {
  const response = await api.post('/trustscore/topics/analyze/', { text, claimed_domain })
  return response.data
}

export default api
