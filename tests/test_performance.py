from http import HTTPStatus

import pytest

MAX_RESPONSE_TIME_SECONDS = 3.0


class TestPerformance:

    @pytest.mark.parametrize("endpoint", ["/people", "/people/1", "/planets/1"])
    def test_response_time(self, api_client, endpoint):
        response, response_time = api_client.measure_response_time(endpoint)

        assert response.status_code == HTTPStatus.OK
        assert response_time < MAX_RESPONSE_TIME_SECONDS
