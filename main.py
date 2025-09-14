from __future__ import annotations

import os
import socket
from datetime import datetime, timezone

from typing import Dict, List, Optional
from uuid import UUID

from fastapi import FastAPI, HTTPException, Query, Path

from models.singer import SingerCreate, SingerRead, SingerUpdate
from models.song import SongCreate, SongRead, SongUpdate, SongBase
from models.health import Health

port = int(os.environ.get("FASTAPIPORT", 8000))

singers: Dict[UUID, SingerRead] = {}
songs: Dict[UUID, SongRead] = {}

app = FastAPI(
    title="Singer/Song API",
    description="Demo FastAPI app using Pydantic v2 models for Singer and Song",
    version="0.1.0",
)

def make_health(echo: Optional[str], path_echo: Optional[str] = None) -> Health:
    return Health(
        status=200,
        status_message="OK",
        timestamp=datetime.now(timezone.utc).isoformat() + "Z",
        ip_address=socket.gethostbyname(socket.gethostname()),
        echo=echo,
        path_echo=path_echo,
    )

@app.get("/health", response_model=Health)
def get_health_no_path(echo: Optional[str] = Query(None, description="Optional echo string")):
    return make_health(echo=echo, path_echo=None)

@app.get("/health/{path_echo}", response_model=Health)
def get_health_with_path(
    path_echo: str = Path(..., description="Required echo in the URL path"),
    echo: Optional[str] = Query(None, description="Optional echo string"),
):
    return make_health(echo=echo, path_echo=path_echo)


# -----------------------------------------------------------------------------
# Singer endpoints
# -----------------------------------------------------------------------------

@app.post("/singers", response_model=SingerRead, status_code=201)
def create_singer(singer: SingerCreate):
    sr = SingerRead(**singer.model_dump())
    singers[sr.id] = sr
    return sr

@app.get("/singers", response_model=List[SingerRead])
def list_singers(
    name: Optional[str] = Query(None, description="Filter by singer name"),
    nationality: Optional[str] = Query(None, description="Filter by nationality"),
    birth_date: Optional[str] = Query(None, description="Filter by birth date (YYYY-MM-DD)"),
    song_title: Optional[str] = Query(None, description="Filter singers who have at least one song with this title"),
    song_genre: Optional[str] = Query(None, description="Filter singers who have at least one song with this genre"),
):
    results = list(singers.values())

    if name is not None:
        results = [s for s in results if s.name == name]
    if nationality is not None:
        results = [s for s in results if s.nationality == nationality]
    if birth_date is not None:
        results = [s for s in results if str(s.birth_date) == birth_date]

    if song_title is not None:
        results = [s for s in results if any(song.title == song_title for song in s.songs)]
    if song_genre is not None:
        results = [s for s in results if any((song.genre == song_genre) for song in s.songs)]

    return results

@app.get("/singers/{singer_id}", response_model=SingerRead)
def get_singer(singer_id: UUID):
    singer = singers.get(singer_id)
    if not singer:
        raise HTTPException(status_code=404, detail="Singer not found")
    return singer

@app.put("/singers/{singer_id}", response_model=SingerRead)
def update_singer(singer_id: UUID, update: SingerUpdate):
    singer = singers.get(singer_id)
    if not singer:
        raise HTTPException(status_code=404, detail="Singer not found")
    stored = singer.model_dump()
    new_vals = update.model_dump(exclude_unset=True)

    if "songs" in new_vals and new_vals["songs"] is not None:
        stored["songs"] = [SongBase(**s) if not isinstance(s, SongBase) else s for s in new_vals.pop("songs")]

    stored.update(new_vals)
    updated = SingerRead(**stored)
    singers[singer_id] = updated
    return updated

@app.delete("/singers/{singer_id}", status_code=204)
def delete_singer(singer_id: UUID):
    if singer_id not in singers:
        raise HTTPException(status_code=404, detail="Singer not found")
    del singers[singer_id]
    return None

# -----------------------------------------------------------------------------
# Song endpoints
# -----------------------------------------------------------------------------

@app.post("/songs", response_model=SongRead, status_code=201)
def create_song(song: SongCreate):
    sr = SongRead(**song.model_dump())
    songs[sr.id] = sr
    return sr

@app.get("/songs", response_model=List[SongRead])
def list_songs(
    title: Optional[str] = Query(None, description="Filter by title"),
    genre: Optional[str] = Query(None, description="Filter by genre"),
    release_year: Optional[int] = Query(None, description="Filter by year of release"),
):
    results = list(songs.values())
    if title is not None:
        results = [s for s in results if s.title == title]
    if genre is not None:
        results = [s for s in results if s.genre == genre]
    if release_year is not None:
        results = [s for s in results if s.release_year == release_year]
    return results

@app.get("/songs/{song_id}", response_model=SongRead)
def get_song(song_id: UUID):
    if song_id not in songs:
        raise HTTPException(status_code=404, detail="Song not found")
    return songs[song_id]

@app.put("/songs/{song_id}", response_model=SongRead)
def update_song(song_id: UUID, update: SongUpdate):
    if song_id not in songs:
        raise HTTPException(status_code=404, detail="Song not found")
    stored = songs[song_id].model_dump()
    stored.update(update.model_dump(exclude_unset=True))
    songs[song_id] = SongRead(**stored)
    return songs[song_id]

@app.delete("/songs/{song_id}", status_code=204)
def delete_song(song_id: UUID):
    if song_id not in songs:
        raise HTTPException(status_code=404, detail="Song not found")
    del songs[song_id]
    return None

# -----------------------------------------------------------------------------
# Root
# -----------------------------------------------------------------------------
@app.get("/")
def root():
    return {"message": "Welcome to the Person/Address API. See /docs for OpenAPI UI."}

# -----------------------------------------------------------------------------
# Entrypoint for `python main.py`
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)