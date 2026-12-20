URL = "/api/v1/users"

USER = {
    "name": "Nikita",
    "age": 20,
    "male": True
}


def create_user(client):
    response = client.post(URL + "/", json=USER)
    assert response.status_code == 201
    return response.json()


def test_create_user(client):
    user_id = create_user(client)
    assert isinstance(user_id, int)


def test_get_user(client):
    user_id = create_user(client)

    response = client.get(f"{URL}/{user_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Nikita"
    assert response.json()["age"] == 20
    assert response.json()["male"] == True


def test_get_users(client):
    create_user(client)

    response = client.get(URL + "/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Nikita"


def test_get_nonexistent_user(client):
    response = client.get(URL + "/999")

    assert response.status_code == 404


def test_update_user(client):
    user_id = create_user(client)

    response = client.put(
        f"{URL}/{user_id}",
        json={"name": "Alex", "age": 25}
    )

    assert response.status_code == 204

    response = client.get(f"{URL}/{user_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Alex"
    assert response.json()["age"] == 25


def test_update_nonexistent_user(client):
    response = client.put(
        URL + "/999",
        json={"age": 25}
    )

    assert response.status_code == 404


def test_delete_user(client):
    user_id = create_user(client)

    response = client.delete(
        URL,
        params={"user_id": user_id}
    )

    assert response.status_code == 204
    assert client.get(f"{URL}/{user_id}").status_code == 404


def test_delete_nonexistent_user(client):
    response = client.delete(
        URL,
        params={"user_id": 999}
    )

    assert response.status_code == 404
