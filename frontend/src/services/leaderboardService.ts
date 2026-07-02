import api from "./api";

export const getLeaderboard = async (
  token: string
) => {

  const response = await api.get(
    "/leaderboard/",
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;

};