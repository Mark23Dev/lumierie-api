from fastapi import APIRouter, HTTPException
from typing import List

from app.domain.movies.models import Movie
from app.infrastructure.movies_repository import MoviesRepository
from app.domain.movies.events import MovieCreated, MovieRatingUpdated
from app.core.events.dispatcher import EventDispatcher

router = APIRouter(prefix="/movies", tags=["Movies"])

# Initialize repo & dispatcher
repo = MoviesRepository()
dispatcher = EventDispatcher()

# Example handlers
def log_created(event):
    print(f"[EVENT] Movie created: {event.title}")

def log_rating(event):
    print(f"[EVENT] Movie {event.movie_id} rating updated to {event.new_rating}")

dispatcher.register(MovieCreated, log_created)
dispatcher.register(MovieRatingUpdated, log_rating)

# --- Routes ---
@router.post("/", response_model=dict)
def create_movie(movie_data: dict):
    try:
        movie = Movie(**movie_data)
        repo.add(movie)
        # Dispatch domain events
        for event in movie.pull_events():
            dispatcher.dispatch(event)
        return movie.to_dict()
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[dict])
def list_movies():
    movies = repo.list_all()
    return [m.to_dict() for m in movies]

@router.put("/{movie_id}/rating", response_model=dict)
def update_rating(movie_id: str, payload: dict):
    try:
        new_rating = payload.get("rating")
        if new_rating is None:
            raise HTTPException(status_code=400, detail="Rating is required")

        movie = repo.get_by_id(movie_id)
        movie.update_rating(new_rating)
        repo.update(movie)

        # Dispatch domain events
        for event in movie.pull_events():
            dispatcher.dispatch(event)

        return movie.to_dict()
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))