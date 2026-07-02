import Navbar from "../../components/dashboard/Navbar";
import DashboardCard from "../../components/dashboard/DashboardCard";
import PerformanceChart from "../../components/dashboard/PerformanceChart";
import { useNavigate } from "react-router-dom";
import { useEffect, useState } from "react";
import { getDashboard } from "../../services/dashboardService";

export default function Dashboard() {
  const navigate = useNavigate();
  const token = localStorage.getItem("token")!;

const [dashboard, setDashboard] = useState<any>(null);

useEffect(() => {
  loadDashboard();
}, []);

const loadDashboard = async () => {
  try {
    const data = await getDashboard(token);
    setDashboard(data);
  } catch (err) {
    console.error(err);
  }
};

if (!dashboard) {
  return (
    <>
      <Navbar />
      <div className="container mt-5 text-center">
        <h3>Loading Dashboard...</h3>
      </div>
    </>
  );
}

  const userName =
    localStorage.getItem("userName") || "Candidate";

  return (
    <>
      <Navbar />

      <div className="container mt-4">

        {/* Welcome Card */}
        <div className="card bg-primary text-white shadow mb-4">
          <div className="card-body">
            <h2>Welcome, {userName} 👋</h2>
            <p className="mb-0">
              Ready for today's AI Interview? Track your progress and improve your skills.
            </p>
          </div>
        </div>

        {/* Statistics */}
        <div className="row g-4">

          <div className="col-md-3">
            <DashboardCard
              title="Total Interviews"
              value={dashboard.total_interviews}
            />
          </div>

          <div className="col-md-3">
            <DashboardCard
              title="Average Score"
              value={`${dashboard.average_score}/10`}
            />
          </div>

          <div className="col-md-3">
            <DashboardCard
              title="Resume"
              value={dashboard.resume_uploaded ? "Uploaded" : "Not Uploaded"}
            />
          </div>

          <div className="col-md-3">
            <DashboardCard
              title="Accuracy"
              value={`${dashboard.accuracy}%`}
            />
          </div>

        </div>

        {/* Performance Chart */}
        <PerformanceChart interviews={dashboard.recent_interviews} />

        <div className="row mt-4">

          {/* Recent Interviews */}
          <div className="col-lg-8">

            <div className="card shadow">

              <div className="card-header">
                <h4 className="mb-0">
                  Recent Interviews
                </h4>
              </div>

              <div className="card-body">

                <table className="table table-hover">

                  <thead>
                    <tr>
                      <th>Date</th>
                      <th>Domain</th>
                      <th>Difficulty</th>
                      <th>Score</th>
                      <th>Status</th>
                    </tr>
                  </thead>

                 
                  <tbody>

{dashboard.recent_interviews.length === 0 ? (

<tr>

<td colSpan={5} className="text-center">

No interviews yet

</td>

</tr>

) : (

dashboard.recent_interviews.map((item: any) => (

<tr key={item.id}>

<td>{item.date}</td>

<td>{item.domain}</td>

<td>{item.difficulty}</td>

<td>{item.score}</td>

<td>

<span className="badge bg-success">

{item.status}

</span>

</td>

</tr>

))

)}

</tbody>

                </table>

              </div>

            </div>

          </div>

          {/* Quick Actions */}
          <div className="col-lg-4">

            <div className="card shadow">

              <div className="card-header">
                <h4 className="mb-0">
                  Quick Actions
                </h4>
              </div>

              <div className="card-body d-grid gap-3">

                <button
                  className="btn btn-primary"
                  onClick={() => navigate("/interview/setup")}
                >
                  🎤 Start Interview
                </button>

                <button
                  className="btn btn-secondary"
                  onClick={() => navigate("/interview/history")}
                >
                  📜 Interview History
                </button>

                <button
                  className="btn btn-success w-100"
                  onClick={() => navigate("/resume")}
                >
                  📄 Upload Resume
                </button>

                <button
                  className="btn btn-warning"
                  onClick={() => navigate("/coding")}
                >
                  💻 Coding Round
                </button>

                <button
                  className="btn btn-info"
                  onClick={() => navigate("/profile")}
                >
                  👤 My Profile
                </button>

                <button className="btn btn-danger mt-3" onClick={() => navigate("/interview/voice")}>
                  🎤 Voice Interview
                </button>
                <button
  className="btn btn-dark"
  onClick={() => navigate("/analytics")}
>
  📊 Analytics
</button>
<button
  className="btn btn-warning"
  onClick={() => navigate("/leaderboard")}
>
  🏆 Leaderboard
</button>


              </div>

            </div>

            {/* Progress Card */}
            <div className="card shadow mt-4">

              <div className="card-body">

                <h5>Learning Progress</h5>

                <p className="mb-2">
                  Interview Preparation
                </p>

                <div className="progress mb-3">
                  <div
                    className="progress-bar bg-success"
                    style={{ width: "80%" }}
                  >
                    80%
                  </div>
                </div>

                <p className="mb-2">
                  Coding Practice
                </p>

                <div className="progress">
                  <div
                    className="progress-bar bg-warning"
                    style={{ width: "60%" }}
                  >
                    60%
                  </div>
                </div>

              </div>

            </div>

          </div>

        </div>

      </div>
    </>
  );
}