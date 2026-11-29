"""Predice la supervivencia y compara con la clase mayoritaria."""
import argparse

import matplotlib.pyplot as plt
import pandas as pd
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

    fig, (por_clase, edades) = plt.subplots(1, 2, figsize=(9, 4))
    datos.groupby("Pclass")["Survived"].mean().plot.bar(ax=por_clase)
    por_clase.set(xlabel="Clase", ylabel="Proporción de supervivientes", ylim=(0, 1))
    edades.hist(datos["Age"].dropna(), bins=20)
    edades.set(xlabel="Edad (años)", ylabel="Pasajeros")
    fig.tight_layout()
    fig.savefig("titanic_exploracion.png", bbox_inches="tight")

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
