import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Projeto com Pandas e Streamlit")

# ======== Leitura de Dados ========
st.header("Leitura de Dados")

opcao = st.radio("Escolha como carregar os dados:", ["Gerar Dados Fictícios", "Upload de Arquivo"])

if opcao == "Gerar Dados Fictícios":
    dados = {
        "Produto": ["Notebook", "Celular", "Fone", "Mouse", "Teclado", "Monitor"],
        "Quantidade": [5, 10, 15, 20, 8, 6],
        "Preço Unitário": [3500, 2000, 150, 100, 200, 900]
    }
    df = pd.DataFrame(dados)
else:
    arquivo = st.file_uploader("Faça upload de um CSV ou Excel", type=["csv", "xlsx"])
    if arquivo is not None:
        if arquivo.name.endswith(".csv"):
            df = pd.read_csv(arquivo)
        else:
            df = pd.read_excel(arquivo)
    else:
        st.warning("Por favor, envie um arquivo para continuar.")
        st.stop()

# ======== Exibição dos Dados ========
st.header("Exibição dos Dados")
st.dataframe(df)

st.write("📌 Informações básicas do DataFrame:")
st.write(f"- Número de linhas: {df.shape[0]}")
st.write(f"- Número de colunas: {df.shape[1]}")
st.write(df.describe())

# ======== Manipulação dos Dados ========
st.header("Manipulação dos Dados")

# Criar um novo campo (valor total da venda)
if "Quantidade" in df.columns and "Preço Unitário" in df.columns:
    df["Valor Total"] = df["Quantidade"] * df["Preço Unitário"]
    st.subheader("Tabela com novo campo (Valor Total)")
    st.dataframe(df)

    # Agrupamento por produto (soma do valor total)
    resumo = df.groupby("Produto")["Valor Total"].sum().reset_index()
    st.subheader("Resumo por Produto")
    st.dataframe(resumo)
else:
    st.warning("Os dados não têm colunas de Quantidade e Preço Unitário para calcular o Valor Total.")

# ======== Visualização ========
st.header("Visualização dos Dados")

if "Valor Total" in df.columns:
    fig, ax = plt.subplots()
    resumo.plot(kind="bar", x="Produto", y="Valor Total", ax=ax, legend=False)
    plt.ylabel("Valor Total (R$)")
    plt.title("Vendas por Produto")
    st.pyplot(fig)

# ======== Exportação ========
st.header("Exportação dos Dados")

if "Valor Total" in df.columns:
    if st.button("Salvar resumo em Excel"):
        resumo.to_excel("resumo_vendas.xlsx", index=False)
        st.success("Arquivo resumo_vendas.xlsx salvo com sucesso!")
    if st.button("Salvar resumo em CSV"):
        resumo.to_csv("resumo_vendas.csv", index=False)
        st.success("Arquivo resumo_vendas.csv salvo com sucesso!")
