from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
import sys
sys.path.append('..')
from database import get_db
from models import PracticeQuestion
from schemas import PracticeQuestionResponse
from typing import List, Optional

router = APIRouter(prefix="/practice", tags=["Practice"])

@router.get("", response_model=List[PracticeQuestionResponse])
def get_practice_questions(
    subject_id: Optional[int] = Query(None),
    topic_id: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(PracticeQuestion)
    
    if subject_id:
        query = query.filter(PracticeQuestion.subject_id == subject_id)
    if topic_id:
        query = query.filter(PracticeQuestion.topic_id == topic_id)
    
    questions = query.all()
    return questions
