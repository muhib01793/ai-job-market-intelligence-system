
import axios from "axios";

// Backend API connection
const api = axios.create({
  baseURL:
    import.meta.env.VITE_API_BASE_URL ||
    "http://127.0.0.1:8000",

  timeout: 20000,

  headers: {
    "Content-Type": "application/json",
  },
});


// 1. Overview Dashboard
export const getOverview = async () => {
  const response = await api.get("/api/overview/");
  return response.data;
};


// 2. Job Demand Analytics
export const getJobDemand = async (
  market = "pakistan",
  limit = 10
) => {
  const response = await api.get("/api/job-demand/", {
    params: { market, limit },
  });

  return response.data;
};


// 3. Salary Intelligence
export const getSalaryIntelligence = async () => {
  const response = await api.get("/api/salary/");
  return response.data;
};


// 4. Skills Intelligence
export const getSkills = async (
  market = "pakistan",
  limit = 20
) => {
  const response = await api.get("/api/skills/", {
    params: { market, limit },
  });

  return response.data;
};


// 5. Market Analytics
export const getMarketAnalytics = async (
  market = "pakistan",
  limit = 15
) => {
  const response = await api.get("/api/market-analytics/", {
    params: { market, limit },
  });

  return response.data;
};


// 6. Model Evaluation
export const getEvaluation = async (
  market = "all"
) => {
  const response = await api.get("/api/evaluation/", {
    params: { market },
  });

  return response.data;
};


// 7. ML Prediction
export const predictJob = async (predictionData) => {
  const response = await api.post(
    "/api/predictions/",
    predictionData
  );

  return response.data;
};


export default api;
