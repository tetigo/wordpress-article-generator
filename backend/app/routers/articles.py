from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import schemas, crud, auth
from ..llm_service import get_llm_service

router = APIRouter()

@router.post("/generate", response_model=schemas.Article)
async def generate_article(
    article: schemas.ArticleCreate,
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    try:
        # Gerar artigo usando LLM
        llm_service = get_llm_service()
        article_data = await llm_service.generate_article(
            topic=article.topic,
            description=article.description,
            tone=article.tone,
            size=article.size
        )
        
        # Salvar no banco
        db_article = crud.create_article(
            db=db,
            article=article,
            user_id=current_user.id,
            article_data=article_data
        )
        
        return db_article
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao gerar artigo: {str(e)}"
        )

@router.get("/", response_model=List[schemas.ArticleList])
def get_articles(
    skip: int = 0,
    limit: int = 100,
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    articles = crud.get_articles_by_user(db, user_id=current_user.id, skip=skip, limit=limit)
    return articles

@router.get("/{article_id}", response_model=schemas.Article)
def get_article(
    article_id: int,
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    article = crud.get_article_by_id(db, article_id=article_id, user_id=current_user.id)
    if article is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artigo não encontrado"
        )
    return article

@router.delete("/{article_id}")
def delete_article(
    article_id: int,
    current_user: schemas.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    success = crud.delete_article(db, article_id=article_id, user_id=current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artigo não encontrado"
        )
    return {"message": "Artigo excluído com sucesso"}
