# Análisis Estadístico de Hábitos Saludables en Universitarios

Este repositorio contiene la entrega final para el **Proyecto de Inferencia Estadística**. Se aborda una investigación basada en el **método científico** para analizar cómo los hábitos de sueño, alimentación y actividad física impactan el rendimiento académico de los jóvenes universitarios.

## Estructura del Proyecto

*   `habitos_saludables_estudiantes.csv`: Dataset simulado ($N = 200$) utilizado como base poblacional del estudio.
*   `main.py`: Script principal de Python que contiene el desarrollo interactivo de las **6 lecciones** del módulo, integrando el código estadístico, extracción de gráficos a `.png` y redacción de conclusiones estadísticamente con comandos print().
*   Gráficos estáticos: Al ejecutar el script se generarán imágenes visuales en el directorio de trabajo (ej. `L3 distribuciones.png` y `L4 tlc.png`).

## Diccionario de Datos

El dataset `habitos_saludables_estudiantes.csv` contiene la información simulada que recae sobre las siguientes variables clave recolectadas:

| Variable | Tipo | Descripción |
| :--- | :--- | :--- |
| **Edad** | Cuantitativa Continua | Edad del estudiante al momento de la recolección, en rango universitario (18-27 años). |
| **Genero** | Cualitativa Nominal | Género auto-reportado (Femenino, Masculino). |
| **Horas_Sueno_Diario** | Cuantitativa Continua | Promedio diario continuo de sueño en horas. (Modelada probabilísticamente como Normal) |
| **Calidad_Sueno** | Cualitativa Ordinal | Métrica subjetiva sobre el descanso (Mala, Regular, Buena, Excelente). |
| **Comidas_Salud_Semana** | Cuantitativa Discreta | Número de días/veces a la semana que el estudiante tiene ingestas ricas en frutas/verduras. (Modelo Poisson) |
| **Horas_Actividad_Fisica_Semana** | Cuantitativa Continua | Horas que el estudiante dedica a actividades deportivas o físicas en la semana. (Modelo Exponencial) |
| **Promedio_Academico** | Cuantitativa Continua | Nota global del estudiante en una escala del 1.0 (mínimo) al 7.0 (máximo). |

## Cómo ejecutar y revisar (Lecciones)

Dentro de `main.py` encontrará un paso a paso secuencial que, al ejecutar el comando `python main.py`, imprime los resultados y gráficas que cubren:

1.  **Lección 1**: Formulación de $H_0$ y $H_1$, enfoque exploratorio del problema y definición de variables y tipo de estudio.
2.  **Lección 2**: Extracción de muestra aleatoria simple y cálculos de probabilidades conjuntas y excluyentes de eventos estadísticos.
3.  **Lección 3**: Pruebas de bondad teóricas, graficando las subvariables bajo preceptos de distribuciones de Poisson, Exponencial y de Normal.
4.  **Lección 4**: Simulación computacional intensiva de un Teorema del Límite Central (TLC) extrayendo más de 1000 medias.
5.  **Lección 5**: Inferencia paramétrica calculando Intervalos de Confianza estandarizados al 90%, 95% y 99% para el promedio.
6.  **Lección 6**: Ejecución del test paramétrico T-Student y extracción del $p$-valor contra una región de rechazo de $0.05$ para validar o rechazar $H_0$.

## Principales Conclusiones 
*(Extraídas del script interactivo)*
*   Se confirmó bajo Inferencia Estadística que la calidad y horas de **sueño** influyen positivamente dentro del diferencial del promedio general. 
*   **Recomendación**: La unida de salud universitaria deberá priorizar campañas que enfoquen concientización sobre la importancia de periodos ininterrumpidos de sueño ($\geq 7$ horas).
