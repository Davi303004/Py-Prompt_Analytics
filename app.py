# Importando as Bibliotecas que serão utilizadas
from functions import populating_df
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import streamlit as st

# Configuração do Site
st.set_page_config(page_title='Dashboard',page_icon='📊',layout='wide',initial_sidebar_state="collapsed")

st.header('Análise de uma IA Fictícia', divider="gray")
st.text('O Dashboard a seguir tem como intuito trazer dados que ajudem uma empresa dona de uma IA a verificar de forma facilitada dados correspondentes aos usuários e o desempenho do produto, de forma que consigam gerar insights perante análise.')
st.divider()


# Criando a Sidebar para Aplicar os Filtros dentro dos Gráficos e Métricas

# Salvando os Dados do Dataframe em memória cache para que não seja regerado toda vez que carregar novamente
@st.cache_data
def carregar_dados(n_linhas: int) -> pd.DataFrame:
    df_base = populating_df(n_linhas).copy()
    df_base["Data e Hora da Requisição"] = pd.to_datetime(
        df_base["Data e Hora da Requisição"]
    )
    return df_base

# Slider que define a quantidade de dados que serão gerados
with st.sidebar:

    st.header("Painel de Filtros", divider="gray")

    qtd_dados = st.slider(
        "Quantidade de registros (DataFrame)",
        min_value=1000,
        max_value=50000,
        value=10000,
        step=1000)

    df = carregar_dados(qtd_dados)

    # Filtros interativos
    data_min = df["Data e Hora da Requisição"].dt.date.min()
    data_max = df["Data e Hora da Requisição"].dt.date.max()

    intervalo_datas = st.date_input(
        "Período",
        value=(data_min, data_max),
        min_value=data_min,
        max_value=data_max)

    plano_select = st.segmented_control(
        "Plano do Usuário",
        options=["Todos", "Gratuito", "Premium"],
        default="Todos")

    modelos_select = st.segmented_control(
        "Tipo do Modelo",
        options=sorted(df["Tipo do Modelo"].unique()),
        default=sorted(df["Tipo do Modelo"].unique()),
        selection_mode="multi")

    tipos_select = st.segmented_control(
        "Tipo de Prompt",
        options=sorted(df["Tipo de Prompt"].unique()),
        default=sorted(df["Tipo de Prompt"].unique()),
        selection_mode="multi")

    categorias_select = st.multiselect(
        "Categoria do Prompt",
        options=sorted(df["Categoria do Prompt"].unique()),
        default=sorted(df["Categoria do Prompt"].unique()))


# Construindo da máscara do df_filtrado
mascara = pd.Series(True, index=df.index)

    # Filtro de Intervalo de Datas
if isinstance(intervalo_datas, tuple) and len(intervalo_datas) == 2:
    data_inicio, data_fim = intervalo_datas
    mascara &= df["Data e Hora da Requisição"].dt.date.between(data_inicio, data_fim)

    # Filtro de Plano de Usuários
if plano_select and plano_select != "Todos":
    mascara &= df["Plano do Usuário"] == plano_select

    # Filtro dos Tipos de Modelo 
if modelos_select:
    mascara &= df["Tipo do Modelo"].isin(modelos_select)

    # Filtro dos Tipos de Prompt
if tipos_select:
    mascara &= df["Tipo de Prompt"].isin(tipos_select)

    # Filto das Categorias de Prompt
if categorias_select:
    mascara &= df["Categoria do Prompt"].isin(categorias_select)

# Criação do DataFrame Filtrado
df_filtrado = df.loc[mascara].copy()

# Criando o Caso de Borda se os Filtros estiverem Vazios
filtros_vazios = (
    plano_select is None
    or len(modelos_select) == 0
    or len(tipos_select) == 0
    or len(categorias_select) == 0
)

# Se algum dos Filtros Essenciais Estiverem Vazio, os gráficos e métricas não exibirão
if filtros_vazios:
    st.warning(
        "O filtro selecionado gerou uma base de dados **vazia**, favor selecionar um filtro válido.")
    st.stop()

# Monstrando as métricas totais de (Custo de Requisição, Tokens Gastos, Tempo de Execução, Dados Totais)
column = st.columns(4)
with column[0]:
    st.metric(label='Custo Total das Requisições',
            value=sum(df_filtrado['Custo de Requisição']),
            format='dollar',
            border=True)

with column[1]:
    st.metric(label='Total de Tokens',
              value=sum(df_filtrado['Tokens Gastos']),
              format='compact',
              border=True)

with column[2]:
    st.metric(label='Tempo Médio de Execução',
              value=df_filtrado['Tempo de Execução'].mean(),
              format="%.2f s",
              border=True)

with column[3]:
    st.metric(label='Volume de Prompts',
              value=len(df_filtrado),
              format='compact',
              border=True)


if df_filtrado.empty:
    st.warning(
        "Nenhuma requisição encontrada com a combinação atual de filtros. "
        "Tente ampliar o período ou selecionar mais opções na barra lateral."
    )
    st.stop()

