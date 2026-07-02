from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.coding import CodeRequest

from app.coding.executor import CodeExecutor
from app.coding.testcase import TestCaseRunner
from app.coding.ai_review import CodeReview
from app.auth.oauth2 import get_current_user
from app.models.user import User

router = APIRouter(
    prefix="/coding",
    tags=["Coding"]
)


@router.post("/submit")
def submit_code(
    request: CodeRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    execution = CodeExecutor.execute_python(
        request.code
    )

    testcase = TestCaseRunner.evaluate(
        execution.get("stdout", ""),
        "Expected Output"
    )

    ai_review = CodeReview.review(
        request.code,
        getattr(request, "question", "")
    )

    passed = testcase.get("passed", False)

    score = 100 if passed else 40

    feedback = ai_review

    if isinstance(ai_review, dict):
        feedback = ai_review.get(
            "feedback",
            str(ai_review)
        )

    return {

        "passed": passed,

        "score": score,

        "execution_time": execution.get(
            "execution_time",
            "0.01 sec"
        ),

        "feedback": feedback,

        "result": execution.get(
            "stdout",
            "No Output"
        ),

        "execution": execution,

        "test_case": testcase,

        "ai_review": ai_review

    }
@router.get("/question")
def get_question(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return {
        "id": 1,
        "title": "Two Sum",
        "difficulty": "Easy",
        "description": """
Given an array of integers nums and an integer target,
return indices of the two numbers such that they add up to target.
""",
        "sample_input": "[2,7,11,15], target=9",
        "sample_output": "[0,1]"
    }