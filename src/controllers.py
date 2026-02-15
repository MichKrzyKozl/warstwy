from src.repositories import BookRepository, Book


class BookController:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    def get_book(self, id: int) -> Book:
        return self.repository.get_book(id)
