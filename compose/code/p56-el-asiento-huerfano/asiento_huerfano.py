"""Puerta 30 — ¿quién responde por el periodo en que no hubo representante?

Modela el ASIENTO REGISTRAL (no el mandato) y responde la única pregunta que
el pase 56 midió en texto primario: cuando el mandato se extingue, ¿queda algún
titular del deber de mantener el asiento al día?

Medido (frontera de palabra, bytes clonados, 6 espejos / 6 dueños del art. 22,
3 espejos / 3 dueños del Anexo VIII, 1 espejo del art. 49, texto DOU de la
Res. CD/ANPD 18/2024):

  - AI Act art. 22(3)(e): el deber de que el asiento sea CORRECTO es una TAREA
    DEL MANDATO.  art. 22(4): el mandato se extingue.  => el deber muere con él.
  - Anexo VIII A.1.0: "thereafter kept up to date"; A.1.3: el campo es la
    identidad del representante.  `update`=0, `immediately`=0, `undue`=0.
  - art. 49: `update`=0, `correct`=0, `accurate`=0, sin reloj.
  - Res. CD/ANPD 18/2024 art. 8: el deber de "divulgar e manter atualizadas" es
    del AGENTE DE TRATAMENTO (la organización), no del encarregado.
    art. 4: sustituto formalmente designado para ausencia/impedimento/vacancia.
    `prazo`=0, `15 dias`=0, `30 dias`=0  => no hay reloj, hay ESTRUCTURA.

Sin dependencias. Ejecutar con `python3 -I`.
"""

from dataclasses import dataclass, field
from typing import Optional

ORGANISATION = "organisation"       # el obligado principal; no puede dimitir de sí mismo
REPRESENTATIVE = "representative"   # el apoderado/encarregado; puede desaparecer
NOBODY = None


@dataclass(frozen=True)
class Regime:
    name: str
    # quién puede practicar el asiento
    may_register: tuple
    # quién SOPORTA el deber de mantenerlo al día, y dónde está escrito ese deber
    update_duty_bearer: str
    update_duty_location: str
    # ¿obliga a tener sustituto designado ANTES de que falte el titular?
    requires_standing_substitute: bool
    # ¿hay plazo numerado para cubrir el hueco?
    interval_deadline_days: Optional[int]
    # ¿el deber de mantener al día es una TAREA DEL MANDATO (muere con él)?
    update_duty_is_mandate_task: bool
    citation: str


EU_AI_ACT = Regime(
    name="EU AI Act (Reg. 2024/1689)",
    may_register=(ORGANISATION, REPRESENTATIVE),          # art. 49(1)
    update_duty_bearer=REPRESENTATIVE,                    # art. 22(3)(e)
    update_duty_location="Anexo VIII A.1.0 (no el articulado)",
    requires_standing_substitute=False,
    interval_deadline_days=None,
    update_duty_is_mandate_task=True,                     # art. 22(3): "tasks ... of the mandate"
    citation="art. 22(3)(e) + art. 22(4) + Anexo VIII A.1.0/A.1.3; art. 49 sin verbo de actualizacion",
)

BR_LGPD_RES18 = Regime(
    name="Brasil — Res. CD/ANPD 18/2024",
    may_register=(ORGANISATION,),
    update_duty_bearer=ORGANISATION,                      # art. 8
    update_duty_location="art. 8 del Anexo (articulado)",
    requires_standing_substitute=True,                    # art. 4
    interval_deadline_days=None,                          # `prazo` = 0
    update_duty_is_mandate_task=False,
    citation="art. 4 (ausencias/impedimentos/vacancias -> substituto formalmente designado) + art. 8",
)

KR_AI_BASIC = Regime(
    name="Corea — AI Basic Act (vigor 2026-01-22)",
    may_register=(ORGANISATION,),                         # el proveedor reporta al MSIT
    update_duty_bearer=ORGANISATION,
    update_duty_location="deber de reportar la designacion al MSIT",
    requires_standing_substitute=False,
    interval_deadline_days=None,                          # ninguna fuente revisada fija plazo
    update_duty_is_mandate_task=False,
    citation="deber de designar + reportar al MSIT; procedimiento de sustitucion NO medido (2056-G4)",
)


@dataclass
class RegistryEntry:
    """Un asiento con el campo que se vuelve falso al extinguirse el mandato."""
    system: str
    representative_name: str
    regime: Regime
    mandate_terminated: bool = False
    substitute_designated: bool = False
    notes: list = field(default_factory=list)

    @property
    def field_is_false(self) -> bool:
        """El campo 'identidad del representante' deja de ser verdadero."""
        if not self.mandate_terminated:
            return False
        return not self.substitute_designated

    @property
    def duty_bearer_after_termination(self):
        """Quién debe corregirlo DESPUES de la extincion. None = nadie."""
        if not self.mandate_terminated:
            return self.regime.update_duty_bearer
        if self.regime.update_duty_is_mandate_task:
            # el deber era tarea del mandato: se extingue con él
            return NOBODY
        return self.regime.update_duty_bearer

    @property
    def is_orphaned(self) -> bool:
        """Asiento HUERFANO: falso y sin titular del deber de corregirlo."""
        return self.field_is_false and self.duty_bearer_after_termination is NOBODY

    def verdict(self) -> str:
        if not self.mandate_terminated:
            return "VIGENTE"
        if self.is_orphaned:
            return "HUERFANO — asiento falso y sin titular"
        if self.field_is_false:
            return f"FALSO PERO CON TITULAR ({self.duty_bearer_after_termination})"
        return "CUBIERTO POR SUSTITUTO"


def gap_has_clock(regime: Regime) -> bool:
    return regime.interval_deadline_days is not None


def report(entries):
    out = []
    for e in entries:
        out.append(
            f"{e.regime.name:38s} | {e.verdict():44s} | reloj={'si' if gap_has_clock(e.regime) else 'NO'}"
        )
    return "\n".join(out)


if __name__ == "__main__":
    es = [
        RegistryEntry("sistema de cribado de CV", "Despacho UE S.L.", EU_AI_ACT, mandate_terminated=True),
        RegistryEntry("sistema de cribado de CV", "Encarregado Ltda.", BR_LGPD_RES18, mandate_terminated=True,
                      substitute_designated=True),
        RegistryEntry("sistema de cribado de CV", "Agente local KR", KR_AI_BASIC, mandate_terminated=True),
    ]
    print(report(es))
