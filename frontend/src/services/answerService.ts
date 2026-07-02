import axios from "axios";

const API = "http://localhost:8000";

export const submitAnswer = async (
  questionId: number,
  answer: string,
  token: string
) => {
  const response = await axios.post(
    `${API}/answers/`,
    {
      question_id: questionId,
      answer_text: answer,
      transcript: answer,
      audio_path: "",
      time_taken: 30,
    },
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
};