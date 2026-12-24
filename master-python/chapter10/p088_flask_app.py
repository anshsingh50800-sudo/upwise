from flask import Flask, jsonify

app = Flask(__name__)
BOOKS = {1: "Python Mastery"}

@app.get("/books/<int:book_id>")
def get_book(book_id):
    if book_id not in BOOKS:
        return jsonify(error="not found"), 404
    return jsonify(id=book_id, title=BOOKS[book_id])

client = app.test_client()           # test without a server
ok, gone = client.get("/books/1"), client.get("/books/9")
print(ok.json, gone.status_code)
