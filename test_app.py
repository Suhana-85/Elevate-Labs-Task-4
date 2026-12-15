import app as app_module


def client():
    return app_module.app.test_client()


def test_get_all():
    r = client().get("/users")
    assert r.status_code == 200 and len(r.get_json()) >= 2


def test_get_one_and_404():
    c = client()
    assert c.get("/users/1").status_code == 200
    assert c.get("/users/999").status_code == 404


def test_create_validate_duplicate():
    c = client()
    r = c.post("/users", json={"name": "Carol", "email": "carol@example.com"})
    assert r.status_code == 201 and r.get_json()["name"] == "Carol"
    assert c.post("/users", json={"name": "X"}).status_code == 400
    assert c.post("/users", json={"name": "C2", "email": "carol@example.com"}).status_code == 409
    assert c.post("/users", data="not json").status_code == 400


def test_update():
    c = client()
    r = c.put("/users/1", json={"name": "Alice B", "email": "aliceb@example.com"})
    assert r.status_code == 200 and r.get_json()["name"] == "Alice B"
    assert c.put("/users/999", json={"name": "A", "email": "a@b.c"}).status_code == 404


def test_delete():
    c = client()
    assert c.delete("/users/2").status_code == 200
    assert c.delete("/users/2").status_code == 404
