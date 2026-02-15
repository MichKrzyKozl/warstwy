from src.repositories import BookRepository


def test_get_existing_book():
    repo = BookRepository()
    book = repo.get_book(1)

    assert book is not None
    assert book.id == 1
    assert book.title == "Ksiazka 1"
    assert book.author == "Autor 1"


def test_get_non_existing_book():
    repo = BookRepository()
    book = repo.get_book(99)

    assert book is None
