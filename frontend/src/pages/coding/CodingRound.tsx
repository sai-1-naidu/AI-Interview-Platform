import { useEffect, useState } from "react";
import { getCodingQuestion, submitCode } from "../../services/codingService";

export default function CodingRound() {
  const [question, setQuestion] = useState<any>(null);
  const [code, setCode] = useState("");
  const [result, setResult] = useState<any>(null);

  useEffect(() => {
    loadQuestion();
  }, []);

  const loadQuestion = async () => {
    try {
      const token = localStorage.getItem("token")!;

      const data = await getCodingQuestion(token);

      setQuestion(data);
    } catch (error) {
      console.log(error);
      alert("Failed to load coding question.");
    }
  };

  const handleSubmit = async () => {
    try {
      const token = localStorage.getItem("token")!;

      const response = await submitCode(
        {
          question_id: question.id,
          language: "python",
          code: code,
        },
        token
      );

      setResult(response);
    } catch (error) {
      console.log(error);
      alert("Submission failed.");
    }
  };

  if (!question) {
    return <h3 className="text-center mt-5">Loading...</h3>;
  }

  return (
    <div className="container mt-5">

      <div className="card shadow p-4">

        <h2>{question.title}</h2>

        <span className="badge bg-primary">
          {question.difficulty}
        </span>

        <hr />

        <p>{question.description}</p>

        <h5>Sample Input</h5>
        <pre>{question.sample_input}</pre>

        <h5>Sample Output</h5>
        <pre>{question.sample_output}</pre>

        <textarea
          rows={12}
          className="form-control mt-4"
          placeholder="Write Python code..."
          value={code}
          onChange={(e) => setCode(e.target.value)}
        />

        <button
          className="btn btn-success mt-3"
          onClick={handleSubmit}
        >
          Submit Code
        </button>

        {result && (
  <div className="card mt-4 border-success">

    <div className="card-header bg-success text-white">
      Coding Evaluation
    </div>

    <div className="card-body">

      <h5>
        Score : {result.score}/100
      </h5>

      <p>
        <strong>Status :</strong>{" "}
        {result.passed ? "Passed ✅" : "Failed ❌"}
      </p>

      <p>
        <strong>Execution Time :</strong>{" "}
        {result.execution_time}
      </p>

      <p>
        <strong>Feedback :</strong>
      </p>

      <div className="alert alert-secondary">
        {result.feedback}
      </div>

    </div>

  </div>
)}
      </div>

    </div>
  );
}