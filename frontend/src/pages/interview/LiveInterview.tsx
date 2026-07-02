import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  getQuestions,
  saveAnswer,
} from "../../services/interviewService";

export default function LiveInterview() {
  const navigate = useNavigate();

  const [questions, setQuestions] = useState<any[]>([]);
  const [current, setCurrent] = useState(0);
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  // 20-minute timer
  const [timeLeft, setTimeLeft] = useState(20 * 60);

  useEffect(() => {
    loadQuestions();
  }, []);

  useEffect(() => {
    if (timeLeft <= 0) {
      alert("Interview Time Finished!");
      navigate("/interview/result");
      return;
    }

    const timer = setInterval(() => {
      setTimeLeft((prev) => prev - 1);
    }, 1000);

    return () => clearInterval(timer);
  }, [timeLeft]);

  const loadQuestions = async () => {
    try {
      const token = localStorage.getItem("token")!;
      const interviewId = Number(localStorage.getItem("interviewId"));

      const data = await getQuestions(interviewId, token);

      setQuestions(data);
    } catch (err) {
      console.log(err);
    }
  };

  const handleNext = async () => {
    try {
      setLoading(true);

      const token = localStorage.getItem("token")!;

      const result = await saveAnswer(
        {
          question_id: questions[current].id,
          answer_text: answer,
          transcript: answer,
          audio_path: null,
          time_taken: 30,
        },
        token
      );

      localStorage.setItem(
        "lastAnswerId",
        result.id.toString()
      );

      if (current < questions.length - 1) {
        setCurrent(current + 1);
        setAnswer("");
      } else {
        alert("Interview Completed");
        navigate("/interview/result");
      }
    } catch (err) {
      alert("Unable to save answer");
    } finally {
      setLoading(false);
    }
  };

  if (questions.length === 0) {
    return (
      <h3 className="text-center mt-5">
        Loading Questions...
      </h3>
    );
  }

  const minutes = Math.floor(timeLeft / 60);
  const seconds = timeLeft % 60;

  const progress =
    ((current + 1) / questions.length) * 100;

  return (
    <div className="container mt-5">

      <div className="d-flex justify-content-between">

        <h2>🎤 AI Interview</h2>

        <h4 className="text-danger">
          ⏱ {minutes}:{seconds
            .toString()
            .padStart(2, "0")}
        </h4>

      </div>

      <div className="progress mt-3">

        <div
          className="progress-bar"
          style={{
            width: `${progress}%`,
          }}
        >
          {Math.round(progress)}%
        </div>

      </div>

      <div className="card shadow p-4 mt-4">

        <h5>
          Question {current + 1} / {questions.length}
        </h5>

        <hr />

        <h4>
          {questions[current].question_text}
        </h4>

        <textarea
          className="form-control mt-4"
          rows={8}
          value={answer}
          placeholder="Type your answer..."
          onChange={(e) =>
            setAnswer(e.target.value)
          }
        />

        <button
          className="btn btn-success mt-4"
          disabled={
            loading ||
            answer.trim() === ""
          }
          onClick={handleNext}
        >
          {loading
            ? "Saving..."
            : current === questions.length - 1
            ? "Finish Interview"
            : "Next Question"}
        </button>

      </div>

    </div>
  );
}