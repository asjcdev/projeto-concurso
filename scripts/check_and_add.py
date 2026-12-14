import sys
import os
import argparse
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models import Questao
from src.analyzer import (
    generate_hash,
    check_against_existing,
    normalize_text
)
from src.database import (
    get_all_questions,
    insert_question,
    get_question_by_hash
)

def analyze_and_insert(
    enunciado: str,
    materia: str = "Direito Previdenciário",
    assunto: str = "Geral",
    banca: str = "Não informada",
    ano: int = None,
    orgao: str = "INSS",
    cargo: str = "Técnico do Seguro Social",
    tipo: str = "CERTO_ERRADO",
    alternativas: dict = None,
    gabarito: str = None,
    justificativa: str = None,
    auto_insert: bool = False
):
    print("=" * 60)
    print("ANALISADOR DE QUESTÕES - VERIFICAÇÃO DE DUPLICIDADE")
    print("=" * 60)
    
    hash_norm = generate_hash(enunciado)
    print(f"Hash normalizado: {hash_norm[:16]}...")
    
    # Busca todas as questões existentes para análise minuciosa
    existing = get_all_questions()
    result = check_against_existing(enunciado, existing)
    
    print(f"\nResultado da Análise:")
    print(f"Status: {result.status}")
    print(f"Mensagem: {result.message}")
    
    if result.is_duplicate:
        print("\n[RECUSADA] Esta questão NÃO deve ser inserida para evitar repetições!")
        if result.matched_question:
            mq = result.matched_question
            print("\nQuestão idêntica/similar já cadastrada:")
            print(f"  * ID: #{mq['id']}")
            print(f"  * Banca: {mq['banca']} ({mq['ano']}) - {mq['orgao']}")
            print(f"  * Assunto: {mq['assunto']}")
            print(f"  * Enunciado: {mq['enunciado'][:140]}...")
        return False, result

    if result.status == "POSSIBLE_SIMILARITY":
        print(f"\n[ALERTA] Similaridade moderada ({result.similarity_percentage}%).")
        print("Pode ser um item da mesma prova ou com pequena adaptação.")
    
    if auto_insert or not result.is_duplicate:
        nova_questao = Questao(
            enunciado=enunciado,
            materia=materia,
            assunto=assunto,
            banca=banca,
            ano=ano,
            orgao=orgao,
            cargo=cargo,
            tipo=tipo,
            alternativas=alternativas,
            gabarito=gabarito,
            justificativa=justificativa,
            hash_normalizado=hash_norm
        )
        new_id = insert_question(nova_questao)
        print(f"\n[SUCESSO] Nova questão cadastrada com ID #{new_id}!")
        return True, result

    return False, result

def main():
    parser = argparse.ArgumentParser(description="Verificador e Inseridor de Questões")
    parser.add_argument("--enunciado", type=str, help="Texto do enunciado da questão")
    parser.add_argument("--file", type=str, help="Caminho para arquivo .txt ou .json contendo o enunciado/questão")
    parser.add_argument("--assunto", type=str, default="Geral", help="Assunto de Direito Previdenciário")
    parser.add_argument("--banca", type=str, default="Não informada", help="Banca examinadora (ex: CEBRASPE)")
    parser.add_argument("--ano", type=int, default=None, help="Ano da questão")
    parser.add_argument("--gabarito", type=str, default=None, help="Gabarito (ex: C, E, A, B)")
    parser.add_argument("--justificativa", type=str, default=None, help="Fundamentação legal / artigo de lei")
    parser.add_argument("--tipo", type=str, default="CERTO_ERRADO", help="Tipo (CERTO_ERRADO ou MULTIPLA_ESCOLHA)")
    parser.add_argument("--insert", action="store_true", help="Inserir automaticamente caso seja inédita")

    args = parser.parse_args()

    enunciado = args.enunciado
    if args.file and os.path.exists(args.file):
        with open(args.file, "r", encoding="utf-8") as f:
            if args.file.endswith(".json"):
                data = json.load(f)
                enunciado = data.get("enunciado", "")
                args.assunto = data.get("assunto", args.assunto)
                args.banca = data.get("banca", args.banca)
                args.ano = data.get("ano", args.ano)
                args.gabarito = data.get("gabarito", args.gabarito)
                args.justificativa = data.get("justificativa", args.justificativa)
                args.tipo = data.get("tipo", args.tipo)
            else:
                enunciado = f.read()

    if not enunciado:
        print("Erro: Forneça um enunciado via --enunciado ou --file.")
        sys.exit(1)

    analyze_and_insert(
        enunciado=enunciado,
        assunto=args.assunto,
        banca=args.banca,
        ano=args.ano,
        tipo=args.tipo,
        gabarito=args.gabarito,
        justificativa=args.justificativa,
        auto_insert=args.insert
    )

if __name__ == "__main__":
    main()
