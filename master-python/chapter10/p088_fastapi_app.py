from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
BOOKS = {1: "Python Mastery"}

@app.get("/books/{book_id}")
def get_book(book_id: int):           # type hint = validation
    if book_id not in BOOKS:
        raise HTTPException(404, "not found")
    return {"id": book_id, "title": BOOKS[book_id]}

client = TestClient(app)
ok, bad = client.get("/books/1"), client.get("/books/x")
print(ok.json(), bad.status_code)
