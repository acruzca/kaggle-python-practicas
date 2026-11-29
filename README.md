# Prácticas de Python con datasets de Kaggle

Cinco ejercicios de iniciación al análisis de datos y al aprendizaje automático con pandas, Matplotlib, Seaborn y scikit-learn. Puedes empezar por Titanic si ya has practicado con pandas.

## Taller para Garage

- [Titanic en 30 minutos](docs/taller-titanic.md) incluye interpretación de métricas y un reto para mejorar el modelo.
- [Procedencia de los datos](docs/datos.md) recoge los CSV incluidos y sus fuentes.
- [Clasificación de solicitudes de soporte](docs/soporte.md) aplica el método a un caso de trabajo con datos sintéticos.

## Inicio rápido con Titanic en Windows

Necesitas Python 3.10 o posterior y Git. Abre CMD en la carpeta donde quieras guardar el proyecto y ejecuta estos comandos.

```cmd
git clone https://github.com/acruzca/kaggle-python-practicas.git
cd kaggle-python-practicas
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

El CSV de Titanic está en `datos\titanic\train.csv`. Desde la raíz del proyecto, ejecuta:

```cmd
.\.venv\Scripts\python.exe .\02_titanic.py .\datos\titanic\train.csv
```

El script guarda **`titanic_exploracion.png`** en la raíz del proyecto e imprime las métricas en la terminal.

Si prefieres usar el editor, consulta [Trabajar con Visual Studio Code](#trabajar-con-visual-studio-code).

### Cómo leer el resultado

![Gráfico de Titanic con el porcentaje de supervivencia por clase y la distribución de edades según si el pasajero sobrevivió](./titanic_exploracion.png)

- **Supervivencia por clase.** Cada barra muestra qué porcentaje de los pasajeros de esa clase sobrevivió. El eje vertical va del 0 al 100 %.
- **Edad según supervivencia.** Las dos distribuciones usan los mismos intervalos de edad. Cada grupo suma el 100 % entre los pasajeros con edad registrada, lo que permite comparar su distribución aunque los tamaños de los grupos sean distintos.
- **Métricas en la terminal.** Compara la exactitud de la regresión logística con la de predecir siempre la clase mayoritaria. Ambas se calculan sobre el mismo conjunto de validación.

## Trabajar con Visual Studio Code

1. En **Archivo → Abrir carpeta**, selecciona la carpeta `kaggle-python-practicas`, donde están el README y los scripts. Si aún no tienes una copia local, clona el repositorio con el comando del inicio rápido.
2. En **Extensiones** (`Ctrl+Shift+X`), instala **Python** y **Pylance**, ambas de Microsoft.
3. Abre **Terminal → Nueva terminal**. Desde la raíz del proyecto, crea `.venv` si todavía no existe e instala las dependencias.

   **Windows (PowerShell o CMD)**

   ~~~powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ~~~

   **macOS y Linux**

   ~~~bash
   python3 -m venv .venv
   ./.venv/bin/python -m pip install -r requirements.txt
   ~~~

4. Pulsa **Ctrl+Shift+P** en Windows/Linux o **Cmd+Shift+P** en macOS. Ejecuta **Python: Seleccionar intérprete** y elige el de `.venv`. Si no aparece, usa **Introducir ruta del intérprete** y selecciona `.venv\Scripts\python.exe` en Windows o `.venv/bin/python` en macOS/Linux.
5. Los CSV incluidos están en las rutas de la tabla de prácticas. Ejecuta los scripts desde la terminal integrada y pasa la ruta al CSV como argumento. Por ejemplo, para Titanic:

   **Windows**

   ~~~powershell
   .\.venv\Scripts\python.exe .\02_titanic.py .\datos\titanic\train.csv
   ~~~

   **macOS y Linux**

   ~~~bash
   ./.venv/bin/python 02_titanic.py datos/titanic/train.csv
   ~~~

   Verás las métricas en la terminal. Puedes abrir `titanic_exploracion.png` desde el Explorador de VS Code. Los comandos usan el ejecutable de `.venv` directamente, así que puedes ejecutarlos aunque PowerShell bloquee la activación del entorno.

### Si Pylance subraya los imports en amarillo

Comprueba que VS Code tiene seleccionado el intérprete de `.venv`. En la terminal, verifica las dependencias con ese mismo Python:

~~~powershell
.\.venv\Scripts\python.exe -c "import matplotlib.pyplot, pandas, seaborn, sklearn; print('Dependencias OK')"
~~~

En macOS/Linux, sustituye `.\.venv\Scripts\python.exe` por `./.venv/bin/python`. Si falta un módulo, vuelve a ejecutar el comando de instalación del paso 3. Si aparece **Dependencias OK** y el aviso persiste, ejecuta **Developer: Reload Window** desde la paleta de comandos.

## Preparación para las demás prácticas

Con Python 3.10 o posterior, abre una terminal en la raíz del repositorio y ejecuta:

```bash
python -m venv .venv
```

Activa el entorno con `.venv\Scripts\Activate.ps1` en PowerShell o `source .venv/bin/activate` en macOS/Linux. Después instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

Los CSV incluidos se encuentran en las rutas de la tabla. Si trabajas con una copia que solo contiene el código, descarga y descomprime cada CSV desde su enlace de origen. Titanic y House Prices tienen sendos `train.csv`, así que usa subcarpetas distintas.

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

## Comprobación automática

[GitHub Actions](https://github.com/acruzca/kaggle-python-practicas/actions/workflows/practicas.yml) ejecuta los cinco scripts con CSV sintéticos y verifica las salidas de terminal y los tres PNG. Para repetir la comprobación localmente con el entorno virtual activo:

~~~bash
python -m unittest discover -s tests -v
~~~