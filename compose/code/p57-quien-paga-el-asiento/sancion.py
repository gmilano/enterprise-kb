"""Puerta 31 — ¿quién paga el asiento falso?

Modela las DOS cosas que el pase 57 midió y que juntas contestan la puerta:

  1. La CUANTÍA existe y está numerada.
  2. El PUNTO DE NOTIFICACIÓN en la Unión desaparece con el mismo acto que
     genera la infracción.

Medido (⚠️ TODO FUENTE SECUNDARIA — `eur-lex.europa.eu` inalcanzable por
política de red, 23.º pase consecutivo):

  - AI Act art. 99(4)(b): 15.000.000 EUR o 3 % del volumen mundial, el MAYOR,
    por «obligations of authorised representatives pursuant to Article 22».
  - AI Act art. 99(6): para PYME y start-up el selector se INVIERTE (el menor).
    El Digital Omnibus (Reg. (EU) 2026/1744, en vigor 27-07-2026) extendió la
    inversión a las «small mid-cap enterprises».
  - AI Act art. 99: tramo superior 35.000.000 / 7 % reservado al art. 5.
  - CRA art. 64(3): 10.000.000 / 2 % para los arts. 18-23 (representante).
    CRA art. 64(2): 15.000.000 / 2,5 % para el art. 14.
    CRA art. 64(10)(b), por corrigendum: las multas de 64(2)-64(9) NO se
    aplican a los «open-source software stewards».
  - Corea, AI Basic Act (vigor 22-01-2026): hasta 30.000.000 KRW, CUANTÍA FIJA.
  - Brasil, LGPD art. 52: 2 % del facturamento EN BRASIL, tope R$ 50 M por
    infracción.
  - North America: no existe la figura => no existe la multa.

Y lo heredado de los pases 55/56, medido allí en bytes sobre texto clonado:
  - art. 22(4) obliga a TERMINAR el mandato y a informar `immediately`.
  - `successor` · `handover` · `transfer of mandate` = 0 exactos en 16 espejos.

Sin dependencias. Ejecutar con `python3 -I`.
"""

from dataclasses import dataclass
from typing import Optional

HIGHER = "higher"          # la multa es el MAYOR de fijo y porcentaje (suelo)
LOWER = "lower"            # PYME / start-up / small mid-cap: el MENOR (techo)
FIXED = "fixed"            # cuantía fija, sin porcentaje (Corea)
NONE = "none"              # no existe la figura, no existe la multa (NA)

WORLDWIDE = "worldwide"    # base: volumen de negocios MUNDIAL (instrumento UE)
NATIONAL = "national"      # base: facturación NACIONAL (Brasil)


@dataclass(frozen=True)
class Tramo:
    """Un tramo sancionador de un régimen."""
    instrumento: str
    articulo: str
    fijo: Optional[int]            # en la moneda del régimen
    moneda: str
    porcentaje: Optional[float]
    base: Optional[str]
    selector: str
    tope_por_infraccion: Optional[int] = None
    exime_a_steward_abierto: bool = False

    def cuantia(self, volumen: float, es_pequena: bool = False) -> Optional[float]:
        """Importe máximo aplicable. `None` si el régimen no tiene multa."""
        if self.selector == NONE:
            return None
        if self.selector == FIXED:
            return float(self.fijo)
        pct = (self.porcentaje / 100.0) * volumen
        sel = LOWER if es_pequena else self.selector
        if self.fijo is None:
            # Brasil no tiene suelo fijo: sólo porcentaje y tope por infracción.
            # El selector no tiene dos cosas entre las que elegir, así que no
            # se aplica. Caso real, encontrado por la bateria C de este pase.
            out = pct
        else:
            out = min(self.fijo, pct) if sel == LOWER else max(self.fijo, pct)
        if self.tope_por_infraccion is not None:
            out = min(out, self.tope_por_infraccion)
        return out


AI_ACT_REPRESENTANTE = Tramo(
    "AI Act", "99(4)(b)", 15_000_000, "EUR", 3.0, WORLDWIDE, HIGHER)
AI_ACT_PROHIBIDAS = Tramo(
    "AI Act", "99(3) / art. 5", 35_000_000, "EUR", 7.0, WORLDWIDE, HIGHER)
CRA_REPRESENTANTE = Tramo(
    "CRA", "64(3) / arts. 18-23", 10_000_000, "EUR", 2.0, WORLDWIDE, HIGHER,
    exime_a_steward_abierto=True)
CRA_VULNERABILIDADES = Tramo(
    "CRA", "64(2) / art. 14", 15_000_000, "EUR", 2.5, WORLDWIDE, HIGHER,
    exime_a_steward_abierto=True)
KR_AI_BASIC = Tramo(
    "AI Basic Act (KR)", "43", 30_000_000, "KRW", None, None, FIXED)
BR_LGPD = Tramo(
    "LGPD (BR)", "52", None, "BRL", 2.0, NATIONAL, HIGHER,
    tope_por_infraccion=50_000_000)
NA_SIN_FIGURA = Tramo(
    "—", "—", None, "—", None, None, NONE)


# ---------------------------------------------------------------------------
# El hallazgo de la puerta: la cifra y el buzón son el mismo hecho.
# ---------------------------------------------------------------------------

@dataclass
class Exposicion:
    """Estado de un proveedor de tercer país con sistemas en el mercado UE."""
    tiene_representante: bool
    autoridad_informada: bool = False

    def asiento_es_falso(self) -> bool:
        return not self.tiene_representante

    def destinatario_de_la_multa(self):
        """Quién es el deudor. OJO: existir no es lo mismo que ser notificable."""
        if self.tiene_representante:
            return ("authorised representative", "provider")
        # art. 22(4) extinguió el mandato: no hay incumbente de la clase.
        # El deudor sigue siendo el proveedor (y el ex-representante en tanto
        # que `operator`), pero NINGUNO está domiciliado en la Unión.
        return ("provider (tercer país)",)

    def punto_de_notificacion_en_la_union(self) -> Optional[str]:
        """El hallazgo: esto es lo que falta, no el destinatario."""
        return "authorised representative" if self.tiene_representante else None

    def es_ejecutable_sin_cooperacion_internacional(self) -> bool:
        return self.punto_de_notificacion_en_la_union() is not None


def terminar_mandato(e: Exposicion) -> Exposicion:
    """art. 22(4): el representante DEBE terminar e informar `immediately`.

    No hay sucesor (`successor`/`handover` = 0 exactos en 16 espejos), así que
    el acto que vuelve falso el asiento es el mismo que retira el buzón.
    """
    return Exposicion(tiene_representante=False, autoridad_informada=True)
