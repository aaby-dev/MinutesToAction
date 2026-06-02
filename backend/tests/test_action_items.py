def test_create_action_item_all_fields(client):
    resp = client.post("/api/action-items", json={
        "description": "Write tests", "owner": "Alice", "due_date": "2026-06-15"
    })
    assert resp.status_code == 201
    data = resp.json()
    assert data["status"] == "Open"
    assert data["owner"] == "Alice"


def test_create_action_item_minimal(client):
    resp = client.post("/api/action-items", json={"description": "Review PR"})
    assert resp.status_code == 201
    data = resp.json()
    assert data["owner"] is None
    assert data["due_date"] is None
    assert data["status"] == "Open"


def test_create_action_item_empty_description_rejected(client):
    resp = client.post("/api/action-items", json={"description": ""})
    assert resp.status_code == 422


def test_status_transition_open_to_in_progress(client):
    item = client.post("/api/action-items", json={"description": "Task A"}).json()
    resp = client.patch(f"/api/action-items/{item['id']}", json={"status": "In Progress"})
    assert resp.status_code == 200
    assert resp.json()["status"] == "In Progress"


def test_status_transition_in_progress_to_done_sets_completed_at(client):
    item = client.post("/api/action-items", json={"description": "Task B"}).json()
    client.patch(f"/api/action-items/{item['id']}", json={"status": "In Progress"})
    resp = client.patch(f"/api/action-items/{item['id']}", json={"status": "Done"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "Done"
    assert data["completed_at"] is not None


def test_invalid_status_rejected(client):
    item = client.post("/api/action-items", json={"description": "Task C"}).json()
    resp = client.patch(f"/api/action-items/{item['id']}", json={"status": "Pending"})
    assert resp.status_code == 422


def test_done_item_cannot_be_edited(client):
    item = client.post("/api/action-items", json={"description": "Task D"}).json()
    client.patch(f"/api/action-items/{item['id']}", json={"status": "Done"})
    resp = client.patch(f"/api/action-items/{item['id']}", json={"description": "New description"})
    assert resp.status_code == 409


def test_delete_action_item(client):
    item = client.post("/api/action-items", json={"description": "Task E"}).json()
    resp = client.delete(f"/api/action-items/{item['id']}")
    assert resp.status_code == 204
    assert client.get(f"/api/action-items?search=Task E").json() == []


def test_list_filter_by_status(client):
    client.post("/api/action-items", json={"description": "Open task"})
    item = client.post("/api/action-items", json={"description": "Done task"}).json()
    client.patch(f"/api/action-items/{item['id']}", json={"status": "Done"})
    resp = client.get("/api/action-items?status=Open")
    statuses = [i["status"] for i in resp.json()]
    assert all(s == "Open" for s in statuses)


def test_list_search_by_keyword(client):
    client.post("/api/action-items", json={"description": "Write unit tests"})
    client.post("/api/action-items", json={"description": "Deploy to production"})
    resp = client.get("/api/action-items?search=unit")
    assert len(resp.json()) == 1
    assert "unit" in resp.json()[0]["description"].lower()
