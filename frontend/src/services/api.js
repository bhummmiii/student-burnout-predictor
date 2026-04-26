import axios from 'axios';

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: `${API_BASE}/api`,
  headers: { 'Content-Type': 'application/json' },
  timeout: 30000,
});

/** POST /api/predict — Get burnout score and risk assessment */
export const predictBurnout = async (features) => {
  const { data } = await api.post('/predict', features);
  return data;
};

/** POST /api/train — Train ML models */
export const trainModels = async (params = {}) => {
  const { data } = await api.post('/train', params);
  return data;
};

/** POST /api/explain — Get SHAP explanation */
export const explainPrediction = async (features) => {
  const { data } = await api.post('/explain', features);
  return data;
};

/** POST /api/recommend — Get personalized recommendations */
export const getRecommendations = async (features) => {
  const { data } = await api.post('/recommend', features);
  return data;
};

/** POST /api/trend — Get burnout trend simulation */
export const getBurnoutTrend = async (features) => {
  const { data } = await api.post('/trend', features);
  return data;
};

/** GET / — Check API health */
export const checkHealth = async () => {
  const { data } = await axios.get(API_BASE);
  return data;
};

export default api;
