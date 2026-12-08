# Datos

Dataset del proyecto y su documentación.

- `WA_Fn-UseC_-Telco-Customer-Churn.csv`: Telco Customer Churn (Kaggle, BlastChar; datos de ejemplo de IBM), obtenido el 22/10/2026. 7 043 clientes y 21 columnas. Pesa menos de 25 MB, por eso se guarda aquí.
- `diccionario_datos.md`: fuente, enlace, licencia, código SHA256 y descripción de cada columna.
- `descargar_datos.py`: recupera el dataset si falta o si cambió, y comprueba su código SHA256. Se ejecuta desde la carpeta principal con `python data/descargar_datos.py`. El cuaderno 01 lo llama solo.
- `processed/`: datos limpios y particiones de entrenamiento y prueba (cuaderno 02) y segmento de cada cliente (cuaderno 04). Se crea al ejecutar los cuadernos.
