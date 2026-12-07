"""
Holdsport API client.

Official API documentation:
  - https://api.holdsport.dk/docs

Copyright (C) 2026 "Daniel Mizsak" <daniel@mizsak.com>
"""

import os
from typing import Self

import httpx2

from pyholdsport.models import (
    HoldsportActivity,
    HoldsportActivityGuest,
    HoldsportActivityUser,
    HoldsportMember,
    HoldsportTeam,
)


class Holdsport:
    """Class for interacting with Holdsport."""

    def __init__(
        self,
        holdsport_username: str | None = None,
        holdsport_password: str | None = None,
        *,
        timeout: float = 30.0,
        client: httpx2.Client | None = None,
    ) -> None:
        """Initialization of the Holdsport object.

        Args:
            holdsport_username: The Holdsport login username. If not specified environment variable
                HOLDSPORT_USERNAME will be used. If neither are set, an exception will be raised. Defaults to None.
            holdsport_password: The Holdsport login password. If not specified environment variable
                HOLDSPORT_PASSWORD will be used. If neither are set, an exception will be raised. Defaults to None.
            timeout: The timeout in seconds for requests. Only used when `client` is not provided.
                Defaults to 30.0.
            client: The httpx2 client to use for requests. If not provided, a client is
                created using `timeout`. A provided client must be closed by its caller. Defaults to None.
        """
        self.api_base_url = "https://api.holdsport.dk/v1"
        self.auth = self._set_auth_credentials(holdsport_username, holdsport_password)
        self.headers = {"Accept": "application/json"}
        self.timeout = timeout
        self._owns_client = client is None
        self._client = httpx2.Client(timeout=timeout) if client is None else client

    def close(self) -> None:
        """Close the httpx2 client if this instance created it, otherwise do nothing."""
        if self._owns_client:
            self._client.close()

    def __enter__(self) -> Self:
        """Enter the context manager."""
        return self

    def __exit__(self, *args: object) -> None:
        """Exit the context manager by closing any client owned by this instance."""
        self.close()

    def _set_auth_credentials(self, holdsport_username: str | None, holdsport_password: str | None) -> tuple[str, str]:
        holdsport_username = holdsport_username or os.getenv("HOLDSPORT_USERNAME")
        if not holdsport_username:
            msg = (
                "Holdsport username must be provided either as argument or as environment variable HOLDSPORT_USERNAME."
            )
            raise ValueError(msg)
        holdsport_password = holdsport_password or os.getenv("HOLDSPORT_PASSWORD")
        if not holdsport_password:
            msg = (
                "Holdsport password must be provided either as argument or as environment variable HOLDSPORT_PASSWORD."
            )
            raise ValueError(msg)
        return (holdsport_username, holdsport_password)

    def get_teams(self) -> list[HoldsportTeam]:
        """Return a list of HoldsportTeam objects the user is member of.

        Returns:
            List of teams the user is member of.

        Raises:
            httpx2.HTTPStatusError: If the request fails.
        """
        url = f"{self.api_base_url}/teams"
        response = self._client.get(url, headers=self.headers, auth=self.auth)
        response.raise_for_status()
        response_dict = response.json()
        return [HoldsportTeam.model_validate(response_entry) for response_entry in response_dict]

    def get_members(self, team_id: int) -> list[HoldsportMember]:
        """Return a list of HoldsportMember objects for the requested team.

        Args:
            team_id: The id of the team.

        Returns:
            List of members in the requested team.

        Raises:
            httpx2.HTTPStatusError: If the request fails.
        """
        url = f"{self.api_base_url}/teams/{team_id}/members"
        response = self._client.get(url, headers=self.headers, auth=self.auth)
        response.raise_for_status()
        response_dict = response.json()
        return [HoldsportMember.model_validate(response_entry) for response_entry in response_dict]

    def get_member(self, team_id: int, member_id: int) -> HoldsportMember | None:
        """Return a HoldsportMember object for the requested team and member id.

        Args:
            team_id: The id of the team.
            member_id: The id of the member.

        Returns:
            The requested member, or None if the API returns no member data.

        Raises:
            httpx2.HTTPStatusError: If the request fails.
        """
        url = f"{self.api_base_url}/teams/{team_id}/members/{member_id}"
        response = self._client.get(url, headers=self.headers, auth=self.auth)
        response.raise_for_status()
        response_dict = response.json()
        if not response_dict:
            return None
        return HoldsportMember.model_validate(response_dict)

    def get_activities(
        self,
        team_id: int,
        date: str | None = None,
        page: int = 1,
        per_page: int = 20,
    ) -> list[HoldsportActivity]:
        """Return a list of HoldsportActivity objects for the requested team.

        Args:
            team_id: The id of the team.
            date: The inclusive starting date to query activities from, in YYYY-MM-DD format.
                If not defined today is used. Defaults to None.
            page: The page number to query. Defaults to 1. API default is 1.
            per_page: The number of activities to query. Defaults to 20.
                API default is 20, maximum is 50.

        Returns:
            List of activities in the requested team.

        Raises:
            httpx2.HTTPStatusError: If the request fails.
        """
        url = f"{self.api_base_url}/teams/{team_id}/activities"
        params: dict[str, int | str] = {"page": page, "per_page": min(per_page, 50)}
        if date:
            params["date"] = date
        response = self._client.get(url, headers=self.headers, auth=self.auth, params=params)
        response.raise_for_status()
        response_dict = response.json()
        return [HoldsportActivity.model_validate(response_entry) for response_entry in response_dict]

    def get_activity(self, team_id: int, activity_id: int) -> HoldsportActivity | None:
        """Return a HoldsportActivity object for the requested team and activity id.

        Args:
            team_id: The id of the team.
            activity_id: The id of the activity.

        Returns:
            The requested activity, or None if the API returns no activity data.

        Raises:
            httpx2.HTTPStatusError: If the request fails.
        """
        url = f"{self.api_base_url}/teams/{team_id}/activities/{activity_id}"
        response = self._client.get(url, headers=self.headers, auth=self.auth)
        response.raise_for_status()
        response_dict = response.json()
        if not response_dict:
            return None
        return HoldsportActivity.model_validate(response_dict)

    def get_activity_users(self, activity_id: int) -> list[HoldsportActivityUser]:
        """Return a list of HoldsportActivityUser objects for the requested activity.

        Entries depend on the activity's registration rules and the caller's permissions.
        To list guests, use `get_activity_guests`.

        Args:
            activity_id: The id of the activity.

        Returns:
            List of users in the requested activity.

        Raises:
            httpx2.HTTPStatusError: If the request fails.
        """
        url = f"{self.api_base_url}/activities/{activity_id}/activities_users"
        response = self._client.get(url, headers=self.headers, auth=self.auth)
        response.raise_for_status()
        response_dict = response.json()
        return [HoldsportActivityUser.model_validate(response_entry) for response_entry in response_dict]

    def get_activity_guests(self, activity_id: int) -> list[HoldsportActivityGuest]:
        """Return a list of HoldsportActivityGuest objects for the requested activity.

        Entries depend on the activity's registration rules and the caller's permissions.

        Args:
            activity_id: The id of the activity.

        Returns:
            List of guests visible to the caller.

        Raises:
            httpx2.HTTPStatusError: If the request fails.
        """
        url = f"{self.api_base_url}/activities/{activity_id}/guests"
        response = self._client.get(url, headers=self.headers, auth=self.auth)
        response.raise_for_status()
        response_dict = response.json()
        return [HoldsportActivityGuest.model_validate(response_entry) for response_entry in response_dict]
