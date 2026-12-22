import asyncio

import pytest

from utils.api_client import SWAPIAsyncClient
from utils.helpers import CHARACTER_TEST_DATA, EXPECTED_CHARACTER_FIELDS


class TestSWAPIPeopleAPI:

    @pytest.mark.parametrize("character_id, expected_name", CHARACTER_TEST_DATA)
    def test_character_name(self, api_client, character_id, expected_name):
        character = api_client.get_character(character_id)

        assert character["name"] == expected_name

    def test_all_characters_have_expected_fields(self, api_client):
        characters = api_client.get_all_characters()

        assert characters
        for character in characters:
            assert set(character) == EXPECTED_CHARACTER_FIELDS, character.get("name")

    def test_homeworld_link_opens_planet(self, api_client):
        character = api_client.get_character(1)
        homeworld = api_client.get_resource(character["homeworld"])

        assert homeworld["name"] == "Tatooine"

    def test_film_links_lead_back_to_character(self, api_client):
        character = api_client.get_character(1)

        assert character["films"]
        for film_url in character["films"]:
            film = api_client.get_resource(film_url)
            assert character["url"] in film["characters"], film["title"]

    def test_characters_loaded_concurrently(self):
        ids = [character_id for character_id, _ in CHARACTER_TEST_DATA]
        characters = asyncio.run(SWAPIAsyncClient().get_characters(ids))

        assert [character["name"] for character in characters] == [
            name for _, name in CHARACTER_TEST_DATA
        ]
