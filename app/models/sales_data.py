"""Carga y procesamiento del archivo de ventas de Walmart."""

from pathlib import Path

import pandas as pd

# Columnas esperadas en el CSV de origen (ver DATOS/Walmart.csv):
# Store, Date, Weekly_Sales, Holiday_Flag, Temperature, Fuel_Price, CPI, Unemployment
DATE_FORMAT = "%d-%m-%Y"


def load_sales_data(csv_path: str | Path) -> pd.DataFrame:
    """Carga el CSV de ventas y normaliza tipos de datos."""
    df = pd.read_csv(csv_path)
    df["Date"] = pd.to_datetime(df["Date"], format=DATE_FORMAT)
    df["Store"] = df["Store"].astype(int)
    return df


def weekly_sales_by_store(df: pd.DataFrame) -> pd.DataFrame:
    """Agrupa las ventas por tienda y por semana (fecha) a lo largo del histórico.

    Cada fila del CSV ya representa una semana por tienda, pero se agrupa
    explícitamente por si existieran registros duplicados para una misma
    tienda/semana, sumando sus ventas.
    """
    weekly = (
        df.groupby(["Store", "Date"], as_index=False)["Weekly_Sales"]
        .sum()
        .sort_values(["Store", "Date"])
        .reset_index(drop=True)
    )
    return weekly


def total_sales_by_store(weekly: pd.DataFrame) -> pd.DataFrame:
    """Calcula el total y promedio de ventas por tienda a partir del detalle semanal."""
    summary = (
        weekly.groupby("Store", as_index=False)["Weekly_Sales"]
        .agg(Total_Sales="sum", Average_Weekly_Sales="mean", Weeks_Reported="count")
        .sort_values("Total_Sales", ascending=False)
        .reset_index(drop=True)
    )
    return summary
