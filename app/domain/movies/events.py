class MovieCreated:
    def __init__(self, movie_id: str, title: str):
        self.movie_id = movie_id
        self.title = title

class MovieRatingUpdated:
    def __init__(self, movie_id: str, new_rating: float):
        self.movie_id = movie_id
        self.new_rating = new_rating