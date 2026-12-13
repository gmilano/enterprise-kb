"""
Puerta 27 — el RELOJ DE LA ENMIENDA (pase 53, enterprise KB).

La Puerta 26 (pase 52) parseó todo plazo a `(numero, unidad, direccion, hecho_generador)`
y `energy` (pase 49) le anadio un cuarto eje `RELATIVO | ABSOLUTO | SIN NUMERAL`.
Este modulo demuestra que para la ENMIENDA de un informe ya presentado esos ejes NO
BASTAN, porque el ancla de la correccion frecuentemente NO es un hecho del mundo:
es un artefacto del PROCEDIMIENTO (otro plazo, otra presentacion, un documento recibido).

QUINTO EJE — CLASE DE ANCLA (`AnchorClass`), medida sobre 7 instrumentos de TRES regiones.

🔴 APAC NO APARECE EN EL CENSO, y es un HUECO DECLARADO, no cobertura: las busquedas
dedicadas a Singapur (PDPC/MAS) no devolvieron nada sobre enmendar una notificacion YA
presentada. El arnes lo fija en una asercion para que no se pierda por deriva.

Nada de terceros se ejecuta aqui: modelo propio, politica de la casa (18.o pase).
"""
from __future__ import annotations

import calendar
from dataclasses import dataclass
from datetime import date, timedelta
from enum import Enum
from typing import Optional


class AnchorClass(Enum):
    """De que pende el plazo de la ENMIENDA. Seis clases medidas en el pase 53."""

    FACT = "fact"                                # el hecho del mundo (Puerta 26)
    PRIOR_FILING = "prior_filing"                # la presentacion anterior (fija)
    PRIOR_FILING_ROLLING = "prior_filing_rolling"  # la ULTIMA presentacion: se REARMA
    NORM_DEADLINE = "norm_deadline"              # la FECHA EN QUE VENCIA el original
    NEW_AVAILABILITY = "new_availability"        # que el dato pase a estar disponible
    THIRD_PARTY_RECEIPT = "third_party_receipt"  # recibir el papel de un tercero
    UNNUMBERED = "unnumbered"                    # el deber existe SIN numeral
    UNRESOLVED_ANCHOR = "unresolved_anchor"      # HAY numeral y NO se sabe de que pende
    PERIODIC_SUPERSEDES = "periodic_supersedes"  # no hay enmienda: la absorbe el ciclo


class Unit(Enum):
    CALENDAR_DAYS = "calendar_days"
    BUSINESS_DAYS = "business_days"
    CALENDAR_MONTHS = "calendar_months"
    HOURS = "hours"
    NONE = "none"


# --- aritmetica de calendario -------------------------------------------------

def add_calendar_months(d: date, months: int) -> date:
    """Suma meses CALENDARIO con recorte a fin de mes.

    🔴 Fuente primaria citada: Art. 5(1)(c) del Reg. Delegado (UE) 2025/301 fija el
    informe final a UN MES del intermedio (o del ULTIMO intermedio actualizado), y las
    guias advierten EXPRESAMENTE que un mes natural NO se convierte a 30 dias.
    Convertirlo es el defecto que este modulo existe para hacer imposible.
    """
    if months == 0:
        return d
    y, m = divmod(d.month - 1 + months, 12)
    y, m = d.year + y, m + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def add_business_days(d: date, n: int) -> date:
    """Dias HABILES contados por dia de la semana.

    ⚠️ LIMITACION DECLARADA: sin calendario de festivos. Un dia habil aqui es
    lunes-viernes. Los festivos nacionales NO se modelan, asi que toda fecha que
    salga de aqui es un LIMITE SUPERIOR del plazo real, nunca el plazo exacto.
    Se declara porque un festivo no modelado produce un vencimiento OPTIMISTA,
    que es la direccion peligrosa.
    """
    if n == 0:
        return d
    step = 1 if n > 0 else -1
    remaining, cur = abs(n), d
    while remaining:
        cur += timedelta(days=step)
        if cur.weekday() < 5:
            remaining -= 1
    return cur


