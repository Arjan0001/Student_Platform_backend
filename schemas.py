from pydantic import BaseModel, EmailStr
from typing import Optional

# Auth Schemas
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    id: int
    name: str
    role: str

# Subject Schemas
class SubjectResponse(BaseModel):
    id: int
    name: str
    
    class Config:
        from_attributes = True

# Topic Schemas
class TopicResponse(BaseModel):
    id: int
    subject_id: int
    name: str
    
    class Config:
        from_attributes = True

# Quiz Schemas
class QuizQuestionResponse(BaseModel):
    id: int
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    
    class Config:
        from_attributes = True

class QuizSubmitRequest(BaseModel):
    question_id: int
    selected_option: str

class QuizSubmitResponse(BaseModel):
    correct: bool
    correct_option: str
    explanation: Optional[str]

class QuizQuestionCreate(BaseModel):
    subject_id: int
    topic_id: int
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_option: str
    explanation: Optional[str] = None

# Video Schemas
class VideoResponse(BaseModel):
    id: int
    subject_id: int
    topic_id: int
    title: str
    youtube_url: str
    
    class Config:
        from_attributes = True

class VideoCreate(BaseModel):
    subject_id: int
    topic_id: int
    title: str
    youtube_url: str

# Practice Schemas
class PracticeQuestionResponse(BaseModel):
    id: int
    subject_id: int
    topic_id: int
    question: str
    solution: str
    
    class Config:
        from_attributes = True

class PracticeQuestionCreate(BaseModel):
    subject_id: int
    topic_id: int
    question: str
    solution: str

# User Schemas
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str
    
    class Config:
        from_attributes = True
