@echo off
echo Iniciando Sistema...

REM Ejecutar Ollama en segundo plano
start "" ollama run llama3

REM Esperar unos segundos
timeout /t 5

REM Ejecutar Streamlit
start "" C:\Users\Usuario\AppData\Local\Python\pythoncore-3.14-64\python.exe -m streamlit run app.py

REM Abrir navegador
timeout /t 3
start http://localhost:8501