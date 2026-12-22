#!/usr/bin/env python3
"""Puerta de calidad del pase 61 de `enterprise-kb`.

Se escribe y se CORRE ANTES del commit.  Cada control asierta una convención
MEDIDA en el árbol pre-pase (`5016a9a`), no heredada de otra industria: el pase
64 de `energy` probó que medir una convención no basta, hay que asertarla en
código (`64-L13`).

Uso:  python3 -I auditoria.py [--vivos]
      --vivos añade el barrido de `git ls-remote` (red, ~1 s por slug).
"""

from __future__ import annotations

import pathlib
import re
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[3]
FICHEROS = [
    "agents/top.md", "agents/trending.md",
    "repos/foundations.md", "repos/trending.md",
    "verticals/solutions.md",
    "intel/market.md", "intel/trends.md",
    "compose/patterns.md",
]
PILA = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
TRENDING = ["agents/trending.md", "repos/trending.md"]
REGIONES = ["North America", "EMEA", "APAC", "LATAM", "Global"]
PASE, FECHA = 61, "2026-12-22"

fallos: list[str] = []
avisos: list[str] = []


def c(nombre: str, ok: bool, detalle: str = "") -> bool:
    print(f"  [{'ok  ' if ok else 'FALLO'}] {nombre}" + (f" :: {detalle}" if detalle else ""))
    if not ok:
        fallos.append(nombre)
    return ok


def texto(f: str) -> str:
    return (RAIZ / f).read_text()


print("== C1-C3 · Cabecera YAML, vocabulario cerrado de región, fin de fichero ==")
for f in FICHEROS:
    t = texto(f)
    m = re.match(r"^---\nindustry: (.+)\nregion: (.+)\nupdated: (.+)\n---\n", t)
    if not c(f"C1 {f} cabecera exacta de 3 claves", bool(m)):
        continue
    ind, reg, upd = m.groups()
    c(f"C2 {f} region en el conjunto cerrado", reg in REGIONES, reg)
    c(f"C1 {f} industry/updated", ind == "enterprise" and upd == FECHA, f"{ind} / {upd}")
    c(f"C3 {f} termina en un solo salto de linea",
      t.endswith("\n") and not t.endswith("\n\n"))

print("== C4 · La pila de citas mide 4 y la nueva encabeza ==")
for f in PILA:
    lineas = texto(f).split("\n")
    citas = [i for i, l in enumerate(lineas) if l.startswith("> ## ")]
    c(f"C4 {f} pila == 4", len(citas) == 4, str(len(citas)))
    c(f"C4 {f} pase {PASE} en la linea 9",
      bool(citas) and citas[0] == 8 and f"Pase {PASE}," in lineas[citas[0]],
      f"linea {citas[0]+1 if citas else '-'}")
    # la pila DESCIENDE
    nums = [int(re.search(r"Pase (\d+),", lineas[i]).group(1)) for i in citas
            if re.search(r"Pase (\d+),", lineas[i])]
    c(f"C4 {f} la pila desciende", nums == sorted(nums, reverse=True), str(nums))

print("== C5 · APPEND-ONLY: un solo marcador (latest), a nivel de ENCABEZADO ==")
for f in TRENDING:
    lineas = texto(f).split("\n")
    # Un `(latest)` en PROSA no es dato: sólo cuentan los que encabezan seccion.
    cabeceras = [i for i, l in enumerate(lineas) if l.startswith("## ") and "(latest)" in l]
    c(f"C5 {f} exactamente 1 encabezado (latest)", len(cabeceras) == 1, str(len(cabeceras)))
    c(f"C5 {f} y es el del pase {PASE}, en la linea 11",
      bool(cabeceras) and cabeceras[0] == 10 and "sexagesimoprimer" in lineas[cabeceras[0]])
    secs = [i for i, l in enumerate(lineas) if re.match(r"^## 20\d\d-\d\d-\d\d", l)]
    c(f"C5 {f} la seccion nueva precede a la del pase 60",
      bool(secs) and secs[0] == 10)

print("== C6 · intel/trends.md: ASCENDENTE, sin huecos, maximo 37 ==")
nums = [int(x) for x in re.findall(r"^## (\d+)\.", texto("intel/trends.md"), re.M)]
c("C6 ascendente y sin huecos", nums == list(range(1, len(nums) + 1)), f"1..{len(nums)}")
c("C6 maximo == 37", nums[-1] == 37, str(nums[-1]))

print("== C7 · compose/patterns.md: Receta ASCENDENTE, maximo 187 ==")
rec = [int(x) for x in re.findall(r"^## Receta (\d+)", texto("compose/patterns.md"), re.M)]
c("C7 ascendente", rec == sorted(rec), "")
c("C7 maximo == 187", rec[-1] == 187, str(rec[-1]))

