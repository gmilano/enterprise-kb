"""
Puerta 26 — el deber de NOTIFICAR UN INCIDENTE GRAVE.

Parsea todo plazo de notificacion a CINCO campos y se niega a comparar dos
plazos que no coincidan en los cuatro ultimos:

    (numero, unidad, direccion, hecho_generador, sujeto)

Los cuatro primeros son la regla heredada de `energy` (pase 48, TITULAR 4).
El QUINTO -- el sujeto -- es aportacion de este pase, medida en LATAM: la
Resolucion CD/ANPD 15/2024 de Brasil DUPLICA el plazo para agentes de
tratamiento de pequeno porte. La longitud del plazo depende de QUIEN eres.

Sin dependencias. Offline. No vendoriza un solo byte de ningun repo de
terceros: guarda HECHOS DE PLAZO (numero, unidad, disparador), no expresion
de programa ajeno.
"""

from datetime import datetime, timedelta, date

HOUR = timedelta(hours=1)

# ---------------------------------------------------------------- vocabulario

UNITS = ("hours", "calendar_days", "business_days")
DIRECTIONS = ("after", "before")

# Resultado de una sonda de red. La tercera causa es aportacion de `energy`
# (pase 48, TITULAR 6): si el clasificador de permisos de la sesion deniega la
# orden, la llamada NUNCA SALIO y NO se publica como medida de red.
PROBE_OK = "OK"
PROBE_HOST_RECHAZA = "HOST_RECHAZA"
PROBE_HOST_NO_EXISTE = "HOST_NO_EXISTE"
PROBE_LLAMADA_NO_EMITIDA = "LLAMADA_NO_EMITIDA"
PROBE_OUTCOMES = (PROBE_OK, PROBE_HOST_RECHAZA, PROBE_HOST_NO_EXISTE,
                  PROBE_LLAMADA_NO_EMITIDA)


class Deadline:
    """Un plazo de notificacion, parseado a los cinco campos."""

    def __init__(self, norm, number, unit, direction, trigger,
                 subject="default", note=""):
        if unit not in UNITS:
            raise ValueError("unidad fuera de vocabulario: %r" % (unit,))
        if direction not in DIRECTIONS:
            raise ValueError("direccion fuera de vocabulario: %r" % (direction,))
        if number <= 0:
            raise ValueError("un plazo no negativo ni nulo: %r" % (number,))
        self.norm = norm
        self.number = number
        self.unit = unit
        self.direction = direction
        self.trigger = trigger
        self.subject = subject
        self.note = note

    def key(self):
        """Los CUATRO campos que tienen que coincidir para poder comparar."""
        return (self.unit, self.direction, self.trigger, self.subject)

    def __repr__(self):
        return "<%s: %s %s %s %s/%s>" % (self.norm, self.number, self.unit,
                                         self.direction, self.trigger,
                                         self.subject)


def comparable(a, b):
    """Dos plazos son comparables solo si coinciden en unidad, direccion,
    hecho generador y sujeto. Comparar 15 'days' con 4 'business days', o
    'tras tomar conocimiento' con 'tras determinar la materialidad', es el
    error que esta funcion existe para impedir."""
    return a.key() == b.key()


def tighter(a, b):
    """El mas estricto de dos plazos COMPARABLES. Lanza si no lo son."""
    if not comparable(a, b):
        raise ValueError("plazos no comparables: %r vs %r" % (a, b))
    return a if a.number <= b.number else b


# -------------------------------------------------------------- aritmetica

def is_business_day(d):
    """Lunes-viernes. No modela festivos nacionales: declarado como limite,
    no como supuesto (ver `holidays_unmodelled`)."""
    return d.weekday() < 5


