from io import BytesIO

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


class PDFService:

    @staticmethod
    def generate(report):

        buffer = BytesIO()

        doc = SimpleDocTemplate(buffer)

        styles = getSampleStyleSheet()

        story = []

        story.append(
            Paragraph(
                "<b>Nihaa AI Interview Report</b>",
                styles["Title"]
            )
        )

        story.append(Spacer(1,20))

        story.append(
            Paragraph(
                f"Overall Score : {report['overall_score']}%",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                f"Technical : {report['technical_score']}%",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Communication : {report['communication_score']}%",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Confidence : {report['confidence_score']}%",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Grammar : {report['grammar_score']}%",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Questions : {report['answered_questions']} / {report['total_questions']}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Status : {report['status']}",
                styles["Normal"]
            )
        )

        doc.build(story)

        buffer.seek(0)

        return buffer