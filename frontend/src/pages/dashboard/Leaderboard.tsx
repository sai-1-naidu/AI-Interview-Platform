import { useEffect, useState } from "react";
import { getLeaderboard } from "../../services/leaderboardService";

export default function Leaderboard() {

  const token = localStorage.getItem("token")!;

  const [leaders, setLeaders] = useState<any[]>([]);

  const [loading, setLoading] = useState(true);

  useEffect(() => {

    loadLeaderboard();

  }, []);

  const loadLeaderboard = async () => {

    try {

      const data = await getLeaderboard(token);

      setLeaders(data);

    } catch (err) {

      console.error(err);

    } finally {

      setLoading(false);

    }

  };

  if (loading) {

    return (

      <div className="container mt-5 text-center">

        <h3>Loading Leaderboard...</h3>

      </div>

    );

  }

  return (

    <div className="container mt-5">

      <div className="card shadow">

        <div className="card-header bg-warning">

          <h2 className="text-center">

            🏆 Leaderboard

          </h2>

        </div>

        <div className="card-body">

          <table className="table table-hover align-middle">

            <thead className="table-dark">

              <tr>

                <th>Rank</th>

                <th>Candidate</th>

                <th>Average Score</th>

                <th>Completed Interviews</th>

              </tr>

            </thead>

            <tbody>

              {leaders.map((user) => (

                <tr key={user.user_id}>

                  <td>

                    {user.rank === 1
                      ? "🥇"
                      : user.rank === 2
                      ? "🥈"
                      : user.rank === 3
                      ? "🥉"
                      : user.rank}

                  </td>

                  <td>

                    {user.name}

                  </td>

                  <td>

                    <span className="badge bg-success fs-6">

                      {user.average_score}

                    </span>

                  </td>

                  <td>

                    {user.completed_interviews}

                  </td>

                </tr>

              ))}

            </tbody>

          </table>

        </div>

      </div>

    </div>

  );

}