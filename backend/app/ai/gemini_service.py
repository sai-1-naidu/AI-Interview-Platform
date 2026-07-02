import json
from pydoc import text
import re
from urllib import response

from app.models import answer, question
import google.generativeai as genai

from app.core.config import GEMINI_API_KEY


# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Load Model
model = genai.GenerativeModel("gemini-2.5-flash")


class GeminiService:

    @staticmethod
    def parse_json_response(response_text: str):
        """
        Convert Gemini response into Python object.
        Removes markdown code blocks if present.
        """

        try:

            cleaned = re.sub(
                r"```json\s*|```",
                "",
                response_text
            ).strip()

            return json.loads(cleaned)

        except Exception as e:

            print("JSON Parse Error:", e)
            print("Response Text:", response_text)

            return None

    @staticmethod
    def generate_questions(
        domain: str,
        difficulty: str,
        number_of_questions: int
    ):

        prompt = f"""
You are an expert technical interviewer.

Generate exactly {number_of_questions} interview questions.

Domain:
{domain}

Difficulty:
{difficulty}

Return ONLY JSON.

Example:

[
    {{
        "question":"Explain Python Decorators",
        "difficulty":"{difficulty}",
        "type":"Technical"
    }}
]
"""

        try:

            response = model.generate_content(prompt)

            questions = GeminiService.parse_json_response(
                response.text
            )

            if questions is None:
                return []

            return questions

        except Exception as e:

            print("Gemini Error:", e)

            return []

    @staticmethod
    def evaluate_answer(question: str, answer: str):

        prompt = f"""
You are a Senior Software Engineer interviewer.

Evaluate the candidate answer.

Question:
{question}

Candidate Answer:
{answer}

Return ONLY valid JSON.

{{
    "technical_score":90,
    "communication_score":88,
    "confidence_score":91,
    "grammar_score":95,
    "overall_score":91,
    "strengths":"Excellent explanation.",
    "weaknesses":"Need more real-world examples.",
    "feedback":"Good understanding of the topic."
}}
"""

        try:

            response = model.generate_content(prompt)

            print("\n========== GEMINI RESPONSE ==========")
            print(response.text)
            print("=====================================\n")

            result = GeminiService.parse_json_response(response.text)

            if result is None:

                return {
                "technical_score": 0,
                "communication_score": 0,
                "confidence_score": 0,
                "grammar_score": 0,
                "overall_score": 0,
                "strengths": "No response",
                "weaknesses": "Gemini returned invalid JSON",
                "feedback": response.text
            }

            return result

        except Exception as e:

            print("Gemini Error:", e)

            return {
            "technical_score": 0,
            "communication_score": 0,
            "confidence_score": 0,
            "grammar_score": 0,
            "overall_score": 0,
            "strengths": "",
            "weaknesses": "",
            "feedback": str(e)
        }
    @staticmethod
    def analyze_resume(
        resume_text: str
    ):

        prompt = f"""
Analyze this resume.

Resume:

{resume_text}

Return ONLY JSON.

{{
    "ats_score":85,

    "missing_keywords":[
        "Docker",
        "Redis",
        "CI/CD"
    ],

    "strengths":[
        "Python",
        "FastAPI",
        "Machine Learning"
    ],

    "improvements":[
        "Add measurable achievements.",
        "Mention deployment experience."
    ]
}}
"""

        try:

            response = model.generate_content(prompt)

            result = GeminiService.parse_json_response(
                response.text
            )

            if result is None:
                return {}

            return result

        except Exception as e:

            print("Gemini Error:", e)

            return {}

    def generate_feedback(interview_summary: str):

        prompt = f"""
You are Nihaa, an expert technical interviewer.

Interview Summary:

{interview_summary}

Evaluate the complete interview.

Return ONLY valid JSON.

{{
    "overall_score":90,
    "communication":88,
    "technical":92,
    "confidence":89,
    "strengths":[
        "Strong Python fundamentals",
        "Good communication"
    ],
    "weaknesses":[
        "Needs better exception handling knowledge"
    ],
    "recommendation":"Practice Python OOP, SQL and DSA."
}}
"""

        return GeminiService.generate_json(prompt)
    @staticmethod
    def generate_json(prompt: str):
        try:
            response = model.generate_content(prompt)
            print("\n============= GEMINI RAW RESPONSE ==============")
            print(response.text)
            print("=========================================\n")

            result = GeminiService.parse_json_response(
                response.text
            )

            if result is None:
                return {}

            return result
        except Exception as e:
            return {
                "error": str(e)
            }
        