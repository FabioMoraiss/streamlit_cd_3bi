import streamlit as st
import pandas as pd
from pathlib import Path
from itens import analise_itens
from campeos import analise_campeoes
from dano import analise_dano

# titulo
st.set_page_config(page_title="League of Legends Dataset", layout="wide")
st.title("League of Legends - Análises Interativas")

# caminho dabase
csv_path = Path(__file__).parent / 'League of Legends Ranked Match Data  Season 15 (EUN).csv'

@st.cache_data
def load_data(path):
    return pd.read_csv(path)

try:
    #carrega a base na pagina
    df = load_data(csv_path)

    # menu
    aba = st.sidebar.selectbox(
        "Escolha a análise:",
        ["Itens", "campeoes", "dano"]
    )

    if aba == "Itens":
        analise_itens(df)
    elif aba == "campeoes":
        analise_campeoes(df)
    elif aba == "dano":
        analise_dano(df)

except Exception as e:
    st.error(f"Erro ao abrir {csv_path.name}: {e}")
