"""Clasifica reseñas en inglés mediante TF-IDF y regresión logística."""
import argparse
import html
import re

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    datos = pd.read_csv(parser.parse_args().csv)
    datos = datos.dropna(subset=["review", "sentiment"]).copy()
    datos["review"] = datos["review"].map(
        lambda texto: re.sub(r"<[^>]+>", " ", html.unescape(texto)).strip()
    )
    datos = datos.loc[datos["review"].ne("")].drop_duplicates(subset="review")
    muestra = datos.sample(n=min(5000, len(datos)), random_state=42)
    x_train, x_val, y_train, y_val = train_test_split(
        muestra["review"], muestra["sentiment"],
        test_size=0.20, random_state=42, stratify=muestra["sentiment"],
    )
    # El vocabulario y los pesos TF-IDF se aprenden solo del entrenamiento.
    modelo = make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), max_features=20000, min_df=2),
        LogisticRegression(max_iter=1000),
    )
    modelo.fit(x_train, y_train)
    print(f"Reseñas utilizadas: {len(muestra)}")
    print(classification_report(y_val, modelo.predict(x_val), zero_division=0))


if __name__ == "__main__":
    main()
