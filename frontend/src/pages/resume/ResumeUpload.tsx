import { useState } from "react";
import { uploadResume } from "../../services/resumeService";

export default function ResumeUpload() {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a PDF.");
      return;
    }

    try {
      setLoading(true);

      const token = localStorage.getItem("token")!;

      const data = await uploadResume(file, token);

      setResult(data);

      alert("Resume uploaded successfully!");

    } catch (err) {
      console.error(err);
      alert("Upload failed.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container mt-5">

      <div className="card shadow p-5">

        <h2 className="text-center mb-4">
          📄 AI Resume Analyzer
        </h2>

        <input
          type="file"
          accept=".pdf"
          className="form-control"
          onChange={(e) =>
            setFile(
              e.target.files
                ? e.target.files[0]
                : null
            )
          }
        />

        <button
          className="btn btn-primary mt-4"
          onClick={handleUpload}
          disabled={loading}
        >
          {loading ? "Uploading..." : "Upload Resume"}
        </button>

        {result && (

          <div className="mt-5">

            <hr />

            <h3>📊 ATS Score</h3>

            <div className="display-4 text-success">
              {result.analysis.ats_score}/100
            </div>

            <hr />

            <h4>✅ Strengths</h4>

            <ul>
              {result.analysis.strengths?.map(
                (item: string, index: number) => (
                  <li key={index}>{item}</li>
                )
              )}
            </ul>

            <h4>❌ Weaknesses</h4>

            <ul>
              {result.analysis.weaknesses?.map(
                (item: string, index: number) => (
                  <li key={index}>{item}</li>
                )
              )}
            </ul>

            <h4>💡 Suggestions</h4>

            <ul>
              {result.analysis.suggestions?.map(
                (item: string, index: number) => (
                  <li key={index}>{item}</li>
                )
              )}
            </ul>

          </div>

        )}

      </div>

    </div>
  );
}