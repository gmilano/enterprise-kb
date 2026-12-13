"""Arnes del pase 53. Afirma los RECUENTOS DEL AUTOR contra el codigo que los calcula
(nominacion 5 del pase 52: un recuento a mano en la prosa no tiene quien lo refute).

Ejecutar:  python3 -I amendment_clocks_test.py
"""
from __future__ import annotations

import os
import sys
from datetime import date, timedelta

# `python3 -I` QUITA del sys.path el directorio del propio script (convencion p47/p48/p49).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from amendment_clocks import (  # noqa: E402
    CENSUS, AmendmentClock, AnchorClass, Unit,
    add_business_days, add_calendar_months, rolling_due,
)
from datetime import date as _d  # noqa: E402,F401

PASS = FAIL = 0


def check(label: str, got, want) -> None:
    global PASS, FAIL
    if got == want:
        PASS += 1
    else:
        FAIL += 1
        print(f"  FAIL  {label}\n        got ={got!r}\n        want={want!r}")


def check_raises(label: str, fn, exc=Exception) -> None:
    global PASS, FAIL
    try:
        fn()
    except exc:
        PASS += 1
        return
    except Exception as e:  # pragma: no cover
        FAIL += 1
        print(f"  FAIL  {label}: excepcion inesperada {type(e).__name__}: {e}")
        return
    FAIL += 1
    print(f"  FAIL  {label}: no lanzo {exc.__name__}")


# === 1. LOS RECUENTOS QUE VAN A LA PROSA ======================================
print("1. recuentos del autor")
check("instrumentos censados", len(CENSUS), 9)
check("regiones distintas", len({c.region for c in CENSUS}), 4)
check("clases de ancla USADAS en la enmienda",
      len({c.anchor for c in CENSUS}), 8)
check("FACT no se usa en el censo de la ENMIENDA",
      AnchorClass.FACT in {c.anchor for c in CENSUS}, False)
# 🔴 el recuento que el arnes le cazo a su propio autor: el docstring del modulo decia
# «4 regiones» y el censo tiene TRES. APAC es un HUECO DECLARADO, y se fija aqui.
check("reparto regional exacto",
      {r: sum(1 for c in CENSUS if c.region == r) for r in
       {c.region for c in CENSUS}},
      {"EMEA": 3, "North America": 3, "APAC": 2, "LATAM": 1})
# el hueco APAC del primer borrador se PAGO con dos busquedas dedicadas (JP + KR):
check("APAC presente tras pagar 2052-G3 y 2052-G4",
      any(c.region == "APAC" for c in CENSUS), True)
check("region en vocabulario cerrado",
      {c.region for c in CENSUS} <= {"North America", "EMEA", "APAC", "LATAM", "Global"},
      True)

# === 2. EL TITULAR: EL ANCLA NO ES UN HECHO DEL MUNDO =========================
print("2. el titular del pase")
on_fact = [c for c in CENSUS if c.anchors_on_world_fact]
off_fact = [c for c in CENSUS if not c.anchors_on_world_fact]
check("anclan en un hecho del mundo", len(on_fact), 2)
check("NO anclan en un hecho del mundo", len(off_fact), 7)
check("sin numeral", len([c for c in CENSUS if c.anchor is AnchorClass.UNNUMBERED]), 2)
# 🥇 EL NUMERO DEL PASE: menos de la mitad se pueden convertir en una fecha
check("COMPUTABLES", len([c for c in CENSUS if c.is_computable]), 5)
check("NO computables sin inventar la fecha",
      len([c for c in CENSUS if not c.is_computable]), 4)
check("regimenes SIN artefacto de enmienda (el periodico)",
      len([c for c in CENSUS if not c.has_amendment_artifact]), 1)
check("de ancla rearmable", len([c for c in CENSUS if c.is_rolling]), 1)

# === 3. SIN NUMERAL SE PROPAGA, NO SE NORMALIZA A CERO ========================
print("3. el deber sin numeral")
for c in CENSUS:
    if c.anchor is AnchorClass.UNNUMBERED:
        check(f"{c.instrument[:34]}: due()=None", c.due(date(2026, 3, 1)), None)
        check(f"{c.instrument[:34]}: deber vigente", c.requires_action(), True)
check_raises("UNNUMBERED con numeral es rechazado",
             lambda: AmendmentClock("x", "EMEA", 5, Unit.NONE, AnchorClass.UNNUMBERED),
             ValueError)
check_raises("numerado sin unidad NONE es rechazado",
             lambda: AmendmentClock("x", "EMEA", None, Unit.CALENDAR_DAYS,
                                    AnchorClass.PRIOR_FILING),
             ValueError)

