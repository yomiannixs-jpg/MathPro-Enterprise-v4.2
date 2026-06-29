# backend/app/main.py
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Dict
from app.core.domain_registry import MATH_DOMAINS, AlgorithmicQuestionEngine

app = FastAPI(title="MathPro Enterprise API Core", version="4.2")

# Memory caches to replace raw localized dropouts
ASSIGNMENT_BANK: Dict[str, dict] = {}
STUDENT_PROFILES = {
    "std_001": {"name": "Abayomi Annixs", "completed_tasks": 14, "bookmarks": []}
}

class AssignmentPayload(BaseModel):
    assignment_id: str
    title: str
    field: str
    topic: str
    difficulty: str
    question_count: int

@app.get("/api/v4/domains")
def get_domain_catalog():
    return {"status": "success", "catalog": MATH_DOMAINS}

@app.get("/api/v4/generate-questions")
def stream_virtual_bank(field: str, topic: str, difficulty: str, limit: int = 5):
    """Generates on-the-fly problems from index ranges safely up to a 2,000 count limit."""
    questions = []
    # Safeguard baseline range checks
    for idx in range(1, min(limit + 1, 2001)):
        q = AlgorithmicQuestionEngine.generate_problem(field, topic, difficulty, seed_index=idx)
        questions.append(q)
    return {"status": "success", "count": len(questions), "data": questions}

@app.post("/api/v4/assignments/save", status_code=status.HTTP_201_CREATED)
def save_assignment_to_bank(payload: AssignmentPayload):
    """Fixes Phase 3/4 bug: explicitly registers built tasks inside system tracking caches."""
    if payload.assignment_id in ASSIGNMENT_BANK:
        raise HTTPException(status_code=400, detail="Assignment ID already locked.")
    
    # Procedurally pull questions matching assignment params
    compiled_questions = []
    for i in range(1, payload.question_count + 1):
        compiled_questions.append(
            AlgorithmicQuestionEngine.generate_problem(payload.field, payload.topic, payload.difficulty, seed_index=i)
        )
        
    record = {
        "metadata": payload.dict(),
        "questions": compiled_questions
    }
    ASSIGNMENT_BANK[payload.assignment_id] = record
    return {"status": "success", "message": "Assignment successfully added to target bank.", "current_bank_size": len(ASSIGNMENT_BANK)}

@app.get("/api/v4/assignments/bank")
def fetch_global_assignments():
    return {"status": "success", "assignments": list(ASSIGNMENT_BANK.values())}

@app.get("/api/v4/students/preview/{student_id}")
def get_student_portal_profile(student_id: str):
    if student_id not in STUDENT_PROFILES:
        raise HTTPException(status_code=404, detail="Student target not registered.")
    return {"status": "success", "profile": STUDENT_PROFILES[student_id]}