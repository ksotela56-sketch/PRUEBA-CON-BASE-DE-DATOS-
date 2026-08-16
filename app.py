"""Script principal: genera reporte_ventas.html a partir de DATOS/Walmart.csv."""

import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

from app.controllers.report_controller import build_report_context

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "DATOS" / "Walmart.csv"
VIEWS_DIR = BASE_DIR / "app" / "views"
OUTPUT_PATH = BASE_DIR / "reporte_ventas.html"


def main() -> None:
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else CSV_PATH
    if not csv_path.exists():
        raise FileNotFoundError(f"No se encontró el archivo de datos: {csv_path}")

    context = build_report_context(csv_path)

    env = Environment(loader=FileSystemLoader(VIEWS_DIR))
    template = env.get_template("report_template.html")
    html = template.render(**context)

    OUTPUT_PATH.write_text(html, encoding="utf-8")
    print(f"Reporte generado en: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
