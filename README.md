# Informe de Incidencias

Aplicación web para la gestión y visualización de reportes de incidencias tecnológicas, desarrollada con **FastAPI** y **Jinja2**.

## Descripción
Este proyecto permite visualizar un listado de incidencias con capacidad de filtrado y estadísticas en tiempo real.

## Características
- **Listado de Incidencias**: Vista detallada con ID, descripción, categoría, gravedad y estado.
- **Filtros**:
  - Por **Categoría** (Red, Hardware, Software).
  - Por **Gravedad Mínima** (1-5).
- **Estadísticas**:
  - Total de incidencias y porcentaje de resolución.
  - Gráfico de distribución por categorías.
  - Gráfico de distribución por gravedad (Doughnut Chart).
- **Visualización**:
  - Resaltado visual para incidencias graves.

## Instalación y Uso

1. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

2. Ejecutar la aplicación:
   ```bash
   python main.py
   ```

3. Abrir en el navegador:
   - Inicio: `http://localhost:8000`
   - Informe: `http://localhost:8000/informe`

## Captura de Pantalla
![Informe de Incidencias](captura_filtro.png)

## Documentación
Para más detalles sobre la implementación, consultar [MEMORIA.md](MEMORIA.md).
