import api from "./api";

export const getCodingQuestion = async (token: string) => {
  const response = await api.get(
    "/coding/question",
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
};

export const submitCode = async (
  data: any,
  token: string
) => {
  const response = await api.post(
    "/coding/submit",
    data,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
};