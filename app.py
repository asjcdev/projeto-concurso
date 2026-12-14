import streamlit as st
import os
import sys
import json

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.models import Questao, TEMAS_OFICIAIS, METAS_TEMAS
from src.database import (
    init_db,
    insert_question,
    get_all_questions,
    get_question_by_id,
    get_statistics,
    salvar_resposta,
    get_caderno_erros,
    get_desempenho_geral
)
from src.analyzer import (
    generate_hash,
    check_against_existing,
    normalize_text
)

# Configuração da Página
st.set_page_config(
    page_title="Gabaritando INSS - Banco de Questões",
    page_icon="🎯",
    layout="wide"
)

# Inicializa banco de dados
init_db()

# Menu lateral
st.sidebar.title("🎯 INSS 5.000")
st.sidebar.caption("Técnico do Seguro Social | Direito Previdenciário")

menu = st.sidebar.radio(
    "Navegação:",
    [
        "📝 Responder Questões",
        "❌ Caderno de Erros",
        "➕ Cadastrar Nova Questão",
        "📊 Progresso e Estatísticas"
    ]
)

# ---------------------------------------------------------
# ABA 1: RESPONDER QUESTÕES (SIMULADO)
# ---------------------------------------------------------
if menu == "📝 Responder Questões":
    st.header("📝 Resolver Questões de Direito Previdenciário")

    # Filtro de Tema
    tema_selecionado = st.selectbox(
        "Filtrar por Tema do Edital:",
        ["Todos os Temas"] + TEMAS_OFICIAIS
    )

    questoes = get_all_questions(materia="Direito Previdenciário")
    if tema_selecionado != "Todos os Temas":
        questoes = [q for q in questoes if q.get("assunto") == tema_selecionado]

    if not questoes:
        st.info("💡 Nenhuma questão cadastrada para este tema ainda. Use a aba **'➕ Cadastrar Nova Questão'** para adicionar questões ao seu banco!")
    else:
        st.write(f"Total disponível neste filtro: **{len(questoes)} questão(ões)**")
        
        # Seletor de índice de questão
        q_idx = st.number_input(
            "Selecione a Questão nº:",
            min_value=1,
            max_value=len(questoes),
            value=1,
            step=1
        ) - 1

        q = questoes[q_idx]

        st.markdown("---")
        # Cabeçalho da Questão
        col1, col2, col3, col4 = st.columns(4)
        col1.markdown(f"**ID:** #{q['id']}")
        col2.markdown(f"**Banca:** {q.get('banca') or 'N/I'} ({q.get('ano') or 'N/I'})")
        col3.markdown(f"**Órgão:** {q.get('orgao') or 'INSS'}")
        col4.markdown(f"**Tipo:** {q.get('tipo') or 'CERTO_ERRADO'}")

        st.caption(f"📌 **Tema:** {q.get('assunto')}")

        # Enunciado em destaque
        st.markdown(
            f"""
            <div style="background-color: #1e293b; padding: 20px; border-radius: 8px; border-left: 5px solid #3b82f6; margin: 15px 0;">
                <p style="font-size: 1.15rem; line-height: 1.6; margin: 0; color: #f8fafc;">
                    {q['enunciado']}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Escolha do Usuário
        gabarito_oficial = (q.get("gabarito") or "").strip().upper()
        
        # Opções de resposta
        resposta_usuario = st.radio(
            "Sua resposta:",
            ["Certo", "Errado"],
            index=None,
            key=f"resp_{q['id']}"
        )

        if st.button("Confirmar Resposta", type="primary", key=f"btn_{q['id']}"):
            if not resposta_usuario:
                st.warning("⚠️ Selecione 'Certo' ou 'Errado' antes de confirmar.")
            else:
                user_code = "C" if resposta_usuario == "Certo" else "E"
                acertou = (user_code == gabarito_oficial) or (resposta_usuario.upper() == gabarito_oficial)

                # Salva no histórico do banco DuckDB
                salvar_resposta(q['id'], resposta_usuario, acertou)

                if acertou:
                    st.success(f"🎉 **PARABÉNS! VOCÊ ACERTOU!** (Gabarito: {gabarito_oficial})")
                else:
                    st.error(f"❌ **VOCÊ ERROU!** (Você marcou: {resposta_usuario} | Gabarito Oficial: {gabarito_oficial})")
                    st.info("📌 Esta questão foi adicionada automaticamente ao seu **Caderno de Erros** para você revisar depois!")

                # Exibição da Justificativa Legal / Explicação
                st.markdown("### 📖 Explicação & Fundamentação Legal:")
                if q.get("justificativa"):
                    st.markdown(
                        f"""
                        <div style="background-color: #0f172a; padding: 15px; border-radius: 6px; border-left: 4px solid #10b981;">
                            {q['justificativa']}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                else:
                    st.write("Sem justificativa cadastrada para esta questão.")

# ---------------------------------------------------------
# ABA 2: CADERNO DE ERROS
# ---------------------------------------------------------
elif menu == "❌ Caderno de Erros":
    st.header("❌ Caderno de Erros (Revisão Ativa)")
    st.caption("Aqui ficam reunidas as questões que você errou, para você reestudar e fixar as pegadinhas da banca.")

    erros = get_caderno_erros()
    if not erros:
        st.balloons()
        st.success("👏 Sensacional! Você não tem nenhuma questão com erro pendente no momento!")
    else:
        st.warning(f"Você possui **{len(erros)} questão(ões)** para revisar neste caderno.")
        
        for idx, q in enumerate(erros, 1):
            with st.expander(f"Questão #{q['id']} - {q.get('assunto')} ({q.get('banca')} {q.get('ano')})", expanded=(idx == 1)):
                st.markdown(f"**Enunciado:**\n> {q['enunciado']}")
                st.markdown(f"**Gabarito Correto:** `{q.get('gabarito')}`")
                st.markdown("**Fundamentação Legal / Por que errou:**")
                st.info(q.get("justificativa") or "Sem explicação detalhada.")

# ---------------------------------------------------------
# ABA 3: CADASTRAR NOVA QUESTÃO COM ANALISADOR
# ---------------------------------------------------------
elif menu == "➕ Cadastrar Nova Questão":
    st.header("➕ Cadastrar Questão no Banco")
    st.caption("O sistema utiliza análise inteligente (Hash SHA-256 e Similaridade Textual) para evitar repetições no seu banco.")

    with st.form("form_cadastro"):
        col1, col2 = st.columns(2)
        with col1:
            tema = st.selectbox("Tema do Edital:", TEMAS_OFICIAIS)
            banca = st.text_input("Banca Examinadora:", value="CEBRASPE")
            ano = st.number_input("Ano da Prova:", min_value=1990, max_value=2030, value=2022)
        with col2:
            orgao = st.text_input("Órgão:", value="INSS")
            cargo = st.text_input("Cargo:", value="Técnico do Seguro Social")
            gabarito = st.selectbox("Gabarito Oficial:", ["Certo", "Errado"])

        enunciado = st.text_area(
            "Enunciado da Questão / Item:",
            placeholder="Cole aqui o texto da assertiva ou item da questão...",
            height=130
        )

        justificativa = st.text_area(
            "Explicação / Fundamentação Legal (Artigo de lei, Súmula ou Comentário):",
            placeholder="Ex: Art. 11, inciso V da Lei 8.213/91...",
            height=100
        )

        submetido = st.form_submit_button("🔍 Verificar e Salvar no DuckDB", type="primary")

    if submetido:
        if not enunciado.strip():
            st.error("⚠️ O enunciado não pode estar vazio!")
        else:
            # Análise de duplicidade
            existentes = get_all_questions()
            resultado = check_against_existing(enunciado, existentes)

            if resultado.is_duplicate:
                st.error("🚫 **QUESTÃO REJEITADA: DUPLICATA DETECTADA!**")
                st.write(resultado.message)
                if resultado.matched_question:
                    mq = resultado.matched_question
                    st.warning(f"**Já cadastrada como Questão #{mq['id']}**\n\n> {mq['enunciado']}")
            else:
                if resultado.status == "POSSIBLE_SIMILARITY":
                    st.warning(f"⚠️ {resultado.message}")

                # Salvar no banco
                gab_code = "C" if gabarito == "Certo" else "E"
                nova_q = Questao(
                    enunciado=enunciado,
                    materia="Direito Previdenciário",
                    assunto=tema,
                    banca=banca,
                    ano=ano,
                    orgao=orgao,
                    cargo=cargo,
                    tipo="CERTO_ERRADO",
                    gabarito=gab_code,
                    justificativa=justificativa,
                    hash_normalizado=generate_hash(enunciado)
                )
                novo_id = insert_question(nova_q)
                st.success(f"✅ **Questão cadastrada com sucesso! (ID #{novo_id})**")
                st.info(f"O seu banco agora possui questões cadastradas no tema: **{tema}**.")

# ---------------------------------------------------------
# ABA 4: PROGRESSO E ESTATÍSTICAS
# ---------------------------------------------------------
elif menu == "📊 Progresso e Estatísticas":
    st.header("📊 Painel de Metas - Concurso INSS")
    
    stats = get_statistics()
    desempenho = get_desempenho_geral()
    total_cadastradas = stats["total"]
    meta_global = 5000

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Questões Cadastradas", f"{total_cadastradas:,}".replace(',', '.'))
    col2.metric("Meta Global", f"{meta_global:,}".replace(',', '.'))
    col3.metric("Faltam Cadastrar", f"{max(0, meta_global - total_cadastradas):,}".replace(',', '.'))
    col4.metric("Taxa de Acertos", f"{desempenho['taxa_acerto']:.1f}%")

    # Barra de Progresso Global
    progresso_pct = min(1.0, total_cadastradas / meta_global)
    st.subheader(f"Progresso Geral: {progresso_pct * 100:.2f}%")
    st.progress(progresso_pct)

    st.markdown("---")
    st.subheader("🎯 Metas por Tema de Direito Previdenciário")

    # Mapeia quantidades existentes por tema
    assuntos_db = dict(stats["assuntos"]) if stats["assuntos"] else {}

    for tema, meta_tema in METAS_TEMAS.items():
        qtd_tema = assuntos_db.get(tema, 0)
        pct_tema = min(1.0, qtd_tema / meta_tema)
        col_t1, col_t2 = st.columns([3, 1])
        col_t1.write(f"**{tema}** ({qtd_tema}/{meta_tema} questões)")
        col_t2.caption(f"{pct_tema * 100:.1f}%")
        st.progress(pct_tema)
