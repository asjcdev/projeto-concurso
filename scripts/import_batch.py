import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models import Questao
from src.database import get_all_questions, insert_question, salvar_resposta
from src.analyzer import generate_hash, check_against_existing

questoes_data = [
    {
        "num": 1,
        "enunciado": "A Lei Eloy Chaves (Decreto Legislativo nº 4.682/1923) é considerada pela doutrina majoritária como o marco inicial da Previdência Social no Brasil, tendo instituído as Caixas de Aposentadorias e Pensões (CAPs) organizadas por categoria profissional em âmbito nacional.",
        "gabarito": "E",
        "justificativa": "A Lei Eloy Chaves (1923) criou as CAPs, mas elas eram organizadas por empresa (cada estrada de ferro tinha a sua), e não por categoria profissional em âmbito nacional. A organização por categoria profissional em âmbito nacional veio com os IAPs na Era Vargas (década de 1930).",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 2,
        "enunciado": "A Constituição Federal de 1988 foi a primeira carta constitucional brasileira a instituir o conceito de Seguridade Social, integrando as ações de saúde, previdência social e assistência social.",
        "gabarito": "C",
        "justificativa": "A CF/88 inovou ao criar o sistema integrado da Seguridade Social (art. 194), reunindo pela primeira vez sob o mesmo sistema o tripé: Saúde, Previdência Social e Assistência Social.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 3,
        "enunciado": "A Lei Orgânica da Previdência Social (LOPS — Lei nº 3.807/1960) promoveu a unificação administrativa de todos os Institutos de Aposentadorias e Pensões (IAPs) em uma única autarquia federal, denominada Instituto Nacional de Previdência Social (INPS).",
        "gabarito": "E",
        "justificativa": "A LOPS (Lei 3.807/1960) promoveu apenas a unificação legislativa (uniformizou as regras). A unificação administrativa, fundindo os antigos IAPs em uma única autarquia federal (o INPS), só ocorreu em 1966 pelo Decreto-Lei nº 72/1966.",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 4,
        "enunciado": "O Instituto Nacional do Seguro Social (INSS) foi criado em 1990 mediante a fusão do Instituto de Administração Financeira da Previdência e Assistência Social (IAPAS) com o Instituto Nacional de Previdência Social (INPS).",
        "gabarito": "C",
        "justificativa": "O INSS foi criado pela Lei nº 8.029/1990 (regulamentada pelo Decreto nº 99.350/1990) a partir da fusão de dois órgãos do antigo SINPAS: o INPS (benefícios) e o IAPAS (arrecadação e gestão financeira).",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 5,
        "enunciado": "Salvo no caso de direito adquirido, não é permitido o recebimento conjunto de aposentadoria e auxílio por incapacidade temporária pelo segurado do Regime Geral de Previdência Social (RGPS).",
        "gabarito": "C",
        "justificativa": "Conforme art. 124, inciso I, da Lei nº 8.213/91, salvo no caso de direito adquirido, não é permitido o recebimento conjunto de aposentadoria e auxílio por incapacidade temporária (antigo auxílio-doença).",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 6,
        "enunciado": "É vedado ao segurado do Regime Geral de Previdência Social (RGPS) receber conjuntamente mais de um auxílio-acidente, salvo se os acidentes de trabalho que deram origem aos benefícios tiverem ocorrido em datas distintas.",
        "gabarito": "E",
        "justificativa": "Conforme art. 124, inciso V, da Lei nº 8.213/91, é absolutamente vedado o recebimento conjunto de mais de um auxílio-acidente. Não existe exceção para acidentes ocorridos em datas distintas.",
        "resp_usuario": "Errado",
        "acertou": True
    },
    {
        "num": 7,
        "enunciado": "É vedada a acumulação de mais de uma pensão por morte deixada por cônjuge ou companheiro no âmbito do mesmo regime de previdência social, ressalvadas as pensões do mesmo instituidor decorrentes do exercício de cargos acumuláveis na forma da Constituição Federal.",
        "gabarito": "C",
        "justificativa": "Art. 24, caput, da EC nº 103/2019. É vedada a acumulação de mais de uma pensão por morte deixada por cônjuge/companheiro no mesmo regime, ressalvadas as pensões do mesmo instituidor decorrentes de cargos acumuláveis.",
        "resp_usuario": "Errado",
        "acertou": False
    },
    {
        "num": 8,
        "enunciado": "Na hipótese de acumulação lícita de pensão por morte deixada por cônjuge ou companheiro no Regime Geral de Previdência Social (RGPS) com aposentadoria concedida no âmbito desse mesmo regime, será assegurada a percepção do valor integral de ambos os benefícios, sem qualquer redutor.",
        "gabarito": "E",
        "justificativa": "Conforme art. 24, § 1º e § 2º da EC nº 103/2019, na acumulação lícita de pensão por morte com aposentadoria, o segurado recebe 100% do benefício de maior valor, e sobre o segundo aplica-se uma escala redutora por faixas salariais.",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 9,
        "enunciado": "É vedado o recebimento conjunto de seguro-desemprego com qualquer benefício de prestação continuada da Previdência Social, exceto pensão por morte ou auxílio-acidente.",
        "gabarito": "C",
        "justificativa": "Art. 124, parágrafo único, da Lei nº 8.213/91. É vedada a percepção conjunta do seguro-desemprego com benefício previdenciário, excetuados expressamente a pensão por morte e o auxílio-acidente.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 10,
        "enunciado": "De acordo com a Lei nº 8.080/1990 (Lei Orgânica da Saúde), a iniciativa privada pode participar do Sistema Único de Saúde (SUS) em caráter complementar, tendo preferência as entidades filantrópicas e as sem fins lucrativos.",
        "gabarito": "C",
        "justificativa": "Art. 199, § 1º da CF/88 e arts. 24 e 25 da Lei nº 8.080/1990. A assistência à saúde é livre à iniciativa privada e pode participar do SUS de forma complementar, com preferência para entidades filantrópicas e sem fins lucrativos.",
        "resp_usuario": "Certo",
        "acertou": True
    }
]

existentes = get_all_questions()
inseridas = 0

for item in questoes_data:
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

print(f"\nFinalizado com sucesso: {inseridas}/10 questões salvas no DuckDB.")
