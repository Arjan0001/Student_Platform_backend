from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import sys
sys.path.append('..')
from database import get_db
from models import User
from schemas import LoginRequest, LoginResponse

router = APIRouter(prefix="/login", tags=["Auth"])

@router.post("", response_model=LoginResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    # Find user by email
    user = db.query(User).filter(User.email == request.email).first()
    
    # Check if user exists and password matches
    if not user or user.password != request.password:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    return LoginResponse(id=user.id, name=user.name, role=user.role)
