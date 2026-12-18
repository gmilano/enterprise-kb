"""Clasificador de mudanzas de repositorio (Receta 174, pase 57).

Un cambio de dueño no es ruido: su DIRECCIÓN es información de gobernanza.
Las cuatro clases salen de las 12 mudanzas medidas en el pase 57 sobre las
1.444 direcciones de esta KB.
"""

GRADUACION = "eponima"        # el proyecto sale a una org con su propio nombre
GOBERNANZA = "fundacion"      # pasa a fundación o consorcio
OCASO = "cold-storage"        # el patrocinador lo manda al almacén frío
RENOMBRE = "renombre"         # mismo dueño, nombre nuevo
DESCONOCIDA = "desconocida"   # no encaja en ninguna: NO se adivina

_OCASO = ("cold-storage", "coldstorage", "archive", "archived", "attic",
          "boneyard", "graveyard", "deprecated")
# 🔴 `proj` a secas estaba aqui y CONTAMINABA: `gemaraproj` es el nombre del
# propio proyecto mas un sufijo, no una fundacion. Lo cazo la bateria E de este
# mismo pase. Es la misma especie de defecto que esta KB lleva registrando desde
# `retail` 60: una subcadena no anclada a palabra.
_FUNDACION = ("foundation", "-org", "-project", "consortium", "alliance",
              "frameworks", "sigs")


def _norm(s: str) -> str:
    return s.strip().lower().replace("_", "-")


def clasificar_mudanza(viejo: str, nuevo: str) -> str:
    """`owner/name` viejo y nuevo -> clase de mudanza.

    El orden de las ramas importa: OCASO se comprueba ANTES que nada, porque un
    dueño de almacén frío puede además parecer una fundación.
    """
    vo, vn = (_norm(x) for x in viejo.split("/", 1))
    no, nn = (_norm(x) for x in nuevo.split("/", 1))

    if any(t in no for t in _OCASO):
        return OCASO
    if vo == no:
        return RENOMBRE if vn != nn else DESCONOCIDA
    # Eponimia en los DOS sentidos: el dueno nuevo puede ser el nombre del repo
    # (`gvisor/gvisor`) o el nombre del repo mas un sufijo (`gemaraproj/gemara`).
    if (no == nn or no == nn.replace(".", "")
            or nn.startswith(no) or no.startswith(nn)):
        return GRADUACION          # dueño nuevo == nombre del repo (o lo lleva)
    if any(t in no for t in _FUNDACION):
        return GOBERNANZA
    return DESCONOCIDA


def construir_encima(clase: str) -> bool:
    """¿Se puede proponer a un cliente que construya sobre esta dependencia?"""
    return clase != OCASO
