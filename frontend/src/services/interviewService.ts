import api from "./api";

export const startInterview = async (
  data: any,
  token: string
) => {
  const response = await api.post(
    "/interview/start",
    data,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
};

export const getQuestions = async (
  interviewId: number,
  token: string
) => {
  const response = await api.get(
    `/questions/interview/${interviewId}`,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
};

export const saveAnswer = async (
  data: any,
  token: string
) => {
  const response = await api.post(
    "/answers",
    data,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
};

export const getFeedback = async (
  answerId: number,
  token: string
) => {
  const response = await api.get(
    `/feedback/${answerId}`,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
};
export const getInterviewHistory = async (
  token: string
) => {

  const response = await api.get(
    "/interview/history",
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
};