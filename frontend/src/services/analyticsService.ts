import api from "./api";

export const getAnalytics = async (token: string) => {
  const response = await api.get("/analytics/dashboard", {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  return response.data;
};