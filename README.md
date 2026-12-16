# Gestión de inventario — Proyecto Práctico Git & GitHub

Creación de primer proyecto de Data Science, de gestión de inventario de una librería

## Estructura

```text
mi-primer-proyecto-ds/
├── README.md
├── .gitignore
├── requirements.txt
├── .github/workflows/ci.yml   # CI automático en cada Pull Request
├── data/sample.csv    # Muestra pequeña con filas sucias a propósito
├── notebooks/01_eda.ipynb
├── src/
│   ├── limpieza.py
│   └── metricas.py
└── tests/test_metricas.py     # Tests sin dependencias externas (unittest)
```

## Datos utilizados

csv con datos sobre títulos, autores, precio y categoría de los libros en stock

## Resultados principales

| Función | Para qué sirve |
| --- | --- |
| max_price_book | Calcula el precio máximo entre los productos en stock |
| value_store | Calcula el valor total de los productos en stock |

## Cómo ejecutar

```bash
python3 src/limpieza.py
python3 src/metricas.py
python3 -m unittest discover -s tests -v
```
