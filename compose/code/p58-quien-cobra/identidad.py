"""Pase 58 — el canal de IDENTIDAD, y lo que significa de verdad un `422`.

Este pase encontro el oraculo de existencia que a esta KB le faltaba desde el
pase 49, y la razon por la que ninguno de sus cuatro canales lo era:

    `search/repositories`  contesta desde un INDICE   -> `422` = el nombre no
                           resuelve EN EL INDICE, que no es lo mismo que no
                           existir, y ademas no sigue la redireccion de mudanza.
    `gh api repos/{o}/{r}` contesta desde la capa de PERMISOS -> `403` para
                           todo lo que esta fuera del alcance: CERO informacion.
    `github.com` (HTML)    contesta desde el PROXY -> `403` para TODO, incluido
                           el referente conocido-falso: CERO informacion.
    `raw.githubusercontent.com` contesta desde un CDN -> SI sigue la
                           redireccion de mudanza (200 sobre el nombre viejo),
                           pero depende de que exista el fichero y la rama.
    `git ls-remote`        pregunta AL REPOSITORIO -> devuelve el SHA de HEAD,
                           sigue la redireccion, y falla con prompt de
                           credenciales cuando el nombre no existe.

La disciplina que lo hace interpretable es la nominacion n.o 2 del pase 57: el
referente CONOCIDO-FALSO (`gmilano/esto-no-existe-pase58`) se paso por los
cinco canales ANTES de interpretar ningun error. Sin el, un `403` uniforme y un
`422` ambiguo se leen como hallazgos.
"""

MUDADO = "mudado"            # el indice no lo tiene, pero el repositorio existe
NO_INDEXADO = "no_indexado"  # existe, no esta en el indice, no hay sucesor
INEXISTENTE = "inexistente"  # no existe en ningun canal
VIVO = "vivo"                # indice y repositorio coinciden
INDETERMINADO = "indeterminado"


def veredicto(en_indice, sha_ls_remote, full_name_indice=None, nombre_pedido=None):
    """Desambigua el `422`. NUNCA presume a favor de un solo canal.

    `en_indice`       -> bool: `search/repositories` con `repo:o/n` devolvio 1.
    `sha_ls_remote`   -> str o None: HEAD segun `git ls-remote` sobre el nombre.
    `full_name_indice`-> str o None: `full_name` al buscar por NOMBRE DESNUDO.
    """
    if en_indice:
        return VIVO
    if sha_ls_remote is None:
        return INEXISTENTE
    # Existe pero el indice no lo tiene por ese nombre.
    if full_name_indice and nombre_pedido and \
            full_name_indice.lower() != nombre_pedido.lower():
        return MUDADO
    if full_name_indice is None:
        return NO_INDEXADO
    return INDETERMINADO


def mismo_objeto(sha_viejo, sha_nuevo):
    """Identidad PROBADA, no plausible: mismo HEAD = mismo objeto git.

    Es la prueba que cierra `2057-G2`. Un `None` no prueba nada en ninguna
    direccion y por eso se devuelve `None` y no `False`.
    """
    if sha_viejo is None or sha_nuevo is None:
        return None
    return sha_viejo == sha_nuevo
