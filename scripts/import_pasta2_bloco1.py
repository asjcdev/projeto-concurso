import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models import Questao
from src.database import get_all_questions, insert_question, salvar_resposta
from src.analyzer import generate_hash, check_against_existing

questoes_pasta2_bloco1 = [
    {
        "num": 1,
        "enunciado": "Considere que Carlos, cidadão argentino domiciliado na Argentina, foi contratado em Buenos Aires por uma empresa brasileira para trabalhar como empregado na agência dessa empresa localizada na capital argentina. Nessa situação, Carlos é considerado segurado obrigatório do Regime Geral de Previdência Social (RGPS) na qualidade de empregado.",
        "gabarito": "E",
        "justificativa": "Art. 11, inciso I, alínea 'c', da Lei nº 8.213/91: O trabalhador no exterior em agência de empresa nacional só é segurado do RGPS se for domiciliado e contratado no Brasil.",
        "resp_usuario": "Errado",
        "acertou": True
    },
    {
        "num": 2,
        "enunciado": "Considere que Mariana foi nomeada para exercer, em comissão, um cargo declarado em lei de livre nomeação e exoneração na Prefeitura de Nova Iguaçu (RJ), não possuindo vínculo efetivo com a administração pública. Nessa situação, Mariana é segurada obrigatória do Regime Geral de Previdência Social (RGPS) na qualidade de empregada.",
        "gabarito": "C",
        "justificativa": "Art. 40, § 13 da CF/88 e Art. 11, inciso I, alínea 'g', da Lei nº 8.213/91: O ocupante exclusivamente de cargo em comissão vincula-se obrigatoriamente ao RGPS na qualidade de empregado.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 3,
        "enunciado": "Considere que Dona Helena contratou uma diarista para realizar serviços de limpeza em sua residência duas vezes por semana, mediante pagamento por dia trabalhado, sem finalidade lucrativa para a contratante. Nessa situação, a trabalhadora enquadra-se como segurada obrigatória do RGPS na qualidade de empregada doméstica.",
        "gabarito": "E",
        "justificativa": "LC nº 150/2015 e Art. 11, II da Lei nº 8.213/91: Empregado doméstico exige trabalho por mais de 2 dias por semana (3 ou mais). Diarista que presta serviços até 2 dias por semana enquadra-se como contribuinte individual.",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 4,
        "enunciado": "O ministro de confissão religiosa e o membro de instituto de vida consagrada, de congregação ou de ordem religiosa são segurados obrigatórios do Regime Geral de Previdência Social (RGPS) na categoria de contribuinte individual.",
        "gabarito": "C",
        "justificativa": "Art. 11, inciso V, alínea 'c', da Lei nº 8.213/91: Ministros de confissão religiosa e membros de ordem/congregação religiosa são segurados obrigatórios do RGPS como contribuintes individuais.",
        "resp_usuario": "Errado",
        "acertou": False
    },
    {
        "num": 5,
        "enunciado": "O trabalhador avulso é aquele que, sindicalizado ou não, presta serviço de natureza urbana ou rural a diversas empresas, sem vínculo empregatício, com a intermediação obrigatória do órgão gestor de mão de obra (OGMO) ou do sindicato da categoria.",
        "gabarito": "C",
        "justificativa": "Art. 11, inciso VI da Lei nº 8.213/91: Definição legal de trabalhador avulso (sindicalizado ou não, urbano ou rural, sem vínculo, com intermediação obrigatória de OGMO ou sindicato).",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 6,
        "enunciado": "Considere que Pedro é produtor rural proprietário de um imóvel rural com área equivalente a 5 módulos fiscais, onde explora atividade agropecuária exclusivamente em regime de economia familiar, sem empregados permanentes. Nessa situação, Pedro enquadra-se como segurado especial do Regime Geral de Previdência Social (RGPS).",
        "gabarito": "E",
        "justificativa": "Art. 11, inciso VII, alínea 'a', item 1, da Lei nº 8.213/91: O limite de área para o segurado especial produtor rural é de até 4 módulos fiscais. Imóvel com 5 módulos enquadra o produtor como contribuinte individual.",
        "resp_usuario": "Errado",
        "acertou": True
    },
    {
        "num": 7,
        "enunciado": "O segurado especial perde essa condição caso contrate trabalhadores temporários para auxiliar na safra, ainda que a contratação ocorra por período inferior a 120 dias no ano civil.",
        "gabarito": "E",
        "justificativa": "Art. 11, § 7º da Lei nº 8.213/91: O segurado especial pode contratar empregados temporários/eventuais à razão de até 120 pessoas/dia no ano civil sem perder a condição de segurado especial.",
        "resp_usuario": "Errado",
        "acertou": True
    },
    {
        "num": 8,
        "enunciado": "Pode filiar-se facultativamente ao Regime Geral de Previdência Social (RGPS), mediante contribuição, o maior de 14 (quatorze) anos de idade que não esteja exercendo atividade remunerada que o enquadre como segurado obrigatório da previdência social.",
        "gabarito": "E",
        "justificativa": "Art. 201, § 5º da CF/88 e Art. 11 do Dec. 3.048/99: A idade mínima para filiação como segurado facultativo é de 16 anos. A idade de 14 anos aplica-se exclusivamente ao menor aprendiz (segurado obrigatório empregado).",
        "resp_usuario": "Errado",
        "acertou": True
    },
    {
        "num": 9,
        "enunciado": "É permitida a filiação ao Regime Geral de Previdência Social (RGPS), na qualidade de segurado facultativo, de servidor público titular de cargo efetivo vinculado a Regime Próprio de Previdência Social (RPPS) que deseje complementar sua futura aposentadoria.",
        "gabarito": "E",
        "justificativa": "Art. 201, § 5º da CF/88: É expressamente vedada a filiação ao RGPS como segurado facultativo de participante de RPPS.",
        "resp_usuario": "Errado",
        "acertou": True
    },
    {
        "num": 10,
        "enunciado": "De acordo com a Lei nº 8.213/1991, os pais do segurado integram a segunda classe de dependentes do Regime Geral de Previdência Social (RGPS) e têm sua dependência econômica presumida, dispensando-se a comprovação.",
        "gabarito": "E",
        "justificativa": "Art. 16, inciso II e § 4º da Lei nº 8.213/91: Os pais integram a 2ª classe de dependentes, mas a dependência econômica DEVE SER COMPROVADA (apenas a 1ª classe tem dependência econômica presumida).",
        "resp_usuario": "Errado",
        "acertou": True
    }
]

existentes = get_all_questions()
inseridas = 0

for item in questoes_pasta2_bloco1:
    check = check_against_existing(item["enunciado"], existentes)
    if check.is_duplicate:
        print(f"Questão {item['num']} ignorada por duplicidade: {check.message}")
        continue
    
    q = Questao(
        enunciado=item["enunciado"],
        materia="Direito Previdenciário",
        assunto="02. Segurados e Dependentes",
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
    print(f"Pasta 2 - Q{item['num']} -> Inserida ID #{qid} | Usuário: {item['resp_usuario']} | Gabarito: {item['gabarito']} | Status: {status}")

print(f"\nFinalizado: {inseridas}/10 questões salvas no DuckDB.")
