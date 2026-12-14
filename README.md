# 🎯 Banco de Questões para Concurso INSS (Direito Previdenciário)

Projeto desenvolvido em **Python + DuckDB** para gerenciar um banco de questões para o concurso de **Técnico do Seguro Social (INSS)** com meta de **5.000 questões únicas**.

O papel do assistente é atuar como **analisador de conteúdo e desduplicador**, garantindo que nenhuma questão repetida ou com pequena variação de redação entre no seu banco de dados.

---

## 📁 Estrutura do Projeto

```text
projeto-concurso/
│
├── data/
│   └── questoes.duckdb          # Banco de dados DuckDB local e rápido
│
├── src/
│   ├── __init__.py
│   ├── database.py              # Conexão, criação de tabelas e queries DuckDB
│   ├── analyzer.py              # Normalização de texto, hash SHA-256 e cálculo de similaridade
│   ├── models.py                # Modelo de dados da Questão
│   └── stats.py                 # Painel de estatísticas e progresso (meta de 5.000)
│
├── scripts/
│   ├── init_db.py               # Inicializa tabelas e índices no DuckDB
│   ├── check_and_add.py         # Script para testar/inserir questão via linha de comando
│   └── status.py                # Exibe o painel de progresso e estatísticas
│
├── input/
│   └── exemplo_questao.json     # Modelo para envio de lotes de questões
├── requirements.txt             # Dependências (duckdb)
└── README.md
```

---

## 🔍 Como Funciona a Análise Antirduplicação

Cada questão enviada passa por uma esteira de três filtros:

1. **Normalização Prévia**:
   - Converte para minúsculas e remove acentos/caracteres especiais.
   - Remove comandos de bancas (ex: *"Julgue o item a seguir...", "Com relação à Seguridade..."*).
   - Remove marcas de gabarito e espaçamentos múltiplos.
2. **Hash SHA-256 (Duplicata Exata)**:
   - Se o hash do texto normalizado já existir, é rejeitada na hora (100% duplicada).
3. **Similaridade Textual (Jaccard + SequenceMatcher)**:
   - Se a similaridade for **$\ge$ 85%**, a questão é classificada como duplicação de alto risco e rejeitada.
   - Se estiver entre **70% e 84%**, é emitido um alerta para validação humana.

---

## 🚀 Como Executar o Aplicativo Visual (Interface Gráfica)

Você tem uma interface web interativa completa para resolver questões, gerenciar o caderno de erros e cadastrar novas questões!

### Modo Fácil (2 Cliques no Windows):
Dê um duplo clique no arquivo:
👉 `iniciar.bat`

### Ou via Terminal:
```powershell
python -m streamlit run app.py
```
O navegador abrirá automaticamente em `http://localhost:8501`.

---

## 🖥️ Telas do Aplicativo:
1. **📝 Responder Questões (Simulado)**: Escolha o tema, responda Certo/Errado, receba o resultado imediato e estude a explicação legal.
2. **❌ Caderno de Erros**: Todas as questões que você errou ficam salvas aqui para revisão das pegadinhas.
3. **➕ Cadastrar Nova Questão**: Cole novas questões com detector automático de duplicidade em tempo real.
4. **📊 Progresso e Estatísticas**: Acompanhe o percentual das 5.000 questões e o progresso nos 10 temas do edital.

### Opção 1: Diretamente no Chat (Recomendada)
Basta colar a questão (ou um lote de questões) aqui no chat com o enunciado e, se tiver, o gabarito/banca/ano.

> **Exemplo de envio no chat:**
> ```text
> Banca: CEBRASPE
> Ano: 2022
> Órgão: INSS
> Cargo: Técnico do Seguro Social
> Assunto: Segurados Obrigatórios
> Enunciado: O segurado especial é a pessoa física residente no imóvel rural ou em aglomerado urbano próximo que, individualmente ou em regime de economia familiar, desenvolve atividade como produtor rural.
> Gabarito: C
> Justificativa: Art. 11, VII da Lei 8.213/91
> ```

O assistente irá:
1. Executar a checagem no DuckDB.
2. Informar se a questão já existe (indicando o ID existente) ou se é inédita.
3. Se inédita, cadastrá-la no DuckDB.
4. Exibir o progresso atualizado rumo às 5.000 questões.

### Opção 2: Via Linha de Comando / Scripts

- **Ver o painel e progresso:**
  ```powershell
  python scripts/status.py
  ```

- **Checar e inserir via comando:**
  ```powershell
  python scripts/check_and_add.py --enunciado "Texto da questão..." --banca "CEBRASPE" --ano 2022 --gabarito "C" --insert
  ```

- **Checar arquivo JSON:**
  ```powershell
  python scripts/check_and_add.py --file input/exemplo_questao.json --insert
  ```
