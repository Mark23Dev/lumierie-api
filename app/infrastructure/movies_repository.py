import json
from pathlib import Path
from typing import List

from app.domain.movies.models import Movie

DATA_FILE = Path("data/movies.json")


class MoviesRepository:
    def __init__(self, file_path: Path = DATA_FILE):
        self.file_path = file_path
        self.file_path.parent.mkdir(exist_ok=True, parents=True)
        if not self.file_path.exists():
            self.file_path.write_text("[]")  # initialize empty JSON array

    def _load_all(self) -> List[dict]:
        with self.file_path.open("r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []

    def _save_all(self, movies_data: List[dict]):
        with self.file_path.open("w") as f:
            json.dump(movies_data, f, indent=4)

    # Public API
    def add(self, movie: Movie):
        movies_data = self._load_all()
        movies_data.append(movie.to_dict())
        self._save_all(movies_data)

    def update(self, movie: Movie):
        movies_data = self._load_all()
        updated = False
        for idx, m_data in enumerate(movies_data):
            if m_data["id"] == movie.id:
                movies_data[idx] = movie.to_dict()
                updated = True
                break
        if not updated:
            raise ValueError(f"Movie with id {movie.id} not found")
        self._save_all(movies_data)

    def get_by_id(self, movie_id: str) -> Movie:
        movies_data = self._load_all()
        for m_data in movies_data:
            if m_data["id"] == movie_id:
                return Movie.from_dict(m_data)
        raise ValueError(f"Movie with id {movie_id} not found")

    def list_all(self) -> List[Movie]:
        movies_data = self._load_all()
        return [Movie.from_dict(m) for m in movies_data]

    def delete(self, movie_id: str):
        movies_data = self._load_all()
        movies_data = [m for m in movies_data if m["id"] != movie_id]
        self._save_all(movies_data)