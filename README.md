# 📊 AI Prompt Analytics & FinOps Dashboard

Um projeto completo de **Engenharia e Análise de Dados** que simula o ecossistema operacional e financeiro de uma plataforma de Inteligência Artificial Generativa. A solução abrange desde a **geração sintética de dados orientada a regras de negócio** até a entrega de um **dashboard interativo em Streamlit** focado em performance, consumo de tokens e gestão de custos (*AI FinOps*).

---

## 🎯 Objetivo do Projeto

Em operações reais de IA, equilibrar **latência (tempo de resposta)**, **complexidade das tarefas** e **custo computacional** é um desafio crítico. Este projeto foi construído para demonstrar a capacidade de:

1. **Modelar um domínio de negócio do zero:** Criar um dataset sintético realista, com correlações estatísticas e variâncias controladas entre variáveis técnicas e financeiras.
2. **Estruturar pipelines de análise:** Tratar, agregar e filtrar grandes volumes de registros (escalável de 1.000 a dezenas de milhares de requisições) mantendo alta performance de resposta.
3. **Traduzir dados em decisões (Data Storytelling):** Responder perguntas estratégicas sobre consumo por plano de assinatura, gargalos de modelos e impacto financeiro de diferentes categorias de prompt.

---

## 🧠 Regras de Negócio e Engenharia de Dados (`functions.py`)

Em vez de utilizar bases genéricas prontas, o módulo `functions.py` atua como um motor de geração de dados sintéticos (`populating_df`), simulando o comportamento real de requisições de IA com dependências lógicas entre as variáveis:

### Estrutura do Dataset
* **`Data e Hora da Requisição`:** Distribuição temporal das chamadas ao longo dos dias e horários, permitindo análises de sazonalidade e picos de demanda.
* **`Plano do Usuário`:** Segmentação entre `Gratuito` e `Premium`.
* **`Tipo do Modelo` (Categoria do Modelo):** Classificado em `Leve/Rápido`, `Intermediário` e `Avançado`.
* **`Tipo de Prompt` (Complexidade):** Níveis `Raso`, `Intermediário` e `Complexo`.
* **`Categoria do Prompt`:** 8 casos de uso distintos:
  * *Pesquisa na Web*
  * *Correção de Código*
  * *Criação de Código*
  * *Criação de Imagem*
  * *Análise de Dados*
  * *Tradução de Textos*
  * *Resumo de Textos*
  * *Resolução de Problemas Lógicos*
* **`Tokens Gastos`:** Calculado dinamicamente a partir da combinação entre **Tipo de Prompt**, **Tipo do Modelo** e **Categoria do Prompt**, aplicando uma **variância controlada de até 50%** sobre o valor-base para evitar dados repetitivos e simular a imprevisibilidade real da linguagem natural.
* **`Custo de Requisição`:** Calculado proporcionalmente ao volume de **Tokens Gastos** multiplicado pelo peso financeiro do **Tipo do Modelo** utilizado.
* **`Tempo de Execução`:** Determinado pela relação entre a capacidade do **Tipo do Modelo** e a exigência da **Categoria do Prompt**, com uma **variância estocástica de até 35%** para refletir oscilações reais de infraestrutura e latência.

---

## 📈 Arquitetura do Dashboard Interativo (`app.py`)

A interface foi desenvolvida em **Streamlit** com visualizações dinâmicas em **Plotly**, seguindo boas práticas de UX e performance:

### 1. Controles e Filtros Dinâmicos (Barra Lateral)
* **Simulador de Escala (`st.slider`):** Permite ao usuário definir o volume de registros gerados dinamicamente, utilizando `@st.cache_data` para garantir reprodutibilidade e resposta instantânea após o carregamento.
* **Recorte Temporal (`st.date_input`):** Filtragem por intervalo de datas inicial e final.
* **Filtros Categóricos (`st.segmented_control` & `st.multiselect`):** Segmentação simultânea por *Plano do Usuário*, *Tipo do Modelo*, *Tipo de Prompt* e *Categoria do Prompt*.
* **Tratamento de Casos de Borda (*Edge Cases*):** Validação ativa de filtros vazios e DataFrames sem resultados, impedindo métricas enganosas (`NaN`) ou falhas de renderização com feedback claro ao usuário.

### 2. Camadas de Visualização
* **KPIs Executivos (`st.metric`):** Monitoramento em tempo real de *Custo Total ($)*, *Total de Tokens*, *Tempo Médio de Execução (em segundos)* e *Volume de Prompts*.
* **Série Temporal de Uso e Custo (Eixo Duplo):** Gráfico combinado (barras para volume de tokens + linha para custo financeiro em eixo secundário `secondary_y`) com agregação diária via `.dt.floor('D')`, resolvendo problemas de sobreposição em bases massivas (>10.000 registros).
* **Análise de Performance vs. Complexidade (`px.scatter`):** Cruzamento entre complexidade do prompt, categoria do modelo e tempo de execução, enriquecido com `custom_data` e `hovertemplate` customizado exibindo a **média de latência do grupo** em tempo real.
* **Distribuição de Consumo por Categoria e Plano (`px.bar`):** Comparação da média de tokens consumidos entre usuários `Gratuito` e `Premium` nas 8 categorias de tarefas.
* **Exploração Granular (`st.dataframe`):** Tabela interativa ao final do relatório com os registros exatos do recorte filtrado.

---

## 💡 Principais Insights Possibilitados pela Análise

* **Visão FinOps:** Identificação imediata de quais categorias de prompt (ex.: *Criação de Código* ou *Análise de Dados*) combinadas a modelos *Avançados* concentram a maior fatia do custo operacional.
* **Eficiência de Modelos:** Avaliação do *trade-off* entre latência e custo ao comparar modelos *Leves/Rápidos* contra *Avançados* em tarefas de baixa complexidade (*Prompts Rasos*).
* **Gestão de Planos:** Análise de consumo médio entre usuários do plano *Gratuito* e *Premium*, fornecendo insumos para definição de limites de uso (*rate limiting*) e precificação.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.10+**
* **Streamlit** (Interface web interativa, gerenciamento de estado e cache)
* **Pandas** (Manipulação de dados, máscaras booleanas, agregações temporais e estatísticas)
* **Faker** (Criação randomica das datas e horários das requisições)
* **Plotly Express & Graph Objects** (Visualizações interativas, subplots com eixo secundário e tooltips customizados)

---

## 📂 Estrutura do Repositório

```text
├── app.py              # Aplicação principal do dashboard em Streamlit
├── functions.py        # Motor de geração do dataset sintético e regras de negócio
├── requirements.txt    # Dependências do projeto
├── .gitignore          # Exclusão de ambientes virtuais e arquivos temporários
└── README.md           # Documentação técnica e de negócio do projeto
```

---

## 🚀 Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Davi303004/Py-Prompt_Analytics.git
   cd Py-Prompt_Analytics
   ```

2. **Crie e ative um ambiente virtual:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux / macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute a aplicação Streamlit:**
   ```bash
   streamlit run app.py
   ```