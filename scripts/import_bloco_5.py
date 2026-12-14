import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models import Questao
from src.database import get_all_questions, insert_question, salvar_resposta
from src.analyzer import generate_hash, check_against_existing

questoes_bloco_5 = [
    {
        "num": 41,
        "enunciado": "De acordo com a Lei nº 8.080/1990, para o estabelecimento de valores a serem transferidos a Estados, Distrito Federal e Municípios, será utilizada a combinação de critérios como o perfil demográfico da região, o perfil epidemiológico da população a ser coberta e as características quantitativas e qualitativas da rede de saúde na área.",
        "gabarito": "C",
        "justificativa": "Art. 35, incisos I, II e III da Lei nº 8.080/1990: Critérios legais para o rateio dos recursos do SUS transferidos a Estados, DF e Municípios.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 42,
        "enunciado": "A Constituição Federal de 1937, outorgada durante o Estado Novo, extinguiu os Institutos de Aposentadorias e Pensões (IAPs) criados na década de 1930, substituindo-os imediatamente por um regime único de capitalização privada obrigatória.",
        "gabarito": "E",
        "justificativa": "A CF/1937 não extinguiu os IAPs e não criou regime de capitalização privada. Os IAPs foram mantidos e expandidos durante o Estado Novo; a unificação só ocorreu em 1966 com a criação do INPS.",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 43,
        "enunciado": "De acordo com a Lei nº 8.080/1990, o processo de planejamento e orçamento do Sistema Único de Saúde (SUS) será descendente, partindo do nível federal até o local, ouvidos seus órgãos deliberativos, de forma a impor aos municípios as metas definidas exclusivamente pela União.",
        "gabarito": "E",
        "justificativa": "Art. 36 da Lei nº 8.080/1990: O planejamento e orçamento do SUS é ASCENDENTE (do nível local até o federal), e não descendente.",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 44,
        "enunciado": "O Programa de Assistência ao Trabalhador Rural (PRORURAL), executado pelo Fundo de Assistência ao Trabalhador Rural (FUNRURAL), foi instituído pela Lei Complementar nº 11/1971 e estendeu benefícios previdenciários aos trabalhadores rurais, que até então estavam excluídos da proteção previdenciária urbana.",
        "gabarito": "C",
        "justificativa": "Lei Complementar nº 11/1971: Criação do PRORURAL executado pelo FUNRURAL, marco da inclusão previdenciária dos trabalhadores rurais.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 45,
        "enunciado": "De acordo com a Lei nº 8.142/1990, os recursos do Fundo Nacional de Saúde (FNS) destinados a despesas de custeio e de capital do Ministério da Saúde, seus órgãos e entidades, da administração direta e indireta, bem como para cobertura das ações e serviços de saúde a serem implementados pelos Municípios, Estados e Distrito Federal, serão repassados de forma regular e automática, independentemente de convênio ou instrumento congênere.",
        "gabarito": "C",
        "justificativa": "Art. 2º, IV e Art. 3º da Lei nº 8.142/1990: Repasses fundo a fundo regulares e automáticos, dispensando convênios para evitar burocracia e barganha política.",
        "resp_usuario": "Errado",
        "acertou": False
    },
    {
        "num": 46,
        "enunciado": "A Emenda Constitucional nº 1/1969 (frequentemente referida como Constituição de 1969) manteve a competência exclusiva da União para legislar sobre previdência social, consolidando o modelo centralizado de proteção social que vigorava durante o regime militar.",
        "gabarito": "C",
        "justificativa": "EC nº 1/1969: Competência legislativa exclusiva da União sobre previdência social. A competência concorrente só surgiu na CF/1988 (art. 24, XII).",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 47,
        "enunciado": "De acordo com a Lei nº 8.080/1990, entende-se por vigilância epidemiológica um conjunto de ações capaz de eliminar, diminuir ou prevenir riscos à saúde e de intervir nos problemas sanitários decorrentes do meio ambiente, da produção e circulação de bens e da prestação de serviços de interesse da saúde.",
        "gabarito": "E",
        "justificativa": "Art. 6º, § 1º da Lei nº 8.080/1990: A definição de intervir em problemas decorrentes do meio ambiente e produção/circulação de bens é de VIGILÂNCIA SANITÁRIA (e não epidemiológica).",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 48,
        "enunciado": "A Emenda Constitucional nº 41/2003 alterou substancialmente o regime previdenciário dos servidores públicos, instituindo a contribuição previdenciária sobre os proventos de aposentadoria e pensões que superassem o teto do Regime Geral de Previdência Social (RGPS) e criando a regra da média aritmética para o cálculo dos benefícios, em substituição à integralidade plena para os novos ingressantes.",
        "gabarito": "C",
        "justificativa": "EC nº 41/2003: Fim da integralidade/paridade para novos servidores, introdução da média e cobrança de contribuição previdenciária de inativos sobre a parcela que excede o teto do RGPS.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 49,
        "enunciado": "Conforme o Regulamento da Previdência Social (Decreto nº 3.048/1999) e a Lei Orgânica da Assistência Social, é vedada a acumulação do Benefício de Prestação Continuada (BPC/LOAS) com qualquer benefício no âmbito da seguridade social ou de outro regime, salvo os da assistência médica e da pensão especial de natureza indenizatória.",
        "gabarito": "C",
        "justificativa": "Art. 20, § 4º da Lei nº 8.742/1993 e Art. 167, IV do Dec. nº 3.048/1999: O BPC não se acumula com nenhum benefício previdenciário ou de outro regime, ressalvadas assistência médica e pensão especial indenizatória.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 50,
        "enunciado": "De acordo com a Lei nº 8.080/1990, a integralidade de assistência, princípio do Sistema Único de Saúde (SUS), é entendida como um conjunto articulado e contínuo das ações e serviços preventivos e curativos, individuais e coletivos, exigidos para cada caso em todos os níveis de complexidade do sistema.",
        "gabarito": "C",
        "justificativa": "Art. 7º, inciso II da Lei nº 8.080/1990: Definição legal expressa do princípio da integralidade de assistência no SUS.",
        "resp_usuario": "Certo",
        "acertou": True
    }
]

existentes = get_all_questions()
inseridas = 0

for item in questoes_bloco_5:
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
