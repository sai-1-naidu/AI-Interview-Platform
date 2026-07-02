import { useEffect, useState } from "react";
import { getAnalytics } from "../../services/analyticsService";

import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  ArcElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from "chart.js";

import {
  Line,
  Pie,
  Bar,
} from "react-chartjs-2";

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  ArcElement,
  BarElement,
  Title,
  Tooltip,
  Legend
);

export default function Analytics() {

  const [data, setData] = useState<any>(null);

  const token = localStorage.getItem("token")!;
  useEffect(() => {

    loadAnalytics();

  }, []);

  const loadAnalytics = async () => {
  const result = await getAnalytics(token!);
  setData(result);
};

  if (!data)
    return (
      <h2 className="text-center mt-5">
        Loading Analytics...
      </h2>
    );
 const lineData = {

  labels: data.history.map((h: any) => h.date),

  datasets: [

    {

      label: "Interview Score",

      data: data.history.map((h: any) => h.score),

      borderColor: "#0d6efd",

      backgroundColor: "#0d6efd",

      tension: 0.4,

    },

  ],

};
const pieData = {

  labels: ["Completed", "Pending"],

  datasets: [

    {

      data: [

        data.completed_interviews,

        data.total_interviews - data.completed_interviews,

      ],

      backgroundColor: [

        "#198754",

        "#dc3545",

      ],

    },

  ],

};
const barData = {

  labels: [
    "Technical",
    "Communication",
    "Confidence",
    "Grammar",
  ],

  datasets: [

    {

      label: "Average Skill Score",

      data: [

        data.technical_average,

        data.communication_average,

        data.confidence_average,

        data.grammar_average,

      ],

      backgroundColor: [
        "#0d6efd",
        "#198754",
        "#ffc107",
        "#0dcaf0",
      ],

      borderRadius: 8,

    },

  ],

};
  
  

  return (

    <div className="container mt-5">

      <h2 className="mb-4">
        📊 Interview Analytics
      </h2>

      <div className="row">

        <div className="col-md-3">

          <div className="card shadow">

            <div className="card-body text-center">

              <h1 className="text-primary">
                {data.total_interviews}
              </h1>

              <h5>Total Interviews</h5>

            </div>

          </div>

        </div>

        <div className="col-md-3">

          <div className="card shadow">

            <div className="card-body text-center">

              <h1 className="text-success">
                {data.completed_interviews}
              </h1>

              <h5>Completed</h5>

            </div>

          </div>

        </div>

        <div className="col-md-3">

          <div className="card shadow">

            <div className="card-body text-center">

              <h1 className="text-warning">
                {data.average_score}
              </h1>

              <h5>Average Score</h5>

            </div>

          </div>

        </div>

        <div className="col-md-3">

          <div className="card shadow">

            <div className="card-body text-center">

              <h1 className="text-danger">
                {data.highest_score}
              </h1>

              <h5>Highest Score</h5>

            </div>

          </div>

        </div>
        <hr className="my-5" />

<div className="row">

  <div className="col-lg-6">

    <div className="card shadow">

      <div className="card-header">

        📈 Score Trend

      </div>

      <div className="card-body">

        <Line data={lineData} />

      </div>

    </div>

  </div>

  <div className="col-lg-6">

    <div className="card shadow">

      <div className="card-header">

        🥧 Interview Completion

      </div>

      <div className="card-body">

        <Pie data={pieData} />

      </div>

    </div>

  </div>

</div>

<div className="card shadow mt-5">

  <div className="card-header">

    📊 Performance Overview

  </div>

  <div className="card-body">

    <Bar data={barData} />

  </div>

</div>
<div className="card mt-5 shadow">

  <div className="card-header">

    📜 Interview History

  </div>

  <div className="card-body">

    <table className="table table-striped">

      <thead>

        <tr>

          <th>Date</th>

          <th>Domain</th>

          <th>Difficulty</th>

          <th>Score</th>

        </tr>

      </thead>

      <tbody>

        {data.history.map((item: any, index: number) => (

          <tr key={index}>

            <td>{item.date}</td>

            <td>{item.domain}</td>

            <td>{item.difficulty}</td>

            <td>{item.score}</td>

          </tr>

        ))}

      </tbody>

    </table>

  </div>

</div>

      </div>

    </div>

  );

}