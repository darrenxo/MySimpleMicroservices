from __future__ import annotations

from typing import Optional, List
from uuid import UUID, uuid4
from datetime import date, datetime,timezone
from pydantic import BaseModel, Field

from .song import SongBase

class SingerBase(BaseModel):
    name: str = Field(
        ...,
        description="Name of the singer",
        json_schema_extra={"example": "Madonna"},
    )
    birth_date: Optional[date] = Field(
        None,
        description="Date of birth (YYYY-MM-DD)",
        json_schema_extra={"example": "1958-08-16"},
    )
    nationality: Optional[str] = Field(
        None,
        description="Country/region",
        json_schema_extra={"example": "US"},
    )

    songs: List[SongBase] = Field(
        default_factory=list,
        description="Songs by this singer",
        json_schema_extra={
            "example": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "title": "Like a Virgin",
                    "album": "Like a Virgin",
                    "release_year": 1984,
                    "genre": "Dance Pop",
                }
            ]
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Madonna",
                    "birth_date": "1958-08-16",
                    "nationality": "US",
                    "songs": [
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "title": "Like a Virgin",
                            "album": "Like a Virgin",
                            "release_year": 1984,
                            "genre": "Dance Pop",
                        }
                    ]
                }
            ]
        }
    }

class SingerCreate(SingerBase):
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Madonna",
                    "birth_date": "1958-08-16",
                    "nationality": "US",
                    "songs": [
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "title": "Like a Virgin",
                            "album": "Like a Virgin",
                            "release_year": 1984,
                            "genre": "Dance Pop",
                        }
                    ]
                }
            ]
        }
    }

class SingerUpdate(BaseModel):
    name: Optional[str] = Field(
        None,
        description="Name of the singer",
        json_schema_extra={"example": "Mariah Carey"},
    )
    birth_date: Optional[date] = Field(
        None,
        description="Date of birth (YYYY-MM-DD)",
        json_schema_extra={"example": "1969-03-27"},
    )
    nationality: Optional[str] = Field(
        None,
        description="Country/region",
        json_schema_extra={"example": "US"},
    )
    songs: Optional[List[SongBase]] = Field(
        None,
        description="Replace the entire set of songs by this singer with this list",
        json_schema_extra={
            "example": [
                {
                    "id": "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
                    "title": "Vision of Love",
                    "album": "Mariah Carey",
                    "release_year": 1990,
                    "genre": "Soul",
                }
            ]
        }
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"name": "Mariah Carey"},
                {"birth_date": "1969-03-27", "nationality": "US"},
                {
                    "songs": [
                        {
                            "id": "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
                            "title": "Vision of Love",
                            "album": "Mariah Carey",
                            "release_year": 1990,
                            "genre": "Soul",
                        }
                    ]
                }
            ]
        }
    }

class SingerRead(SingerBase):
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Singer ID.",
        json_schema_extra={"example": "99999999-9999-4999-8999-999999999999"},
    )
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
                    "id": "99999999-9999-4999-8999-999999999999",
                    "name": "Madonna",
                    "birth_date": "1958-08-16",
                    "nationality": "US",
                    "songs": [
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "title": "Like a Virgin",
                            "album": "Like a Virgin",
                            "release_year": 1984,
                            "genre": "Dance Pop",
                        }
                    ],
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }

