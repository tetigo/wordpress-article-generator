@echo off
echo Iniciando Gerador de Artigos WordPress com IA...
echo.

echo [1/4] Criando ambiente virtual Python...
cd backend
python -m venv venv
if %errorlevel% neq 0 (
    echo Erro ao criar ambiente virtual Python
    pause
    exit /b 1
)

echo.
echo [2/4] Ativando ambiente virtual e instalando dependências do backend...
call venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Erro ao instalar dependências do backend
    pause
    exit /b 1
)

echo.
echo [3/4] Instalando dependências do frontend...
cd ..\frontend
npm install
if %errorlevel% neq 0 (
    echo Erro ao instalar dependências do frontend
    pause
    exit /b 1
)

echo.
echo [4/4] Iniciando servidores...
echo.
echo Backend será iniciado em http://localhost:8000
echo Frontend será iniciado em http://localhost:3000
echo.
echo IMPORTANTE: Configure sua chave da OpenAI no arquivo backend/.env
echo.

start "Backend" cmd /k "cd ..\backend && call venv\Scripts\activate && python run.py"
timeout /t 3 /nobreak > nul
start "Frontend" cmd /k "npm start"

echo.
echo Servidores iniciados! Acesse http://localhost:3000
echo.
echo Para parar os servidores, feche as janelas do terminal ou pressione Ctrl+C
echo.
pause
