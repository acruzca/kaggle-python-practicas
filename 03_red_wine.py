"""Explora la relación entre el grado de alcohol y la calidad del vino."""
import argparse

import matplotlib.pyplot as plt
import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    datos = pd.read_csv(parser.parse_args().csv, sep=None, engine="python")
    datos.columns = datos.columns.str.strip()

    print(datos.groupby("quality")["alcohol"].agg(["count", "mean", "median"]).round(2))
    print("\nCorrelaciones de Pearson con la calidad:")
    correlaciones = datos.corr(numeric_only=True)["quality"].drop("quality")
    print(correlaciones.reindex(correlaciones.abs().sort_values(ascending=False).index).round(3))

    fig, (histograma, cajas) = plt.subplots(1, 2, figsize=(10, 4))
    histograma.hist(datos["alcohol"].dropna(), bins=20)
    histograma.set(xlabel="Alcohol (%)", ylabel="Muestras")
    datos.boxplot(column="alcohol", by="quality", ax=cajas)
    fig.suptitle("")
    cajas.set(title="Alcohol por puntuación de calidad", xlabel="Calidad", ylabel="Alcohol (%)")
    fig.tight_layout()
    fig.savefig("vino_alcohol_calidad.png", bbox_inches="tight")


if __name__ == "__main__":
    main()
