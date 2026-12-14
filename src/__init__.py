"""
Módulo de Banco de Questões para Concursos (INSS) com DuckDB.
"""
from .models import Questao
from .analyzer import (
    normalize_text,
    generate_hash,
    check_against_existing,
    DuplicationCheckResult,
)
from .database import (
    init_db,
    insert_question,
    get_question_by_hash,
    get_question_by_id,
    get_all_questions,
    get_statistics,
)
from .stats import print_dashboard, format_progress_bar

__all__ = [
    "Questao",
    "normalize_text",
    "generate_hash",
    "check_against_existing",
    "DuplicationCheckResult",
    "init_db",
    "insert_question",
    "get_question_by_hash",
    "get_question_by_id",
    "get_all_questions",
    "get_statistics",
    "print_dashboard",
    "format_progress_bar",
]
