"""Security headers found by the DAST scan must be on every API response."""


def test_api_responses_carry_security_headers(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.headers["x-content-type-options"] == "nosniff"
    assert r.headers["x-frame-options"] == "DENY"
    assert r.headers["referrer-policy"] == "no-referrer"


def test_error_responses_carry_them_too(client):
    r = client.get("/users/me")  # 401, no token
    assert r.status_code == 401
    assert r.headers["x-content-type-options"] == "nosniff"
