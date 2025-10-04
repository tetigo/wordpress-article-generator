from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from .database import engine
from . import models
from .routers import auth, articles

# Criar tabelas no banco
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="WordPress Article Generator API", version="1.0.0")

# Configurar CORS - Configuração mais permissiva para desenvolvimento
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todas as origens em desenvolvimento
    allow_credentials=False,  # Desabilita credentials para evitar problemas
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(auth.router, prefix="/auth", tags=["authentication"])
app.include_router(articles.router, prefix="/articles", tags=["articles"])

@app.get("/")
def read_root():
    return {"message": "WordPress Article Generator API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
