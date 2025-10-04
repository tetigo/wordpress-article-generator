#!/bin/bash

echo "Iniciando ambiente de desenvolvimento..."
echo

echo "[1/2] Verificando ambiente virtual Python..."
cd backend
if [ ! -d "venv" ]; then
    echo "Criando ambiente virtual..."
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
else
    echo "Ambiente virtual encontrado, ativando..."
    source venv/bin/activate
fi

echo
echo "[2/2] Iniciando servidores de desenvolvimento..."
echo
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo
echo "Para parar os servidores, pressione Ctrl+C"
echo

# Iniciar backend em background
python run.py &
BACKEND_PID=$!

# Aguardar um pouco e iniciar frontend
sleep 3
cd ../frontend
npm start &
FRONTEND_PID=$!

echo
echo "Servidores iniciados! Acesse http://localhost:3000"
echo

# Aguardar por sinal de interrupção
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
