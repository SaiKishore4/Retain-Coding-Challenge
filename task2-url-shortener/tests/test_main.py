def test_shorten(client):
    res = client.post("/api/shorten", json={"url": "http://example.com"})
    assert res.status_code == 200