"""Estima el precio de venta y mide el error medio en dólares."""
import argparse

import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="Ruta al train.csv de House Prices")
    datos = pd.read_csv(parser.parse_args().csv)
    x = datos[["GrLivArea", "OverallQual", "YearBuilt", "GarageCars"]]
    y = datos["SalePrice"]
    x_train, x_val, y_train, y_val = train_test_split(
        x, y, test_size=0.20, random_state=42
    )
    base = DummyRegressor(strategy="median").fit(x_train, y_train)
    modelo = make_pipeline(SimpleImputer(strategy="median"), LinearRegression())
    modelo.fit(x_train, y_train)
    error_base = mean_absolute_error(y_val, base.predict(x_val))
    error_modelo = mean_absolute_error(y_val, modelo.predict(x_val))
    print(f"MAE al predecir siempre la mediana: {error_base:,.2f} USD")
    print(f"MAE de la regresión lineal: {error_modelo:,.2f} USD")


if __name__ == "__main__":
    main()
