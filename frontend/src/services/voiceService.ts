import axios from "axios";
import api from "./api";

export async function evaluateVoiceAnswer(
    data: any,
    token: string
) {

    const response = await axios.post(

        "http://127.0.0.1:8000/voice/evaluate",

        data,

        {
            headers: {
                Authorization: `Bearer ${token}`
            }
        }

    );

    return response.data;
}
export const getVoiceQuestion = async (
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