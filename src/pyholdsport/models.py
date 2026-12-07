"""
Models for Holdsport API responses.

Official API documentation:
  - https://api.holdsport.dk/docs

Copyright (C) 2026 "Daniel Mizsak" <daniel@mizsak.com>
"""

from enum import IntEnum

from pydantic import BaseModel, ConfigDict, Field


class HoldsportTeam(BaseModel):
    """Data model for team in Holdsport."""

    id: int
    name: str
    primary_color: str
    secondary_color: str
    role: "HoldsportRole"


class HoldsportMember(BaseModel):
    """Data model for member in Holdsport."""

    id: int
    firstname: str
    lastname: str
    role: "HoldsportRole"
    member_number: str
    birthday: str | bool = Field(description="Return value is False for insufficient permissions")
    addresses: list["HoldsportAddress"]
    profile_picture_path: str
    # club_fields: list[HoldsportClubField]  # Not added as I do not know what this is for.  # noqa: ERA001


class HoldsportActivity(BaseModel):
    """Data model for activity in Holdsport."""

    model_config = ConfigDict(validate_by_name=True)

    id: int
    # club: str  # noqa: ERA001
    # department: str  # noqa: ERA001
    name: str
    starttime: str
    endtime: str
    comment: str
    place: str
    pickup_place: str
    pickup_time: str = Field(description="Pickup time in HH:MM format, or an empty string if not set")
    status: int
    registration_type: int
    # actions: list  # noqa: ERA001
    # action_path: str  # noqa: ERA001
    # action_method: str  # noqa: ERA001
    activity_users: list["HoldsportActivityUser"] = Field(
        validation_alias="activities_users",
        description="Activity users include entries with Unknown status. This may not be a complete team roster.",
    )
    # ride: bool  # noqa: ERA001
    # ride_comment: str  # noqa: ERA001
    # rides: list  # noqa: ERA001
    # show_ride_button: bool  # noqa: ERA001
    event_type: str
    event_type_id: int


class HoldsportActivityUserStatus(IntEnum):
    """Holdsport activity user attendance status enumeration."""

    ATTENDING = 1
    NOT_ATTENDING = 2
    AVAILABLE = 3
    SELECTED = 4
    UNKNOWN = 5


class HoldsportActivityUser(BaseModel):
    """Data model for activity user in Holdsport."""

    id: int
    name: str
    status: str
    status_code: HoldsportActivityUserStatus
    updated_at: str
    user_id: int


class HoldsportActivityGuest(BaseModel):
    """Data model for activity guest in Holdsport."""

    id: int
    user_id: int | None = Field(description="The id of the member who brought the guest")
    user_name: str | None = Field(description="Name of the member who brought the guest")
    type: str = Field(description="Guest type configured by the coach")
    name: str | None = Field(description="Guest name, if required by the activity and entered")


class HoldsportRole(IntEnum):
    """Holdsport member role enumeration."""

    PLAYER = 1
    COACH = 2
    ASSISTANT_COACH = 3
    INJURED = 4
    INACTIVE = 5
    TEAM_LEADER = 6


class HoldsportAddress(BaseModel):
    """Data model for address in Holdsport."""

    street: str = Field(description="Return value is empty for insufficient permissions")
    city: str = Field(description="Return value is empty for insufficient permissions")
    postcode: str = Field(description="Return value is empty for insufficient permissions")
    telephone: str = Field(description="Return value is empty for insufficient permissions")
    mobile: str = Field(description="Return value is empty for insufficient permissions")
    email: str | bool | None = Field(description="Return value is False for insufficient permissions")
    email_ex: str | bool | None = Field(description="Return value is False for insufficient permissions")
    # parents_name: str | None  # Not added as I do not have access to example response.  # noqa: ERA001


class HoldsportNote(BaseModel):
    """Data model for note in Holdsport."""

    # attachment_path: str  # noqa: ERA001
    body: str
    created_at: str
    created_by: str
    title: str
