import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { getInterviewHistory } from "../../services/interviewService";

export default function InterviewHistory() {
  const navigate = useNavigate();

  const [history, setHistory] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadHistory();
  }, []);

  const loadHistory = async () => {
    try {
      const token = localStorage.getItem("token")!;

      const data = await getInterviewHistory(token);

      setHistory(data);
    } catch (error) {
      console.error(error);
      alert("Failed to load interview history.");
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="container mt-5 text-center">
        <h3>Loading Interview History...</h3>
      </div>
    );
  }

  return (
    <div className="container mt-5">

      <div className="card shadow">

        <div className="card-header bg-primary text-white">
          <h3 className="mb-0">📜 Interview History</h3>
        </div>

        <div className="card-body">

          {history.length === 0 ? (
            <div className="alert alert-warning">
              No interview history found.
            </div>
          ) : (

            <table className="table table-hover">

              <thead className="table-dark">
                <tr>
                  <th>ID</th>
                  <th>Date</th>
                  <th>Domain</th>
                  <th>Difficulty</th>
                  <th>Status</th>
                  <th>Score</th>
                  <th>Action</th>
                </tr>
              </thead>

              <tbody>

                {history.map((item: any) => (

                  <tr key={item.id}>

                    <td>{item.id}</td>

                    <td>{item.date}</td>

                    <td>{item.domain}</td>

                    <td>{item.difficulty}</td>

                    <td>
                      <span
                        className={
                          item.status === "Completed"
                            ? "badge bg-success"
                            : "badge bg-warning text-dark"
                        }
                      >
                        {item.status}
                      </span>
                    </td>

                    <td>
                      <span className="badge bg-info">
                        {item.score}/10
                      </span>
                    </td>

                    <td>

                      <button
                        className="btn btn-primary btn-sm"
                        onClick={() => {

                          localStorage.setItem(
                            "interviewId",
                            item.id.toString()
                          );

                          navigate("/interview/result");

                        }}
                      >
                        View Result
                      </button>

                    </td>

                  </tr>

                ))}

              </tbody>

            </table>

          )}

        </div>

      </div>

    </div>
  );
}