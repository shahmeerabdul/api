from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel
app = FastAPI()

books = [
    {"id": 1, "title": "The Hobbit", "author": "J.R.R. Tolkien"},
    {"id": 2, "title": "Clean Code", "author": "Robert C. Martin"},
    {"id": 3, "title": "Atomic Habits", "author": "James Clear"},
]
class CreateBook(BaseModel):
    title: str
    author: str
@app.get("/")
def read_root_URL():
    return {"status": "success", "message": "My first Read API is now Live"}

@app.get("/books")
def get_all_books():
    return {"total": len(books), "data": books}

@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"]==book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found") 

@app.post("/books",status_code=201)
def create_book(book: CreateBook):
    new_id= books[-1]["id"] + 1 if books else 1
    new_book = {
        "id": new_id,
        "title": book.title,
        "author": book.author
    }

    books.append(new_book)
    return new_book      