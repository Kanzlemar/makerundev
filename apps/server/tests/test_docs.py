from fastapi.testclient import TestClient
from makerundev_server.app import create_app


def test_docs_are_disabled_and_openapi_is_available(tmp_path):
    client = TestClient(create_app(data_dir=tmp_path))
    assert client.get("/docs").status_code == 404
    assert client.get("/redoc").status_code == 404
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["title"] == "makerundev"
