# Prácticas de Python con datasets de Kaggle

Cinco ejercicios de iniciación al análisis de datos y al aprendizaje automático con pandas, Matplotlib, Seaborn y scikit-learn. Puedes empezar por Titanic si ya has practicado con pandas.

## Preparación

Con Python 3.10 o posterior, abre una terminal en la raíz del repositorio y ejecuta:

```bash
python -m venv .venv
```

Activa el entorno con `.venv\Scripts\Activate.ps1` en PowerShell o `source .venv/bin/activate` en macOS/Linux. Después instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

Descarga y descomprime los CSV desde Kaggle. Guarda cada fichero en la ruta del ejemplo. Titanic y House Prices tienen sendos `train.csv`, así que usa subcarpetas distintas.

| Práctica | Dataset | CSV local | Resultado |
| --- | --- | --- | --- |
| Iris | [Iris Species](https://www.kaggle.com/datasets/uciml/iris) | `datos/iris/Iris.csv` | Clasificación KNN y gráfico de pétalos |
| Titanic | [Titanic](https://www.kaggle.com/competitions/titanic/data) | `datos/titanic/train.csv` | Supervivencia por clase, distribución de edades por desenlace y comparación con la clase mayoritaria |
| Vino tinto | [Red Wine Quality](https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-al-2009) | `datos/vino/winequality-red.csv` | Estadísticas, correlaciones y distribución del alcohol por calidad con recuentos |
| Viviendas | [House Prices](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data) | `datos/casas/train.csv` | Regresión y error absoluto medio en dólares |
| Reseñas | [IMDB Movie Reviews](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews) | `datos/imdb/IMDB Dataset.csv` | Análisis de sentimientos sobre hasta 5.000 reseñas |

## Ejecutar los ejercicios

```bash
python 01_iris.py datos/iris/Iris.csv
python 02_titanic.py datos/titanic/train.csv
python 03_red_wine.py datos/vino/winequality-red.csv
python 04_house_prices.py datos/casas/train.csv
python 05_imdb.py "datos/imdb/IMDB Dataset.csv"
```

Los ejercicios imprimen resultados en la terminal y, cuando corresponde, guardan los gráficos PNG en el directorio de ejecución. Los modelos usan el 80 % de los datos para entrenar y el 20 % para validar. La evaluación de House Prices usa el MAE en dólares para facilitar la interpretación en esta práctica local.

Los datos se descargan por separado desde Kaggle.