@dataclass(frozen=True)
class AmendmentClock:
    """Un deber de RECTIFICAR, parseado a los cinco ejes."""

    instrument: str
    region: str                 # vocabulario cerrado de la KB
    amount: Optional[int]
    unit: Unit
    anchor: AnchorClass
    note: str = ""

    NO_NUMERAL = (AnchorClass.UNNUMBERED, AnchorClass.PERIODIC_SUPERSEDES)

    def __post_init__(self) -> None:
        no_numeral = self.anchor in self.NO_NUMERAL
        if no_numeral != (self.amount is None):
            raise ValueError(
                f"{self.instrument}: sin numeral y amount=None deben ir juntos"
            )
        if no_numeral and self.unit is not Unit.NONE:
            raise ValueError(f"{self.instrument}: sin numeral exige Unit.NONE")
        if self.anchor is AnchorClass.UNRESOLVED_ANCHOR and self.amount is None:
            raise ValueError(
                f"{self.instrument}: UNRESOLVED_ANCHOR es TENER el numeral sin el ancla"
            )

    @property
    def has_amendment_artifact(self) -> bool:
        """False cuando el regimen NO produce enmienda: el ciclo siguiente la absorbe.

        Corea es el caso medido: su deber es PERIODICO (confirmar que existe un sistema
        interno), no disparado por un incidente. Un informe periodico no se rectifica,
        se vuelve a presentar. Donde el deber es periodico, la Puerta 27 NO EXISTE.
        """
        return self.anchor is not AnchorClass.PERIODIC_SUPERSEDES

    @property
    def is_rolling(self) -> bool:
        return self.anchor is AnchorClass.PRIOR_FILING_ROLLING

    @property
    def anchors_on_world_fact(self) -> bool:
        """True solo si el ancla es un hecho del mundo.

        El hallazgo del pase: para la ENMIENDA esto es FALSO en la mayoria de los
        instrumentos, y por eso la tupla de la Puerta 26 no puede expresarlos.
        """
        return self.anchor in (AnchorClass.FACT, AnchorClass.NEW_AVAILABILITY,
                               AnchorClass.THIRD_PARTY_RECEIPT)

    @property
    def is_computable(self) -> bool:
        """Si un sistema puede fijar una fecha sin inventarla."""
        return self.anchor not in (AnchorClass.UNNUMBERED,
                                   AnchorClass.UNRESOLVED_ANCHOR,
                                   AnchorClass.PERIODIC_SUPERSEDES)

    def due(self, anchor_date: Optional[date]) -> Optional[date]:
        """Vencimiento de la enmienda, o None si el deber NO tiene numeral.

        🔴 `None` AQUI SIGNIFICA «EL DEBER EXISTE Y NO TIENE NUMERAL», no «no hay
        deber». `energy` (pase 49) midio que devolver None para dos cosas distintas
        es el peor modo de fallo posible aguas abajo. Usa `requires_action()` para
        distinguirlas: nunca leas la ausencia de fecha como ausencia de deber.
        """
        if self.anchor is AnchorClass.UNRESOLVED_ANCHOR:
            raise ValueError(
                f"{self.instrument}: hay numeral ({self.amount}) y el ancla NO esta "
                "resuelta. Calcular aqui seria INVENTAR el vencimiento. "
                "Resuelvelo contra la fuente primaria antes de usarlo."
            )
        if self.anchor in self.NO_NUMERAL:
            return None
        if anchor_date is None:
            raise ValueError(f"{self.instrument}: ancla obligatoria para un plazo numerado")
        assert self.amount is not None
        if self.unit is Unit.CALENDAR_DAYS:
            return anchor_date + timedelta(days=self.amount)
        if self.unit is Unit.BUSINESS_DAYS:
            return add_business_days(anchor_date, self.amount)
        if self.unit is Unit.CALENDAR_MONTHS:
            return add_calendar_months(anchor_date, self.amount)
        if self.unit is Unit.HOURS:
            return anchor_date + timedelta(days=(self.amount + 23) // 24)
        raise AssertionError(f"unidad no cubierta: {self.unit}")

    def requires_action(self) -> bool:
        """El deber de rectificar existe, CON o SIN numeral. Siempre True aqui."""
        return True


def rolling_due(clock: AmendmentClock, filings: list[date]) -> date:
    """Vencimiento de un informe final cuyo ancla se REARMA con cada actualizacion.

    🔴 EL DEFECTO COMERCIAL DEL PLANO: bajo DORA cada informe intermedio ACTUALIZADO
    mueve el vencimiento del informe final. Un sistema que calcula el vencimiento UNA
    VEZ, con el primer intermedio, queda mal en cuanto se presenta una actualizacion.
    Por eso el ancla es `max(filings)` y no `filings[0]`.
    """
    if not clock.is_rolling:
        raise ValueError(f"{clock.instrument} no es de ancla rearmable")
    if not filings:
        raise ValueError("se necesita al menos una presentacion previa")
    due = clock.due(max(filings))
    assert due is not None
    return due


# --- el censo del pase 53 ------------------------------------------------------
# 7 instrumentos, 4 regiones. Cada fila sale de una medicion de ESTE pase.

CENSUS: tuple[AmendmentClock, ...] = (
    AmendmentClock(
        "AI Act art. 73(5) — informe completo tras el inicial incompleto",
        "EMEA", None, Unit.NONE, AnchorClass.UNNUMBERED,
        "Verbatim en dos fuentes independientes. El completo NO tiene numeral.",
    ),
    AmendmentClock(
        "RGPD art. 33(4) — informacion por fases",
        "EMEA", None, Unit.NONE, AnchorClass.UNNUMBERED,
        "«without undue further delay»: deber sin numeral.",
    ),
    AmendmentClock(
        "DORA / Reg. Del. (UE) 2025/301 art. 5(1)(c) — informe final",
        "EMEA", 1, Unit.CALENDAR_MONTHS, AnchorClass.PRIOR_FILING_ROLLING,
        "Un mes desde el ULTIMO intermedio ACTUALIZADO: se rearma.",
    ),
    AmendmentClock(
        "SEC Form 8-K item 9.01(b)(2) — estados financieros por enmienda",
        "North America", 71, Unit.CALENDAR_DAYS, AnchorClass.NORM_DEADLINE,
        "71 dias naturales desde la fecha en que VENCIA el original, no desde su presentacion.",
    ),
    AmendmentClock(
        "SEC Form 8-K item 5.02(c)/(d) — enmienda por dato no disponible",
        "North America", 4, Unit.BUSINESS_DAYS, AnchorClass.NEW_AVAILABILITY,
        "4 dias habiles desde que el dato se determina o pasa a estar disponible.",
    ),
    AmendmentClock(
        "SEC Form 8-K — carta del auditor/consejero como anexo por enmienda",
        "North America", 2, Unit.BUSINESS_DAYS, AnchorClass.THIRD_PARTY_RECEIPT,
        "2 dias habiles desde la RECEPCION del papel de un tercero.",
    ),
    AmendmentClock(
        "JP Active Cyber Defense — informe detallado tras el primer informe",
        "APAC", 30, Unit.CALENDAR_DAYS, AnchorClass.UNRESOLVED_ANCHOR,
        "Vigente 2026-10-01. Primer informe 3-5 dias desde el conocimiento (DDoS: cuanto "
        "antes) y DETALLADO a 30 dias. ⚠️ Las fuentes NO dicen si los 30 dias penden del "
        "conocimiento o del primer informe: numeral SIN ancla, declarado como tal.",
    ),
    AmendmentClock(
        "KR Ley Marco de IA + Decreto 36053 — informe PERIODICO a MSIT",
        "APAC", None, Unit.NONE, AnchorClass.PERIODIC_SUPERSEDES,
        "Conflicto del pase 52 resuelto hacia LexLint: NO hay deber de notificar un "
        "incidente concreto ni reloj desde el conocimiento. Es un informe periodico de "
        "que existe un sistema interno ⇒ no hay enmienda que regular.",
    ),
    AmendmentClock(
        "ANPD Res. CD/ANPD n.o 15/2024 §3 — complementacion del incidente",
        "LATAM", 20, Unit.BUSINESS_DAYS, AnchorClass.PRIOR_FILING,
        "20 dias habiles desde la fecha de la COMUNICACION, por peticion intercorrente.",
    ),
)
