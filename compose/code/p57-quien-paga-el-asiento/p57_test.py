"""Aserciones del pase 57. `python3 -I p57_test.py`; PASS/FAIL al final.

Hereda la disciplina del pase 56 (módulo + test, sin dependencias) y añade DOS
baterías nuevas. Cada comprobación nueva se demuestra que DISPARA: por cada
positivo que FIRE hay un negativo que SILENT.
"""
import os, sys
# `-I` (modo aislado) quita el directorio del script de sys.path: se repone a
# mano, que es la unica razon por la que este fichero empieza asi.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sancion import (
    AI_ACT_REPRESENTANTE, AI_ACT_PROHIBIDAS, CRA_REPRESENTANTE,
    CRA_VULNERABILIDADES, KR_AI_BASIC, BR_LGPD, NA_SIN_FIGURA,
    Exposicion, terminar_mandato, HIGHER, LOWER, FIXED, NONE,
    WORLDWIDE, NATIONAL,
)
from mudanzas import (
    clasificar_mudanza, construir_encima,
    GRADUACION, GOBERNANZA, OCASO, RENOMBRE, DESCONOCIDA,
)

P = F = 0


def check(label, got, want):
    global P, F
    ok = got == want
    P, F = (P + 1, F) if ok else (P, F + 1)
    print(("  ok   " if ok else "  FAIL ") + label + ("" if ok else f"  got={got!r} want={want!r}"))


print("== A. La cuantia existe y esta numerada (C1 del sobre) ==")
# Empresa grande: 2.000 M EUR de volumen mundial -> el 3 % (60 M) supera los 15 M.
check("art. 99(4)(b), grande: gana el porcentaje",
      AI_ACT_REPRESENTANTE.cuantia(2_000_000_000), 60_000_000.0)
# Empresa pequena: el MISMO tramo, selector invertido por art. 99(6).
check("art. 99(6), pyme: el selector se INVIERTE y gana el menor",
      AI_ACT_REPRESENTANTE.cuantia(2_000_000_000, es_pequena=True), 15_000_000.0)
# Y para una pyme de verdad pequena el porcentaje es lo menor.
check("art. 99(6), pyme de 10 M: gana el porcentaje por ser el menor",
      AI_ACT_REPRESENTANTE.cuantia(10_000_000, es_pequena=True), 300_000.0)
check("el tramo del art. 5 es OTRO y no alcanza al art. 22",
      (AI_ACT_PROHIBIDAS.fijo, AI_ACT_PROHIBIDAS.porcentaje), (35_000_000, 7.0))
check("la base del AI Act es MUNDIAL", AI_ACT_REPRESENTANTE.base, WORLDWIDE)

print("== B. El contraste entre dos reglamentos europeos (C3) ==")
check("CRA representante por debajo del AI Act",
      CRA_REPRESENTANTE.cuantia(2_000_000_000) < AI_ACT_REPRESENTANTE.cuantia(2_000_000_000), True)
check("CRA art. 64(2) es el tramo alto de la CRA",
      CRA_VULNERABILIDADES.porcentaje > CRA_REPRESENTANTE.porcentaje, True)
# FIRE: la CRA exime al steward abierto.
check("FIRE  la CRA exime de multa al steward de software abierto",
      CRA_REPRESENTANTE.exime_a_steward_abierto, True)
# SILENT: el AI Act NO tiene esa exencion. Es el control negativo de la rama.
check("SILENT el AI Act no exime a nadie por ser abierto",
      AI_ACT_REPRESENTANTE.exime_a_steward_abierto, False)

print("== C. Las regiones: la cuantia mide de que familia copio (C4) ==")
check("Corea: cuantia FIJA, el volumen no la mueve",
      KR_AI_BASIC.cuantia(1_000_000_000_000) == KR_AI_BASIC.cuantia(1), True)
check("Corea: 30 M KRW", KR_AI_BASIC.cuantia(0), 30_000_000.0)
check("Brasil: base NACIONAL, no mundial", BR_LGPD.base, NATIONAL)
check("Brasil: el tope por infraccion MUERDE sobre facturacion grande",
      BR_LGPD.cuantia(10_000_000_000), 50_000_000.0)
check("Brasil: sin tope que muerda, manda el 2 %",
      BR_LGPD.cuantia(1_000_000_000), 20_000_000.0)
