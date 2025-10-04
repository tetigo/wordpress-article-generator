# 🛠️ Guia de Desenvolvimento

## 🔧 Configuração do Ambiente de Desenvolvimento

### Pré-requisitos para Desenvolvimento
- Python 3.8+
- Node.js 16+
- Git
- Editor de código (VS Code recomendado)
- Chave da API OpenAI

## 🐍 Backend (Python + FastAPI)

### Configuração do Ambiente Virtual

```bash
cd backend

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Verificar se está ativo (deve mostrar o caminho do venv)
which python  # Linux/Mac
where python  # Windows
```

### Instalação das Dependências

```bash
# Atualizar pip
pip install --upgrade pip

# Instalar dependências de desenvolvimento
pip install -r requirements.txt

# Instalar dependências adicionais para desenvolvimento (opcional)
pip install pytest black flake8 mypy
```

### Estrutura do Backend

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # Aplicação principal
│   ├── config.py            # Configurações
│   ├── database.py          # Conexão com banco
│   ├── models.py            # Modelos SQLAlchemy
│   ├── schemas.py           # Schemas Pydantic
│   ├── auth.py              # Autenticação JWT
│   ├── crud.py              # Operações CRUD
│   ├── llm_service.py       # Serviço de IA
│   └── routers/             # Rotas da API
│       ├── __init__.py
│       ├── auth.py
│       └── articles.py
├── venv/                    # Ambiente virtual (não versionado)
├── requirements.txt
├── .env                     # Variáveis de ambiente (não versionado)
└── run.py
```

### Comandos Úteis

```bash
# Executar servidor de desenvolvimento
python run.py

# Executar com reload automático
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Executar testes (se configurado)
pytest

# Formatar código
black .

# Verificar linting
flake8 .

# Verificar tipos
mypy .
```

## ⚛️ Frontend (React)

### Configuração do Projeto

```bash
cd frontend

# Instalar dependências
npm install

# Instalar dependências de desenvolvimento (opcional)
npm install --save-dev eslint prettier
```

### Estrutura do Frontend

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/          # Componentes reutilizáveis
│   │   └── Layout.js
│   ├── pages/              # Páginas da aplicação
│   │   ├── Home.js
│   │   ├── Login.js
│   │   ├── Register.js
│   │   ├── GenerateArticle.js
│   │   ├── MyArticles.js
│   │   └── ViewArticle.js
│   ├── contexts/           # Context API
│   │   └── AuthContext.js
│   ├── services/           # Serviços de API
│   │   └── api.js
│   ├── App.js              # Componente principal
│   ├── index.js            # Ponto de entrada
│   └── index.css           # Estilos globais
├── node_modules/           # Dependências (não versionado)
└── package.json
```

### Comandos Úteis

```bash
# Executar em modo desenvolvimento
npm start

# Build para produção
npm run build

# Executar testes
npm test

# Verificar linting
npm run lint

# Formatar código
npm run format
```

## 🔄 Fluxo de Desenvolvimento

### 1. Configuração Inicial

```bash
# Clone o repositório
git clone <url-do-repositorio>
cd wordpress-article-generator

# Configure o backend
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
pip install -r requirements.txt

# Configure o frontend
cd ../frontend
npm install
```

### 2. Configuração das Variáveis de Ambiente

Crie o arquivo `backend/.env`:

```env
DATABASE_URL=sqlite:///./wordpress_generator.db
SECRET_KEY=dev-secret-key-change-in-production
OPENAI_API_KEY=your-openai-api-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 3. Executar o Projeto

```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate  # Linux/Mac
python run.py

# Terminal 2 - Frontend
cd frontend
npm start
```

## 🧪 Testes

### Backend
```bash
cd backend
source venv/bin/activate
pytest
```

### Frontend
```bash
cd frontend
npm test
```

## 📦 Deploy

### Backend
1. Configure variáveis de ambiente de produção
2. Use PostgreSQL ou MySQL em vez de SQLite
3. Configure HTTPS
4. Use um servidor WSGI como Gunicorn

### Frontend
1. Execute `npm run build`
2. Sirva os arquivos estáticos
3. Configure proxy para API

## 🔍 Debugging

### Backend
- Use `print()` ou logging
- Acesse `http://localhost:8000/docs` para documentação interativa
- Verifique logs no terminal

### Frontend
- Use DevTools do navegador (F12)
- Console para erros JavaScript
- Network para requisições HTTP
- React DevTools (extensão do navegador)

## 📝 Convenções de Código

### Python
- Use snake_case para variáveis e funções
- Use PascalCase para classes
- Siga PEP 8
- Use type hints

### JavaScript/React
- Use camelCase para variáveis e funções
- Use PascalCase para componentes
- Use const/let em vez de var
- Use arrow functions quando apropriado

## 🚀 Scripts de Desenvolvimento

### start-dev.bat (Windows)
```batch
@echo off
echo Iniciando ambiente de desenvolvimento...
start "Backend" cmd /k "cd backend && call venv\Scripts\activate && python run.py"
timeout /t 3
start "Frontend" cmd /k "cd frontend && npm start"
```

### start-dev.sh (Linux/Mac)
```bash
#!/bin/bash
echo "Iniciando ambiente de desenvolvimento..."
cd backend && source venv/bin/activate && python run.py &
cd ../frontend && npm start &
wait
```

## 🔧 Troubleshooting

### Problemas Comuns

1. **Erro de módulo não encontrado**
   - Verifique se o ambiente virtual está ativo
   - Reinstale as dependências

2. **Erro de porta em uso**
   - Mude a porta no arquivo de configuração
   - Mate o processo que está usando a porta

3. **Erro de CORS**
   - Verifique se o backend está rodando
   - Verifique a configuração de CORS

4. **Erro de autenticação**
   - Verifique se o token está sendo enviado
   - Verifique se o token não expirou
