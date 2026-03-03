from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
import sys
sys.path.append('..')
from database import get_db
from models import QuizQuestion
from schemas import QuizQuestionResponse, QuizSubmitRequest, QuizSubmitResponse
from typing import List, Optional

router = APIRouter(prefix="/quiz", tags=["Quiz"])

@router.get("", response_model=List[QuizQuestionResponse])
def get_quiz_questions(
    subject_id: Optional[int] = Query(None),
    topic_id: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(QuizQuestion)
    
    if subject_id:
        query = query.filter(QuizQuestion.subject_id == subject_id)
    if topic_id:
        query = query.filter(QuizQuestion.topic_id == topic_id)
    
    questions = query.all()
    return questions

@router.post("/submit", response_model=QuizSubmitResponse)
def submit_quiz(request: QuizSubmitRequest, db: Session = Depends(get_db)):
    question = db.query(QuizQuestion).filter(QuizQuestion.id == request.question_id).first()
    
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    correct = question.correct_option == request.selected_option
    
    return QuizSubmitResponse(
        correct=correct,
        correct_option=question.correct_option,
        explanation=question.explanation
    )
