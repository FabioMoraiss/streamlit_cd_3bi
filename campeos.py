import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def analise_campeoes(df: pd.DataFrame):

    st.subheader("⚔️ Análise de Campeões - Dano vs Kills")

    # controles
    col1, col2 = st.columns([2, 1])
    with col1:
        top_n = st.slider(
            "Quantos campeões exibir (ordenados por dano)?",
            min_value=5,
            max_value=170,
            value=20,
        )
    with col2:
        show_labels = st.checkbox("Mostrar nomes dos campeões", value=True)

    # caululo
    champ_stats = df.groupby("champion_name")[["damage_to_champ", "kills"]].mean()
    champ_stats = champ_stats.sort_values("damage_to_champ", ascending=False).head(top_n)

    # grafico
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=champ_stats, x="damage_to_champ", y="kills", ax=ax)

    # nome dos campeoes( se o usuario quiser)
    if show_labels:
        for champ, row in champ_stats.iterrows():
            ax.text(row["damage_to_champ"], row["kills"] + 0.1, champ, fontsize=8)

    ax.set_title(f"Top {top_n} Campeões: Dano Médio vs Kills Médias", fontsize=14)
    ax.set_xlabel("Dano Médio Causado")
    ax.set_ylabel("Kills Médias")
    ax.grid(True)
    plt.tight_layout()

    st.pyplot(fig)