# Série Temporal de Uso e Custo
    # Copiando o dataframe filtrado para realizar modificações somente nos valores usados
df_plot = df_filtrado.copy()
df_plot["Data e Hora da Requisição"] = pd.to_datetime(df_plot["Data e Hora da Requisição"])

    # Criando a coluna Período para simplificar as requisições por dia
df_plot['Período'] = df_plot['Data e Hora da Requisição'].dt.floor('D')

    # Cria uma coluna com a data truncada no dia
df_agg = (
    df_plot.groupby("Período", as_index=False)
    .agg(
        tokens_totais=("Tokens Gastos","sum"),
        custo_total=("Custo de Requisição","sum"),
        qtd_prompts=("Tokens Gastos","count"),)
    .rename(columns={"Período":"Data e Hora da Requisição"})
    )

    # Criando a figura que armazenará os gráficos
fig = make_subplots(specs=[[{"secondary_y": True}]])

    # Grafico de Barras com os Tokens Gastos
fig.add_trace(go.Bar(
    x=df_agg['Data e Hora da Requisição'],
    y=df_agg['tokens_totais'],
    name='Tokens Gastos',
    opacity=0.65,
    hovertemplate="<b>%{x|%d/%m/%Y}</b><br>Tokens: %{y:,.0f}<extra></extra>"
), secondary_y=False,)

    # Grafico de Linha com o Custo da Requisição
fig.add_trace(go.Scatter(
    x=df_agg['Data e Hora da Requisição'],
    y=df_agg["custo_total"],
    name='Custo em $',
    mode='lines+markers',
    hovertemplate="<b>%{x|%d/%m/%Y}</b><br>Custo: $%{y:,.2f}<extra></extra>"
),secondary_y=True,)

    # Adicionando o título, hover mode e a legenda
fig.update_layout(
    title="Uso (Tokens) e Custo ao Longo do Tempo",
    hovermode="x unified",
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
)

fig.update_yaxes(title_text="Tokens Gastos", secondary_y=False)
fig.update_yaxes(title_text="Custo Total", secondary_y=True)

st.plotly_chart(fig, use_container_width=True)
st.divider()


# Análise de Performance VS Complexidade
    # Copiando o dataframe filtrado para realizar modificações somente nos valores usados
df_scatter = df_filtrado.copy()

    # Cria uma nova Coluna para visualizar o tempo médio de execução
df_scatter['Tempo Médio de Execução'] = df_scatter.groupby(['Tipo de Prompt', "Tipo do Modelo"])["Tempo de Execução"].transform("mean")


    # Criação do Gráfico de Dispersão
fig = px.scatter(
    title="Performance VS Complexidade do Prompt",
    data_frame=df_scatter,
    x="Tipo de Prompt",
    y="Tipo do Modelo",
    size="Tempo de Execução",
    color="Plano do Usuário",
    custom_data=["Tempo Médio de Execução","Categoria do Prompt", "Tokens Gastos"],
)

    # Atualizando as informações mostradas ao passar por cima do dado
fig.update_traces(
    hovertemplate=(
        "<b>Tipo de Prompt:</b> %{x}<br>"
        "<b>Tipo do Modelo:</b> %{y}<br>"
        "<b>Categoria:</b> %{customdata[1]}<br>"
        "<b>Tempo de Execução:</b> %{marker.size:.2f}s<br>"
        "<b>Média do Grupo:</b> %{customdata[0]:.2f}s<br>"
        "<b>Tokens Gastos:</b> %{customdata[2]:,.0f}"
        "<extra></extra>"
    ))


st.plotly_chart(fig, use_container_width=True)
st.divider()


# Distribuição por Categoria e Plano
    # Copiando o dataframe filtrado para realizar modificações somente nos valores usados
df_bar = (
    df_filtrado.groupby(["Plano do Usuário", "Categoria do Prompt"], as_index=False)["Tokens Gastos"]
    .mean()
    .rename(columns={"Tokens Gastos": "Tokens Médios"})
)

    # Criando o Gráfico de Grupo de Barras  
fig = px.bar(
    title="Média de Tokens por Categoria e Plano do Usuário",
    data_frame=df_bar,
    x="Plano do Usuário",
    y="Tokens Médios",
    color="Categoria do Prompt",
    barmode="group",
)

    # Melhorando o Layout das informações mostradas ao passar por cima
fig.update_traces(
    hovertemplate=(
        "<b>Categoria do Prompt:</b> %{fullData.name}<br>"
        "<b>Tokens Médios da Categoria:</b> %{y:,.2f}<br>"
        "<b>Plano do Usuário:</b> %{x}<br>"
        "<extra></extra>"
    ))

st.plotly_chart(fig, use_container_width=True)
st.divider()

# Tabela com Todos os Dados
st.dataframe(data=df_filtrado, hide_index=True)