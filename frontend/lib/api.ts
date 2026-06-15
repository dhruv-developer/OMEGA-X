import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authAPI = {
  login: async (email: string, password: string) => {
    const formData = new FormData();
    formData.append('username', email);
    formData.append('password', password);
    const response = await api.post('/auth/login', formData);
    return response.data;
  },
  register: async (userData: any) => {
    const response = await api.post('/auth/register', userData);
    return response.data;
  },
};

export const apkAPI = {
  upload: async (file: File) => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await api.post('/apk/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },
  analyze: async (apkId: string) => {
    const response = await api.post('/apk/analyze', { apk_id: apkId });
    return response.data;
  },
  getStatus: async (apkId: string) => {
    const response = await api.get(`/apk/status/${apkId}`);
    return response.data;
  },
  getReport: async (apkId: string, reportType: string = 'executive') => {
    const response = await api.get(`/apk/report/${apkId}?report_type=${reportType}`);
    return response.data;
  },
  getTimeline: async (apkId: string) => {
    const response = await api.get(`/apk/timeline/${apkId}`);
    return response.data;
  },
  getFraudDNA: async (apkId: string) => {
    const response = await api.get(`/apk/dna/${apkId}`);
    return response.data;
  },
  getCampaign: async (apkId: string) => {
    const response = await api.get(`/apk/campaign/${apkId}`);
    return response.data;
  },
  getRisk: async (apkId: string) => {
    const response = await api.get(`/apk/risk/${apkId}`);
    return response.data;
  },
};

export default api;
