from app import VERSION, app


def test_index_returns_200_and_version():
    resp = app.test_client().get("/")
    assert resp.status_code == 200
    assert f"Версія: {VERSION}" in resp.get_data(as_text=True)


def test_health():
    resp = app.test_client().get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok", "version": VERSION}
