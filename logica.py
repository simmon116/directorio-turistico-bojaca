"""Reglas de negocio del Directorio Turístico de Bojacá, sin pantalla."""
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "datos" / "directorio_turistico_bojaca.csv"


def cargar_sitios(ruta=DATOS):
    """Lee el directorio turístico y limpia espacios en columnas clave."""
    df = pd.read_csv(ruta)
    for col in ["Clasificación de bien", "área territorial", "tipo particular o publico", "Institucion"]:
        df[col] = df[col].astype(str).str.strip()
    return df


def clasificaciones(df):
    """Lista ordenada de clasificaciones de bienes turísticos."""
    return sorted(df["Clasificación de bien"].dropna().unique())


def areas_territoriales(df):
    """Opciones de filtro por área territorial."""
    return ["Todas"] + sorted(df["área territorial"].dropna().unique())


def filtrar_sitios(df, clasificacion, area="Todas"):
    """Filtra sitios por clasificación y opcionalmente por área territorial."""
    resultado = df[df["Clasificación de bien"] == clasificacion]
    if area != "Todas":
        resultado = resultado[resultado["área territorial"] == area]
    return resultado


def resumen_publico_privado(df_filtrado):
    """Cuenta cuántos sitios son públicos y cuántos privados en la selección."""
    conteo = df_filtrado["tipo particular o publico"].value_counts()
    return int(conteo.get("PUBLICO", 0)), int(conteo.get("PRIVADO", 0))
