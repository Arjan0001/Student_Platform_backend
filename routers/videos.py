from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
import sys
sys.path.append('..')
from database import get_db
from models import Video
from schemas import VideoResponse
from typing import List, Optional

router = APIRouter(prefix="/videos", tags=["Videos"])

@router.get("", response_model=List[VideoResponse])
def get_videos(
    subject_id: Optional[int] = Query(None),
    topic_id: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Video)
    
    if subject_id:
        query = query.filter(Video.subject_id == subject_id)
    if topic_id:
        query = query.filter(Video.topic_id == topic_id)
    
    videos = query.all()
    return videos
