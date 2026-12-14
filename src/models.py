from dataclasses import dataclass, asdict
from typing import Optional, Dict
import json

TEMAS_OFICIAIS = [
    "01. Benefícios em Espécie",
    "02. Segurados e Dependentes",
    "03. Financiamento e Custeio",
    "04. Carência e Cálculo de Benefícios",
    "05. Seguridade Social na Constituição",
    "06. Manutenção, Perda e Restabelecimento",
    "07. Assistência Social (LOAS / BPC)",
    "08. Decadência, Prescrição e Recursos",
    "09. Crimes Previdenciários e Infrações",
    "10. Legislação Complementar e Histórico"
]

METAS_TEMAS = {
    "01. Benefícios em Espécie": 1500,
    "02. Segurados e Dependentes": 1000,
    "03. Financiamento e Custeio": 750,
    "04. Carência e Cálculo de Benefícios": 500,
    "05. Seguridade Social na Constituição": 300,
    "06. Manutenção, Perda e Restabelecimento": 250,
    "07. Assistência Social (LOAS / BPC)": 250,
    "08. Decadência, Prescrição e Recursos": 200,
    "09. Crimes Previdenciários e Infrações": 150,
    "10. Legislação Complementar e Histórico": 100
}

@dataclass
class Questao:
    enunciado: str
    materia: str = "Direito Previdenciário"
    assunto: Optional[str] = "02. Segurados e Dependentes"
    banca: Optional[str] = "Não informada"
    ano: Optional[int] = None
    orgao: Optional[str] = "INSS"
    cargo: Optional[str] = "Técnico do Seguro Social"
    tipo: str = "CERTO_ERRADO"  # 'CERTO_ERRADO' ou 'MULTIPLA_ESCOLHA'
    alternativas: Optional[Dict[str, str]] = None
    gabarito: Optional[str] = None
    justificativa: Optional[str] = None
    hash_normalizado: Optional[str] = None
    id: Optional[int] = None
    criado_em: Optional[str] = None

    def to_db_tuple(self) -> tuple:
        return (
            self.materia,
            self.assunto,
            self.banca,
            self.ano,
            self.orgao,
            self.cargo,
            self.tipo,
            self.enunciado,
            json.dumps(self.alternativas, ensure_ascii=False) if self.alternativas else None,
            self.gabarito,
            self.justificativa,
            self.hash_normalizado,
        )