print("== C8 · intel/market.md: UNA rubrica de region, las CUATRO, y pase 61 el primero de cada una ==")
t = texto("intel/market.md")
c("C8 una sola `## Opportunities by region`", t.count("\n## Opportunities by region\n") == 1)
for r in ["North America", "EMEA", "APAC", "LATAM"]:
    i = t.find(f"\n### {r}\n")
    c(f"C8 existe `### {r}`", i >= 0)
    if i < 0:
        continue
    resto = t[i:]
    j4 = resto.find("\n#### ")
    primero = resto[j4:j4 + 120].strip() if j4 >= 0 else ""
    c(f"C8 {r}: el primer #### es el del pase {PASE}",
      primero.startswith(f"#### 📌 Pase {PASE}, {FECHA}"), primero[:60])
c("C8 no hay seccion de region fuera del vocabulario",
  not re.search(r"^### (Latam|LatAm|Europe|Brazil|Brasil|Asia)\b", t, re.M))

print("== C9 · MARCADOR-COMO-DATO: una cabecera SIN separador ni datos debajo ==")
# El defecto que la flota describe no es «una fila dice Nombre|Repo»: es una fila
# de cabecera o de ejemplo COMPILADA COMO DATO.  Una cabecera legitima va seguida
# de la fila separadora `|---|` y de al menos una fila con contenido.  La primera
# version de este control disparo 5 veces, las 5 sobre cabeceras legitimas con
# separador y datos debajo -> se reinspeccionaron las filas ANTES de tocar el
# detector (es la leccion de `automotive`, 6 de 6 falsos positivos) y se estrecho
# el detector, no se relajo la regla.
PLANTILLAS = [
    r"Nombre\s*\|\s*Repo", r"Name\s*\|\s*Repo",
    r"owner/repo", r"\bTBD\b", r"\bxxx\b", r"\bFIXME\b",
    r"Agente\s*\|\s*Repo\s*\|\s*Licencia\s*\|\s*$",
]
for f in FICHEROS:
    lineas = texto(f).split("\n")
    malas = []
    for i, l in enumerate(lineas):
        if not l.startswith("|"):
            continue
        # Un token entre acentos graves es una CITA, no un dato.  Este control
        # disparo en `agents/trending.md:1340`, que es una fila de datos de una
        # tabla HISTORICA cuyo propio texto documenta el mismo falso positivo de
        # un pase anterior: la puerta reprodujo el falso positivo que la KB ya
        # tenia escrito (`61-L9`).  Mismo principio que `automotive`: una
        # etiqueta con un VALOR al lado esta exenta.
        sin_citas = re.sub(r"`[^`]*`", "", l)
        if not any(re.search(p, sin_citas, re.I) for p in PLANTILLAS):
            continue
        sig = lineas[i + 1] if i + 1 < len(lineas) else ""
        sig2 = lineas[i + 2] if i + 2 < len(lineas) else ""
        es_cabecera = re.match(r"^\|[\s\-:|]+\|$", sig.strip()) and sig2.startswith("|")
        if not es_cabecera:
            malas.append(i + 1)
    c(f"C9 {f} sin cabeceras compiladas como dato", not malas, str(malas))

print("== C10 · El nombre NO CANONICO no se publica como fila viva EN EL TEXTO NUEVO ==")
# Alcance correcto: el texto que ESTE pase escribe.  Las secciones historicas son
# un registro fechado de lo que la KB dijo entonces y reescribirlas destruiria el
# append-only; lo que se hace con ellas es CONTARLAS y declararlas, no borrarlas.
CORTES = {
    "agents/top.md": "> ## 🔄 Pase 60,",
    "repos/foundations.md": "> ## 🔄 Pase 60,",
    "verticals/solutions.md": "> ## 🔄 Pase 60,",
    "agents/trending.md": "## 2026-12-22 — sexagésimo pase —",
    "repos/trending.md": "## 2026-12-22 — sexagésimo pase —",
}
APPEND = {
    "intel/market.md": "\n### 📊 Resumen del pase 61 (2026-12-22) — Puerta 35\n",
    "intel/trends.md": "\n## 34. El rol que una bifurcación asigna",
    "compose/patterns.md": "\n## Receta 185 —",
}
NO_CANONICO = "ossf/security-insights-spec"
heredadas = 0
for f in FICHEROS:
    t_f = texto(f)
    corte = CORTES.get(f)
    if corte and corte in t_f:
        nuevo, viejo_txt = t_f.split(corte, 1)
    elif f in APPEND:
        # El texto nuevo esta al FINAL (append).  El limite es un ANCLA, nunca un
        # desplazamiento en bytes: la primera version uso `-26000` y barrio texto
        # del pase 60 hacia dentro, fabricando 3 fallos (`61-L10`).
        anc = APPEND[f]
        assert anc in t_f, f"ancla de append no encontrada en {f}: {anc}"
        viejo_txt, nuevo = t_f.split(anc, 1)
    else:
        nuevo, viejo_txt = "", t_f
    heredadas += viejo_txt.count(NO_CANONICO)
    malas = []
    for m in re.finditer(re.escape(NO_CANONICO), nuevo):
        ctx = nuevo[max(0, m.start() - 300):m.start() + 160]
        if not any(k in ctx for k in ("422", "no canónico", "no canonico", "CORRECCIÓN",
                                      "canónico es", "durante dos pases", "nombre viejo")):
            malas.append(nuevo[:m.start()].count("\n") + 1)
    c(f"C10 {f} texto nuevo limpio o con contexto de correccion", not malas, str(malas))
