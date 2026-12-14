import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models import Questao
from src.database import get_all_questions, insert_question, salvar_resposta
from src.analyzer import generate_hash, check_against_existing

questoes_bloco_2 = [
    {
        "num": 11,
        "enunciado": "De acordo com a Lei nº 8.080/1990, a saúde é um direito fundamental do ser humano, devendo o Estado prover as condições indispensáveis ao seu pleno exercício, o que exclui o dever das pessoas, da família, das empresas e da sociedade de contribuir para a garantia desse direito.",
        "gabarito": "E",
        "justificativa": "Art. 2º, § 2º, da Lei nº 8.080/1990: O dever do Estado de garantir a saúde NÃO exclui o dever das pessoas, da família, das empresas e da sociedade.",
        "resp_usuario": "Errado",
        "acertou": True
    },
    {
        "num": 12,
        "enunciado": "Estão incluídas no campo de atuação do Sistema Único de Saúde (SUS) a execução de ações de vigilância sanitária, de vigilância epidemiológica, de saúde do trabalhador e de assistência terapêutica integral, inclusive farmacêutica.",
        "gabarito": "C",
        "justificativa": "Art. 6º, inciso I, alíneas 'a' a 'd', da Lei nº 8.080/1990: O campo de atuação do SUS inclui expressamente vigilância sanitária, vigilância epidemiológica, saúde do trabalhador e assistência terapêutica integral (inclusive farmacêutica).",
        "resp_usuario": "Errado",
        "acertou": False
    },
    {
        "num": 13,
        "enunciado": "Conforme a Lei nº 8.080/1990, a direção do Sistema Único de Saúde (SUS) é única, sendo exercida, no âmbito da União, pelo Ministério da Previdência Social, e, no âmbito dos Estados e do Distrito Federal, pelas respectivas Secretarias de Saúde.",
        "gabarito": "E",
        "justificativa": "Art. 9º, inciso I, da Lei nº 8.080/1990: A direção única do SUS na União é exercida pelo Ministério da Saúde (e NÃO pelo Ministério da Previdência Social).",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 14,
        "enunciado": "Os recursos financeiros do Sistema Único de Saúde (SUS) serão depositados em conta especial, em cada esfera de sua atuação, e movimentados sob fiscalização dos respectivos Conselhos de Saúde.",
        "gabarito": "C",
        "justificativa": "Art. 33, caput, da Lei nº 8.080/1990: Os recursos financeiros do SUS são depositados em conta especial em cada esfera de governo e movimentados sob a fiscalização dos respectivos Conselhos de Saúde.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 15,
        "enunciado": "De acordo com a Lei nº 8.080/1990, é vedada a participação direta ou indireta de empresas ou de capitais estrangeiros na assistência à saúde no País, sem qualquer exceção prevista em lei.",
        "gabarito": "E",
        "justificativa": "Art. 199, § 3º da CF/88 e art. 23 da Lei nº 8.080/1990: A vedação ao capital estrangeiro possui exceções expressas na lei (ex: hospitais gerais e especializados, policlínicas, doações da ONU, pesquisas de planejamento familiar). O termo 'sem qualquer exceção' torna o item incorreto.",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 16,
        "enunciado": "De acordo com a Lei nº 8.142/1990, o Sistema Único de Saúde (SUS) contará, em cada esfera de governo, com duas instâncias colegiadas: a Conferência de Saúde e o Conselho de Saúde, sendo que a Conferência de Saúde se reúne a cada quatro anos com a representação dos vários segmentos sociais.",
        "gabarito": "C",
        "justificativa": "Art. 1º, caput e § 1º, da Lei nº 8.142/1990: O SUS conta com duas instâncias colegiadas: Conferência de Saúde (reúne-se a cada 4 anos) e Conselho de Saúde (órgão permanente e deliberativo).",
        "resp_usuario": "Errado",
        "acertou": False
    },
    {
        "num": 17,
        "enunciado": "No Conselho de Saúde, a representação dos usuários será paritária em relação ao conjunto dos demais segmentos (governo, prestadores de serviço e profissionais de saúde).",
        "gabarito": "C",
        "justificativa": "Art. 1º, § 4º, da Lei nº 8.142/1990 e Resolução CNS 453/2012: A representação dos usuários é paritária em relação ao conjunto dos demais segmentos (50% usuários, 25% trabalhadores de saúde, 25% governo e prestadores).",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 18,
        "enunciado": "A Constituição Federal de 1934 foi a primeira carta constitucional brasileira a estabelecer a forma tríplice de custeio da previdência social, prevendo a contribuição igualitária entre os trabalhadores, os empregadores e o Estado.",
        "gabarito": "C",
        "justificativa": "Art. 121, § 1º, alínea 'h' da CF/1934: Marco da introdução da forma tríplice de custeio (contribuição igualitária de Estado, empregador e empregado).",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 19,
        "enunciado": "É vedado ao segurado do Regime Geral de Previdência Social (RGPS) o recebimento conjunto de auxílio-acidente com qualquer aposentadoria.",
        "gabarito": "C",
        "justificativa": "Art. 86, § 2º, da Lei nº 8.213/91: O recebimento conjunto de auxílio-acidente com qualquer aposentadoria é expressamente vedado (o auxílio-acidente cessa com o início da aposentadoria).",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 20,
        "enunciado": "O seguro-desemprego foi previsto pela primeira vez no texto constitucional brasileiro na Constituição Federal de 1967, embora sua regulamentação efetiva só tenha ocorrido décadas mais tarde.",
        "gabarito": "C",
        "justificativa": "Art. 158, inciso XVI da CF/1967: O seguro-desemprego apareceu pela primeira vez no texto constitucional na CF/1967. A sua regulamentação ocorreu em 1986 (DL 2.284/86) e foi consolidada na CF/88 e Lei 7.998/90.",
        "resp_usuario": "Errado",
        "acertou": False
    }
]

existentes = get_all_questions()
inseridas = 0

for item in questoes_bloco_2:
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
