import json

from app.ai.gemini_service import model


class CodeReview:

    @staticmethod
    def review(code: str, question: str):

        prompt = f"""
You are a senior Python interviewer.

Question:
{question}

Candidate Code:
{code}

Evaluate the solution and return ONLY valid JSON in this format:

{{
  "score": 0-100,
  "time_complexity": "",
  "space_complexity": "",
  "strengths": "",
  "weaknesses": "",
  "feedback": "",
  "optimized_solution": ""
}}

Do not include markdown or explanations outside the JSON.
"""

        response = model.generate_content(prompt)

        text = response.text.strip()

        if text.startswith("```json"):
            text = text.replace("```json", "").replace("```", "").strip()

        elif text.startswith("```"):
            text = text.replace("```", "").strip()

        return json.loads(text)