from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import sys
sys.path.append('..')
from database import get_db
from models import Subject, Topic
from schemas import SubjectResponse, TopicResponse
from typing import List

router = APIRouter(prefix="/subjects", tags=["Subjects"])

@router.get("", response_model=List[SubjectResponse])
def get_subjects(db: Session = Depends(get_db)):
    subjects = db.query(Subject).all()
    return subjects

@router.get("/{subject_id}/topics", response_model=List[TopicResponse])
def get_topics(subject_id: int, db: Session = Depends(get_db)):
    topics = db.query(Topic).filter(Topic.subject_id == subject_id).all()
    return topics
