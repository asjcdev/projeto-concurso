import os
import duckdb
from typing import Optional, List, Dict, Any
from .models import Questao

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "questoes.duckdb")

def get_connection(db_path: Optional[str] = None) -> duckdb.DuckDBPyConnection:
    """Retorna uma conexão com o banco DuckDB."""
    path = db_path or DEFAULT_DB_PATH
    os.makedirs(os.path.dirname(path), exist_ok=True)
    return duckdb.connect(database=path)

def init_db(db_path: Optional[str] = None) -> None:
    """Inicializa as tabelas e índices no DuckDB."""
    with get_connection(db_path) as conn:
        conn.execute("""
            CREATE SEQUENCE IF NOT EXISTS seq_questoes_id START 1;
            CREATE SEQUENCE IF NOT EXISTS seq_respostas_id START 1;
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS questoes (
                id INTEGER PRIMARY KEY DEFAULT nextval('seq_questoes_id'),
                materia VARCHAR NOT NULL,
                assunto VARCHAR,
                banca VARCHAR,
                ano INTEGER,
                orgao VARCHAR,
                cargo VARCHAR,
                tipo VARCHAR,
                enunciado TEXT NOT NULL,
                alternativas JSON,
                gabarito VARCHAR(10),
                justificativa TEXT,
                hash_normalizado VARCHAR(64) UNIQUE,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS respostas_usuario (
                id INTEGER PRIMARY KEY DEFAULT nextval('seq_respostas_id'),
                questao_id INTEGER REFERENCES questoes(id),
                resposta_usuario VARCHAR(10),
                acertou BOOLEAN,
                data_resposta TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_questoes_hash ON questoes(hash_normalizado);
        """)
        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_questoes_materia ON questoes(materia);
        """)
        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_questoes_assunto ON questoes(assunto);
        """)

def insert_question(questao: Questao, db_path: Optional[str] = None) -> int:
    """Insere uma nova questão no banco e retorna o ID gerado."""
    with get_connection(db_path) as conn:
        cursor = conn.execute("""
            INSERT INTO questoes (
                materia, assunto, banca, ano, orgao, cargo, tipo,
                enunciado, alternativas, gabarito, justificativa, hash_normalizado
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            RETURNING id;
        """, questao.to_db_tuple())
        result = cursor.fetchone()
        return result[0] if result else -1

