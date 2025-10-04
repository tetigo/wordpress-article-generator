from sqlalchemy.orm import Session
from . import models, schemas
from typing import List, Optional

# User CRUD
def create_user(db: Session, user: schemas.UserCreate):
    from .auth import get_password_hash
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

# Article CRUD
def create_article(db: Session, article: schemas.ArticleCreate, user_id: int, article_data: dict):
    db_article = models.Article(
        title=article_data["title"],
        slug=article_data["slug"],
        meta_description=article_data.get("meta_description"),
        keywords=article_data.get("keywords"),
        content=article_data["content"],
        topic=article.topic,
        description=article.description,
        tone=article.tone,
        size=article.size,
        owner_id=user_id
    )
    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    return db_article

def get_articles_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Article).filter(models.Article.owner_id == user_id).offset(skip).limit(limit).all()

def get_article_by_id(db: Session, article_id: int, user_id: int):
    return db.query(models.Article).filter(
        models.Article.id == article_id,
        models.Article.owner_id == user_id
    ).first()

def delete_article(db: Session, article_id: int, user_id: int):
    article = get_article_by_id(db, article_id, user_id)
    if article:
        db.delete(article)
        db.commit()
        return True
    return False
