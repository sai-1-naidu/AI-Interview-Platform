import jsPDF from "jspdf";

export const downloadReport = (feedback: any) => {
  const doc = new jsPDF();

  doc.setFontSize(20);
  doc.text("AI Interview Report", 20, 20);

  doc.setFontSize(12);

  doc.text(`Overall Score: ${feedback.overall_score}/10`, 20, 40);

  doc.text(
    `Technical Score: ${feedback.technical_score}`,
    20,
    55
  );

  doc.text(
    `Communication Score: ${feedback.communication_score}`,
    20,
    70
  );

  doc.text(
    `Confidence Score: ${feedback.confidence_score}`,
    20,
    85
  );

  doc.text(
    `Grammar Score: ${feedback.grammar_score}`,
    20,
    100
  );

  doc.text("Strengths:", 20, 120);

  doc.text(
    feedback.strengths || "N/A",
    20,
    130
  );

  doc.text("Weaknesses:", 20, 155);

  doc.text(
    feedback.weaknesses || "N/A",
    20,
    165
  );

  doc.text("AI Feedback:", 20, 190);

  doc.text(
    feedback.ai_feedback || "N/A",
    20,
    200,
    {
      maxWidth: 170,
    }
  );

  doc.save("Interview_Report.pdf");
};