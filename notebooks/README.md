# Cuadernos

Se ejecutan de inicio a fin en Google Colab, sin pasos manuales. Orden de ejecución:

1. `01_carga_datos.ipynb`: deja el dataset en `data/` (lo descarga solo si falta), verifica el archivo (SHA256, filas, columnas y clientes únicos), resume su calidad y calcula la línea base de 26.54 %.
2. `02_comprension_preparacion.ipynb`: explora la calidad de los datos, aplica y justifica las decisiones de preparación y guarda las particiones de entrenamiento y prueba en `data/processed/`.
3. `03_modelado_clasificacion.ipynb`: primera técnica, clasificación. Compara regresión logística (sin regularizar, Ridge, Lasso y Elastic Net) con un bosque aleatorio, elige el umbral, evalúa en prueba y guarda sus tablas en `resultados/`, entre ellas las probabilidades de baja de cada cliente.
4. `04_clustering_kmeans.ipynb`: segunda técnica, segmentación con K-means (k = 6). Describe cada segmento, lo cruza con las probabilidades del cuaderno 03 y guarda los segmentos en `data/processed/04_segmentos_clientes.csv`.

## Reglas comunes

- Semilla fija `SEMILLA = 42` en la primera celda. Se usa también como `random_state` en particiones y modelos.
- Rutas relativas a la carpeta principal del repositorio.
- Cada cuaderno genera lo que le falta: el 03 ejecuta el 02 si no están los datos preparados, y el 04 ejecuta el 03 si no están las probabilidades.
