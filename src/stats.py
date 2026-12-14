from typing import Dict, Any, Optional
from .database import get_statistics

def format_progress_bar(current: int, target: int = 5000, bar_length: int = 30) -> str:
    """Gera uma barra de progresso visual em texto."""
    if target <= 0:
        return "[--------------------] 0.0%"
    percent = min(100.0, (current / target) * 100)
    filled_len = int(bar_length * current // target)
    bar = '=' * filled_len + ('-' * (bar_length - filled_len))
    return f"[{bar}] {percent:.1f}% ({current:,}/{target:,} questões)".replace(',', '.')

def print_dashboard(target: int = 5000, db_path: Optional[str] = None) -> str:
    """Gera um relatório formatado do banco de questões."""
    stats = get_statistics(db_path)
    total = stats["total"]
    faltam = max(0, target - total)

    lines = []
    lines.append("=" * 65)
    lines.append("   PAINEL DE PREPARAÇÃO - BANCO DE QUESTÕES INSS (DUCKDB)")
    lines.append("=" * 65)
    lines.append(f"Meta Global: {target:,} questões".replace(',', '.'))
    lines.append(f"Cadastradas: {total:,} questões".replace(',', '.'))
    lines.append(f"Faltam:      {faltam:,} questões".replace(',', '.'))
    lines.append("")
    lines.append("Progresso:")
    lines.append(format_progress_bar(total, target))
    lines.append("-" * 65)

    # Por Matéria
    if stats["materias"]:
        lines.append("DISTRIBUIÇÃO POR MATÉRIA:")
        for mat, qtd in stats["materias"]:
            lines.append(f"  * {mat:<30} {qtd:>5} questões")
        lines.append("-" * 65)

    # Por Assunto (Direito Previdenciário)
    if stats["assuntos"]:
        lines.append("DIREITO PREVIDENCIÁRIO (POR ASSUNTO):")
        for ass, qtd in stats["assuntos"]:
            lines.append(f"  * {ass:<35} {qtd:>5} questões")
        lines.append("-" * 65)

    # Por Banca
    if stats["bancas"]:
        lines.append("DISTRIBUIÇÃO POR BANCA:")
        for banca, qtd in stats["bancas"]:
            lines.append(f"  * {banca:<25} {qtd:>5} questões")
        lines.append("-" * 65)

    # Por Tipo
    if stats["tipos"]:
        lines.append("DISTRIBUIÇÃO POR TIPO:")
        for tipo, qtd in stats["tipos"]:
            lines.append(f"  * {tipo:<25} {qtd:>5} questões")
        lines.append("=" * 65)

    report = "\n".join(lines)
    return report
