from dotenv import load_dotenv

# Load environment variables FIRST before any other imports
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import auth, subjects, quiz, videos, practice, teacher

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="School Project Backend", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Include routers
app.include_router(auth.router)
app.include_router(subjects.router)
app.include_router(quiz.router)
app.include_router(videos.router)
app.include_router(practice.router)
app.include_router(teacher.router)

@app.get("/")
def root():
    return {"message": "School Project Backend API"}
