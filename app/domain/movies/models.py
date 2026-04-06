# app/domain/movies/models.py
from uuid import uuid4
from datetime import datetime
from typing import Optional

from app.domain.core.base_entity import BaseEntity
from app.domain.movies.value_objects import Genre
from app.domain.movies.events import MovieCreated, MovieRatingUpdated

class Movie(BaseEntity):
    def __init__(
        self,
        title: str,
        genre: str,
        year: int,
        rating: Optional[float] = None,
        id: Optional[str] = None,
        created_at: Optional[datetime] = None,
    ):
        super().__init__()  # initialize BaseEntity

        # Validate inputs
        if not title:
            raise ValueError("Title cannot be empty")
        if year < 1800:
            raise ValueError("Year is invalid")
        if rating is not None and not (0 <= rating <= 10):
            raise ValueError("Rating must be between 0 and 10")

        # Set attributes
        self._id = id or str(uuid4())
        self._title = title
        self._genre = Genre(genre) if isinstance(genre, str) else genre
        self._year = year
        self._rating = rating
        self._created_at = created_at or datetime.utcnow()

        # Trigger created event
        self._add_event(MovieCreated(self._id, self._title))

    # Read-only properties
    @property
    def id(self): return self._id

    @property
    def title(self): return self._title

    @property
    def genre(self): return self._genre

    @property
    def year(self): return self._year

    @property
    def rating(self): return self._rating

    @property
    def created_at(self): return self._created_at

    # Controlled mutation
    def update_rating(self, new_rating: float):
        if not (0 <= new_rating <= 10):
            raise ValueError("Rating must be between 0 and 10")
        self._rating = new_rating
        self._add_event(MovieRatingUpdated(self._id, new_rating))

    # Serialization
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "genre": str(self.genre),
            "year": self.year,
            "rating": self.rating,
            "created_at": self.created_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Movie":
        return cls(
            id=data.get("id"),
            title=data["title"],
            genre=data["genre"],
            year=data["year"],
            rating=data.get("rating"),
            created_at=datetime.fromisoformat(data["created_at"])
            if data.get("created_at")
            else None,
        )