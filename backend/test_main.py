import pytest
from fastapi.testclient import TestClient
from .main import app, character_storage

client = TestClient(app)

@pytest.fixture(autouse=True)
def run_before_and_after_tests():
    """Fixture to execute asserts before and after a test is run"""
    # Setup: clear character storage before each test
    character_storage.clear()
    yield # this is where the testing happens

def test_create_character():
    response = client.post("/api/character", json={"name": "Test User", "country": "Canada", "background": "Tester", "finances": {"cash": 0, "income": 0, "expenses": 0}})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test User"
    assert "finances" in data
    assert data["finances"]["cash"] > 0
    assert "main_character" in character_storage

def test_get_character():
    # First, create a character to ensure there's something to get
    client.post("/api/character", json={"name": "Test User", "country": "Canada", "background": "Tester", "finances": {"cash": 0, "income": 0, "expenses": 0}})

    response = client.get("/api/character")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test User"

def test_get_jobs():
    response = client.get("/api/jobs")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "title" in data[0]

def test_apply_for_job():
    # Create a character first
    client.post("/api/character", json={"name": "Test User", "country": "Canada", "background": "Tester", "finances": {"cash": 0, "income": 0, "expenses": 0}})

    # Get jobs to find a valid ID
    jobs_response = client.get("/api/jobs")
    job_id = jobs_response.json()[0]["id"]
    job_salary = jobs_response.json()[0]["salary"]

    # Apply for the job
    response = client.post(f"/api/character/apply-job?job_id={job_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["job"] is not None
    assert data["job"]["id"] == job_id
    assert data["finances"]["income"] == job_salary

def test_apply_for_nonexistent_job():
    client.post("/api/character", json={"name": "Test User", "country": "Canada", "background": "Tester", "finances": {"cash": 0, "income": 0, "expenses": 0}})

    response = client.post("/api/character/apply-job?job_id=999")
    # The application currently doesn't handle this error gracefully, so this will fail.
    # This is a good example of a test that reveals a bug.
    # For now, I'll assert what I expect to be the correct behavior.
    assert response.status_code == 404