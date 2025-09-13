import os
import pytest
from fastapi.testclient import TestClient

# use default sqlite for tests (dev.db) - fine for quick unit tests
from app.main import app

client = TestClient(app)

def test_register_login_create_project_and_task():
    email = "tester@example.com"
    password = "password123"
    # cleanup may be necessary if re-running tests against the same DB
    
    # register
    r = client.post("/auth/register", json={"email": email, "password": password, "full_name": "Tester"})
    assert r.status_code in (201, 400)  # 400 if already registered from previous run
    # login
    login = client.post("/auth/login", data={"username": email, "password": password})
    assert login.status_code == 200
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    # create project
    proj = client.post("/projects/", headers=headers, json={"title":"MyProj","description":"desc"})
    assert proj.status_code == 201
    pid = proj.json()["id"]
    # create task
    t = client.post(f"/projects/{pid}/tasks", headers=headers, json={"title":"T1","description":"task1"})
    assert t.status_code == 201
    assert t.json()["title"] == "T1"
