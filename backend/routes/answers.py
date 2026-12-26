import uuid

from fastapi import APIRouter, Request, Depends, HTTPException
from sqlalchemy.orm import Session
from auth.utils import get_current_user
from db.session import get_db
from db.models import User, Quiz, UploadedFile, QuizAttempt, UserAnswer

router = APIRouter()


@router.post("/")
async def check_answers(request: Request, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        data = await request.json()
        quiz_id = uuid.UUID(data["quizData"]["quiz_id"])
        answers = data["userAnswers"]
        if isinstance(answers, list):
            answers = {item["question_id"]: item["answer"] for item in answers}
        if not isinstance(answers, dict):
            raise ValueError
    except (AttributeError, KeyError, TypeError, ValueError):
        raise HTTPException(status_code=422, detail="Invalid quiz submission.")

    quiz = db.query(Quiz).join(UploadedFile).filter(
        Quiz.id == quiz_id, UploadedFile.user_id == current_user.id
    ).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found.")
    if set(answers) - {str(q.id) for q in quiz.questions}:
        raise HTTPException(status_code=422, detail="Unknown question.")

    attempt = QuizAttempt(user_id=current_user.id, quiz_id=quiz.id, score=0)
    results = []
    for question in quiz.questions:
        answer = answers.get(str(question.id))
        if answer is not None and (not isinstance(answer, str) or answer not in question.options):
            raise HTTPException(status_code=422, detail="Unknown answer.")
        correct = answer is not None and answer == question.correct_answer
        attempt.score += int(correct)
        attempt.answers.append(UserAnswer(
            user_id=current_user.id, question_id=question.id,
            answer=answer, is_correct=correct
        ))
        results.append({
            "id": str(question.id), "question": question.text,
            "user_answer": answer, "correct_answer": question.correct_answer,
            "is_correct": correct, "explanation": question.explanation
        })

    db.add(attempt)
    db.commit()
    return {"results": results}
