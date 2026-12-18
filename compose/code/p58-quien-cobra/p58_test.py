"""Aserciones del pase 58. `python3 -I p58_test.py`; PASS/FAIL al final.

Hereda la disciplina de los pases 56 y 57 (modulo + test, sin dependencias,
ninguna funcion perdida) y anade TRES baterias nuevas. Cada comprobacion nueva
se demuestra que DISPARA: por cada positivo que FIRE hay un negativo que SILENT.

Los textos de licencia usados como fixture son FRAGMENTOS LITERALES leidos por
bytes de `raw.githubusercontent.com` el 2026-12-18 sobre la rama por defecto
MEDIDA de cada repositorio; el fichero `fixtures_licencia.py` dice de donde
sale cada uno. No hay red en este test.
"""
import os, sys
# `-I` (modo aislado) quita el directorio del script de sys.path: se repone a
# mano, que es la unica razon por la que este fichero empieza asi.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from vigilancia import (
    CRA_CUSTODIO, CRA_FABRICANTE, AI_ACT_REPRESENTANTE, NA_FISCAL_GENERAL,
    cobrable, queda_obligacion_tras_eximir_la_multa,
    MULTA, ORDEN_CORRECTORA, NINGUNO,
    DESIGNADA, NO_DESIGNADA, DESCONOCIDO,
)
from licencia import (
    familia, ejes_de_particion, expresable_en_un_campo_spdx, DESCONOCIDA,
    POR_DIRECTORIO, POR_MARCA_DE_FICHERO, POR_PROCEDENCIA, SIN_PARTICION,
)
from identidad import (
    veredicto, mismo_objeto,
    MUDADO, NO_INDEXADO, INEXISTENTE, VIVO, INDETERMINADO,
)
from fixtures_licencia import (
    ODOO_20, TWENTY, CREWAI, AUTOGEN_DOCS, AUTOGEN_CODE, AUTOGPT, MCP_SERVERS,
    LANGFUSE, PHOENIX, AULITE, NEMO, ORCWG, VAULT_MIT, GPL3_CON_SECCION_13,
)

P = F = 0


def check(label, got, want):
    global P, F
    ok = got == want
    P, F = (P + 1, F) if ok else (P, F + 1)
    print(("  ok   " if ok else "  FAIL ") + label + ("" if ok else f"  got={got!r} want={want!r}"))


print("== A. Puerta 32: la multa y la ORDEN son instrumentos distintos ==")
check("custodio CRA: NO hay multa (art. 64(10)(b))",
      MULTA in CRA_CUSTODIO.instrumentos(), False)
check("custodio CRA: SI hay orden correctora (art. 52(3))",
      ORDEN_CORRECTORA in CRA_CUSTODIO.instrumentos(), True)
check("CORRECCION AL PASE 57: eximir la multa NO saca del procedimiento",
      queda_obligacion_tras_eximir_la_multa(CRA_CUSTODIO), True)
check("fabricante CRA: los dos instrumentos",
      CRA_FABRICANTE.instrumentos(), [MULTA, ORDEN_CORRECTORA])
check("del custodio NO se puede cobrar, y por la razon correcta",
      cobrable(CRA_CUSTODIO)[1], "el instrumento no alcanza a esta clase de operador")

print("== B. Las dos causas de N = 0 son INDEPENDIENTES y se distinguen ==")
# Esta es la bateria que decide el mecanismo M1 del sobre: un N = 0 por falta de
# autoridad y un N = 0 por falta de instrumento se parecen desde fuera.
check("FIRE  sin autoridad designada no se cobra aunque el instrumento exista",
      cobrable(AI_ACT_REPRESENTANTE, NO_DESIGNADA)[0], False)
check("FIRE  y la causa que se devuelve es la de la AUTORIDAD",
      "autoridad designada" in cobrable(AI_ACT_REPRESENTANTE, NO_DESIGNADA)[1], True)
check("FIRE  con autoridad designada SI se cobra",
      cobrable(AI_ACT_REPRESENTANTE, DESIGNADA)[0], True)
check("FIRE  el estado DESCONOCIDO no se presume designado",
      cobrable(AI_ACT_REPRESENTANTE, DESCONOCIDO)[0], False)
# SILENT: las dos causas no se confunden la una con la otra.
check("SILENT la causa del custodio NO es la autoridad",
      "autoridad designada" in cobrable(CRA_CUSTODIO, NO_DESIGNADA)[1], False)
check("SILENT North America no tiene orden correctora de producto",
      ORDEN_CORRECTORA in NA_FISCAL_GENERAL.instrumentos(), False)

print("== C. La regla de familia CORREGIDA: linea 1 falla y se demuestra ==")
# FIRE: los tres casos reales en que la LINEA 1 de `travel` 77 no basta.
check("FIRE  odoo nombra LGPL, y NO en la linea 1",
      familia(ODOO_20)[0], "LGPL")
check("FIRE  odoo: el escalon es 1 pero la linea NO es la 1",
      (familia(ODOO_20)[1], familia(ODOO_20)[2] > 1), (1, True))
check("FIRE  twenty nombra AGPL despues de la excepcion del art. 7",
      familia(TWENTY)[0], "AGPL")
check("FIRE  twenty: la linea que nombra esta MUY por debajo de la 1",
      familia(TWENTY)[2] > 10, True)
check("FIRE  crewAI: NINGUNA linea nombra -> decide la CLAUSULA DE CONCESION",
      (familia(CREWAI)[0], familia(CREWAI)[1]), ("MIT", 2))