check("North America: no hay figura, luego no hay multa",
      NA_SIN_FIGURA.cuantia(2_000_000_000), None)

print("== D. LA PUERTA 31: la cifra y el buzon son el mismo hecho ==")
antes = Exposicion(tiene_representante=True)
check("con representante: hay punto de notificacion en la Union",
      antes.punto_de_notificacion_en_la_union(), "authorised representative")
check("con representante: el asiento no es falso", antes.asiento_es_falso(), False)
check("con representante: ejecutable sin cooperacion internacional",
      antes.es_ejecutable_sin_cooperacion_internacional(), True)

despues = terminar_mandato(antes)
check("art. 22(4): el asiento pasa a ser FALSO", despues.asiento_es_falso(), True)
check("art. 22(4): la autoridad SI se entera (`immediately`)",
      despues.autoridad_informada, True)
# El matiz que corrige mi propio mecanismo `M1`, declarado perdible y partido:
check("el DESTINATARIO sigue existiendo (no es «nadie paga»)",
      len(despues.destinatario_de_la_multa()) > 0, True)
check("FIRE  lo que desaparece es el PUNTO DE NOTIFICACION, no el deudor",
      despues.punto_de_notificacion_en_la_union(), None)
check("FIRE  cobrar exige cooperacion internacional",
      despues.es_ejecutable_sin_cooperacion_internacional(), False)
check("y la multa aplicable sigue siendo la misma cifra",
      AI_ACT_REPRESENTANTE.cuantia(2_000_000_000), 60_000_000.0)

print("== E. Clasificador de mudanzas (Receta 174) — cada FIRE con su SILENT ==")
# FIRE: graduacion a org eponima. Los cuatro casos reales del pase 57.
for v, n in (("All-Hands-AI/OpenHands", "OpenHands/OpenHands"),
             ("google/gvisor", "gvisor/gvisor"),
             ("huggingface/safetensors", "safetensors/safetensors"),
             ("CycloneDX/cdxgen", "cdxgen/cdxgen"),
             ("ossf/gemara", "gemaraproj/gemara"),
             ("robusta-dev/holmesgpt", "HolmesGPT/holmesgpt")):
    check(f"FIRE  graduacion: {v} -> {n}", clasificar_mudanza(v, n), GRADUACION)
# FIRE: ocaso. Y se comprueba ANTES que cualquier otra rama.
check("FIRE  ocaso: grafana/oncall -> grafana-cold-storage/oncall",
      clasificar_mudanza("grafana/oncall", "grafana-cold-storage/oncall"), OCASO)
check("FIRE  y el ocaso prohibe construir encima",
      construir_encima(OCASO), False)
# FIRE: gobernanza.
check("FIRE  fundacion: nexb -> aboutcode-org",
      clasificar_mudanza("nexb/scancode-toolkit", "aboutcode-org/scancode-toolkit"), GOBERNANZA)
check("FIRE  consorcio: openwallet-foundation -> digital-credential-frameworks",
      clasificar_mudanza("openwallet-foundation/credo-ts",
                         "digital-credential-frameworks/credo-ts"), GOBERNANZA)
# FIRE: renombre con el mismo dueno.
check("FIRE  renombre: ever-co/ever-gauzy -> ever-co/gauzy",
      clasificar_mudanza("ever-co/ever-gauzy", "ever-co/gauzy"), RENOMBRE)
# SILENT: los controles negativos. Si estos disparan, el clasificador adivina.
check("SILENT no se inventa clase para un traspaso cualquiera",
      clasificar_mudanza("common-fate/granted", "fwdcloudsec/granted"), DESCONOCIDA)
check("SILENT un no-cambio no es una mudanza",
      clasificar_mudanza("odoo/odoo", "odoo/odoo"), DESCONOCIDA)
check("SILENT construir encima SI se permite fuera del ocaso",
      all(construir_encima(c) for c in (GRADUACION, GOBERNANZA, RENOMBRE, DESCONOCIDA)), True)
# El caso de borde que ordena las ramas: un dueno de almacen frio que ADEMAS
# contendria el token de fundacion. OCASO debe ganar.
check("SILENT->FIRE  el ocaso gana a la fundacion en el orden de ramas",
      clasificar_mudanza("x/y", "some-foundation-cold-storage/y"), OCASO)

print(f"\nPASS={P} FAIL={F}")
sys.exit(1 if F else 0)
