"""Pase 58 — la licencia como FUNCION DEL CAMINO, y la regla de familia corregida.

Dos cosas que este pase midio por bytes y que cambian como esta KB debe leer
una licencia:

1. LA REGLA DE FAMILIA DE `travel` 77 ("decide la LINEA DE TITULO") es
   NECESARIA PERO NO SUFICIENTE. Medido en tres ficheros reales:
     - `odoo/odoo@20.0/LICENSE`      -> linea 1 VACIA; nombra en la linea 4.
     - `twentyhq/twenty/LICENSE`     -> linea 1 VACIA; nombra en la linea 59,
       porque las 58 primeras son la EXCEPCION del art. 7 de la AGPL, impresa
       ANTES de la licencia que modifica.
     - `crewAIInc/crewAI/LICENSE`    -> NINGUNA linea nombra familia; la unica
       linea 1 es un copyright, y solo la CLAUSULA DE CONCESION identifica MIT.
   => La regla correcta es de TRES ESCALONES: primera linea que NOMBRA una
   familia; si ninguna nombra, decide la CLAUSULA DE CONCESION; y en ningun
   caso un sondeo de subcadena sobre el blob entero, que sigue contaminado por
   el propio articulado (GPL-3.0 seccion 13 nombra a la AGPL).

2. LA LICENCIA DE UN REPOSITORIO NO ES UN VALOR UNICO. Tres ejes de particion,
   los tres medidos este pase:
     - por DIRECTORIO    (`microsoft/autogen`, `Significant-Gravitas/AutoGPT`,
                          `langfuse/langfuse`, `mcekikj/eu-ai-act-knowledge-graph`)
     - por MARCA DE FICHERO (`twentyhq/twenty`: ficheros `@license Enterprise`
                          dentro de un repositorio AGPL)
     - por PROCEDENCIA DE LA CONTRIBUCION (`modelcontextprotocol/servers`:
                          transicion MIT -> Apache-2.0 consentida contribucion
                          a contribucion, con documentacion en CC-BY-4.0)
   => Un unico campo SPDX por repositorio NO PUEDE expresar estos repos, y toda
   tabla con una sola columna de licencia por fila es LOSSY POR CONSTRUCCION.
"""

import re

# --- Escalon 1: lineas que NOMBRAN una familia ------------------------------
# Orden importante: las variantes largas de GNU antes que las cortas.
_NOMBRES = [
    (r"GNU AFFERO GENERAL PUBLIC LICENSE", "AGPL"),
    (r"GNU LESSER GENERAL PUBLIC LICENSE", "LGPL"),
    (r"GNU GENERAL PUBLIC LICENSE", "GPL"),
    (r"GNU Library General Public License", "LGPL"),
    (r"Apache License", "Apache"),
    (r"(?:The )?MIT License", "MIT"),
    (r"Mozilla Public License", "MPL"),
    (r"Business Source License", "BUSL"),
    (r"Elastic License", "ELv2"),
    (r"Polyform", "Polyform"),
    (r"Server Side Public License", "SSPL"),
    (r"Attribution-ShareAlike 4\.0 International", "CC-BY-SA-4.0"),
    (r"Attribution 4\.0 International", "CC-BY-4.0"),
    (r"W3C Software and Document [Ll]icense", "W3C"),
    (r"BSD", "BSD"),
]

# --- Escalon 2: clausulas de CONCESION --------------------------------------
# Solo se consultan cuando NINGUNA linea nombra una familia.
_CONCESIONES = [
    (r"Permission is hereby granted, free of charge", "MIT"),
    (r"Redistribution and use in source and binary forms", "BSD"),
]

DESCONOCIDA = "DESCONOCIDA"


def familia(texto):
    """(familia, escalon, numero_de_linea). Nunca adivina: devuelve DESCONOCIDA.

    `escalon` es 1 (linea que nombra), 2 (clausula de concesion) o 0 (ninguno),
    y se devuelve PARA QUE SE PUEDA PUBLICAR: una familia hallada por clausula
    de concesion es una inferencia mas debil que una hallada por nombre, y esta
    KB no debe presentarlas como la misma cosa.
    """
    lineas = texto.split("\n")
    for i, ln in enumerate(lineas, 1):
        for patron, fam in _NOMBRES:
            if re.search(patron, ln):
                return (fam, 1, i)
    for i, ln in enumerate(lineas, 1):
        for patron, fam in _CONCESIONES:
            if re.search(patron, ln):
                return (fam, 2, i)
    return (DESCONOCIDA, 0, 0)


# --- Los tres ejes de particion ---------------------------------------------
POR_DIRECTORIO = "por_directorio"
POR_MARCA_DE_FICHERO = "por_marca_de_fichero"
POR_PROCEDENCIA = "por_procedencia_de_contribucion"
SIN_PARTICION = "sin_particion"

_SENAL_DIRECTORIO = [
    r"Everything inside the \S+ folder",
    r"Portions of this software are licensed as follows",
    r"covers the tooling in",
    r"It does NOT cover",
    r"Everything outside the \S+ folder",
]
_SENAL_MARCA = [
    r"@license Enterprise",
    r"files marked",
    r"ADDITIONAL PERMISSION UNDER AGPLv3 SECTION 7",
]
_SENAL_PROCEDENCIA = [
    r"undergoing a licensing transition",
    r"relicensing consent has been obtained",
    r"who have not yet granted explicit permission to relicense",
]


def ejes_de_particion(texto):
    """Lista de ejes detectados. Vacia -> `SIN_PARTICION`.

    Se devuelve una LISTA y no un valor porque `twentyhq/twenty` tiene dos a la
    vez (la excepcion del art. 7 y los ficheros marcados), y reducirlo a uno
    volveria a tirar informacion, que es justo el defecto que esta funcion
    existe para no repetir.
    """
    ejes = []
    if any(re.search(p, texto) for p in _SENAL_DIRECTORIO):
        ejes.append(POR_DIRECTORIO)
    if any(re.search(p, texto) for p in _SENAL_MARCA):
        ejes.append(POR_MARCA_DE_FICHERO)
    if any(re.search(p, texto) for p in _SENAL_PROCEDENCIA):
        ejes.append(POR_PROCEDENCIA)
    return ejes or [SIN_PARTICION]


def expresable_en_un_campo_spdx(texto):
    """False cuando la licencia del repo NO cabe en un unico campo SPDX."""
    return ejes_de_particion(texto) == [SIN_PARTICION]
