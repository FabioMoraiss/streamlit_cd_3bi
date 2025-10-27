import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def analise_itens(df: pd.DataFrame):
    st.subheader("🏆 Análise de Itens e Taxa de Vitória")

    # controles
    col1, col2 = st.columns([2, 1])
    with col1:
        min_freq = st.slider(
            "Filtrar itens com no mínimo X ocorrências:",
            min_value=10,
            max_value=1000,
            value=100,
            step=10
        )
    with col2:
        top_n = st.number_input(
            "Quantos itens exibir?",
            min_value=3,
            max_value=30,
            value=5,
            step=1
        )

    # processamento de dados
    item_cols = [f'item{i}' for i in range(6)]
    all_items = df[item_cols].stack()

    # Filtra itens frequentes
    item_counts = all_items.value_counts()
    frequent_items = item_counts[item_counts >= min_freq].index
    filtered_items = all_items[all_items.isin(frequent_items)]

    # Calcula taxa de vitória
    filtered_items_df = filtered_items.reset_index(level=1, drop=True).rename('item_id').to_frame()
    merged_filtered_df = filtered_items_df.merge(df['win'], left_index=True, right_index=True)
    item_win_rates = merged_filtered_df.groupby('item_id')['win'].mean().sort_values(ascending=False)

    # Seleciona os top N
    top_items = item_win_rates.head(top_n)

    # grafico
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(x=top_items.index, y=top_items.values, palette=sns.color_palette("husl", len(top_items)), ax=ax)
    ax.set_title(f"Top {top_n} Itens com Maior Taxa de Vitória", fontsize=14)
    ax.set_xlabel("Item ID")
    ax.set_ylabel("Win Rate")
    ax.set_ylim(0.5, 1.0)
    plt.xticks(rotation=45, ha='right')

    st.pyplot(fig)
