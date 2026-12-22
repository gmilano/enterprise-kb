"""Pase 61 — Puerta 35: quien es custodio de una bifurcacion.

Decide, a partir de un fichero de custodia publicado, SOBRE QUE REPOSITORIO
habla, que no es lo mismo que EN QUE REPOSITORIO vive.  El caso que lo motiva
se midio por bytes el 2026-12-22:

    ossf/scorecard   security-insights.yml  8.544 B  sha256_12 37258345be78
    ydnmu/scorecard  security-insights.yml  8.564 B  sha256_12 aa0d65481ddd

Una sola diferencia de 20 bytes, dentro de un parrafo de modelo de amenazas.
Todos los identificadores de custodia (header.url, repository.url) siguen
nombrando a ossf/scorecard.  Una maquina que lee el segundo aprende que
ossf/scorecard esta `active` y no aprende NADA de ydnmu/scorecard.

No ejecuta codigo de terceros: solo clasifica documentos.
"""

from __future__ import annotations

# Enum de #Repository.status, leido por bytes de spec/schema.cue:362
# (ossf/security-insights, 19.069 B, rama main, 2026-12-22).
SI_STATUS = (
    "active", "abandoned", "concept", "inactive",
    "moved", "suspended", "unsupported", "WIP",
)

# Enum de fork.upstream_sync.status, leido por bytes de
# fork-metadata-standard.md (SAP/fork-metadata-standard, 8.115 B, Apache-2.0).
FMS_STATUS = ("actively-synchronized", "one-time-fork", "abandoned")

# La interseccion de los dos vocabularios de abandono publicados.
INTERSECCION = tuple(sorted(set(SI_STATUS) & set(FMS_STATUS)))  # ('abandoned',)

AJENO = "ajeno"
PROPIO = "propio"
MUDO = "mudo"


def _repo_de_url(url: str) -> str | None:
    """owner/name a partir de una URL de github.com o raw.githubusercontent.com."""
    if not url:
        return None
    for marca in ("github.com/", "raw.githubusercontent.com/"):
        if marca in url:
            resto = url.split(marca, 1)[1].strip("/").split("?")[0]
            partes = [p for p in resto.split("/") if p]
            if len(partes) >= 2:
                return f"{partes[0]}/{partes[1]}"
    return None


def sujeto_de_la_declaracion(repo_anfitrion: str, doc: dict) -> tuple[str, str | None]:
    """Devuelve (veredicto, repo_nombrado).

    PROPIO  el documento habla del repositorio que lo aloja.
    AJENO   habla de OTRO repositorio: la declaracion es del padre y el
            lector la atribuira al hijo.  Es el defecto de la Puerta 35.
    MUDO    no nombra repositorio alguno: no se puede verificar.
    """
    candidatos = []
    repositorio = doc.get("repository") or {}
    candidatos.append(_repo_de_url(repositorio.get("url", "")))
    cabecera = doc.get("header") or {}
    candidatos.append(_repo_de_url(cabecera.get("url", "")))
    candidatos.append(_repo_de_url(cabecera.get("project-si-source", "")))
    nombrados = [c for c in candidatos if c]
    if not nombrados:
        return MUDO, None
    anfitrion = repo_anfitrion.lower()
    for n in nombrados:
        if n.lower() != anfitrion:
            return AJENO, n
    return PROPIO, nombrados[0]


def hereda_por_copia(repo_anfitrion: str, doc: dict) -> bool:
    """True si el fichero importa la custodia del padre por el solo hecho de existir.

    Dos vias medidas en el esquema (ossf/security-insights, lineas 139-177):
      1. `header.project-si-source` apunta al fichero padre y el esquema
         PROHIBE entonces llevar `project` propio (`project?: _|_`).
      2. `header.url` declara la ubicacion canonica de ESTE fichero; en una
         copia sigue siendo la del padre, asi que manda al lector rio arriba.
    """
    veredicto, _ = sujeto_de_la_declaracion(repo_anfitrion, doc)
    return veredicto == AJENO


def fms_defecto_de_clave(texto_spec: str) -> dict:
    """La contradiccion de bytes de fork-metadata-standard.md.

    El bloque normativo escribe `upstream_project:` (linea 35) y el ejemplo
    inmediatamente debajo escribe `original_project:` (linea 62).  Un validador
    escrito contra el formato RECHAZA el ejemplo del propio estandar.
    """
    return {
        "upstream_project": texto_spec.count("upstream_project:"),
        "original_project": texto_spec.count("original_project:"),
        "contradictorio": (
            "upstream_project:" in texto_spec and "original_project:" in texto_spec
        ),
    }


def primer_acto_de_custodia(doc: dict) -> str | None:
    """La fecha datable que la Puerta 35 necesita y que ningun esquema exige.

    Devuelve una fecha SOLO si el documento data un acto de custodia.  Ninguno
    de los dos esquemas publicados lo hace:

      * `security-insights` trae `header.last-reviewed` y `header.last-updated`:
        son fechas del DOCUMENTO.  En la copia medida valen 2026-10-08, es decir
        la copia declara haber sido revisada por quien reviso OTRO repositorio.
      * FMS trae `fork.details.created` y `fork.upstream_sync.last_sync`: son
        fechas del FORK, no de la custodia.  Se devuelven porque datan un acto
        del bifurcador, que es lo mas cercano que existe hoy.

    Esta funcion fallo su propia prueba en el pase 61 devolviendo
    `last-reviewed`, que su propia docstring excluia.  Se arreglo el CODIGO, no
    la prueba (61-L8).
    """
    for ruta in (
        ("fork", "details", "created"),
        ("fork", "upstream_sync", "last_sync"),
    ):
        nodo: object = doc
        for paso in ruta:
            if not isinstance(nodo, dict):
                nodo = None
                break
            nodo = nodo.get(paso)
        if isinstance(nodo, str) and nodo:
            return nodo
    return None