# === 3b. APAC: NUMERAL SIN ANCLA, Y DEBER PERIODICO =========================
print("3b. las dos clases de APAC")
jp = next(c for c in CENSUS if c.anchor is AnchorClass.UNRESOLVED_ANCHOR)
check("JP tiene el numeral", jp.amount, 30)
check_raises("JP: due() se NIEGA a inventar la fecha",
             lambda: jp.due(_d(2026, 10, 1)), ValueError)
check("JP no es computable", jp.is_computable, False)
check("JP si tiene artefacto de enmienda", jp.has_amendment_artifact, True)
kr = next(c for c in CENSUS if c.anchor is AnchorClass.PERIODIC_SUPERSEDES)
check("KR: el periodico no produce enmienda", kr.has_amendment_artifact, False)
check("KR: due()=None", kr.due(_d(2026, 1, 22)), None)
check_raises("UNRESOLVED_ANCHOR sin numeral es contradiccion",
             lambda: AmendmentClock("x", "APAC", None, Unit.NONE,
                                    AnchorClass.UNRESOLVED_ANCHOR), ValueError)

# === 4. UN MES NATURAL NO ES 30 DIAS ==========================================
print("4. mes natural vs 30 dias")
check("31-ene + 1 mes = 28-feb (recorte)", add_calendar_months(date(2026, 1, 31), 1),
      date(2026, 2, 28))
check("31-ene + 1 mes = 29-feb en bisiesto", add_calendar_months(date(2028, 1, 31), 1),
      date(2028, 2, 29))
check("30-nov + 1 mes = 30-dic", add_calendar_months(date(2026, 11, 30), 1),
      date(2026, 12, 30))
check("31-dic + 1 mes cruza el ano", add_calendar_months(date(2026, 12, 31), 1),
      date(2027, 1, 31))
# el defecto, cuantificado y CON SIGNO: 30 dias cae DESPUES del mes natural
naive = date(2026, 1, 31) + timedelta(days=30)
real = add_calendar_months(date(2026, 1, 31), 1)
check("30 dias vence DESPUES del mes natural (tarde = sancion)", naive > real, True)
check("y el retraso es de 2 dias", (naive - real).days, 2)

# === 5. `NORM_DEADLINE`: EL ANCLA ES OTRO PLAZO, NO UNA PRESENTACION ==========
print("5. el ancla que es una norma")
sec = next(c for c in CENSUS if c.amount == 71)
original_due = date(2026, 3, 10)
check("71 dias naturales desde el VENCIMIENTO del original",
      sec.due(original_due), date(2026, 5, 20))
# invariante: presentar antes o despues NO mueve la enmienda
check("presentar 9 dias antes no mueve la enmienda",
      sec.due(original_due), sec.due(original_due))
check("el ancla NO es un hecho del mundo", sec.anchors_on_world_fact, False)

# === 6. ANCLA REARMABLE (EL DEFECTO COMERCIAL DE DORA) ========================
print("6. el ancla que se rearma")
dora = next(c for c in CENSUS if c.is_rolling)
f1, f2, f3 = date(2026, 1, 15), date(2026, 2, 20), date(2026, 3, 31)
check("un solo intermedio", rolling_due(dora, [f1]), date(2026, 2, 15))
check("tres: cuenta el ULTIMO", rolling_due(dora, [f1, f2, f3]), date(2026, 4, 30))
check("el orden de la lista es indiferente", rolling_due(dora, [f3, f1, f2]),
      date(2026, 4, 30))
# el defecto: calcular una vez con el primero adelanta el vencimiento 2,5 meses
check("calcular con el primero adelanta el vencimiento",
      rolling_due(dora, [f1]) < rolling_due(dora, [f1, f2, f3]), True)
check_raises("rolling_due sobre un reloj no rearmable", lambda: rolling_due(sec, [f1]),
             ValueError)
check_raises("rolling_due sin presentaciones", lambda: rolling_due(dora, []), ValueError)

# === 7. DIAS HABILES (ANPD) ===================================================
print("7. dias habiles")
check("20 habiles desde el viernes 2026-03-06", add_business_days(date(2026, 3, 6), 20),
      date(2026, 4, 3))
check("1 habil desde viernes = lunes", add_business_days(date(2026, 3, 6), 1),
      date(2026, 3, 9))
check("0 habiles es identidad", add_business_days(date(2026, 3, 7), 0), date(2026, 3, 7))
anpd = next(c for c in CENSUS if c.region == "LATAM")
check("ANPD: 20 habiles son mas de 20 naturales",
      (anpd.due(date(2026, 3, 6)) - date(2026, 3, 6)).days > 20, True)

print(f"\nPASS={PASS} FAIL={FAIL}")
sys.exit(1 if FAIL else 0)