def get_question_by_hash(hash_norm: str, db_path: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """Busca questão diretamente pelo hash normalizado."""
    with get_connection(db_path) as conn:
        cursor = conn.execute("""
            SELECT id, materia, assunto, banca, ano, orgao, cargo, tipo,
                   enunciado, alternativas, gabarito, justificativa, hash_normalizado, criado_em
            FROM questoes
            WHERE hash_normalizado = ?
            LIMIT 1;
        """, [hash_norm])
        row = cursor.fetchone()
        if not row:
            return None
        return _row_to_dict(cursor.description, row)

def get_question_by_id(question_id: int, db_path: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """Busca questão pelo ID."""
    with get_connection(db_path) as conn:
        cursor = conn.execute("""
            SELECT id, materia, assunto, banca, ano, orgao, cargo, tipo,
                   enunciado, alternativas, gabarito, justificativa, hash_normalizado, criado_em
            FROM questoes
            WHERE id = ?;
        """, [question_id])
        row = cursor.fetchone()
        if not row:
            return None
        return _row_to_dict(cursor.description, row)

def get_all_questions(materia: Optional[str] = None, db_path: Optional[str] = None) -> List[Dict[str, Any]]:
    """Recupera todas as questões cadastradas (ou filtradas por matéria)."""
    with get_connection(db_path) as conn:
        query = "SELECT id, materia, assunto, banca, ano, orgao, cargo, tipo, enunciado, alternativas, gabarito, justificativa, hash_normalizado, criado_em FROM questoes"
        params = []
        if materia:
            query += " WHERE materia = ?"
            params.append(materia)
        query += " ORDER BY id ASC;"
        
        cursor = conn.execute(query, params)
        rows = cursor.fetchall()
        cols = cursor.description
        return [_row_to_dict(cols, r) for r in rows]

def get_statistics(db_path: Optional[str] = None) -> Dict[str, Any]:
    """Coleta estatísticas gerais para acompanhamento da meta de 5.000 questões."""
    with get_connection(db_path) as conn:
        total = conn.execute("SELECT COUNT(*) FROM questoes;").fetchone()[0]

        # Por matéria
        materias = conn.execute("""
            SELECT materia, COUNT(*) as qtd
            FROM questoes
            GROUP BY materia
            ORDER BY qtd DESC;
        """).fetchall()

        # Por assunto (Direito Previdenciário)
        assuntos = conn.execute("""
            SELECT assunto, COUNT(*) as qtd
            FROM questoes
            WHERE materia = 'Direito Previdenciário'
            GROUP BY assunto
            ORDER BY qtd DESC;
        """).fetchall()

        # Por banca
        bancas = conn.execute("""
            SELECT banca, COUNT(*) as qtd
            FROM questoes
            GROUP BY banca
            ORDER BY qtd DESC;
        """).fetchall()

        # Por tipo
        tipos = conn.execute("""
            SELECT tipo, COUNT(*) as qtd
            FROM questoes
            GROUP BY tipo
            ORDER BY qtd DESC;
        """).fetchall()

        return {
            "total": total,
            "materias": materias,
            "assuntos": assuntos,
            "bancas": bancas,
            "tipos": tipos
        }

def salvar_resposta(questao_id: int, resposta_usuario: str, acertou: bool, db_path: Optional[str] = None) -> None:
    """Registra uma tentativa do usuário para estatísticas e caderno de erros."""
    with get_connection(db_path) as conn:
        conn.execute("""
            INSERT INTO respostas_usuario (questao_id, resposta_usuario, acertou)
            VALUES (?, ?, ?);
        """, [questao_id, resposta_usuario, acertou])

def get_caderno_erros(db_path: Optional[str] = None) -> List[Dict[str, Any]]:
    """Retorna as questões que o usuário errou na última tentativa."""
    with get_connection(db_path) as conn:
        cursor = conn.execute("""
            WITH ultimas_tentativas AS (
                SELECT questao_id, acertou, data_resposta,
                       ROW_NUMBER() OVER (PARTITION BY questao_id ORDER BY data_resposta DESC) as rn
                FROM respostas_usuario
            )
            SELECT q.id, q.materia, q.assunto, q.banca, q.ano, q.orgao, q.cargo, q.tipo,
                   q.enunciado, q.alternativas, q.gabarito, q.justificativa, q.hash_normalizado, q.criado_em,
                   u.data_resposta as ultima_data_erro
            FROM ultimas_tentativas u
            JOIN questoes q ON q.id = u.questao_id
            WHERE u.rn = 1 AND u.acertou = FALSE
            ORDER BY u.data_resposta DESC;
        """)
        rows = cursor.fetchall()
        return [_row_to_dict(cursor.description, r) for r in rows]

def get_desempenho_geral(db_path: Optional[str] = None) -> Dict[str, Any]:
    """Retorna estatísticas de acertos e erros do usuário."""
    with get_connection(db_path) as conn:
        res = conn.execute("""
            SELECT 
                COUNT(*) as total_respondidas,
                SUM(CASE WHEN acertou THEN 1 ELSE 0 END) as acertos,
                SUM(CASE WHEN NOT acertou THEN 1 ELSE 0 END) as erros
            FROM respostas_usuario;
        """).fetchone()
        
        total = res[0] or 0
        acertos = res[1] or 0
        erros = res[2] or 0
        taxa = (acertos / total * 100) if total > 0 else 0.0

        return {
            "total_respondidas": total,
            "acertos": acertos,
            "erros": erros,
            "taxa_acerto": taxa
        }

def _row_to_dict(description, row) -> Dict[str, Any]:
    return {col[0]: row[idx] for idx, col in enumerate(description)}
