import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dashboard de Vendas de Café", layout="wide") # Configuração da página do Streamlit

### Carregar dados ###
def load_data(path: str) -> pd.DataFrame: # Função para carregar os dados do arquivo CSV
    df = pd.read_csv(path) # Lendo o arquivo CSV
    df["date"] = pd.to_datetime(df["date"], errors="coerce") # Convertendo a coluna de data para o formato datetime
    df["month_year"] = df["date"].dt.to_period("M").astype(str) # Extraindo mês e ano da data
    return df

df = load_data("coffee.csv") #carregando a base de dados em csv

st.title("☕ Dashboard de Vendas de Café") # Título do dashboard 

# --- Filtro simples---
st.sidebar.header("Filtro") # Cabeçalho do filtro na barra lateral
opcoes = ["Todos"] + sorted(df["month_year"].dropna().unique().tolist())# Opções de filtro
mes = st.sidebar.selectbox("Período (mês/ano)", opcoes, index=0)# Seleção do filtro

dff = df if mes == "Todos" else df[df["month_year"] == mes].copy() # Aplicando o filtro e criando um novo DataFrame 


### Tabela de Dados ###
st.subheader("Visualização dos Dados") # Subtítulo da seção de tabela
st.dataframe(dff, use_container_width=True) # Exibindo a tabela com largura total do contêiner

### Gráfico de Linha: Vendas ao longo do tempo ###

if {"date", "money"}.issubset(dff.columns): # Verificando se as colunas necessárias existem
    st.subheader("📈 Gráfico de Linha - Vendas ao longo do tempo") # Subtítulo do gráfico
    dff_sorted = dff.sort_values("date") # Ordenando os dados por data
    fig1, ax1 = plt.subplots() # Criando a figura e os eixos do gráfico
    ax1.plot(dff_sorted["date"], dff_sorted["money"]) # Plotando os dados
    ax1.set_xlabel("Data") # Definindo o rótulo do eixo x
    ax1.set_ylabel("Valor das Vendas") # Definindo o rótulo do eixo y   
    ax1.set_title("Evolução das Vendas") # Definindo o título do gráfico
    st.pyplot(fig1, clear_figure=True) # Exibindo o gráfico no Streamlit

### Gráfico de Barras: Total por tipo de café ###
if {"coffee_name", "money"}.issubset(dff.columns): # Verificando se as colunas necessárias existem
    st.subheader("📊 Gráfico de Barras - Total por tipo de café") # Subtítulo do gráfico
    vendas_por_cafe = dff.groupby("coffee_name")["money"].sum().sort_values(ascending=False) # Agrupando e somando as vendas por tipo de café
    fig2, ax2 = plt.subplots()  # Criando a figura e os eixos do gráfico 
    vendas_por_cafe.plot(kind="bar", ax=ax2) # Plotando os dados em um gráfico de barras
    ax2.set_xlabel("Tipo de Café") # Definindo o rótulo do eixo x
    ax2.set_ylabel("Total em Vendas") # Definindo o rótulo do eixo y
    ax2.set_title("Total por Tipo de Café") # Definindo o título do gráfico
    st.pyplot(fig2, clear_figure=True) # Exibindo o gráfico no Streamlit

### Gráfico de Dispersão: Hora do dia x Valor da venda ###
if {"hour_of_day", "money"}.issubset(dff.columns): # Verificando se as colunas necessárias existem
    st.subheader("💧 Gráfico de Dispersão - Hora do dia x Valor da Venda") # Subtítulo do gráfico
    fig3, ax3 = plt.subplots() # Criando a figura e os eixos do gráfico
    ax3.scatter(dff["hour_of_day"], dff["money"], alpha=0.6) # Plotando os dados
    ax3.set_xlabel("Hora do Dia") # Definindo o rótulo do eixo x
    ax3.set_ylabel("Valor da Venda") # Definindo o rótulo do eixo y
    ax3.set_title("Hora do Dia x Valor da Venda") # Definindo o título do gráfico
    st.pyplot(fig3, clear_figure=True) # Exibindo o gráfico no Streamlit

### Gráfico de Pizza: Percentual de vendas por forma de pagamento ###
if "cash_type" in dff.columns: # Verificando se a coluna necessária existe
    st.subheader("🥧 Gráfico de Pizza - Formas de Pagamento") # Subtítulo do gráfico
    formas_pagamento = dff["cash_type"].value_counts() # Contando as formas de pagamento
    fig4, ax4 = plt.subplots() # Criando a figura e os eixos do gráfico
    ax4.pie(formas_pagamento, labels=formas_pagamento.index, autopct="%1.1f%%", startangle=90)
    ax4.axis("equal")
    ax4.set_title("Participação por Forma de Pagamento")
    st.pyplot(fig4, clear_figure=True) # Exibindo o gráfico no Streamlit    
