from http import HTTPStatus

import pytest


class TestBasicAPI:

    def test_api_is_accessible(self, api_client):
        response = api_client.get("/people")

        assert response.status_code == HTTPStatus.OK

    def test_response_is_json(self, api_client):
        response = api_client.get("/people/1")

        assert "application/json" in response.headers["Content-Type"]

    @pytest.mark.parametrize("character_id", ["-1", "999", "abc"])
    def test_invalid_id_returns_404(self, api_client, character_id):
        response = api_client.get(f"/people/{character_id}")

        assert response.status_code == HTTPStatus.NOT_FOUND
