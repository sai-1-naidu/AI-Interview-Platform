import { useEffect, useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";
import {downloadReport} from "../../utils/downloadReport";

export default function Results() {
  const [feedback, setFeedback] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  const navigate = useNavigate();

  useEffect(() => {
    loadFeedback();
  }, []);

  const loadFeedback = async () => {
    try {
      const answerId = localStorage.getItem("lastAnswerId");
      const token = localStorage.getItem("token");

      if (!answerId) {
        alert("No interview result found.");
        navigate("/dashboard");
        return;
      }

      const response = await axios.get(
        `http://localhost:8000/feedback/${answerId}`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      setFeedback(response.data);
    } catch (error) {
      console.error(error);
      alert("Failed to load interview results.");
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="container mt-5 text-center">
        <h3>Loading Results...</h3>
      </div>
    );
  }

  if (!feedback) {
    return (
      <div className="container mt-5 text-center">
        <h3>No Results Available</h3>
      </div>
    );
  }

  return (
    <div className="container mt-5">

      <div className="card shadow p-4">

        <h2 className="text-center mb-4">
          🎯 Interview Results
        </h2>

        <h3 className="text-success">
          Overall Score: {feedback.overall_score}/10
        </h3>

        <hr />

        <div className="row">

          <div className="col-md-6">
            <p><strong>Technical Score:</strong> {feedback.technical_score}</p>
            <p><strong>Communication Score:</strong> {feedback.communication_score}</p>
            <p><strong>Confidence Score:</strong> {feedback.confidence_score}</p>
          </div>

          <div className="col-md-6">
            <p><strong>Grammar Score:</strong> {feedback.grammar_score}</p>
            <p><strong>Problem Solving:</strong> {feedback.problem_solving_score}</p>
          </div>

        </div>

        <hr />

        <h4>✅ Strengths</h4>
        <p>{feedback.strengths}</p>

        <hr />

        <h4>❌ Weaknesses</h4>
        <p>{feedback.weaknesses}</p>

        <hr />

        <h4>🤖 AI Feedback</h4>
        <p>{feedback.ai_feedback}</p>

        <button
          className="btn btn-primary mt-4"
          onClick={() => downloadReport(feedback)}
        >
          Download Report
        </button>

        <button
          className="btn btn-secondary mt-4"
          onClick={() => navigate("/dashboard")}
        >
          Back to Dashboard
        </button>

      </div>

    </div>
  );
}