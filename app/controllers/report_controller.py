"""Arma los datos necesarios para el reporte de ventas de Walmart."""

import base64
from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

from app.models.sales_data import load_sales_data, total_sales_by_store, weekly_sales_by_store


def _build_trend_chart(weekly) -> str:
    """Genera un gráfico de líneas (ventas semanales por tienda) y lo devuelve en base64."""
    fig, ax = plt.subplots(figsize=(13, 7))

    for store, store_df in weekly.groupby("Store"):
        ax.plot(store_df["Date"], store_df["Weekly_Sales"], linewidth=0.9, alpha=0.85, label=f"Tienda {store}")

    ax.set_title("Tendencia de ventas semanales por tienda", fontsize=14)
    ax.set_xlabel("Semana")
    ax.set_ylabel("Ventas semanales (USD)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=9, fontsize=6, frameon=False)
    fig.tight_layout()

    buffer = BytesIO()
    fig.savefig(buffer, format="png", dpi=150)
    plt.close(fig)
    buffer.seek(0)
    encoded = base64.b64encode(buffer.read()).decode("utf-8")
    return encoded


def build_report_context(csv_path: str | Path) -> dict:
    """Construye el contexto (datos + gráfico) que consumirá la vista del reporte."""
    df = load_sales_data(csv_path)
    weekly = weekly_sales_by_store(df)
    summary = total_sales_by_store(weekly)

    chart_base64 = _build_trend_chart(weekly)

    summary_rows = [
        {
            "store": int(row.Store),
            "total_sales": f"{row.Total_Sales:,.2f}",
            "average_weekly_sales": f"{row.Average_Weekly_Sales:,.2f}",
            "weeks_reported": int(row.Weeks_Reported),
        }
        for row in summary.itertuples(index=False)
    ]

    return {
        "chart_base64": chart_base64,
        "summary_rows": summary_rows,
        "store_count": int(weekly["Store"].nunique()),
        "week_start": weekly["Date"].min().strftime("%d-%m-%Y"),
        "week_end": weekly["Date"].max().strftime("%d-%m-%Y"),
        "total_weeks": int(weekly["Date"].nunique()),
        "grand_total_sales": f"{summary['Total_Sales'].sum():,.2f}",
    }
