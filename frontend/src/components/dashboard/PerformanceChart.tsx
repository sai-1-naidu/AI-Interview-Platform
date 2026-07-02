import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from "chart.js";

import { Line } from "react-chartjs-2";

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

interface Props {
  interviews: any[];
}

export default function PerformanceChart({ interviews }: Props) {

  if (interviews.length === 0) {
    return (
      <div className="card shadow p-4 mt-4">
        <h4>Performance Analytics</h4>
        <div className="text-center text-muted py-5">
          No interview data available
        </div>
      </div>
    );
  }

  const data = {
    labels: interviews.map((_, index) => `Interview ${index + 1}`),
    datasets: [
      {
        label: "Overall Score",
        data: interviews.map(i => i.score),
        borderColor: "#0d6efd",
        backgroundColor: "#0d6efd",
        tension: 0.4,
      },
    ],
  };

  return (
    <div className="card shadow p-4 mt-4">
      <h4>Performance Analytics</h4>
      <Line data={data} />
    </div>
  );
}