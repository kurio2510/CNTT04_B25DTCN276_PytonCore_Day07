from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()

class CreateBook(BaseModel):
    ten_sach: str
    tac_gia: str
    nam_xuat_ban: int
    so_luong: int

class BookResponse(CreateBook):
    id: int

    class Config:
        orm_mode = True

book_db = []

book_id_counter = 1

@app.post("/books", response_model=BookResponse)
def create_book(book:CreateBook):
    global book_id_counter
    new_book ={
        "id": book_id_counter,
        "ten_sach": book.ten_sach,
        "tac_gia": book.tac_gia,
        "nam_xuat_ban": book.nam_xuat_ban,
        "so_luong": book.so_luong
    }
    book_db.append(new_book)
    book_id_counter += 1
    return new_book

@app.get("/books", response_model=list[BookResponse])
def get_books():
    return book_db

@app.get("/books/{id}", response_model=BookResponse)
def get_book_by_id(id: int):
    for book in book_db:
        if book["id"] == id:
            return book
    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )

@app.put("/books/{id}", response_model=BookResponse)
def update_book(id:int, book: CreateBook):
    for b in book_db:
        if b["id"] == id:
            b.update({
                "ten_sach": book.ten_sach,
                "tac_gia": book.tac_gia,
                "nam_xuat_ban": book.nam_xuat_ban,
                "so_luong": book.so_luong,
            })
            return b
    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )

@app.delete("/books/{id}")
def delete_book(id:int):
    for b in book_db:
        if b["id"] == id:
            book_db.remove(b)
            return {"message": "Book deleted successfully"}
    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )