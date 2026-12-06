"""
Unofficial Python library for interacting with Holdsport.

Copyright (C) 2026 "Daniel Mizsak" <daniel@mizsak.com>
"""

from importlib.metadata import PackageNotFoundError, version

from pyholdsport.holdsport import Holdsport
from pyholdsport.models import (
    HoldsportActivitiesUser,
    HoldsportActivity,
    HoldsportActivityUserStatus,
    HoldsportAddress,
    HoldsportMember,
    HoldsportNote,
    HoldsportRole,
    HoldsportTeam,
)

try:
    __version__ = version("pyholdsport")
except PackageNotFoundError:
    __version__ = "unknown"

__all__ = [
    "Holdsport",
    "HoldsportActivitiesUser",
    "HoldsportActivity",
    "HoldsportActivityUserStatus",
    "HoldsportAddress",
    "HoldsportMember",
    "HoldsportNote",
    "HoldsportRole",
    "HoldsportTeam",
    "__version__",
]
