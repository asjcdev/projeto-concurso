import sys
import os

# Adiciona o diretório raiz ao PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.database import init_db, DEFAULT_DB_PATH

if __name__ == "__main__":
    print(f"Inicializando banco de dados DuckDB em: {DEFAULT_DB_PATH}")
    init_db()
    print("Banco de dados inicializado com sucesso!")
    print("Tabela 'questoes' e índices criados.")
