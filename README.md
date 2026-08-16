# Reporte de Ventas Walmart

Aplicativo con arquitectura MVC que analiza el histórico de ventas semanales de
Walmart (`DATOS/Walmart.csv`) y genera un reporte HTML autocontenido con:

- Un gráfico de líneas con la tendencia de ventas semanales por tienda.
- Una tabla resumen con el total, promedio semanal y semanas reportadas por tienda.

## Estructura del proyecto

```
app/
  models/
    sales_data.py         # Carga del CSV y agrupación de ventas por tienda/semana
  controllers/
    report_controller.py  # Arma el contexto del reporte (datos + gráfico en base64)
  views/
    report_template.html  # Template Jinja2 del reporte
app.py                    # Script principal: genera reporte_ventas.html
DATOS/
  Walmart.csv             # Datos de origen (Store, Date, Weekly_Sales, ...)
```

### Datos de origen

El CSV contiene una fila por tienda y semana, con las columnas:

`Store, Date, Weekly_Sales, Holiday_Flag, Temperature, Fuel_Price, CPI, Unemployment`

- 45 tiendas, 143 semanas por tienda (fechas en formato `DD-MM-YYYY`).

## Requisitos

- [uv](https://docs.astral.sh/uv/) para gestionar dependencias y el entorno virtual.

## Cómo regenerar el reporte

Desde la raíz del proyecto:

```bash
uv run app.py
```

Esto instala automáticamente las dependencias (si hace falta) y genera el
archivo `reporte_ventas.html` en la raíz del proyecto. Abrir ese archivo con
cualquier navegador para ver el reporte (el gráfico va embebido como imagen
base64, por lo que el HTML no depende de archivos externos).

Opcionalmente se puede indicar otra ruta de CSV con la misma estructura:

```bash
uv run app.py ruta/a/otro_archivo.csv
```

## Dependencias

Gestionadas con `uv` (ver `pyproject.toml` / `uv.lock`):

- `pandas` — carga y agrupación de datos.
- `matplotlib` — generación del gráfico de tendencia.
- `jinja2` — renderizado del template HTML del reporte.
