from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime, timezone
from pydantic import BaseModel, Field

class SongBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="Persistent Song ID (server-generated)",
        json_schema_extra = {"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    title: str = Field(
        ...,
        description="Song title",
        json_schema_extra={"example": "Like a Virgin"},
    )
    album: str = Field(
        ...,
        description="Album name",
        json_schema_extra={"example": "Fearless"},
    )
    release_year: int = Field(
        ...,
        description="Year of release",
        json_schema_extra={"example": 1984},
    )
    genre: Optional[str] = Field(
        None,
        description="Optional genre",
        json_schema_extra={"example": "Dance Pop"}
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "title": "Like a Virgin",
                    "album": "Like a Virgin",
                    "release_year": 1984,
                    "genre": "Dance Pop",
                }
            ]
        }
    }

class SongCreate(SongBase):
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "title": "Like a Virgin",
                    "album": "Like a Virgin",
                    "release_year": 1984,
                    "genre": "Dance Pop",
                }
            ]
        }
    }

class SongUpdate(BaseModel):
    title: Optional[str] = Field(
        None,
        description="Song title",
        json_schema_extra={"example": "Papa Don't Preach"},
    )
    album: Optional[str] = Field(
        None,
        description="Album name",
        json_schema_extra={"example": "True Blue"},
    )
    release_year: Optional[int] = Field(
        None,
        description="Year of release",
        json_schema_extra={"example": 1984},
    )
    genre: Optional[str] = Field(
        None,
        description="Optional genre",
        json_schema_extra={"example": "Dance Pop"}
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "Papa Don't Preach",
                    "album": "True Blue",
                    "release_year": 1984,
                    "genre": "Dance Pop",
                },
                {"release_year": 1986},
            ]
        }
    }

class SongRead(SongBase):
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"},
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "title": "Like a Virgin",
                    "album": "Like a Virgin",
                    "release_year": 1984,
                    "genre": "Dance Pop",
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }