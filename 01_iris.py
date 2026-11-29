"""Clasifica las tres especies de iris con KNN."""
import argparse

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    args = parser.parse_args()
    datos = pd.read_csv(args.csv)
    medidas = ["SepalLengthCm", "SepalWidthCm", "PetalLengthCm", "PetalWidthCm"]

    fig, ax = plt.subplots()
    for especie, grupo in datos.groupby("Species"):
        ax.scatter(grupo["PetalLengthCm"], grupo["PetalWidthCm"], label=especie)
    ax.set(xlabel="Longitud del pétalo (cm)", ylabel="Anchura del pétalo (cm)")
    ax.legend()
    fig.savefig("iris_petalo.png", bbox_inches="tight")

    x = datos[medidas]
    y = datos["Species"]
    x_train, x_val, y_train, y_val = train_test_split(
        x, y, test_size=0.20, random_state=42, stratify=y
    )
    # El escalador aprende solo de los datos de entrenamiento.
    modelo = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
    modelo.fit(x_train, y_train)
    print(classification_report(y_val, modelo.predict(x_val), zero_division=0))


if __name__ == "__main__":
    main()
