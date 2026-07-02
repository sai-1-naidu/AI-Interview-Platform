from unittest import result

from app.ai.gemini_service import GeminiService


class InterviewFlow:

    @staticmethod
    def start_interview(domain: str, difficulty: str):

        prompt = f"""
You are Nihaa, a professional AI interviewer.

Your name is Nihaa.

Introduce yourself in one friendly sentence.

Then ask ONLY ONE interview question.

Interview Domain:
{domain}

Difficulty:
{difficulty}

Return ONLY valid JSON.

{{
    "intro": "Hello! I'm Nihaa, your AI interviewer.",
    "question": "Tell me about yourself."
}}
"""

        return GeminiService.generate_json(prompt)

    @staticmethod
    def next_question(
    previous_question: str,
    candidate_answer: str
):

        prompt = f"""
You are Nihaa, a professional AI interviewer.

Previous Question:
{previous_question}

Candidate Answer:
{candidate_answer}

Evaluate the answer internally.

If the answer is good, ask a slightly harder follow-up question.
If the answer is weak, ask an easier follow-up question.

Return ONLY valid JSON.

{{
    "intro": "Good job!",
    "question": "Explain the difference between a list and a tuple in Python."
}}
"""

        result = GeminiService.generate_json(prompt)

        print("NEXT QUESTION RESULT:")
        print(result)

        return result