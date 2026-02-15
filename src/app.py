from flask import Flask, jsonify
from src.controllers import BookController
from src.repositories import BookRepository

app = Flask(__name__)

repository = BookRepository()
controller = BookController(repository)


@app.route("/book/<int:id>", methods=["GET"])
def get_book(id) -> tuple:
    book = controller.get_book(id)

    if book is None:
        return jsonify({"error": "Book not exist"})

    return jsonify(book.to_json())

if __name__ == "__main__":
    app.run(debug=True)
