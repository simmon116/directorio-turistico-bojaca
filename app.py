"""App web Solara: Directorio Turístico y Cultural de Bojacá, Cundinamarca."""
import os

import solara

from logica import (
    areas_territoriales,
    cargar_sitios,
    clasificaciones,
    filtrar_sitios,
    resumen_publico_privado,
)

NOMBRE = os.environ.get("NOMBRE_APP", "Directorio Turístico de Bojacá")
CLAVE_ADMIN = os.environ.get("CLAVE_ADMIN", "")

NECESIDAD = (
    "**¿Para quién es y qué resuelve?** Para turistas, visitantes y gestores culturales que planean "
    "recorrer Bojacá (Cundinamarca): permite consultar y filtrar los sitios turísticos, gastronómicos "
    "y patrimoniales del municipio según su clasificación y ubicación urbana o rural."
)

FUENTE = (
    "**Fuente de datos abiertos:** [Directorio Turístico Bojacá - Cundinamarca](https://www.datos.gov.co), "
    "Alcaldía Municipal de Bojacá, portal Datos Abiertos Colombia (Licencia CC BY-SA 4.0)."
)

sitios = cargar_sitios()
lista_clasificaciones = clasificaciones(sitios)
clasificacion = solara.reactive(
    "Patrimonio Cultural Material" if "Patrimonio Cultural Material" in lista_clasificaciones else lista_clasificaciones[0]
)
area = solara.reactive("Todas")
clave = solara.reactive("")

COLUMNAS_PUBLICAS = [
    "Institucion",
    "Clasificación de bien",
    "área territorial",
    "direccion",
    "barrio o vereda",
    "tipo particular o publico",
]

COLUMNAS_ADMIN = COLUMNAS_PUBLICAS + ["telefono", "correo electronico"]


@solara.component
def Page():
    solara.Title(NOMBRE)
    solara.Markdown(f"# {NOMBRE}\n\n{NECESIDAD}")

    with solara.Row():
        solara.Select(label="Clasificación de bien", value=clasificacion, values=lista_clasificaciones)
        solara.Select(label="Área territorial", value=area, values=areas_territoriales(sitios))

    filtrados = filtrar_sitios(sitios, clasificacion.value, area.value)
    publicos, privados = resumen_publico_privado(filtrados)

    solara.Markdown(
        f"**Resultados encontrados:** {len(filtrados)} sitios "
        f"({publicos} públicos · {privados} privados)"
    )

    solara.DataFrame(filtrados[COLUMNAS_PUBLICAS])

    solara.InputText("Clave de administración (ver teléfonos y correos)", value=clave, password=True)
    if CLAVE_ADMIN and clave.value == CLAVE_ADMIN:
        solara.Markdown("### Vista administrativa — Datos de contacto")
        solara.DataFrame(filtrados[COLUMNAS_ADMIN])

    solara.Markdown(f"---\n{FUENTE}")
