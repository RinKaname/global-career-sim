from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import random
from typing import List, Optional

# --- Data Models ---
class Finances(BaseModel):
    cash: int
    income: int
    expenses: int

class Job(BaseModel):
    id: int
    title: str
    salary: int

class Character(BaseModel):
    name: str
    country: str
    background: str
    finances: Finances
    job: Optional[Job] = None

# --- In-Memory Database ---
character_storage = {}
available_jobs = [
    Job(id=1, title="Barista", salary=2200),
    Job(id=2, title="Retail Assistant", salary=2400),
    Job(id=3, title="Admin Assistant", salary=2800),
    Job(id=4, title="Junior Developer", salary=4500),
]

# --- FastAPI App ---
app = FastAPI()

origins = [
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve Frontend
app.mount("/src", StaticFiles(directory="frontend/src"), name="src")
app.mount("/public", StaticFiles(directory="frontend/public"), name="public")

# --- API Endpoints ---
@app.post("/api/character", response_model=Character)
def create_character(character_data: Character):
    character_data.finances = Finances(
        cash=random.randint(500, 2000),
        income=0,  # Start with no income
        expenses=random.randint(800, 1500)
    )
    character_storage["main_character"] = character_data
    return character_data

@app.get("/api/character", response_model=Character)
def get_character():
    return character_storage.get("main_character")

@app.get("/api/jobs", response_model=List[Job])
def get_jobs():
    return available_jobs

@app.post("/api/reset")
def reset_state():
    character_storage.clear()
    return {"message": "State reset successfully"}

@app.post("/api/character/apply-job", response_model=Character)
def apply_for_job(job_id: int):
    character = character_storage.get("main_character")
    if not character:
        raise HTTPException(status_code=404, detail="Character not found")

    job_to_apply = next((job for job in available_jobs if job.id == job_id), None)
    if not job_to_apply:
        raise HTTPException(status_code=404, detail="Job not found")

    # Update character's job and finances
    character.job = job_to_apply
    character.finances.income = job_to_apply.salary
    return character

@app.get("/")
def read_root():
    return FileResponse('frontend/index.html')