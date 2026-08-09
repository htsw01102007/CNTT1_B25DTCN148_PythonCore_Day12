from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.book_model import BookModel
from models.author_model import AuthorModel
from schemas.book_schema import BookCreateSchema

class BookService:
    @staticmethod
    def create_book(db: Session, book_in: BookCreateSchema) -> BookModel:
        # Kiểm tra author_id phải tồn tại trong DB
        existing_author = db.query(AuthorModel).filter(AuthorModel.id == book_in.author_id).first()
        if not existing_author:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Mã tác giả author_id = {book_in.author_id} không tồn tại trong hệ thống CSDL!"
            )
        
        db_book = BookModel(
            title=book_in.title,
            price=book_in.price,
            author_id=book_in.author_id
        )
        db.add(db_book)
        db.commit()
        db.refresh(db_book)
        return db_book