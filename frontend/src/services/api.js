import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

// Create axios instance with default config
const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Tasks API
export const tasksAPI = {
  getAll: async () => {
    const response = await api.get('/tasks/');
    return response.data;
  },
  
  getById: async (id) => {
    const response = await api.get(`/tasks/${id}`);
    return response.data;
  },
  
  getByStatus: async (status) => {
    const response = await api.get(`/tasks/status/${status}`);
    return response.data;
  },
  
  create: async (taskData) => {
    const response = await api.post('/tasks/', taskData);
    return response.data;
  },
  
  update: async (id, taskData) => {
    const response = await api.put(`/tasks/${id}`, taskData);
    return response.data;
  },
  
  delete: async (id) => {
    const response = await api.delete(`/tasks/${id}`);
    return response.data;
  },
};

// Team API
export const teamAPI = {
  getAll: async () => {
    const response = await api.get('/team/');
    return response.data;
  },
  
  getById: async (id) => {
    const response = await api.get(`/team/${id}`);
    return response.data;
  },
  
  getByDepartment: async (department) => {
    const response = await api.get(`/team/department/${department}`);
    return response.data;
  },
  
  create: async (memberData) => {
    const response = await api.post('/team/', memberData);
    return response.data;
  },
  
  update: async (id, memberData) => {
    const response = await api.put(`/team/${id}`, memberData);
    return response.data;
  },
  
  delete: async (id) => {
    const response = await api.delete(`/team/${id}`);
    return response.data;
  },
};

// Schedule API
export const scheduleAPI = {
  getAll: async () => {
    const response = await api.get('/schedule/');
    return response.data;
  },
  
  getById: async (id) => {
    const response = await api.get(`/schedule/${id}`);
    return response.data;
  },
  
  getByDay: async (day) => {
    const response = await api.get(`/schedule/day/${day}`);
    return response.data;
  },
  
  create: async (eventData) => {
    const response = await api.post('/schedule/', eventData);
    return response.data;
  },
  
  update: async (id, eventData) => {
    const response = await api.put(`/schedule/${id}`, eventData);
    return response.data;
  },
  
  delete: async (id) => {
    const response = await api.delete(`/schedule/${id}`);
    return response.data;
  },
};

// KPIs API
export const kpisAPI = {
  get: async () => {
    const response = await api.get('/kpis/');
    return response.data;
  },
};

// Utils API
export const utilsAPI = {
  recalculateWorkloads: async () => {
    const response = await api.post('/utils/recalculate-workloads');
    return response.data;
  },
  
  getConflicts: async () => {
    const response = await api.get('/utils/conflicts');
    return response.data;
  },
};

export default api;
