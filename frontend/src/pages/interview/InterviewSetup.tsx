import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { startInterview } from "../../services/interviewService";

export default function InterviewSetup() {
  const navigate = useNavigate();

  const [domain, setDomain] = useState(1);
  const [difficulty, setDifficulty] = useState(1);
  const [duration, setDuration] = useState(20);
  const [loading, setLoading] = useState(false);

  const handleStart = async () => {
    try {
      setLoading(true);

      const token = localStorage.getItem("token");

      if (!token) {
        alert("Please login first.");
        navigate("/login");
        return;
      }

      const interview = {
        domain_id: domain,
        difficulty_id: difficulty,
        interview_type_id: 1,
        duration: duration,
      };

      const response = await startInterview(interview, token);

      localStorage.setItem(
        "interviewId",
        response.id.toString()
      );

      navigate("/interview/live");
    } catch (error) {
      console.error(error);
      alert("Failed to start interview.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container mt-5">
      <h2>Interview Setup</h2>

      <div className="card p-4 mt-4">

        <label className="form-label">Domain</label>

        <select
          className="form-select mb-3"
          value={domain}
          onChange={(e) => setDomain(Number(e.target.value))}
        >
          <option value={1}>Python</option>
          <option value={2}>Java</option>
          <option value={3}>React</option>
        </select>

        <label className="form-label">Difficulty</label>

        <select
          className="form-select mb-3"
          value={difficulty}
          onChange={(e) => setDifficulty(Number(e.target.value))}
        >
          <option value={1}>Easy</option>
          <option value={2}>Medium</option>
          <option value={3}>Hard</option>
        </select>

        <label className="form-label">Duration</label>

        <select
          className="form-select mb-4"
          value={duration}
          onChange={(e) => setDuration(Number(e.target.value))}
        >
          <option value={15}>15 Minutes</option>
          <option value={30}>30 Minutes</option>
          <option value={45}>45 Minutes</option>
        </select>

        <button
          className="btn btn-primary"
          onClick={handleStart}
          disabled={loading}
        >
          {loading ? "Starting..." : "Start AI Interview"}
        </button>

      </div>
    </div>
  );
}