"""Pase 58 / Puerta 32 — quien cobra, y con que procedimiento.

Modela lo que el pase 58 midio en primario-por-bytes sobre `orcwg/cra-hub`
(CC-BY-4.0, 180 estrellas, push 2026-11-11) y en secundario sobre el AI Act:

    la multa y la ORDEN DE MEDIDA CORRECTORA son dos instrumentos distintos,
    y para el custodio de software abierto el primero esta EXPRESAMENTE
    excluido mientras el segundo sigue siendo obligatorio para la autoridad.

Es la correccion del pase 57, que publico la exencion de multa de la CRA sin
la obligacion del art. 52(3) que la sustituye. Una exencion de MULTA no es una
exencion de PROCEDIMIENTO.

Sin dependencias. `python3 -I p58_test.py`.
"""

# --- Instrumentos de la autoridad -------------------------------------------
MULTA = "multa"                      # sancion pecuniaria
ORDEN_CORRECTORA = "orden_correctora"  # art. 52(3) CRA: "shall require [...]"
RETIRADA = "retirada"                # retirada o recuperacion del producto
NINGUNO = "ninguno"

# --- Estado de designacion de la autoridad nacional -------------------------
DESIGNADA = "designada"
NO_DESIGNADA = "no_designada"
DESCONOCIDO = "desconocido"


class Regimen:
    """Un regimen de vigilancia de mercado, tal y como se midio este pase."""

    def __init__(self, nombre, articulo_multa, articulo_correccion,
                 multa_aplicable, correccion_obligatoria, base_legal):
        self.nombre = nombre
        self.articulo_multa = articulo_multa
        self.articulo_correccion = articulo_correccion
        self.multa_aplicable = multa_aplicable
        self.correccion_obligatoria = correccion_obligatoria
        self.base_legal = base_legal

    def instrumentos(self):
        """Que puede hacer la autoridad, en orden de gravedad."""
        out = []
        if self.multa_aplicable:
            out.append(MULTA)
        if self.correccion_obligatoria:
            out.append(ORDEN_CORRECTORA)
        return out or [NINGUNO]

    def se_puede_cobrar(self):
        return MULTA in self.instrumentos()


# El custodio de software abierto de la CRA: SIN multa, CON orden correctora.
# art. 64(10)(b): las multas administrativas "shall not apply to [...] any
# infringement of this Regulation by open-source software stewards".
# art. 52(3): la autoridad "shall require the open-source software steward to
# ensure that all appropriate corrective actions are taken".
# Recital 120: los Estados no impondran "other kinds of penalties with
# pecuniary character" a los custodios.
CRA_CUSTODIO = Regimen(
    "CRA, open-source software steward",
    articulo_multa="64(10)(b) — EXCLUIDO",
    articulo_correccion="52(3)",
    multa_aplicable=False,
    correccion_obligatoria=True,
    base_legal="CRA",
)

# El fabricante ordinario de la CRA: ambos instrumentos.
CRA_FABRICANTE = Regimen(
    "CRA, fabricante",
    articulo_multa="64(2)-(3)",
    articulo_correccion="52(1)",
    multa_aplicable=True,
    correccion_obligatoria=True,
    base_legal="CRA",
)

# El representante autorizado del AI Act: multa del art. 99(4)(b) (pase 57).
AI_ACT_REPRESENTANTE = Regimen(
    "AI Act, representante autorizado",
    articulo_multa="99(4)(b)",
    articulo_correccion="79-80",
    multa_aplicable=True,
    correccion_obligatoria=True,
    base_legal="AI Act",
)

# North America: no hay figura de autoridad de vigilancia de mercado para IA.
# La ejecucion es litigio del fiscal general del estado, no expediente de
# producto. No hay orden correctora de producto porque no hay marcado CE.
NA_FISCAL_GENERAL = Regimen(
    "North America, fiscal general del estado",
    articulo_multa="ley estatal (p. ej. TRAIGA, Texas)",
    articulo_correccion=None,
    multa_aplicable=True,
    correccion_obligatoria=False,
    base_legal="derecho del consumidor / estatal",
)


def cobrable(regimen, autoridad=DESIGNADA):
    """La pregunta de la Puerta 32: se puede COBRAR aqui y ahora?

    Dos condiciones INDEPENDIENTES, y esa independencia es el hallazgo: una
    multa necesita (a) que el instrumento exista para esa clase de operador y
    (b) que haya autoridad designada que instruya el expediente. Fallar (a) y
    fallar (b) se parecen desde fuera -- en los dos casos N = 0 -- y tienen
    remedios opuestos.
    """
    if not regimen.se_puede_cobrar():
        return (False, "el instrumento no alcanza a esta clase de operador")
    if autoridad == NO_DESIGNADA:
        return (False, "no hay autoridad designada que instruya el expediente")
    if autoridad == DESCONOCIDO:
        return (False, "estado de designacion no medido; no se presume ninguno")
    return (True, "instrumento aplicable y autoridad designada")


def queda_obligacion_tras_eximir_la_multa(regimen):
    """La correccion al pase 57, en una funcion.

    El pase 57 publico "la CRA EXIME DE MULTA AL CUSTODIO" y se quedo ahi.
    Lo que esta funcion contesta es que la exencion deja intacta la obligacion
    de la AUTORIDAD de ordenar medidas correctoras, de modo que el custodio
    sigue dentro del procedimiento.
    """
    return ORDEN_CORRECTORA in regimen.instrumentos()
