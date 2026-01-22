# Memoria: Informe Web de Incidencias con FastAPI y Jinja2

## 1. Estructura del Informe
La aplicación se ha estructurado utilizando **FastAPI** para el backend y **Jinja2** para el motor de plantillas.
- `main.py`: Contiene la lógica del servidor, la lista de incidencias simulada y las funciones de filtrado.
- `templates/base.html`: Plantilla base con la estructura común (HTML, head, estilos CSS).
- `templates/informe.html`: Plantilla específica que extiende de la base y muestra el contenido dinámico.

## 2. Filtros Implementados
Se han implementado dos tipos de filtros en la ruta `/informe` mediante parámetros GET:
- **Categoría (`categoria`)**: Permite seleccionar incidencias de tipo `red`, `hardware` o `software`.
- **Gravedad Mínima (`min_gravedad`)**: Permite ocultar incidencias con una gravedad inferior a la seleccionada (rango 1 a 5).

## 3. Cálculos de Totales
En el backend (`main.py`) se calculan las siguientes estadísticas en tiempo real basándose en las incidencias filtradas:
- **Total de Incidencias**: Conteo de elementos tras aplicar filtros.
- **Resueltas**: Conteo de incidencias cuyo estado es 'resuelta'.
- **Porcentaje de Resolución**: `(Resueltas / Total) * 100`.

## 4. Modificación de la Plantilla (Requisito Extra)
Para cumplir con el requisito de modificación de plantilla, se han realizado dos mejoras visuales además de la estructura base:

1.  **Segundo Gráfico (Doughnut Chart)**: Se ha añadido un gráfico circular extra utilizando Chart.js para visualizar las incidencias agrupadas por tramos de gravedad (Leve, Media, Grave). Esto permite un análisis visual rápido de la criticidad de los problemas.
2.  **Visualización Condicional de Gravedad**: En la tabla, las incidencias con gravedad alta (4 o 5) se destacan visualmente con texto en **negrita y color rojo** para llamar la atención del operador.
