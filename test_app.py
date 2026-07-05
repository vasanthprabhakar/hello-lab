from app import app

def test_ready():
    client = app.test_client()
    resp = client.get("/health/ready")
    assert resp.status_code == 200
 
def test_index():
    client = app.test_client()
    resp = client.get("/")
    assert resp.json["message"] == "hello from the lab"

