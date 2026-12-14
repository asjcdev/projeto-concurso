import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models import Questao
from src.database import get_all_questions, insert_question, salvar_resposta
from src.analyzer import generate_hash, check_against_existing

questoes_bloco_3 = [
    {
        "num": 21,
        "enunciado": "É vedado o recebimento conjunto de mais de uma aposentadoria no âmbito do Regime Geral de Previdência Social (RGPS), ressalvados os casos de direito adquirido.",
        "gabarito": "C",
        "justificativa": "Art. 124, inciso II, da Lei nº 8.213/91: É expressamente vedado o recebimento conjunto de mais de uma aposentadoria dentro do mesmo regime (RGPS), ressalvado direito adquirido.",
        "resp_usuario": "Errado",
        "acertou": False
    },
    {
        "num": 22,
        "enunciado": "É permitido o recebimento conjunto de salário-maternidade e auxílio por incapacidade temporária pela mesma segurada, desde que os fatos geradores dos dois benefícios ocorram simultaneamente.",
        "gabarito": "E",
        "justificativa": "Art. 124, inciso IV, da Lei nº 8.213/91: É vedada a acumulação de salário-maternidade com auxílio por incapacidade temporária. Havendo parto/adoção durante a incapacidade, o auxílio é suspenso.",
        "resp_usuario": "Errado",
        "acertou": True
    },
    {
        "num": 23,
        "enunciado": "É vedado o recebimento conjunto de mais de uma pensão deixada por cônjuge ou companheiro, ressalvado o direito de opção pela mais vantajosa.",
        "gabarito": "C",
        "justificativa": "Art. 124, inciso VI, da Lei nº 8.213/91 e Art. 24 da EC nº 103/2019: É vedado o recebimento conjunto de mais de uma pensão por morte de cônjuge/companheiro no mesmo regime, cabendo a opção pela mais vantajosa.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 24,
        "enunciado": "O Sistema Nacional de Previdência e Assistência Social (SINPAS), instituído na década de 1970, integrava diversas entidades com funções específicas, cabendo ao INAMPS a prestação de assistência médica e ao IAPAS a arrecadação, fiscalização e cobrança das contribuições previdenciárias.",
        "gabarito": "C",
        "justificativa": "Lei nº 6.439/1977 (SINPAS): Divisão histórica com INPS (benefícios), IAPAS (arrecadação/fiscalização), INAMPS (médica), LBA (assistência aos carentes) e DATAPREV.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 25,
        "enunciado": "De acordo com a Lei nº 8.080/1990, a igualdade da assistência à saúde, sem preconceitos ou privilégios de qualquer espécie, e a divulgação de informações quanto ao potencial dos serviços de saúde e a sua utilização pelo usuário constituem princípios expressos do Sistema Único de Saúde (SUS).",
        "gabarito": "C",
        "justificativa": "Art. 7º, incisos IV e VI, da Lei nº 8.080/1990: A igualdade da assistência à saúde e a divulgação de informações sobre os serviços e utilização pelo usuário são princípios expressos do SUS.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 26,
        "enunciado": "A Constituição Imperial de 1824 já previa expressamente a instituição dos \"socorros públicos\", constituindo a primeira referência constitucional brasileira à assistência social, embora ainda desvinculada de um sistema previdenciário contributivo.",
        "gabarito": "C",
        "justificativa": "Art. 179, inciso XXXI da CF/1824: Primeira previsão constitucional brasileira sobre 'socorros públicos', matriz histórica da assistência social no Brasil.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 27,
        "enunciado": "A Constituição de 1891 foi a primeira carta constitucional brasileira a mencionar o termo \"aposentadoria\", prevendo-a exclusivamente para os funcionários públicos em caso de invalidez no serviço da Nação.",
        "gabarito": "C",
        "justificativa": "Art. 75 da CF/1891: Primeira aparição do termo 'aposentadoria' em texto constitucional no Brasil, restrita a servidores públicos da Nação tornados inválidos.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 28,
        "enunciado": "A Constituição Federal de 1946 inovou ao utilizar pela primeira vez a expressão \"previdência social\" em substituição ao termo \"seguro social\", que era empregado nas constituições anteriores.",
        "gabarito": "C",
        "justificativa": "Art. 157, inciso XVI da CF/1946: Substituiu a expressão 'seguro social' (usada em 1934 e 1937) pelo termo 'previdência social'.",
        "resp_usuario": "Errado",
        "acertou": False
    },
    {
        "num": 29,
        "enunciado": "De acordo com a Lei nº 8.080/1990, a descentralização político-administrativa do Sistema Único de Saúde (SUS) obedece à direção única em cada esfera de governo, com ênfase na descentralização dos serviços para os municípios e na regionalização e hierarquização da rede de serviços de saúde.",
        "gabarito": "C",
        "justificativa": "Art. 7º, inciso IX, alíneas 'a' e 'b' da Lei nº 8.080/1990: A descentralização obedece à direção única em cada esfera, com foco na municipalização e na regionalização/hierarquização da rede.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 30,
        "enunciado": "Conforme a Lei nº 8.142/1990, para receberem os recursos destinados à cobertura das ações e serviços de saúde a serem implementados pelos Municípios, Estados e Distrito Federal, esses entes devem contar, entre outros requisitos, com Fundo de Saúde, Conselho de Saúde e plano de saúde.",
        "gabarito": "C",
        "justificativa": "Art. 4º da Lei nº 8.142/1990: Condições para repasse fundo a fundo: Fundo de Saúde, Conselho paritário, Plano de saúde, Relatório de gestão, contrapartida e comissão de PCCS.",
        "resp_usuario": "Certo",
        "acertou": True
    }
]

existentes = get_all_questions()
inseridas = 0

for item in questoes_bloco_3:
    check = check_against_existing(item["enunciado"], existentes)
    if check.is_duplicate:
        print(f"Questão {item['num']} ignorada por duplicidade: {check.message}")
        continue
    
    q = Questao(
        enunciado=item["enunciado"],
        materia="Direito Previdenciário",
        assunto="10. Legislação Complementar e Histórico",
        banca="CEBRASPE",
        ano=2022,
        orgao="INSS",
        cargo="Técnico do Seguro Social",
        tipo="CERTO_ERRADO",
        gabarito=item["gabarito"],
        justificativa=item["justificativa"],
        hash_normalizado=generate_hash(item["enunciado"])
    )
    qid = insert_question(q)
    salvar_resposta(qid, item["resp_usuario"], item["acertou"])
    existentes.append({"id": qid, "hash_normalizado": q.hash_normalizado, "enunciado": q.enunciado})
    inseridas += 1
    status = "ACERTOU" if item["acertou"] else "ERROU"
    print(f"Questão {item['num']} -> Inserida ID #{qid} | Usuário: {item['resp_usuario']} | Gabarito: {item['gabarito']} | Status: {status}")

print(f"\nFinalizado: {inseridas}/10 questões salvas no DuckDB.")
