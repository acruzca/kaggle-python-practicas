# Taller Titanic en 30 minutos

**Objetivo.** Entrenar un modelo de clasificación, compararlo con una referencia sencilla y explicar sus resultados. Necesitas Python y la carpeta del proyecto abierta en VS Code. Sigue el [inicio rápido](../README.md#inicio-rápido-con-titanic-en-windows) para preparar el entorno.

## 1. Ejecutar la práctica (5 minutos)

Desde la raíz del repositorio, con el entorno virtual activo:

~~~bash
python 02_titanic.py datos/titanic/train.csv
~~~

Abre el PNG generado y guarda las dos exactitudes de la terminal para compararlas al final.

## 2. Entender qué aprende el modelo (10 minutos)

| Columna | Papel | Tratamiento |
| --- | --- | --- |
| `Survived` | Etiqueta. 1 indica que sobrevivió y 0 que no. | Se usa para entrenar y evaluar. |
| `Age` | Edad en años. | Las edades ausentes se rellenan con la mediana del entrenamiento y luego se aplica escalado. |
| `Sex`, `Pclass` | Categorías registradas y clase del billete. | Se rellenan los valores ausentes con la categoría más frecuente del entrenamiento y se codifican como indicadores. |

El script reserva el 20 % para validación, con semilla 42 y una proporción de supervivencia similar a la del conjunto completo. La imputación y el resto del preprocesado se ajustan solo con el 80 % de entrenamiento. La referencia predice para todos la clase más frecuente en ese mismo conjunto de entrenamiento.

## 3. Interpretar los resultados (5 minutos)

El [gráfico del README](../README.md#cómo-leer-el-resultado) muestra la supervivencia observada por clase y las edades registradas en cada grupo. Compara los dos perfiles de edad recordando que cada distribución suma el 100 % dentro de su grupo. Las diferencias observadas describen este conjunto y por sí solas no establecen causalidad.

En la terminal, resta la exactitud de la referencia a la del modelo y expresa la diferencia en puntos porcentuales. Revisa también el *recall* de la clase 1, que indica qué proporción de los supervivientes reales identificó el modelo.

## 4. Reto con la tarifa (10 minutos)

1. Añade `Fare` a las columnas de entrada junto a `Age`, `Sex` y `Pclass`.
2. En el transformador de columnas, incorpora `Fare` a la lista de columnas numéricas que reciben imputación por mediana y escalado. Mantén la misma partición y semilla.
3. Ejecuta de nuevo y completa la tabla. Si una métrica mejora y otra empeora, indica cuál priorizarías y por qué.

| Variante | Exactitud en validación | Recall de supervivientes |
| --- | --- | --- |
| Modelo inicial | | |
| Modelo con `Fare` | | |

[Aplicación a la clasificación de solicitudes de soporte](soporte.md)
