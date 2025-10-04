# Gerador de Artigos WordPress com IA

Sistema completo para geração de artigos WordPress usando inteligência artificial, com backend em FastAPI e frontend em React.

## 🚀 Funcionalidades

- **Geração Inteligente**: Utiliza a API da OpenAI para gerar artigos relevantes e bem estruturados
- **Personalização**: Personalize o estilo, tom e formato dos artigos
- **Gerenciamento**: Mantenha todos os artigos organizados em um só lugar
- **Autenticação**: Sistema seguro com JWT
- **Interface Intuitiva**: Design moderno e responsivo

## 🛠️ Stack Tecnológica

### Backend
- **FastAPI** - Framework web moderno e rápido
- **SQLAlchemy** - ORM para banco de dados
- **SQLite** - Banco de dados (facilmente migrável para PostgreSQL/MongoDB)
- **JWT** - Autenticação segura
- **OpenAI API** - Geração de conteúdo com IA
- **Ambiente Virtual Python** - Isolamento de dependências

### Frontend
- **React** - Biblioteca para interface de usuário
- **React Router** - Roteamento
- **Bootstrap** - Framework CSS
- **Axios** - Cliente HTTP
- **npm** - Gerenciador de pacotes (isola dependências automaticamente)

## 📋 Pré-requisitos

- Python 3.8+
- Node.js 16+
- Chave da API OpenAI

## 🚀 Instalação e Execução

### 1. Clone o repositório
```bash
git clone <url-do-repositorio>
cd wordpress-article-generator
```

### 2. Configurar Backend

```bash
cd backend

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependências
pip install --upgrade pip
pip install -r requirements.txt
```

Crie um arquivo `.env` na pasta `backend` com:
```
DATABASE_URL=sqlite:///./wordpress_generator.db
SECRET_KEY=sua-chave-secreta-aqui
OPENAI_API_KEY=sua-chave-openai-aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Execute o backend:
```bash
python run.py
```

O backend estará disponível em `http://localhost:8000`

### 3. Configurar Frontend

```bash
cd frontend
npm install
```

**💡 Nota:** O npm já isola as dependências por projeto automaticamente, não sendo necessário criar um ambiente virtual separado.

Execute o frontend:
```bash
npm start
```

O frontend estará disponível em `http://localhost:3000`

## 📖 Como Usar

1. **Registre-se** ou faça login
2. **Gere um artigo**:
   - Digite o tópico do artigo
   - Descreva detalhadamente o que deseja
   - Escolha o tom (Profissional, Casual, Formal, Amigável, Especialista)
   - Selecione o tamanho (Curto, Médio, Longo)
3. **Visualize e gerencie** seus artigos na seção "Meus Artigos"
4. **Copie o conteúdo** para seu WordPress

## 🔧 Estrutura do Projeto

```
wordpress-article-generator/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── auth.py
│   │   ├── crud.py
│   │   ├── llm_service.py
│   │   └── routers/
│   │       ├── __init__.py
│   │       ├── auth.py
│   │       └── articles.py
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── contexts/
│   │   ├── services/
│   │   └── App.js
│   └── package.json
└── README.md
```

## 🔐 Segurança

- Senhas são criptografadas com bcrypt
- Autenticação JWT com expiração
- Validação de dados com Pydantic
- CORS configurado adequadamente

## 🚀 Deploy

### Backend (Heroku/Railway/DigitalOcean)
1. Configure as variáveis de ambiente
2. Instale as dependências
3. Execute as migrações do banco

### Frontend (Vercel/Netlify)
1. Configure a URL da API
2. Build do projeto
3. Deploy estático

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT.

## 🚀 Execução Rápida

### Instalação Completa (Primeira vez)
- **Windows**: Execute `start.bat`
- **Linux/Mac**: Execute `./start.sh`

### Desenvolvimento (Ambiente já configurado)
- **Windows**: Execute `start-dev.bat`
- **Linux/Mac**: Execute `./start-dev.sh`

**⚠️ Importante:** Configure o arquivo `.env` no backend antes de executar qualquer script.

## 📚 Documentação Adicional

- [Guia de Instalação Detalhado](INSTALACAO.md)
- [Guia de Desenvolvimento](DESENVOLVIMENTO.md)
- [Guia de Testes](teste_sistema.md)

## 🆘 Suporte

Para dúvidas ou problemas, abra uma issue no repositório.
