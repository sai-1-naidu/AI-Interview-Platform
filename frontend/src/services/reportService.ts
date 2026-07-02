import api from "./api";

export const getInterviewReport = async (
  interviewId: number,
  token: string
) => {

  const response = await api.get(
    `/report/${interviewId}`,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
};