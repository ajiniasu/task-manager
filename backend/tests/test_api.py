import pytest
from fastapi.testclient import TestClient



def test_get_task(test_client: TestClient):
    result = test_client.get("/tasks")

    assert result.status_code == 200
    assert result.json() == []



def test_create_task(test_client: TestClient):
    result = test_client.post("/tasks", json = {"id": 1, "title": "Тестовая задача", "completed": False})
    body = result.json()

    assert result.status_code == 200
    assert body['id'] == 1
    assert body['title'] == 'Тестовая задача'
    assert body['completed'] == False



def test_createAndGet_task(test_client: TestClient):
    post_result = test_client.post("/tasks", json={"id": 1, "title": "Тестовая задача 2", "completed": False})

    assert post_result.status_code == 200

    get_result = test_client.get("/tasks")

    assert get_result.status_code == 200

    get_body = get_result.json()

    assert len(get_body) == 1
    assert get_body[0]["title"] == "Тестовая задача 2"
    assert get_body[0]["completed"] == False



@pytest.mark.parametrize( 
    argnames = ["payload", "expected_title", "expected_completed"],
    argvalues = [
        [{"title": "Новая задача"}, "Новая задача", False],
        [{"completed": True}, "Начальная задача", True],
        [{"title": "Новая задача 2", "completed": True}, "Новая задача 2", True]
    ]
)

def test_update_task(test_client, created_task, payload, expected_title, expected_completed):
    created_task_id = created_task['id']
    result = test_client.patch(f"/tasks/{created_task_id}", json = payload)
    body = result.json()

    assert body['title'] == expected_title
    assert body['completed'] == expected_completed