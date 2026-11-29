"""Comprobaciones de ejecución con CSV sintéticos."""
import csv
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
FILAS = range(60)

CASOS = [
    ("01_iris.py", ["SepalLengthCm", "SepalWidthCm", "PetalLengthCm",
                    "PetalWidthCm", "Species"],
     [(5 + i % 3, 3, 1 + i % 3, 0.2 + i % 3, ("setosa", "versicolor", "virginica")[i % 3])
      for i in FILAS], "accuracy", "iris_petalo.png"),
    ("02_titanic.py", ["Age", "Sex", "Pclass", "Survived"],
     [(None if i % 5 == 0 else 10 + i, ("male", "female")[i % 2],
       1 + i % 3, i % 2) for i in FILAS],
     "Exactitud de la regresión logística", "titanic_exploracion.png"),
    ("03_red_wine.py", ["quality", "alcohol", "pH"],
     [(4 + i % 4, 9 + i / 20, 3 + (i % 10) / 10) for i in FILAS],
     "Correlaciones de Pearson", "vino_alcohol_calidad.png"),
    ("04_house_prices.py", ["GrLivArea", "OverallQual", "YearBuilt", "GarageCars", "SalePrice"],
     [(650 + i * 15, 3 + i % 7, 1950 + i, i % 3, 50000 + i * 1200)
      for i in FILAS], "MAE de la regresión lineal", None),
    ("05_imdb.py", ["review", "sentiment"],
     [(f"Terrible movie with boring scenes {i}" if i % 2 == 0
       else f"Wonderful movie with great acting {i}",
       ("negative", "positive")[i % 2]) for i in FILAS],
     "Reseñas utilizadas: 60", None),
]


class PracticasTest(unittest.TestCase):
    def test_ejecucion_de_los_cinco_scripts(self):
        for script, columnas, filas, salida, grafico in CASOS:
            with self.subTest(script=script), TemporaryDirectory() as directorio:
                carpeta = Path(directorio)
                entrada = carpeta / "entrada.csv"
                with entrada.open("w", newline="", encoding="utf-8") as archivo:
                    escritor = csv.writer(
                        archivo, delimiter=";" if script == "03_red_wine.py" else ","
                    )
                    escritor.writerow(columnas)
                    escritor.writerows(filas)
                proceso = subprocess.run(
                    [sys.executable, str(ROOT / script), str(entrada)],
                    cwd=carpeta, capture_output=True, encoding="utf-8", timeout=60,
                    env={**os.environ, "MPLBACKEND": "Agg", "PYTHONIOENCODING": "utf-8"},
                )
                self.assertEqual(proceso.returncode, 0, proceso.stderr)
                self.assertIn(salida, proceso.stdout)
                esperados = {grafico} if grafico else set()
                self.assertEqual({png.name for png in carpeta.glob("*.png")}, esperados)
                if grafico:
                    with (carpeta / grafico).open("rb") as imagen:
                        self.assertEqual(imagen.read(8), b"\x89PNG\r\n\x1a\n")


if __name__ == "__main__":
    unittest.main()
