import pytest


def test_create_then_read_user(api, base_url):
    created = api.post(f"{base_url}/users", json={"name": "Asha"}, timeout=5)
    assert created.status_code == 201
    fetched = api.get(f"{base_url}/users/{created.json()['id']}", timeout=5)
    assert fetched.status_code == 200
    assert fetched.json() == created.json()


# Boundary values for name length (1 to 50 characters)
@pytest.mark.parametrize("length, status", [(0, 400), (1, 201), (50, 201), (51, 400)])
def test_name_length_boundaries(api, base_url, length, status):
    response = api.post(f"{base_url}/users", json={"name": "a" * length}, timeout=5)
    assert response.status_code == status


def test_unknown_user_returns_404(api, base_url):
    assert api.get(f"{base_url}/users/999", timeout=5).status_code == 404
