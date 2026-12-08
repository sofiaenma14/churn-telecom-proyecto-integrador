# Predicción de churn en telecomunicaciones

Proyecto integrador · Herramientas para la Ciencia de Datos · UPC

**Estado:** Hito 2 (sustentación final)

## Integrantes

- Patricio Rodriguez Delgado
- Romina Enriquez Martinez
- Anais Huayhuapuma De la cruz

## Problema de negocio

Una empresa de telecomunicaciones pierde cada mes a parte de sus clientes y
reparte su presupuesto de retención sin saber quién está por irse. El análisis
busca decidir a qué clientes ofrecerles una promoción, empezando por los de
mayor riesgo de darse de baja.

- **Pregunta analítica:** ¿qué clientes tienen más probabilidad de darse de baja?
- **Decisión que habilita:** a qué clientes contactar primero en la campaña de retención.
- **Unidad de análisis:** un cliente por fila.
- **Variable objetivo:** `Churn` (sí / no).
- **KPI:** tasa de fuga = clientes que se dieron de baja / total de clientes × 100.
  Línea base: 26.54 % (1 869 de 7 043 clientes). Meta de referencia del equipo: 21.23 %.

## Cuadernos (ejecutar en este orden)

| Orden | Cuaderno | Qué hace | Abrir |
| --- | --- | --- | --- |
| 1 | `notebooks/01_carga_datos.ipynb` | Descarga (si falta) y verifica el dataset, resume su calidad y calcula la línea base | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sofiaenma14/churn-telecom-proyecto-integrador/blob/main/notebooks/01_carga_datos.ipynb) |
| 2 | `notebooks/02_comprension_preparacion.ipynb` | Calidad, decisiones de preparación y particiones de entrenamiento y prueba | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sofiaenma14/churn-telecom-proyecto-integrador/blob/main/notebooks/02_comprension_preparacion.ipynb) |
| 3 | `notebooks/03_modelado_clasificacion.ipynb` | Primera técnica: clasificación con regresión logística (y bosque aleatorio como comparación). Da la probabilidad de baja de cada cliente | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sofiaenma14/churn-telecom-proyecto-integrador/blob/main/notebooks/03_modelado_clasificacion.ipynb) |
| 4 | `notebooks/04_clustering_kmeans.ipynb` | Segunda técnica: segmentación con K-means. Agrupa a los clientes por consumo, plan y antigüedad | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sofiaenma14/churn-telecom-proyecto-integrador/blob/main/notebooks/04_clustering_kmeans.ipynb) |

Cada cuaderno se puede abrir solo en Colab: descarga el repositorio por su cuenta
y se ejecuta de inicio a fin con *Entorno de ejecución → Ejecutar todas*, sin
pasos manuales. Si a un cuaderno le faltan los archivos de uno anterior, los
genera solo: el 03 ejecuta el 02 y el 04 ejecuta el 03.

## Documentos del proyecto

Hito 2:

- [Informe ejecutivo](informes/Informe_final_Hito_2.docx)
- [Presentación de sustentación](informes/Sustentacion_Hito2.pdf)

Hito 1:

- [Ficha CRISP-DM](informes/Ficha_Proyecto_CRISP-DM_Hito1.docx)
- [Canvas del proyecto de datos](informes/Canvas_Proyecto_Datos_Hito1.docx)
- [Plan de modelado](informes/Plan%20de%20modelado.docx)
- [Presentación del avance (PDF)](informes/Hito1_Avance_Proyecto_Integrador.pdf)

## Resultados principales

Todas las cifras son del grupo de prueba (1 409 clientes que los modelos no vieron al entrenar).

- **Regresión logística (cuaderno 03):** ROC-AUC 0.841 y PR-AUC 0.635 (línea base 0.265).
  Contactando solo al 20 % de clientes con más riesgo se captura el 50.0 % de las bajas,
  2.5 veces más que llamando al azar.
- **K-means (cuaderno 04):** 6 segmentos (silueta 0.39). Los segmentos 1 (fibra, contrato
  mes a mes) y 2 (DSL, clientes recientes) reúnen el 46.5 % de los clientes y el 79.1 % de las bajas.
- **KPI:** la meta de referencia (21.23 de cada 100) solo se alcanza si la promoción retiene
  a la mitad de las bajas contactadas. Ese porcentaje es un supuesto y debe medirse con un piloto.

## Datos

- **Fuente:** Telco Customer Churn (Kaggle, BlastChar), datos de ejemplo de IBM —
  https://www.kaggle.com/datasets/blastchar/telco-customer-churn
- **Fecha de obtención:** 22/10/2026
- **Contenido:** 7 043 clientes y 21 columnas (servicios contratados, tipo de
  contrato, cargos, meses de antigüedad y si se dio de baja).
- **Periodo:** los datos son una foto de un solo momento, sin fechas.
- **Peso:** 977 501 bytes (menos de 25 MB), por eso el archivo está en `data/`.
- **Diccionario de datos:** [data/diccionario_datos.md](data/diccionario_datos.md)

### Script de descarga

Si el archivo no está en `data/` o cambió, se recupera con:

```bash
python data/descargar_datos.py
```

El script revisa primero el archivo que ya existe. Si falta, lo descarga de una
copia pública y comprueba que su código SHA256 sea el mismo del original de
Kaggle (`88be4b93…1358a`). El cuaderno 01 lo ejecuta solo, así que en Colab no
hace falta correrlo a mano.

## Reproducibilidad

- **Semilla fija:** `SEMILLA = 42`, declarada en la primera celda de cada
  cuaderno y usada como `random_state` en la partición, la validación cruzada
  y los modelos.
- **Rutas relativas:** todo parte de la carpeta principal del repositorio
  (`data/...`, `figuras/...`). Ningún cuaderno usa rutas de una computadora en
  particular.
- **Datos verificados:** cada cuaderno comprueba el código SHA256 y el tamaño del
  dataset antes de usarlo.
- **Archivos generados:** `data/processed/` (cuadernos 02 y 04), `resultados/`
  (tablas del cuaderno 03) y `figuras/` se crean al ejecutar los cuadernos.

## Estructura del repositorio

| Carpeta | Contenido |
| --- | --- |
| `data/` | Dataset, diccionario de datos y script de descarga |
| `notebooks/` | Cuadernos ejecutables en Google Colab |
| `resultados/` | Tablas de resultados del cuaderno 03 (métricas, lift, equidad, escenario del KPI y probabilidades por cliente) |
| `figuras/` | Gráficos que generan los cuadernos |
| `informes/` | Ficha CRISP-DM, canvas, plan de modelado, informe ejecutivo y presentaciones |