def add_business_days(start, n):
    """Avanza `n` dias HABILES desde `start`.

    Reglas que esto tiene que respetar y que una implementacion ingenua
    rompe:
      - El dia de partida NO cuenta como habil consumido.
      - Si el dia de partida es fin de semana, el conteo empieza el
        siguiente habil.
      - El resultado NUNCA puede caer en fin de semana.
    """
    if n <= 0:
        raise ValueError("n debe ser positivo")
    d = start
    remaining = n
    while remaining > 0:
        d = d + timedelta(days=1)
        if is_business_day(d):
            remaining -= 1
    return d


def add_months(d, n):
    """Suma meses recortando al ultimo dia del mes destino.
    31-ene + 1 mes = 28-feb (29 en bisiesto). Heredado de `energy` T348:
    un plazo en MESES se comprueba contra una fecha de vencimiento
    CONSTRUIDA, nunca contra un conteo truncado de meses."""
    y = d.year + (d.month - 1 + n) // 12
    m = (d.month - 1 + n) % 12 + 1
    last = [31, 29 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 28,
            31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    day = min(d.day, last)
    if isinstance(d, datetime):
        return d.replace(year=y, month=m, day=day)
    return date(y, m, day)


def due_date(deadline, t0):
    """Fecha de vencimiento de un plazo a partir del instante del hecho
    generador. Respeta la DIRECCION: un plazo 'before' vence ANTES de t0."""
    sign = 1 if deadline.direction == "after" else -1
    n = deadline.number
    if deadline.unit == "hours":
        return t0 + sign * timedelta(hours=n)
    if deadline.unit == "calendar_days":
        return t0 + sign * timedelta(days=n)
    if deadline.unit == "business_days":
        if sign < 0:
            raise NotImplementedError(
                "plazo en dias habiles hacia atras: no medido en este plano")
        return add_business_days(t0, n)
    raise AssertionError("unidad imposible")


def scaled_for_subject(deadline, subject):
    """Aportacion LATAM de este pase. Resolucion CD/ANPD 15/2024 (Brasil):
    el plazo se DUPLICA para agentes de tratamiento de pequeno porte.
    La longitud del plazo depende del SUJETO OBLIGADO, no solo del hecho."""
    if subject == "small_processing_agent" and deadline.norm.startswith("BR-ANPD"):
        return Deadline(deadline.norm, deadline.number * 2, deadline.unit,
                        deadline.direction, deadline.trigger,
                        subject=subject,
                        note="duplicado por pequeno porte (Res. CD/ANPD 15/2024)")
    return deadline


# ------------------------------------------------- el caso DORA de doble reloj

def dora_initial_due(aware, classified):
    """DORA art. 19 + Reglamento Delegado (UE) 2025/301: la notificacion
    inicial vence a las 4 h de CLASIFICAR como grave, y en todo caso no mas
    tarde de 24 h desde TOMAR CONOCIMIENTO.

    Son DOS hechos generadores sobre UN plazo, asi que el vencimiento es el
    MINIMO de los dos -- salvo que la clasificacion llegue despues de las
    24 h, caso en que lo que manda es la clasificacion. Devuelve
    (vencimiento, motivo) para que el motivo sea auditable.

    Esta es la unica forma medida en todo el plano de un plazo con dos
    disparadores, y es la que `CVasilopoulos/dora-incident-desk` (MIT)
    implementa y la que el 'difusor de 5 relojes' no implementa.
    """
    if aware is None and classified is None:
        raise ValueError("hace falta al menos un hecho generador")
    if classified is None:
        return aware + 24 * HOUR, "falta la clasificacion: 24 h desde el conocimiento"
    if aware is None:
        return classified + 4 * HOUR, "4 h desde la clasificacion como grave"
    if classified > aware + 24 * HOUR:
        return classified + 4 * HOUR, "clasificacion tardia: 4 h desde la clasificacion"
    from_class = classified + 4 * HOUR
    cap = aware + 24 * HOUR
    if from_class <= cap:
        return from_class, "4 h desde la clasificacion como grave"
    return cap, "24 h desde el conocimiento (tope)"


# ------------------------------------------------------------------- puertas

def earliest_binding(deadlines, events):
    """De un conjunto de plazos con hechos generadores DISTINTOS, cual vence
    primero. No los compara entre si (seria ilicito): calcula el vencimiento
    de cada uno contra SU PROPIO hecho y ordena los instantes."""
    out = []
    for d in deadlines:
        if d.trigger not in events:
            continue
        out.append((due_date(d, events[d.trigger]), d))
    if not out:
        return None
    out.sort(key=lambda p: p[0])
    return out[0]


def trigger_census(deadlines):
    """Cuantos hechos generadores DISTINTOS hay. Si un producto asume uno
    solo, este numero es cuantas veces se equivoca."""
    return sorted({d.trigger for d in deadlines})


def collapses_to_single_t0(deadlines):
    """True si todos los plazos comparten hecho generador, es decir si es
    licito tratarlos como desplazamientos de un unico t0. Es exactamente lo
    que hace el 'difusor de 5 relojes' y exactamente por lo que no es
    correcto en este plano."""
    return len(trigger_census(deadlines)) <= 1


def covers_aggravated(subtypes_implemented, subtypes_required):
    """Cobertura de los subtipos AGRAVADOS. El art. 73 tiene 15 dias en
    general, 10 si hay fallecimiento y 2 si hay infraccion generalizada o
    perturbacion de infraestructura critica. Un producto que solo implementa
    el general falla precisamente en los casos graves."""
    missing = sorted(set(subtypes_required) - set(subtypes_implemented))
    return (not missing), missing


def vendorable(spdx):
    """Que puede empotrar Globant. Copyleft fuerte y licencias de CONTENIDO
    no son licencias de software reutilizable."""
    return spdx in ("MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause")


def licence_text_is_complete(body):
    """Un `spdx_id` que dice MIT no prueba que el CUERPO sea MIT.

    Medido en este pase: `ToolOracle/incidentoracle` declara `MIT License`
    en 214 B y el texto esta MUTILADO -- no enumera ni un solo derecho
    (usar, copiar, modificar, fusionar, publicar, distribuir, sublicenciar,
    vender) y no conserva la condicion de aviso. Una concesion que dice
    'se concede permiso a cualquiera que obtenga una copia' y PUNTO no
    concede nada identificable.
    """
    low = body.lower()
    rights = ("use", "copy", "modify", "merge", "publish", "distribute",
              "sublicense", "sell")
    has_rights = all(r in low for r in rights)
    has_notice = "above copyright notice" in low
    return has_rights and has_notice


def is_hex_token(s):
    """Un acronimo que es hexadecimal valido no se puede censar por nombre.
    Medido aqui: `EBA` (Autoridad Bancaria Europea, actor de primer nivel de
    este plano) ES hex; `DORA`, `NIS2`, `CERT`, `CSIRT`, `ANPD`, `MAS` y
    `METI` NO lo son -- comprobado, no supuesto."""
    return len(s) > 0 and all(c in "0123456789abcdefABCDEF" for c in s)


def probe_is_discriminating(real_results, invented_results):
    """Una sonda solo vale si DISCRIMINA. En este pase `curl -sI` contra
    github.com devolvio 403 a los 15 repos reales Y al control inventado:
    no discrimina, asi que no se publica como verificacion.
    `raw.githubusercontent.com` dio 200 a 10 reales y 404 a 3 inventados."""
    return (all(c == 200 for c in real_results)
            and all(c == 404 for c in invented_results)
            and len(real_results) > 0 and len(invented_results) > 0)


def holidays_unmodelled():
    """Limite declarado, no supuesto: `is_business_day` no conoce festivos
    nacionales. Para Brasil (3 dias habiles) y la SEC (4 dias habiles) eso
    puede desplazar el vencimiento. Se declara porque un calendario de
    festivos no medido es exactamente el tipo de dato que esta KB se niega
    a inventar."""
    return True
