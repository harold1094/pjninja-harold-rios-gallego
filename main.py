from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn

app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# Datos simulados de Incidencias
INCIDENCIAS = [
    {"id": 1, "descripcion": "Fallo en router principal", "categoria": "red", "gravedad": 5, "estado": "abierta"},
    {"id": 2, "descripcion": "Pantalla azul PC Recepción", "categoria": "hardware", "gravedad": 4, "estado": "resuelta"},
    {"id": 3, "descripcion": "Actualización de antivirus fallida", "categoria": "software", "gravedad": 2, "estado": "abierta"},
    {"id": 4, "descripcion": "Impresora atascada", "categoria": "hardware", "gravedad": 1, "estado": "resuelta"},
    {"id": 5, "descripcion": "Lentitud en la red WiFi", "categoria": "red", "gravedad": 3, "estado": "abierta"},
    {"id": 6, "descripcion": "Servidor de correos caído", "categoria": "software", "gravedad": 5, "estado": "en_proceso"},
    {"id": 7, "descripcion": "Ratón no funciona", "categoria": "hardware", "gravedad": 1, "estado": "resuelta"},
]


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        "base.html",
        {
            "request": request,
            "contenido": "<p>Bienvenido al Sistema de Incidencias. Ve a <a href='/informe'>/informe</a> para ver el reporte.</p>",
        },
    )


@app.get("/informe", response_class=HTMLResponse)
async def informe(
    request: Request,
    categoria: Optional[str] = Query(None, description="Filtrar por categoría (red, hardware, software)"),
    min_gravedad: int = Query(1, ge=1, le=5, description="Gravedad mínima (1-5)"),
):
    # 1. Filtrado
    incidencias_filtradas = []
    for inc in INCIDENCIAS:
        # Filtro por Categoría
        if categoria and inc["categoria"] != categoria:
            continue
        # Filtro por Gravedad Mínima
        if inc["gravedad"] < min_gravedad:
            continue
        incidencias_filtradas.append(inc)

    # 2. Cálculos globales (sobre las filtradas)
    total_incidencias = len(incidencias_filtradas)
    resueltas = sum(1 for inc in incidencias_filtradas if inc["estado"] == "resuelta")
    porcentaje_resueltas = (resueltas / total_incidencias * 100) if total_incidencias > 0 else 0

    resumen = {
        "total": total_incidencias,
        "resueltas": resueltas,
        "porcentaje_resueltas": round(porcentaje_resueltas, 2),
    }

    # 3. Datos para el Gráfico (Por Categoría)
    categorias_posibles = ["red", "hardware", "software"]
    labels = categorias_posibles
    # Contamos cuántas hay de cada categoría dentro de las filtradas
    values = [sum(1 for inc in incidencias_filtradas if inc["categoria"] == cat) for cat in categorias_posibles]

    # EXTRA: Datos para segundo gráfico (Por Gravedad)
    labels_gravedad = ["Leve (1-2)", "Media (3)", "Grave (4-5)"]
    values_gravedad = [
        sum(1 for inc in incidencias_filtradas if 1 <= inc["gravedad"] <= 2),
        sum(1 for inc in incidencias_filtradas if inc["gravedad"] == 3),
        sum(1 for inc in incidencias_filtradas if inc["gravedad"] >= 4),
    ]

    return templates.TemplateResponse(
        "informe.html",
        {
            "request": request,
            "incidencias": incidencias_filtradas,
            "resumen": resumen,
            "labels": labels,  # Categorías
            "values": values,
            "labels_gravedad": labels_gravedad, # Extra
            "values_gravedad": values_gravedad, # Extra
            "filtro_categoria": categoria,
            "filtro_min_gravedad": min_gravedad,
        },
    )


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
