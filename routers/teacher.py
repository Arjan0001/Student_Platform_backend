from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import sys
sys.path.append('..')
from database import get_db
from models import QuizQuestion, Video, PracticeQuestion, User
from schemas import (
    QuizQuestionCreate, VideoCreate, PracticeQuestionCreate,
    UserResponse
)
from typing import List

router = APIRouter(prefix="/teacher", tags=["Teacher"])

@router.post("/questions")
def add_quiz_question(request: QuizQuestionCreate, db: Session = Depends(get_db)):
    question = QuizQuestion(**request.model_dump())
    db.add(question)
    db.commit()
    db.refresh(question)
    return {"message": "Quiz question added successfully", "id": question.id}

@router.post("/videos")
def add_video(request: VideoCreate, db: Session = Depends(get_db)):
    video = Video(**request.model_dump())
    db.add(video)
    db.commit()
    db.refresh(video)
    return {"message": "Video added successfully", "id": video.id}

@router.post("/practice")
def add_practice_question(request: PracticeQuestionCreate, db: Session = Depends(get_db)):
    question = PracticeQuestion(**request.model_dump())
    db.add(question)
    db.commit()
    db.refresh(question)
    return {"message": "Practice question added successfully", "id": question.id}

@router.get("/students", response_model=List[UserResponse])
def get_students(db: Session = Depends(get_db)):
    students = db.query(User).filter(User.role == "student").all()
    return students
