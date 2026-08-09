from typing import Optional
from pydantic import BaseModel

class AuthorResponseSchema(BaseModel):
    id: int
    name: str
    email: str
    bio: Optional[str] = None

    class Config:
        from_attributes = True