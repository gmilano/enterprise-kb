"""Aserciones del pase 56. `python3 -I asiento_huerfano_test.py`; PASS/FAIL al final."""
import os, sys
# `-I` (modo aislado) quita el directorio del script de sys.path: se repone a mano,
# que es la unica razon por la que este fichero empieza con dos lineas de fontaneria.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asiento_huerfano import (
    EU_AI_ACT, BR_LGPD_RES18, KR_AI_BASIC, RegistryEntry, gap_has_clock, NOBODY,
    ORGANISATION, REPRESENTATIVE,
)

P = F = 0


def check(label, got, want):
    global P, F
    if got == want:
        P += 1
    else:
        F += 1
        print(f"  FAIL {label}: got={got!r} want={want!r}")


# --- El hallazgo central: el asiento europeo queda huerfano -------------------
eu = RegistryEntry("s", "Despacho UE", EU_AI_ACT, mandate_terminated=True)
check("UE: el campo se vuelve falso", eu.field_is_false, True)
check("UE: nadie soporta el deber tras la extincion", eu.duty_bearer_after_termination, NOBODY)
check("UE: asiento HUERFANO", eu.is_orphaned, True)

# Antes de la extincion el deber SI tiene titular: el propio representante.
eu_vivo = RegistryEntry("s", "Despacho UE", EU_AI_ACT)
check("UE: vigente no es huerfano", eu_vivo.is_orphaned, False)
check("UE: vigente, titular = representante", eu_vivo.duty_bearer_after_termination, REPRESENTATIVE)
check("UE: veredicto vigente", eu_vivo.verdict(), "VIGENTE")

# --- La inversion brasilena: no hay hueco porque el deber es de la organizacion
br = RegistryEntry("s", "Encarregado Ltda.", BR_LGPD_RES18, mandate_terminated=True,
                   substitute_designated=True)
check("BR: cubierto por sustituto", br.field_is_false, False)
check("BR: nunca huerfano", br.is_orphaned, False)
check("BR: titular = organizacion", br.duty_bearer_after_termination, ORGANISATION)

# Y aunque NO se designe sustituto, el asiento es falso pero NO huerfano:
# el art. 8 deja el deber en la organizacion, que no puede dimitir de si misma.
br_sin = RegistryEntry("s", "Encarregado Ltda.", BR_LGPD_RES18, mandate_terminated=True)
check("BR: falso sin sustituto", br_sin.field_is_false, True)
check("BR: falso PERO con titular", br_sin.is_orphaned, False)

# --- Corea: deber de reportar, sin reloj --------------------------------------
kr = RegistryEntry("s", "Agente KR", KR_AI_BASIC, mandate_terminated=True)
check("KR: falso pero con titular", kr.is_orphaned, False)

# --- NINGUN regimen medido resuelve el hueco con un PLAZO ---------------------
for r in (EU_AI_ACT, BR_LGPD_RES18, KR_AI_BASIC):
    check(f"sin reloj: {r.name}", gap_has_clock(r), False)

# --- El control que delata el error de modelado -------------------------------
# Si alguien "arregla" el modelo haciendo que el deber europeo sobreviva al
# mandato, este aserto cae y avisa de que se ha borrado el hallazgo del pase.
check("UE: el deber ES tarea del mandato", EU_AI_ACT.update_duty_is_mandate_task, True)
check("BR: el deber NO es tarea del mandato", BR_LGPD_RES18.update_duty_is_mandate_task, False)

# --- Y la asimetria estructural, en una sola asercion -------------------------
check("solo la UE deja asiento huerfano",
      [RegistryEntry("s", "x", r, mandate_terminated=True).is_orphaned
       for r in (EU_AI_ACT, BR_LGPD_RES18, KR_AI_BASIC)],
      [True, False, False])

print(f"PASS={P} FAIL={F}")
raise SystemExit(1 if F else 0)
