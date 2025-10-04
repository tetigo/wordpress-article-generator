@echo off
echo Iniciando ambiente de desenvolvimento...
echo.

echo [1/2] Verificando ambiente virtual Python...
cd backend
if not exist "venv" (
    echo Criando ambiente virtual...
    python -m venv venv
    call venv\Scripts\activate
    pip install --upgrade pip
    pip install -r requirements.txt
) else (
    echo Ambiente virtual encontrado, ativando...
    call venv\Scripts\activate
)

echo.
echo [2/2] Iniciando servidores de desenvolvimento...
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Para parar os servidores, feche as janelas do terminal
echo.

start "Backend Dev" cmd /k "cd backend && call venv\Scripts\activate && python run.py"
timeout /t 3 /nobreak > nul
start "Frontend Dev" cmd /k "cd frontend && npm start"

echo.
echo Servidores iniciados! Acesse http://localhost:3000
echo.
pause
