from src.controllers import BookController
from src.repositories import BookRepository


def test_controller():
    repository = BookRepository()
    controller = BookController(repository)

    book = controller.get_book(1)

    assert book.id == 1


def test_controller_no_book():
    repository = BookRepository()
    controller = BookController(repository)

    book = controller.get_book(999)

    assert book is None
