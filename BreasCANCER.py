import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="BreastCancerPre - Dashboard", layout="wide")

# Título
st.title("📊 Dashboard – Previsão de Câncer de Mama")

# Carregando os dados
df = pd.read_csv("breast-cancer.csv")

st.sidebar.header("Filtros")

# Filtro simples
diagnosis_filter = st.sidebar.selectbox("Filtrar por diagnóstico:", ["Todos", "Maligno", "Benigno"])

if diagnosis_filter != "Todos":
    df_filtered = df[df["diagnosis"] == diagnosis_filter]
else:
    df_filtered = df

# Exibição dos dados
st.subheader("Visão Geral dos Dados")
st.dataframe(df_filtered.head())

# Métricas
st.subheader("📌 Indicadores Principais")
col1, col2, col3 = st.columns(3)

col1.metric("Total de Amostras", len(df_filtered))
col2.metric("Quantidade Malignas", sum(df_filtered["diagnosis"] == "Maligno"))
col3.metric("Quantidade Benignas", sum(df_filtered["diagnosis"] == "Benigno"))

# Gráfico 1 – Distribuição
st.subheader("📈 Distribuição de Diagnósticos")
fig, ax = plt.subplots()
sns.countplot(x="diagnosis", data=df_filtered, ax=ax)
st.pyplot(fig)

# Gráfico 2 – Correlação
st.subheader("📊 Matriz de Correlação")
fig2, ax2 = plt.subplots(figsize=(10,5))
sns.heatmap(df_filtered.corr(numeric_only=True), cmap='coolwarm', ax=ax2)
st.pyplot(fig2)

# Observações gerais
st.info("Este dashboard apresenta indicadores gerais sobre o conjunto de dados do câncer de mama, permitindo análises exploratórias e suporte ao diagnóstico preditivo.")
