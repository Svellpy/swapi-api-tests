import asyncio
import time
from typing import Any, Dict, List, Tuple

import httpx

BASE_URL = "https://swapi.info/api"


class SWAPIClient:

    def __init__(self, timeout: float = 30):
        self.client = httpx.Client(timeout=timeout, base_url=BASE_URL)

    def get(self, endpoint: str) -> httpx.Response:
        return self.client.get(endpoint)

    def get_character(self, character_id: int) -> Dict[str, Any]:
        return self.get_resource(f"/people/{character_id}")

    def get_all_characters(self) -> List[Dict[str, Any]]:
        return self.get_resource("/people")

    def get_resource(self, url: str) -> Any:
        """Принимает и путь ("/people/1"), и полный URL из ответа API."""
        response = self.client.get(url)
        response.raise_for_status()
        return response.json()

    def measure_response_time(self, endpoint: str) -> Tuple[httpx.Response, float]:
        start_time = time.perf_counter()
        response = self.client.get(endpoint)
        return response, time.perf_counter() - start_time

    def close(self) -> None:
        self.client.close()


class SWAPIAsyncClient:
    """Загружает несколько персонажей параллельно через один HTTP-клиент."""

    def __init__(self, timeout: float = 30):
        self.timeout = timeout

    async def get_characters(self, character_ids: List[int]) -> List[Dict[str, Any]]:
        async with httpx.AsyncClient(timeout=self.timeout, base_url=BASE_URL) as client:
            responses = await asyncio.gather(
                *(client.get(f"/people/{character_id}") for character_id in character_ids)
            )
        for response in responses:
            response.raise_for_status()
        return [response.json() for response in responses]
