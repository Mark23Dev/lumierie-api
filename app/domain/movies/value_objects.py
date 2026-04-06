from app.domain.core.value_object import ValueObject

class Genre(ValueObject):
    ALLOWED = {"Action", "Comedy", "Drama", "Sci-Fi", "Horror", "Romance"}

    def __init__(self, value: str):
        if value not in self.ALLOWED:
            raise ValueError(f"Invalid genre: {value}")
        self._value = value

    @property
    def value(self):
        return self._value

    def __str__(self):
        return self._value