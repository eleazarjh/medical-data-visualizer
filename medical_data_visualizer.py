# medical_data_visualizer.py
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np


def load_data(path="medical_examination.csv"):
    # Cargar datos
    df = pd.read_csv(path)

    # Añadir columna "overweight"
    df["overweight"] = ((df["weight"] / ((df["height"] / 100) ** 2)) > 25).astype(int)

    # Normalizar colesterol y glucosa: 0 = bueno, 1 = malo
    df["cholesterol"] = (df["cholesterol"] > 1).astype(int)
    df["gluc"] = (df["gluc"] > 1).astype(int)

    return df


def draw_cat_plot():
    df = load_data()

    # Crear DataFrame categórico
    df_cat = pd.melt(
        df,
        id_vars=["cardio"],
        value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"],
    )

    # Agrupar y contar
    df_cat = (
        df_cat.groupby(["cardio", "variable", "value"])
        .size()
        .reset_index(name="total")
    )

    # Crear gráfico categórico
    fig = sns.catplot(
        x="variable", y="total", hue="value", col="cardio",
        data=df_cat, kind="bar"
    ).fig

    # Guardar imagen
    fig.savefig("catplot.png")

    return fig


def draw_heat_map():
    df = load_data()

    # Filtrar datos erróneos
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # Calcular correlación
    corr = df_heat.corr()

    # Máscara
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Dibujar heatmap
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(
        corr, mask=mask, annot=True, fmt=".1f",
        center=0, vmax=0.3, vmin=-0.3,
        cmap="coolwarm", square=True
    )
    plt.tight_layout()

    # Guardar imagen
    fig.savefig("heatmap.png")

    return fig
