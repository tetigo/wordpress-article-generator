#!/bin/bash

echo "Iniciando Gerador de Artigos WordPress com IA..."
echo

echo "[1/4] Criando ambiente virtual Python..."
cd backend
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "Erro ao criar ambiente virtual Python"
    exit 1
fi

echo
echo "[2/4] Ativando ambiente virtual e instalando dependências do backend..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Erro ao instalar dependências do backend"
    exit 1
fi

echo
echo "[3/4] Instalando dependências do frontend..."
cd ../frontend
npm install
if [ $? -ne 0 ]; then
    echo "Erro ao instalar dependências do frontend"
    exit 1
fi

echo
echo "[4/4] Iniciando servidores..."
echo
echo "Backend será iniciado em http://localhost:8000"
echo "Frontend será iniciado em http://localhost:3000"
echo
echo "IMPORTANTE: Configure sua chave da OpenAI no arquivo backend/.env"
echo

# Iniciar backend em background
cd ../backend
source venv/bin/activate
python run.py &
BACKEND_PID=$!

# Aguardar um pouco e iniciar frontend
sleep 3
cd ../frontend
npm start &
FRONTEND_PID=$!

echo
echo "Servidores iniciados! Acesse http://localhost:3000"
echo "Para parar os servidores, pressione Ctrl+C"
echo

# Aguardar por sinal de interrupção
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
