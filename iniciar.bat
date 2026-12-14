@echo off
title Sistema de Questoes INSS - DuckDB
echo Iniciando o aplicativo de questoes do INSS...
cd /d "%~dp0"
python -m streamlit run app.py
pause
