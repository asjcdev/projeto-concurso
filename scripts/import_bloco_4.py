import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models import Questao
from src.database import get_all_questions, insert_question, salvar_resposta
from src.analyzer import generate_hash, check_against_existing

questoes_bloco_4 = [
    {
        "num": 31,
        "enunciado": "De acordo com a Lei nº 8.080/1990, o Subsistema de Atenção à Saúde Indígena é componente do Sistema Único de Saúde (SUS), devendo ser financiado pela União, com recursos de seu orçamento, cabendo aos Estados, Municípios e outras instituições governamentais e não governamentais atuar complementarmente no custeio e execução das ações.",
        "gabarito": "C",
        "justificativa": "Arts. 19-A e 19-C da Lei nº 8.080/1990: O Subsistema de Atenção à Saúde Indígena integra o SUS e é financiado principalmente pela União, com atuação complementar dos demais entes.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 32,
        "enunciado": "Antes mesmo da publicação da Lei Eloy Chaves, em 1923, o Decreto Legislativo nº 3.724/1919 instituiu o seguro obrigatório contra acidentes do trabalho no Brasil, representando um importante antecedente histórico da proteção social nacional.",
        "gabarito": "C",
        "justificativa": "Decreto Legislativo nº 3.724/1919: Primeira lei brasileira a instituir o seguro obrigatório contra acidentes do trabalho e a responsabilidade objetiva do empregador, 4 anos antes da Lei Eloy Chaves.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 33,
        "enunciado": "Conforme o Regulamento da Previdência Social (Decreto nº 3.048/1999), o benefício previdenciário não pode ser objeto de penhora, arresto ou sequestro, sendo nula de pleno direito a sua venda ou cessão, bem como a outorga de poderes irrevogáveis ou em causa própria para o seu recebimento, ressalvados os descontos expressamente autorizados por lei, como o pagamento de benefício além do devido e a pensão alimentícia determinada judicialmente.",
        "gabarito": "C",
        "justificativa": "Art. 114 da Lei nº 8.213/91 e Art. 154 do Decreto nº 3.048/99: Regra da impenhorabilidade do benefício previdenciário com ressalva para descontos autorizados por lei (ex: pensão alimentícia, débito com o INSS).",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 34,
        "enunciado": "De acordo com a Lei nº 8.080/1990, o atendimento e a internação domiciliares estão incluídos no âmbito do Sistema Único de Saúde (SUS) e somente poderão ser realizados por indicação médica, com expressa concordância do paciente e de sua família.",
        "gabarito": "C",
        "justificativa": "Art. 19-I, caput e § 2º da Lei nº 8.080/1990: Atendimento e internação domiciliar pelo SUS exigem dois requisitos cumulativos: indicação médica e expressa concordância do paciente e de sua família.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 35,
        "enunciado": "A Emenda Constitucional nº 20/1998 promoveu profunda reforma na Previdência Social brasileira, substituindo a antiga aposentadoria por tempo de serviço pela aposentadoria por tempo de contribuição e vedando a contagem de qualquer tempo de contribuição fictício.",
        "gabarito": "C",
        "justificativa": "EC nº 20/1998 e Art. 40, § 10 da CF/88: Extinguiu a aposentadoria por tempo de serviço, instituiu a aposentadoria por tempo de contribuição e proibiu a contagem de tempo fictício de contribuição.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 36,
        "enunciado": "Conforme a Lei nº 8.080/1990, os serviços de saúde do Sistema Único de Saúde (SUS), da rede própria ou conveniada, ficam obrigados a permitir a presença, junto à parturiente, de 1 (um) acompanhante durante todo o período de trabalho de parto, parto e pós-parto imediato, devendo esse acompanhante ser obrigatoriamente o cônjuge ou companheiro da gestante.",
        "gabarito": "E",
        "justificativa": "Art. 19-J da Lei nº 8.080/1990: A parturiente tem direito a 1 acompanhante durante o trabalho de parto, parto e pós-parto, mas esse acompanhante é indicado LIVREMENTE pela parturiente (não precisa ser obrigatoriamente cônjuge/companheiro).",
        "resp_usuario": "Certo",
        "acertou": False
    },
    {
        "num": 37,
        "enunciado": "De acordo com a Lei nº 8.080/1990, a incorporação, a exclusão ou a alteração pelo SUS de novos medicamentos, produtos e procedimentos, bem como a constituição ou a alteração de protocolo clínico ou de diretriz terapêutica, são atribuições do Ministério da Saúde, assessorado pela Comissão Nacional de Incorporação de Tecnologias no SUS (Conitec).",
        "gabarito": "C",
        "justificativa": "Art. 19-Q da Lei nº 8.080/1990: Incorporação, exclusão ou alteração de medicamentos, protocolos clínicos e procedimentos pelo SUS competem ao Ministério da Saúde, assessorado pela Conitec.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 38,
        "enunciado": "O Montepio Geral de Economia dos Servidores do Estado (MONGERAL), criado em 1835 durante o período regencial, é reconhecido pela doutrina previdenciária como a primeira entidade privada de previdência complementar (mutuária) instituída no Brasil.",
        "gabarito": "C",
        "justificativa": "Decreto de 10 de janeiro de 1835: O MONGERAL é considerado pela doutrina o pioneiro da previdência privada fechada/mutuária no Brasil.",
        "resp_usuario": "Errado",
        "acertou": False
    },
    {
        "num": 39,
        "enunciado": "Conforme a Lei nº 8.080/1990, a assistência terapêutica integral no âmbito do Sistema Único de Saúde (SUS) compreende a dispensação de medicamentos e produtos de interesse para a saúde cuja prescrição esteja em conformidade com as diretrizes terapêuticas definidas em protocolo clínico para a doença ou o agravo à saúde a ser tratado, bem como a oferta de procedimentos terapêuticos em regime domiciliar, ambulatorial e hospitalar.",
        "gabarito": "C",
        "justificativa": "Art. 19-M, incisos I e II da Lei nº 8.080/1990: A assistência terapêutica integral compreende medicamentos prescritos em conformidade com protocolos e procedimentos domiciliares, ambulatoriais e hospitalares.",
        "resp_usuario": "Certo",
        "acertou": True
    },
    {
        "num": 40,
        "enunciado": "Conforme o Regulamento da Previdência Social (Decreto nº 3.048/1999), constatado o pagamento de benefício previdenciário além do devido por erro administrativo da própria Previdência Social, o desconto da importância paga a maior deverá ser feito de uma única vez no pagamento seguinte, independentemente do valor ou da boa-fé do segurado.",
        "gabarito": "E",
        "justificativa": "Art. 154, §§ 2º e 3º do Decreto nº 3.048/1999: Quando o pagamento a maior decorre de erro administrativo sem má-fé do beneficiário, o desconto é parcelado com teto de até 30% da renda mensal do benefício (não de uma só vez).",
        "resp_usuario": "Certo",
        "acertou": False
    }
]

existentes = get_all_questions()
inseridas = 0

for item in questoes_bloco_4:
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
