from fastapi.testclient import TestClient

def test_signup(client: TestClient):
    print("client:", client)
    response = client.post(
        "/users/",
        json={
            "name": "이승욱",
            "phone_number": "01012345678",
            "password": "1234",
            "role": "owner"
        }
    )

    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1
    assert data["name"] == "이승욱"

    assert "password" not in data
    assert "hashed_password" not in data

    assert isinstance(data, dict)