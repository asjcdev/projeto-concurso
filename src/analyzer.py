import re
import unicodedata
import hashlib
from difflib import SequenceMatcher
from dataclasses import dataclass
from typing import Optional, List, Tuple, Dict, Any

def normalize_text(text: str) -> str:
    """
    Normaliza o texto do enunciado para comparação:
    - Converte para minúsculas
    - Remove acentuação
    - Remove pontuação, quebras de linha e caracteres especiais
    - Remove numerações iniciais comuns (ex: 'Questão 01:', '1.', 'Item 12:')
    - Colapsa múltiplos espaços em um só
    """
    if not text:
        return ""
    
    # Minúsculas
    text = text.lower()
    
    # Remover prefixos e comandos clássicos de bancas (CEBRASPE/FCC/FGV)
    text = re.sub(r'^(quest[aã]o\s*\d+[\s.:-]*|item\s*\d+[\s.:-]*|\d+[\s.:)-]+)', '', text.strip(), flags=re.IGNORECASE)
    text = re.sub(r'^(com\s+(base|rela[cç][aã]o|refer[eê]ncia)\s+[^.:\n]+(?:julgue|assinale)[^.:\n]*[:.]\s*)', '', text, flags=re.IGNORECASE)
    text = re.sub(r'^(acerca\s+[^.:\n]+(?:julgue|assinale)[^.:\n]*[:.]\s*)', '', text, flags=re.IGNORECASE)
    text = re.sub(r'^(julgue\s+o(?:\s+item|\s+pr[oó]ximo\s+item|\s+item\s+a\s+seguir)[^.:\n]*[:.]\s*)', '', text, flags=re.IGNORECASE)
    
    # Remover marcas de gabarito como '( ) certo ( ) errado' ou 'certo ( ) errado ( )'
    text = re.sub(r'\(\s*\)\s*certo|\(\s*\)\s*errado|certo\s*\(\s*\)|errado\s*\(\s*\)', '', text, flags=re.IGNORECASE)

    # Remover acentuação
    nfkd = unicodedata.normalize('NFKD', text)
    text = ''.join([c for c in nfkd if not unicodedata.combining(c)])
    
    # Remover pontuações e manter apenas letras e números
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    
    # Colapsar espaços
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def generate_hash(text: str) -> str:
    """Gera hash SHA-256 do texto normalizado."""
    norm = normalize_text(text)
    return hashlib.sha256(norm.encode('utf-8')).hexdigest()

def calculate_jaccard_similarity(text1: str, text2: str) -> float:
    """Calcula similaridade de Jaccard baseada no conjunto de palavras."""
    words1 = set(normalize_text(text1).split())
    words2 = set(normalize_text(text2).split())
    if not words1 or not words2:
        return 0.0
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    return len(intersection) / len(union)

def calculate_sequence_similarity(text1: str, text2: str) -> float:
    """Calcula similaridade sequencial (difflib SequenceMatcher)."""
    norm1 = normalize_text(text1)
    norm2 = normalize_text(text2)
    if not norm1 or not norm2:
        return 0.0
    return SequenceMatcher(None, norm1, norm2).ratio()

@dataclass
class DuplicationCheckResult:
    is_duplicate: bool
    status: str  # 'EXACT_DUPLICATE', 'HIGH_SIMILARITY', 'POSSIBLE_SIMILARITY', 'UNIQUE'
    similarity_percentage: float
    matched_question: Optional[Dict[str, Any]] = None
    message: str = ""

def check_against_existing(
    new_enunciado: str,
    existing_questions: List[Dict[str, Any]],
    high_threshold: float = 0.85,
    possible_threshold: float = 0.70
) -> DuplicationCheckResult:
    """
    Compara o novo enunciado contra uma lista de questões já cadastradas.
    Retorna o resultado da checagem com o nível de duplicação/similaridade.
    """
    new_hash = generate_hash(new_enunciado)
    new_norm = normalize_text(new_enunciado)

    if not new_norm:
        return DuplicationCheckResult(
            is_duplicate=True,
            status="INVALID",
            similarity_percentage=0.0,
            message="Enunciado vazio ou inválido."
        )

    best_match = None
    max_similarity = 0.0

    for q in existing_questions:
        # Checagem 1: Hash exato
        if q.get('hash_normalizado') == new_hash:
            return DuplicationCheckResult(
                is_duplicate=True,
                status="EXACT_DUPLICATE",
                similarity_percentage=100.0,
                matched_question=q,
                message=f"Duplicata exata detectada! Já existe como Questão #{q.get('id')} ({q.get('banca', 'N/A')} - {q.get('ano', 'N/A')})."
            )

        # Checagem 2: Similaridade rápida por palavras (Jaccard) como pré-filtro
        jaccard = calculate_jaccard_similarity(new_enunciado, q.get('enunciado', ''))
        if jaccard > 0.60:
            # Refina com SequenceMatcher
            seq_sim = calculate_sequence_similarity(new_enunciado, q.get('enunciado', ''))
            sim = max(jaccard, seq_sim)
            if sim > max_similarity:
                max_similarity = sim
                best_match = q

    if max_similarity >= high_threshold and best_match:
        sim_pct = round(max_similarity * 100, 1)
        return DuplicationCheckResult(
            is_duplicate=True,
            status="HIGH_SIMILARITY",
            similarity_percentage=sim_pct,
            matched_question=best_match,
            message=f"Alta probabilidade de duplicação ({sim_pct}% de similaridade com a Questão #{best_match.get('id')})."
        )

    if max_similarity >= possible_threshold and best_match:
        sim_pct = round(max_similarity * 100, 1)
        return DuplicationCheckResult(
            is_duplicate=False,
            status="POSSIBLE_SIMILARITY",
            similarity_percentage=sim_pct,
            matched_question=best_match,
            message=f"Atenção: Questão similar encontrada ({sim_pct}% de semelhança com Questão #{best_match.get('id')}). Verifique se é uma variação válida."
        )

    return DuplicationCheckResult(
        is_duplicate=False,
        status="UNIQUE",
        similarity_percentage=0.0,
        message="Questão inédita no banco de dados. Pronta para inserção!"
    )
