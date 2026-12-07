"""
Tests for the get_activity_guests method.

Copyright (C) 2026 "Daniel Mizsak" <daniel@mizsak.com>
"""

import httpx2
import pytest
from pydantic import ValidationError

from pyholdsport import Holdsport, HoldsportActivityGuest
from tests.http_mock import HTTPMock


def test_get_activity_guests__invalid_authentication(
    http_mock: HTTPMock,
    activity_id: int,
    holdsport: Holdsport,
) -> None:
    http_mock.expect(
        "GET",
        f"{holdsport.api_base_url}/activities/{activity_id}/guests",
        response=httpx2.Response(status_code=401),
    )

    with pytest.raises(httpx2.HTTPStatusError):
        holdsport.get_activity_guests(activity_id=activity_id)


def test_get_activity_guests__malformed_response(
    http_mock: HTTPMock,
    activity_id: int,
    holdsport: Holdsport,
) -> None:
    http_mock.expect(
        "GET",
        f"{holdsport.api_base_url}/activities/{activity_id}/guests",
        response=httpx2.Response(
            status_code=200,
            json=[
                {
                    "id": "string",
                    "user_id": "string",
                    "user_name": 1,
                    "type": None,
                    "name": 1,
                },
            ],
        ),
    )

    with pytest.raises(ValidationError) as exception_info:
        holdsport.get_activity_guests(activity_id=activity_id)

    errors = exception_info.value.errors()
    assert len(errors) == 5

    error_details = {(error["loc"][0], error["type"], error["msg"]) for error in errors}
    assert error_details == {
        ("id", "int_parsing", "Input should be a valid integer, unable to parse string as an integer"),
        ("user_id", "int_parsing", "Input should be a valid integer, unable to parse string as an integer"),
        ("user_name", "string_type", "Input should be a valid string"),
        ("type", "string_type", "Input should be a valid string"),
        ("name", "string_type", "Input should be a valid string"),
    }


def test_get_activity_guests__parses_named_and_unnamed_guests(
    http_mock: HTTPMock,
    activity_id: int,
    holdsport: Holdsport,
) -> None:
    http_mock.expect(
        "GET",
        f"{holdsport.api_base_url}/activities/{activity_id}/guests",
        response=httpx2.Response(
            status_code=200,
            json=[
                {
                    "id": 1,
                    "user_id": 1,
                    "user_name": "user_name",
                    "type": "type",
                    "name": "name",
                },
                {
                    "id": 2,
                    "user_id": None,
                    "user_name": None,
                    "type": "type",
                    "name": None,
                },
            ],
        ),
    )
    expected_guests = [
        HoldsportActivityGuest(id=1, user_id=1, user_name="user_name", type="type", name="name"),
        HoldsportActivityGuest(id=2, user_id=None, user_name=None, type="type", name=None),
    ]

    guests = holdsport.get_activity_guests(activity_id=activity_id)

    assert guests == expected_guests