check("FIRE  autogen: el fichero LICENSE es CC-BY-4.0, no una licencia de software",
      familia(AUTOGEN_DOCS)[0], "CC-BY-4.0")
check("FIRE  autogen: y LICENSE-CODE si es MIT -> la insignia escogio el otro",
      familia(AUTOGEN_CODE)[0], "MIT")
check("FIRE  phoenix es Elastic License 2.0, no permisiva",
      familia(PHOENIX)[0], "ELv2")
check("FIRE  aulite es Business Source License, no permisiva",
      familia(AULITE)[0], "BUSL")
check("FIRE  NeMo Guardrails es Apache por bytes pese a NOASSERTION",
      familia(NEMO)[0], "Apache")
check("FIRE  orcwg/cra-hub es CC-BY-4.0: licencia de DOCUMENTO, no de codigo",
      familia(ORCWG)[0], "CC-BY-4.0")
# SILENT: los controles negativos del lector de familia.
check("SILENT no adivina familia donde no hay ninguna",
      familia("Este fichero no dice nada de licencias.\nNada.")[0], DESCONOCIDA)
check("SILENT un texto vacio tampoco es una familia",
      familia("")[0], DESCONOCIDA)
# SILENT->FIRE: la contaminacion que `travel` 77 encontro NO debe repetirse.
# La GPL-3.0 nombra a la AGPL en su seccion 13; la primera linea que nombra
# sigue siendo la GPL, asi que el lector debe decir GPL y no AGPL.
check("SILENT->FIRE  GPL-3.0 con su seccion 13 NO se lee como AGPL",
      familia(GPL3_CON_SECCION_13)[0], "GPL")

print("== D. La licencia como FUNCION DEL CAMINO: tres ejes, los tres medidos ==")
check("FIRE  AutoGPT particiona por DIRECTORIO (autogpt_platform/)",
      POR_DIRECTORIO in ejes_de_particion(AUTOGPT), True)
check("FIRE  langfuse particiona por DIRECTORIO ('Portions of this software')",
      POR_DIRECTORIO in ejes_de_particion(LANGFUSE), True)
check("FIRE  el vault del AI Act particiona por DIRECTORIO (tools/ vs texto UE)",
      POR_DIRECTORIO in ejes_de_particion(VAULT_MIT), True)
check("FIRE  twenty particiona por MARCA DE FICHERO (y tiene DOS ejes)",
      POR_MARCA_DE_FICHERO in ejes_de_particion(TWENTY), True)
check("FIRE  MCP servers particiona por PROCEDENCIA DE LA CONTRIBUCION",
      POR_PROCEDENCIA in ejes_de_particion(MCP_SERVERS), True)
check("FIRE  y por eso NO cabe en un unico campo SPDX",
      expresable_en_un_campo_spdx(MCP_SERVERS), False)
# SILENT: una licencia limpia no se marca como particionada.
check("SILENT crewAI MIT limpia NO esta particionada",
      ejes_de_particion(CREWAI), [SIN_PARTICION])
check("SILENT y por tanto SI cabe en un campo SPDX",
      expresable_en_un_campo_spdx(CREWAI), True)
check("SILENT odoo LGPL plana tampoco esta particionada",
      ejes_de_particion(ODOO_20), [SIN_PARTICION])

print("== E. El canal de IDENTIDAD y la desambiguacion del 422 ==")
# FIRE: los tres veredictos que este pase midio de verdad.
check("FIRE  MetaGPT: 422 en indice + SHA en ls-remote + otro full_name = MUDADO",
      veredicto(False, "11cdf466", "FoundationAgents/MetaGPT", "geekan/MetaGPT"), MUDADO)
check("FIRE  NeMo-Guardrails: mismo patron = MUDADO",
      veredicto(False, "88968bb5", "NVIDIA-NeMo/Guardrails", "NVIDIA/NeMo-Guardrails"), MUDADO)
check("FIRE  oso/oso: 422 y ls-remote vacio = INEXISTENTE",
      veredicto(False, None, "osohq/oso", "oso/oso"), INEXISTENTE)
check("FIRE  eudi-wallet-it-docs: existe, no indexado, sin sucesor = NO_INDEXADO",
      veredicto(False, "8440b8db", None, "italia/eudi-wallet-it-docs"), NO_INDEXADO)
check("FIRE  un repo en el indice es VIVO sin mirar otra cosa",
      veredicto(True, None, None, "crewAIInc/crewAI"), VIVO)
# FIRE: identidad PROBADA por SHA (cierra 2057-G2).
check("FIRE  mismo HEAD = mismo objeto, probado",
      mismo_objeto("2ffc889e", "2ffc889e"), True)
check("FIRE  HEAD distinto = objeto distinto",
      mismo_objeto("2ffc889e", "5cc7bd67"), False)
# SILENT: los controles negativos del canal.
check("SILENT un SHA ausente no prueba NADA en ninguna direccion",
      mismo_objeto(None, "2ffc889e"), None)
check("SILENT dos ausencias tampoco prueban identidad",
      mismo_objeto(None, None), None)
check("SILENT mismo nombre en indice y pedido NO es una mudanza",
      veredicto(False, "abc12345", "mindsdb/mindshub", "mindsdb/mindshub"), INDETERMINADO)

print(f"\nPASS={P} FAIL={F}")
sys.exit(1 if F else 0)
