from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Mini database (in-memory list)
books = []

@app.route("/")
def home():
    return render_template("index.html", books=books)

# GET /books → retrieve all books
@app.route("/books", methods=["GET"])
def get_books():
    return jsonify(books)

# POST /books → add a new book
@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json()
    new_book = {
        "book_id": len(books) + 1,
        "title": data["title"],
        "author": data["author"],
        "price": data["price"]
    }
    books.append(new_book)
    return jsonify({"message": "Book added successfully", "book": new_book})

if __name__ == "__main__":
    app.run(debug=True)
