from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class User(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Article schemas
class ArticleBase(BaseModel):
    topic: str
    description: str
    tone: str
    size: str

class ArticleCreate(ArticleBase):
    pass

class Article(ArticleBase):
    id: int
    title: str
    slug: str
    meta_description: Optional[str] = None
    keywords: Optional[str] = None
    content: str
    created_at: datetime
    owner_id: int
    
    class Config:
        from_attributes = True

class ArticleList(BaseModel):
    id: int
    title: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Token schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
