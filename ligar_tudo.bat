@echo off
echo ==========================================
echo 🚀 INICIANDO O SISTEMA COFRE DE IA
echo ==========================================

:: 1. Abre o Backend (FastAPI) numa janela separada
start cmd /k "call venv\Scripts\activate && uvicorn main:app --reload"

:: Aguarda 3 segundos pro servidor ligar
timeout /t 3

:: 2. Abre o Frontend (Streamlit) noutra janela
start cmd /k "call venv\Scripts\activate && streamlit run app_frontend.py"

echo ==========================================
echo ✅ Tudo rodando! Pode fechar esta janela.
echo ==========================================