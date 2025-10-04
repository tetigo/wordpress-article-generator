# 🧪 Guia de Teste do Sistema

## ✅ Checklist de Funcionalidades

### 🔐 Autenticação
- [ ] **Registro de usuário**
  - Acesse `/register`
  - Preencha todos os campos
  - Verifique se redireciona para login após registro
  - Teste validação de email duplicado
  - Teste validação de senhas diferentes

- [ ] **Login de usuário**
  - Acesse `/login`
  - Faça login com credenciais válidas
  - Verifique se redireciona para `/generate`
  - Teste login com credenciais inválidas
  - Verifique mensagens de erro

- [ ] **Logout**
  - Faça login
  - Clique em "Sair"
  - Verifique se redireciona para home
  - Verifique se não consegue acessar rotas protegidas

### 🏠 Página Inicial
- [ ] **Carregamento da página**
  - Acesse `/` sem estar logado
  - Verifique se mostra botões "Começar Agora" e "Fazer Login"
  - Acesse `/` estando logado
  - Verifique se mostra apenas "Começar Agora"

- [ ] **Navegação**
  - Teste todos os links do header
  - Verifique se rotas protegidas redirecionam para login

### 📝 Geração de Artigos
- [ ] **Formulário de geração**
  - Acesse `/generate` (deve estar logado)
  - Preencha todos os campos obrigatórios
  - Teste diferentes tons e tamanhos
  - Verifique validação de campos vazios

- [ ] **Geração com OpenAI**
  - Configure chave da OpenAI no `.env`
  - Gere um artigo de teste
  - Verifique se retorna título, slug, meta descrição, palavras-chave e conteúdo
  - Verifique se salva no banco de dados

### 📚 Gerenciamento de Artigos
- [ ] **Listagem de artigos**
  - Acesse `/my-articles`
  - Verifique se lista artigos criados
  - Teste com lista vazia

- [ ] **Visualização de artigo**
  - Clique em "Ver" em um artigo
  - Verifique se mostra todas as informações
  - Teste botão "Voltar para Meus Artigos"

- [ ] **Exclusão de artigo**
  - Clique em "Excluir" em um artigo
  - Confirme a exclusão no modal
  - Verifique se remove da lista
  - Teste cancelar exclusão

### 🔧 Funcionalidades Técnicas
- [ ] **Responsividade**
  - Teste em diferentes tamanhos de tela
  - Verifique se layout se adapta

- [ ] **Validação de formulários**
  - Teste campos obrigatórios
  - Teste formatos de email
  - Teste tamanho mínimo de senha

- [ ] **Tratamento de erros**
  - Teste com chave OpenAI inválida
  - Teste com servidor backend offline
  - Verifique mensagens de erro apropriadas

## 🚀 Cenários de Teste

### Cenário 1: Usuário Novo
1. Acesse a aplicação
2. Registre uma nova conta
3. Faça login
4. Gere seu primeiro artigo
5. Visualize o artigo
6. Exclua o artigo

### Cenário 2: Usuário Existente
1. Faça login com conta existente
2. Gere vários artigos com diferentes configurações
3. Navegue entre os artigos
4. Teste exclusão de múltiplos artigos

### Cenário 3: Teste de Performance
1. Gere 5+ artigos
2. Verifique tempo de carregamento da listagem
3. Teste visualização de artigos longos
4. Verifique uso de memória

## 🐛 Problemas Conhecidos e Soluções

### Erro: "Could not validate credentials"
- **Causa**: Token JWT expirado ou inválido
- **Solução**: Faça logout e login novamente

### Erro: "Erro ao gerar artigo"
- **Causa**: Chave OpenAI inválida ou sem créditos
- **Solução**: Verifique chave no arquivo `.env`

### Erro: "Connection refused"
- **Causa**: Backend não está rodando
- **Solução**: Inicie o backend com `python run.py`

### Página em branco
- **Causa**: Erro JavaScript no frontend
- **Solução**: Verifique console do navegador (F12)

## 📊 Métricas de Sucesso

- ✅ Tempo de carregamento da página inicial < 2s
- ✅ Tempo de geração de artigo < 30s
- ✅ Interface responsiva em mobile e desktop
- ✅ Zero erros JavaScript no console
- ✅ Validação adequada de todos os formulários
- ✅ Navegação fluida entre páginas

## 🔍 Logs para Verificar

### Backend (Terminal)
```
INFO:     Started server process
INFO:     Waiting for application startup
INFO:     Application startup complete
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Frontend (Terminal)
```
Compiled successfully!
You can now view wordpress-article-generator-frontend in the browser.
Local:            http://localhost:3000
```

### Navegador (Console F12)
- Sem erros vermelhos
- Apenas logs informativos
