# Prácticas de Python con datasets de Kaggle

Cinco ejercicios de iniciación al análisis de datos y al aprendizaje automático con pandas, Matplotlib, Seaborn y scikit-learn. Puedes empezar por Titanic si ya has practicado con pandas.

## Inicio rápido con Titanic en Windows

Necesitas Python 3.10 o posterior y Git. Abre CMD en la carpeta donde quieras guardar el proyecto y ejecuta estos comandos.

```cmd
git clone https://github.com/acruzca/kaggle-python-practicas.git
cd kaggle-python-practicas
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
mkdir datos\titanic
```

Descarga y descomprime `train.csv` de [Titanic en Kaggle](https://www.kaggle.com/competitions/titanic/data). Guárdalo como `datos\titanic\train.csv` dentro del proyecto. Después ejecuta:

```cmd
.\.venv\Scripts\python.exe .\02_titanic.py .\datos\titanic\train.csv
```

El script guarda **`titanic_exploracion.png`** en la raíz del proyecto e imprime las métricas en la terminal.

**En VS Code**, abre la carpeta del proyecto y pulsa **Ctrl + Shift + P → Python: Seleccionar intérprete**. Selecciona `.venv\Scripts\python.exe`. Si Pylance subraya los imports en amarillo, comprueba que el intérprete seleccionado sea ese mismo y que la instalación de dependencias haya terminado correctamente.

### Cómo leer el resultado

![Gráfico de Titanic con el porcentaje de supervivencia por clase y la distribución de edades según si el pasajero sobrevivió](./titanic_exploracion.png)

- **Supervivencia por clase.** Cada barra muestra qué porcentaje de los pasajeros de esa clase sobrevivió. El eje vertical va del 0 al 100 %.
- **Edad según supervivencia.** Las dos distribuciones usan los mismos intervalos de edad. Cada grupo suma el 100 % entre los pasajeros con edad registrada, lo que permite comparar su distribución aunque los tamaños de los grupos sean distintos.
- **Métricas en la terminal.** Compara la exactitud de la regresión logística con la de predecir siempre la clase mayoritaria. Ambas se calculan sobre el mismo conjunto de validación.

## Preparación para las demás prácticas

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
| Iris | [Iris Species](https://www.kaggle.com/datasets/uciml/iris) | `datos/iris/Iris.csv` | Informe de clasificación en terminal y `iris_petalo.png` |
| Titanic | [Titanic](https://www.kaggle.com/competitions/titanic/data) | `datos/titanic/train.csv` | Exactitud e informe de clasificación en terminal y `titanic_exploracion.png` |
| Vino tinto | [Red Wine Quality](https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-al-2009) | `datos/vino/winequality-red.csv` | Estadísticas y correlaciones en terminal y `vino_alcohol_calidad.png` |
| Viviendas | [House Prices](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data) | `datos/casas/train.csv` | Error absoluto medio en dólares en terminal |
| Reseñas | [IMDB Movie Reviews](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews) | `datos/imdb/IMDB Dataset.csv` | Informe de clasificación en terminal sobre hasta 5.000 reseñas |

## Ejecutar los ejercicios

Ejecuta estos comandos desde la raíz del proyecto con el entorno virtual activo. En Windows también puedes sustituir `python` por `.\.venv\Scripts\python.exe`.

```bash
python 01_iris.py datos/iris/Iris.csv
python 02_titanic.py datos/titanic/train.csv
python 03_red_wine.py datos/vino/winequality-red.csv
python 04_house_prices.py datos/casas/train.csv
python 05_imdb.py "datos/imdb/IMDB Dataset.csv"
```

Los ejercicios imprimen resultados en la terminal y, cuando corresponde, guardan los gráficos PNG en el directorio de ejecución. Los modelos usan el 80 % de los datos para entrenar y el 20 % para validar. La evaluación de House Prices usa el MAE en dólares para facilitar la interpretación en esta práctica local.

Los datos se descargan por separado desde Kaggle.
