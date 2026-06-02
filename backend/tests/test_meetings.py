from datetime import date


def test_create_meeting_success(client):
    resp = client.post("/api/meetings", json={"title": "Sprint Review", "notes": "We discussed the sprint."})
    assert resp.status_code == 201
    data = resp.json()
    assert data["id"] is not None
    assert data["title"] == "Sprint Review"
    assert data["date"] == str(date.today())


def test_create_meeting_defaults_date_to_today(client):
    resp = client.post("/api/meetings", json={"title": "Standup", "notes": "Daily sync."})
    assert resp.json()["date"] == str(date.today())


def test_create_meeting_empty_title_rejected(client):
    resp = client.post("/api/meetings", json={"title": "", "notes": "Some notes."})
    assert resp.status_code == 422


def test_create_meeting_empty_notes_rejected(client):
    resp = client.post("/api/meetings", json={"title": "Meeting", "notes": ""})
    assert resp.status_code == 422


def test_get_meeting_success(client):
    created = client.post("/api/meetings", json={"title": "Planning", "notes": "Planning notes."}).json()
    resp = client.get(f"/api/meetings/{created['id']}")
    assert resp.status_code == 200
    assert resp.json()["notes"] == "Planning notes."


def test_get_meeting_not_found(client):
    resp = client.get("/api/meetings/99999")
    assert resp.status_code == 404
