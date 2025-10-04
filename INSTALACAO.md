# 🚀 Guia de Instalação - Gerador de Artigos WordPress com IA

## 📋 Pré-requisitos

Antes de começar, certifique-se de ter instalado:

- **Python 3.8+** - [Download aqui](https://www.python.org/downloads/)
- **Node.js 16+** - [Download aqui](https://nodejs.org/)
- **Git** - [Download aqui](https://git-scm.com/)
- **Chave da API OpenAI** - [Obtenha aqui](https://platform.openai.com/api-keys)

## 🔒 Ambientes Virtuais

Este projeto utiliza **ambientes virtuais** para isolar as dependências Python do sistema principal:

- **Python**: Usa `venv` para criar um ambiente isolado
- **Node.js**: O npm já isola dependências por projeto automaticamente

**Vantagens:**
- ✅ Não interfere com outros projetos Python
- ✅ Dependências específicas do projeto
- ✅ Facilita o deploy e distribuição
- ✅ Evita conflitos de versões

## 🔧 Instalação Passo a Passo

### 1. Clone o Repositório
```bash
git clone <url-do-repositorio>
cd wordpress-article-generator
```

### 2. Configure o Backend

#### 2.1 Crie e ative o ambiente virtual Python
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

#### 2.2 Instale as dependências no ambiente virtual
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### 2.3 Configure as variáveis de ambiente
Crie um arquivo `.env` na pasta `backend` com o seguinte conteúdo:

```env
DATABASE_URL=sqlite:///./wordpress_generator.db
SECRET_KEY=sua-chave-secreta-super-segura-aqui
OPENAI_API_KEY=sua-chave-openai-aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**⚠️ IMPORTANTE:**
- Substitua `sua-chave-secreta-super-segura-aqui` por uma string aleatória longa
- Substitua `sua-chave-openai-aqui` pela sua chave real da OpenAI

#### 2.4 Execute o backend
```bash
python run.py
```

O backend estará rodando em `http://localhost:8000`

### 3. Configure o Frontend

#### 3.1 Instale as dependências
```bash
cd frontend
npm install
```

**💡 Dica:** O npm já isola as dependências por projeto automaticamente, então não é necessário criar um ambiente virtual separado para Node.js.

#### 3.2 Execute o frontend
```bash
npm start
```

O frontend estará rodando em `http://localhost:3000`

## 🚀 Execução Rápida (Windows)

Se você estiver no Windows, pode usar o arquivo `start.bat`:

1. Configure o arquivo `.env` no backend (passo 2.2)
2. Execute `start.bat` na raiz do projeto
3. Aguarde a instalação e inicialização automática

## 🚀 Execução Rápida (Linux/Mac)

Se você estiver no Linux ou Mac, pode usar o arquivo `start.sh`:

1. Configure o arquivo `.env` no backend (passo 2.2)
2. Torne o script executável: `chmod +x start.sh`
3. Execute: `./start.sh`

## 🔍 Verificação da Instalação

### Backend
Acesse `http://localhost:8000` - você deve ver:
```json
{"message": "WordPress Article Generator API"}
```

### Frontend
Acesse `http://localhost:3000` - você deve ver a página inicial do gerador de artigos.

### API Docs
Acesse `http://localhost:8000/docs` para ver a documentação interativa da API.

## 🐛 Solução de Problemas

### Erro de dependências Python
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Erro de dependências Node.js
```bash
npm cache clean --force
npm install
```

### Erro de conexão com OpenAI
- Verifique se a chave da API está correta
- Verifique se você tem créditos na conta OpenAI
- Verifique sua conexão com a internet

### Erro de banco de dados
- Delete o arquivo `wordpress_generator.db` na pasta backend
- Reinicie o backend para recriar o banco

## 📱 Primeiro Uso

1. Acesse `http://localhost:3000`
2. Clique em "Registrar" para criar uma conta
3. Faça login com suas credenciais
4. Clique em "Gerar Artigo" para criar seu primeiro artigo
5. Preencha os campos e clique em "Gerar e Salvar Artigo"
6. Visualize seu artigo em "Meus Artigos"

## 🔐 Configurações de Segurança

Para produção, altere as seguintes configurações:

1. **SECRET_KEY**: Use uma chave aleatória longa e complexa
2. **DATABASE_URL**: Use PostgreSQL ou MySQL em vez de SQLite
3. **CORS**: Configure adequadamente para seu domínio
4. **HTTPS**: Use certificados SSL

## 📞 Suporte

Se encontrar problemas:

1. Verifique se todos os pré-requisitos estão instalados
2. Verifique se as portas 3000 e 8000 estão livres
3. Verifique os logs de erro no terminal
4. Abra uma issue no repositório com detalhes do erro
