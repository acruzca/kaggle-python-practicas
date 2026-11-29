"""Explora la relación entre el grado de alcohol y la calidad del vino."""
import argparse

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    datos = pd.read_csv(parser.parse_args().csv, sep=None, engine="python")
    datos.columns = datos.columns.str.strip()

    print(datos.groupby("quality")["alcohol"].agg(["count", "mean", "median"]).round(2))
    print("\nCorrelaciones de Pearson con la calidad:")
    correlaciones = datos.corr(numeric_only=True)["quality"].drop("quality")
    print(correlaciones.reindex(correlaciones.abs().sort_values(ascending=False).index).round(3))

    sns.set_theme(style="whitegrid")
    fig, (histograma, cajas) = plt.subplots(1, 2, figsize=(11, 4))
    sns.histplot(data=datos, x="alcohol", bins=20, ax=histograma)
    histograma.set(title="Distribución del grado de alcohol",
                   xlabel="Alcohol (%)", ylabel="Muestras")

    muestras = datos.dropna(subset=["quality", "alcohol"])
    recuentos = muestras.groupby("quality").size().sort_index()
    sns.boxplot(data=muestras, x="quality", y="alcohol",
                order=recuentos.index.tolist(), ax=cajas)
    etiquetas = [f"{calidad}\n(n={total})" for calidad, total in recuentos.items()]
    cajas.set_xticks(range(len(etiquetas)), etiquetas)
    cajas.set(title="Alcohol por puntuación de calidad",
              xlabel="Calidad y número de vinos", ylabel="Alcohol (%)")
    fig.tight_layout()
    fig.savefig("vino_alcohol_calidad.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
