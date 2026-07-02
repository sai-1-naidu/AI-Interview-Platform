import { useEffect, useState } from "react";
import { getInterviewReport } from "../../services/reportService";
import {downloadReport} from "../../services/pdfService";

export default function FinalReport() {

  const [report, setReport] = useState<any>(null);

  const token = localStorage.getItem("token")!;
  const interviewId = Number(
    localStorage.getItem("interviewId")
  );

  useEffect(() => {

    loadReport();

  }, []);

  const loadReport = async () => {

    const data = await getInterviewReport(
      interviewId,
      token
    );

    setReport(data);

  };

  if (!report)
    return (
      <h2 className="text-center mt-5">
        Loading Report...
      </h2>
    );

 return (

  <div className="container mt-5">

    <div className="row justify-content-center">

      <div className="col-lg-10">

        <div className="card shadow-lg border-0">

          <div className="card-header bg-success text-white text-center">

            <h2>🎉 Interview Completed</h2>

            <p className="mb-0">
              Congratulations! Here is your AI Interview Report
            </p>

          </div>

          <div className="card-body">

            <div className="text-center mb-5">

              <h1 className="display-2 text-success">

                {report.overall_score}%

              </h1>

              <h4>Overall Performance</h4>

            </div>

            <div className="mt-4">

              <h5 className="mb-2">

                💻 Technical Skills

              </h5>

              <div className="progress mb-4" style={{ height: "28px" }}>

                <div
                  className="progress-bar bg-primary progress-bar-striped progress-bar-animated"
                  style={{
                    width: `${report.technical_score}%`
                  }}
                >

                  {report.technical_score}%

                </div>

              </div>

              <h5 className="mb-2">

                🗣 Communication

              </h5>

              <div className="progress mb-4" style={{ height: "28px" }}>

                <div
                  className="progress-bar bg-success progress-bar-striped progress-bar-animated"
                  style={{
                    width: `${report.communication_score}%`
                  }}
                >

                  {report.communication_score}%

                </div>

              </div>

              <h5 className="mb-2">

                😎 Confidence

              </h5>

              <div className="progress mb-4" style={{ height: "28px" }}>

                <div
                  className="progress-bar bg-warning progress-bar-striped progress-bar-animated"
                  style={{
                    width: `${report.confidence_score}%`
                  }}
                >

                  {report.confidence_score}%

                </div>

              </div>

              <h5 className="mb-2">

                ✍ Grammar

              </h5>

              <div className="progress mb-4" style={{ height: "28px" }}>

                <div
                  className="progress-bar bg-info progress-bar-striped progress-bar-animated"
                  style={{
                    width: `${report.grammar_score}%`
                  }}
                >

                  {report.grammar_score}%

                </div>

              </div>

            </div>

            <hr />

            <div className="row text-center">

              <div className="col-md-4">

                <div className="card shadow-sm">

                  <div className="card-body">

                    <h2 className="text-primary">

                      {report.total_questions}

                    </h2>

                    <p>Total Questions</p>

                  </div>

                </div>

              </div>

              <div className="col-md-4">

                <div className="card shadow-sm">

                  <div className="card-body">

                    <h2 className="text-success">

                      {report.answered_questions}

                    </h2>

                    <p>Answered</p>

                  </div>

                </div>

              </div>

              <div className="col-md-4">

                <div className="card shadow-sm">

                  <div className="card-body">

                    <h2 className="text-warning">

                      {report.status}

                    </h2>

                    <p>Status</p>

                  </div>

                </div>

              </div>

            </div>

            <hr />

            <div className="text-center mt-5">

              <button
  className="btn btn-success btn-lg me-3"
  onClick={() =>
    downloadReport(
      interviewId,
      token
    )
  }
>
  📄 Download Report
</button>

              <button
                className="btn btn-primary btn-lg"
                onClick={() => window.location.href="/dashboard"}
              >

                🏠 Back to Dashboard

              </button>

            </div>

          </div>

        </div>

      </div>

    </div>

  </div>

);
}