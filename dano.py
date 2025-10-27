import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

def analise_dano(df: pd.DataFrame):
    """Análise: Taxa de Vitória por Faixa de Dano Causado"""

    st.subheader("🔥 Taxa de Vitória por Faixa de Dano Causado a Campeões")

    # controlers
    col1, col2 = st.columns([2, 1])
    with col1:
        num_bins = st.slider(
            "Número de faixas de dano:",
            min_value=4,
            max_value=20,
            value=4,
            step=1
        )
    with col2:
        mostrar_valores = st.checkbox("Mostrar valores exatos (%)", value=True)

    # nova coluna no DF
    df = df.copy()
    df['win_numeric'] = df['win'].astype(int)

    # cirar faixas de dano
    max_damage = df['damage_to_champ'].max()
    bins = np.linspace(0, max_damage, num_bins + 1)
    labels = [f"{int(bins[i]/1000)}k-{int(bins[i+1]/1000)}k" for i in range(len(bins)-1)]

    df['damage_bin'] = pd.cut(df['damage_to_champ'], bins=bins, labels=labels, right=False)

    # Taxa de vitória por faixa
    win_rate_by_damage = (
        df.groupby('damage_bin')['win_numeric']
        .mean()
        .reset_index()
        .rename(columns={'win_numeric': 'Taxa de Vitória'})
    )
    win_rate_by_damage['Taxa de Vitória (%)'] = win_rate_by_damage['Taxa de Vitória'] * 100

    # grafico
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(
        x='damage_bin',
        y='Taxa de Vitória (%)',
        data=win_rate_by_damage,
        palette='viridis',
        ax=ax
    )

    ax.set_title('Taxa de Vitória por Faixa de Dano Causado', fontsize=14)
    ax.set_xlabel('Faixa de Dano Causado a Campeões')
    ax.set_ylabel('Taxa de Vitória (%)')
    ax.set_ylim(0, 100)
    ax.grid(axis='y')

    # Mostrar valores no topo das barras
    if mostrar_valores:
        for i, v in enumerate(win_rate_by_damage['Taxa de Vitória (%)']):
            ax.text(i, v + 1, f"{v:.1f}%", ha='center', fontsize=8)

    st.pyplot(fig)
