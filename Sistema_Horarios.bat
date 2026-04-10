@echo off
echo Iniciando Sistema de Horarios...

REM Iniciar Ollama en segundo plano
start "" /B ollama run llama3

REM Esperar a que arranque
timeout /t 5

REM Abrir navegador
start http://localhost:8501

REM Ejecutar Streamlit con Python correcto
C:\Users\Usuario\AppData\Local\Python\pythoncore-3.14-64\python.exe -m streamlit run app.py

pause