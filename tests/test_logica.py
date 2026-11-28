"""Pruebas unitarias y cifra de control por otro camino."""
import csv
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent))
from logica import (  # noqa: E402
    DATOS,
    areas_territoriales,
    cargar_sitios,
    clasificaciones,
    filtrar_sitios,
    resumen_publico_privado,
)

MUESTRA = pd.DataFrame({
    "Institucion": ["Biblioteca", "Restaurante A", "Mirador"],
    "Clasificación de bien": ["Patrimonio Cultural Material", "RESTAURANTE", "Patrimonio Cultural Material"],
    "área territorial": ["URBANA", "URBANA", "RURAL"],
    "tipo particular o publico": ["PUBLICO", "PRIVADO", "PUBLICO"],
})


def test_clasificaciones_y_areas():
    assert clasificaciones(MUESTRA) == ["Patrimonio Cultural Material", "RESTAURANTE"]
    assert areas_territoriales(MUESTRA) == ["Todas", "RURAL", "URBANA"]


def test_resumen_publico_privado():
    pub, priv = resumen_publico_privado(MUESTRA)
    assert pub == 2 and priv == 1


def test_cifra_de_control_por_otro_camino():
    """Recalcula sin pandas (con csv.DictReader) Patrimonio Cultural Material en área URBANA."""
    with open(DATOS, encoding="utf-8", newline="") as f:
        esperados = [
            fila
            for fila in csv.DictReader(f)
            if fila["Clasificación de bien"].strip() == "Patrimonio Cultural Material"
            and fila["área territorial"].strip() == "URBANA"
        ]
    df = cargar_sitios()
    filtrados = filtrar_sitios(df, "Patrimonio Cultural Material", "URBANA")
    assert len(filtrados) == len(esperados) == 15