avisos.append(
    f"C10 DECLARADO, NO ARREGLADO: {heredadas} apariciones de `{NO_CANONICO}` en secciones "
    f"HISTORICAS (pases 59-60). Son filas vivas con un nombre que hoy devuelve 422; se cuentan "
    f"y se publican como defecto heredado (`2061-G9`), no se reescribe la historia."
)

print("== C11 · El sobre sellado sigue siendo byte-identico ==")
sobre = RAIZ / "compose" / "predictions_pase61.md"
sha = subprocess.run(["sha256sum", str(sobre)], capture_output=True, text=True).stdout[:12]
c("C11 sha256_12 == 94a5f57ec72a", sha == "94a5f57ec72a", sha)
c("C11 tamano == 7591 B", sobre.stat().st_size == 7591, str(sobre.stat().st_size))

print("== C12 · La suite del artefacto pasa ==")
r = subprocess.run([sys.executable, "-I", "linaje_test.py"],
                   cwd=pathlib.Path(__file__).parent, capture_output=True, text=True)
c("C12 linaje_test.py en verde", r.returncode == 0, r.stdout.strip().splitlines()[-1] if r.stdout else "")

print("== C13 · Coherencia de lo DECLARADO (no se afirma lo que no se hizo) ==")
tt = texto("agents/trending.md")
c("C13 eur-lex se declara como connect_rejected, no como leido",
  "connect_rejected" in tt and "27.º pase sin host normativo primario" in tt)
c("C13 se declara 0 terceros ejecutados",
  "0 repositorios de terceros clonados o ejecutados" in tt)
c("C13 se declara 0 acciones hacia fuera",
  "0 acciones hacia fuera" in tt and "DECLARADO Y NO HECHO" in tt)

print("== C14 · Toda cifra de bytes publicada en el texto nuevo esta medida ==")
MEDIDAS = {"8.544", "8.564", "8.115", "19.069", "789", "1.435", "43.529", "8.592",
           "39.965", "18.002", "15.057", "13.277", "2.232", "262.666", "11.355",
           "1.707", "7.591"}
for f in ["agents/trending.md", "repos/foundations.md", "agents/top.md"]:
    t = texto(f)
    seccion = t[:t.find("## 2026-12-22 — sexagésimo pase —")] if "sexagésimo pase —" in t else t[:40000]
    citadas = set(re.findall(r"\*\*([\d.]+) ?B(?:ytes)?\*\*", seccion))
    desconocidas = {x for x in citadas if x not in MEDIDAS}
    c(f"C14 {f} sin cifras de bytes sin medir", not desconocidas, str(desconocidas))

if "--vivos" in sys.argv:
    print("== C15 · Barrido de vida por `refs` (NUNCA por el codigo de salida de un pipe) ==")
    SLUGS = ["ossf/security-insights", "SAP/fork-metadata-standard", "CycloneDX/specification",
             "anchore/syft", "ossf/si-tooling", "ossf/scorecard", "orcwg/cra-hub",
             "jantman/repostatus.org", "maximhq/bifrost", "odoo/odoo", "nocobase/nocobase",
             "twentyhq/twenty", "idempiere/idempiere", "metasfresh/metasfresh",
             "apache/ofbiz-framework", "krayin/laravel-crm", "Dolibarr/dolibarr",
             "frappe/erpnext", "hcengineering/platform", "OpenHands/OpenHands",
             "crewAIInc/crewAI", "run-llama/llama_index", "langchain-ai/langgraph",
             "openai/openai-agents-python", "microsoft/semantic-kernel",
             "pydantic/pydantic-ai", "microsoft/agent-framework", "BerriAI/litellm",
             "ydnmu/scorecard", "laurentsimon/scorecard",
             "gmilano/repo-inventado-control-p61"]
    for s in SLUGS:
        p = subprocess.run(["git", "ls-remote", f"https://github.com/{s}"],
                           capture_output=True, text=True, timeout=60)
        refs = len([l for l in p.stdout.splitlines() if l.strip()])
        esperado_muerto = s.startswith("gmilano/repo-inventado")
        ok = (refs == 0) if esperado_muerto else (refs >= 1)
        c(f"C15 {s} {'MUERTO (control)' if esperado_muerto else 'vivo'}", ok, f"refs={refs}")

print()
print(f"Controles con fallo: {len(fallos)}")
for x in fallos:
    print(f"  🔴 {x}")
for x in avisos:
    print(f"  ⚠️  {x}")
print("🟢 VERDE" if not fallos else "🔴 ROJO — no se commitea hasta arreglarlo")
sys.exit(1 if fallos else 0)
