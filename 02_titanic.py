"""Predice la supervivencia y compara con la clase mayoritaria."""
import argparse

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.ticker import PercentFormatter
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="Ruta al train.csv de Titanic")
    datos = pd.read_csv(parser.parse_args().csv)

    sns.set_theme(style="whitegrid")
    fig, (por_clase, edades) = plt.subplots(1, 2, figsize=(11, 4))

    tasas = datos.groupby("Pclass", as_index=False)["Survived"].mean()
    tasas["Porcentaje"] = tasas["Survived"] * 100
    sns.barplot(data=tasas, x="Pclass", y="Porcentaje", errorbar=None, ax=por_clase)
    por_clase.set(title="Supervivencia por clase", xlabel="Clase",
                  ylabel="Pasajeros que sobrevivieron", ylim=(0, 100))
    por_clase.yaxis.set_major_formatter(PercentFormatter(xmax=100))

    # Cada grupo suma el 100 % entre los pasajeros con edad registrada.
    edades_validas = datos.dropna(subset=["Age", "Survived"]).copy()
    edades_validas["Resultado"] = edades_validas["Survived"].map(
        {0: "No sobrevivió", 1: "Sobrevivió"}
    )
    sns.histplot(
        data=edades_validas, x="Age", hue="Resultado", bins=20,
        stat="percent", common_bins=True, common_norm=False,
        element="step", fill=False, ax=edades,
    )
    edades.set(title="Edad según supervivencia", xlabel="Edad (años)",
               ylabel="Pasajeros dentro de cada grupo")
    edades.yaxis.set_major_formatter(PercentFormatter(xmax=100))

    fig.tight_layout()
    fig.savefig("titanic_exploracion.png", bbox_inches="tight")
    plt.close(fig)

    x = datos[["Age", "Sex", "Pclass"]]
    y = datos["Survived"]
    x_train, x_val, y_train, y_val = train_test_split(
        x, y, test_size=0.20, random_state=42, stratify=y
    )
    preprocesado = ColumnTransformer([
        ("edad", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), ["Age"]),
        ("categorias", make_pipeline(
            SimpleImputer(strategy="most_frequent"),
            OneHotEncoder(handle_unknown="ignore"),
        ), ["Sex", "Pclass"]),
    ])
    base = DummyClassifier(strategy="most_frequent").fit(x_train, y_train)
    modelo = make_pipeline(preprocesado, LogisticRegression()).fit(x_train, y_train)
    predicciones = modelo.predict(x_val)
    print(f"Exactitud de la clase mayoritaria: {base.score(x_val, y_val):.3f}")
    print(f"Exactitud de la regresión logística: {accuracy_score(y_val, predicciones):.3f}")
    print(classification_report(y_val, predicciones, zero_division=0))


if __name__ == "__main__":
    main()
