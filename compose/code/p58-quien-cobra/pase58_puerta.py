"""Puerta de higiene del corpus, pase 58. `python3 -I pase58_puerta.py`

Hereda las comprobaciones que la flota viene exigiendo y anade UNA nueva, que se
demuestra que DISPARA (ver `--autotest`). Paga ademas la deuda 4 de `travel` 77:

    TODA CONDICION QUE EL MEDIDOR IMPRIME SE CUENTA, Y EL MEDIDOR ASEVERA QUE
    LEYO ALGO.

En el pase 77 de `travel` la puerta imprimia `SIN FRONTMATTER` y NO lo sumaba a
`total_defectos`, de modo que salia 0 sobre un corpus con 5 ficheros rotos. Aqui
cada rama que imprime un defecto hace `+= 1` sobre el mismo contador, y la
primera asercion del programa es que el corpus NO ESTA VACIO.
"""
import os, re, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]
REGIONES_VALIDAS = {"North America", "EMEA", "APAC", "LATAM", "Global"}
HOY = "2026-12-18"
TRENDING = ["agents/trending.md", "repos/trending.md"]

# Los seis repos cuya licencia NO cabe en un campo SPDX (hallazgo 4 del pase 58).
# La comprobacion NUEVA: si una fila los nombra, la fila debe llevar marca de
# particion. Si no, la tabla esta publicando una licencia que no existe.
PARTICIONADOS = {
    "Significant-Gravitas/AutoGPT": ["Polyform", "autogpt_platform"],
    "microsoft/autogen": ["LICENSE-CODE", "CC-BY-4.0", "docs", "DOCUMENTO"],
    "langfuse/langfuse": ["particionada", "Portions", "ClickHouse", "carve-out", "core"],
    "modelcontextprotocol/servers": ["TRANSICI", "PROCEDENCIA", "transition",
                                     "contribuci", "/tree/main/src/", "pyproject.toml"],
    "twentyhq/twenty": ["art. 7", "EXCEPCI", "Enterprise", "concesiones",
                        "qualification", "t\u00e9rminos propios", "no resuelve SPDX"],
    "mcekikj/eu-ai-act-knowledge-graph": ["exclusi", "EXCLUSI", "NO cubre", "tools/"],
}

# La comprobacion solo se aplica a filas que HACEN UNA AFIRMACION DE LICENCIA.
# Una fila que nombra el repo para otra cosa (p. ej. la cita del DOUE en
# `repos/foundations.md`) no esta publicando una licencia y no se le exige
# declarar particion. Esto se descubrio corriendo la puerta contra el corpus
# real: de 11 disparos, 10 eran de esta clase o de redaccion no reconocida, y
# el instrumento se corrigio ANTES de tocar el corpus, no al reves.
_TOKENS_DE_LICENCIA = re.compile(
    r"\b(MIT|Apache-2\.0|AGPL-3\.0|GPL-3\.0|LGPL-3\.0|BSD|NOASSERTION|"
    r"CC-BY|BUSL|ELv2|Polyform|SSPL|W3C)\b")

# Cabeceras de ejemplo que NUNCA deben aparecer como DATO (regla de la flota).
CABECERAS_PROHIBIDAS = [
    ["nombre", "repo", "licencia"], ["name", "repo", "license"],
    ["agente", "repo", "licencia"], ["agent", "repo", "license"],
    ["plataforma", "repo", "licencia"], ["repositorio", "estrellas", "licencia"],
]


def celdas(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def auditar(raiz=RAIZ, ficheros=FICHEROS, verbose=True):
    defectos = 0
    leidos = 0
    filas_totales = 0

    for rel in ficheros:
        ruta = os.path.join(raiz, rel)
        if not os.path.exists(ruta):
            if verbose: print(f"🔴 FALTA EL FICHERO: {rel}")
            defectos += 1
            continue
        texto = open(ruta, encoding="utf-8").read()
        if not texto.strip():
            if verbose: print(f"🔴 FICHERO VACIO: {rel}")
            defectos += 1
            continue
        leidos += 1
        lineas = texto.split("\n")

        # --- 1. frontmatter presente, Y CONTADO ---------------------------
        if not texto.startswith("---\n"):
            if verbose: print(f"🔴 SIN FRONTMATTER: {rel}")
            defectos += 1
        else:
            fin = texto.index("\n---\n", 3)
            fm = texto[4:fin]
            m = re.search(r"^region:\s*(.+)$", fm, re.M)
            if not m:
                if verbose: print(f"🔴 SIN CAMPO region: {rel}")
                defectos += 1
            elif m.group(1).strip() not in REGIONES_VALIDAS:
                if verbose: print(f"🔴 region FUERA DE VOCABULARIO CERRADO: {rel} -> {m.group(1)!r}")
                defectos += 1
            u = re.search(r"^updated:\s*(.+)$", fm, re.M)
            if not u:
                if verbose: print(f"🔴 SIN CAMPO updated: {rel}")
                defectos += 1
            elif u.group(1).strip() != HOY:
                if verbose: print(f"🔴 updated NO ES DE HOY: {rel} -> {u.group(1)!r}")
                defectos += 1
            if not re.search(r"^industry:\s*enterprise\s*$", fm, re.M):
                if verbose: print(f"🔴 industry NO ES enterprise: {rel}")
                defectos += 1

        # --- 2. cabeceras como dato, y tablas sin datos --------------------
        en_tabla = False
        filas_de_esta_tabla = 0
        for i, ln in enumerate(lineas):
            es_fila = ln.lstrip(">").strip().startswith("|")
            if es_fila:
                filas_totales += 1
                cs = [c.lower() for c in celdas(ln.lstrip("> "))]
                for prohibida in CABECERAS_PROHIBIDAS:
                    if cs == prohibida and en_tabla and filas_de_esta_tabla > 1:
                        if verbose: print(f"🔴 CABECERA COMO DATO: {rel}:{i+1} -> {ln.strip()[:70]}")
                        defectos += 1
                if re.match(r"^[\s>|:\-]+$", ln):
                    pass
                else:
                    filas_de_esta_tabla += 1
                en_tabla = True
            else:
                if en_tabla and filas_de_esta_tabla <= 1:
                    if verbose: print(f"🔴 TABLA SIN DATOS (solo cabecera): {rel}:{i}")
                    defectos += 1
                en_tabla = False
                filas_de_esta_tabla = 0

        # --- 3. COMPROBACION NUEVA DEL PASE 58 -----------------------------
        # Una fila que nombra un repo de licencia PARTICIONADA debe llevar la
        # marca de la particion EN LA PROPIA FILA.
        for i, ln in enumerate(lineas):
            if not ln.lstrip(">").strip().startswith("|"):
                continue
            if not _TOKENS_DE_LICENCIA.search(ln):
                continue
            for repo, marcas in PARTICIONADOS.items():
                if repo in ln and not any(mk in ln for mk in marcas):
                    if verbose:
                        print(f"🔴 LICENCIA PARTICIONADA SIN DECLARAR: {rel}:{i+1} -> {repo}")
                    defectos += 1

    # --- 4. invariantes de intel/market.md --------------------------------
    mk = os.path.join(raiz, "intel/market.md")
    if os.path.exists(mk):
        s = open(mk, encoding="utf-8").read()
        n = s.count("\n## Opportunities by region\n")
        if n != 1:
            if verbose: print(f"🔴 '## Opportunities by region' aparece {n} veces, debe ser 1")
            defectos += 1
        else:
            corte = s.index("\n## Posicionamiento Globant\n") if "\n## Posicionamiento Globant\n" in s else len(s)
            dentro = s[s.index("\n## Opportunities by region\n"):corte]
            fuera = s[:s.index("\n## Opportunities by region\n")] + s[corte:]
            for r in ("North America", "EMEA", "APAC", "LATAM"):
                d, f = dentro.count(f"\n### {r}\n"), fuera.count(f"\n### {r}\n")
                if d != 1 or f != 0:
                    if verbose: print(f"🔴 '### {r}': DENTRO={d} (debe 1), FUERA={f} (debe 0)")
                    defectos += 1

    # --- 5. append-only de los dos trending -------------------------------
    for rel in TRENDING:
        ruta = os.path.join(raiz, rel)
        if not os.path.exists(ruta):
            continue
        s = open(ruta, encoding="utf-8").read()
        latest = s.count("(latest)")
        if latest != 1:
            if verbose: print(f"🔴 '(latest)' aparece {latest} veces en {rel}, debe ser 1")
            defectos += 1
        if "quincuagesimoctavo pase (latest)" not in s:
            if verbose: print(f"🔴 el pase 58 no encabeza {rel}")
            defectos += 1
        if "quincuagesimoséptimo pase" not in s:
            if verbose: print(f"🔴 APPEND-ONLY ROTO: falta la historia del pase 57 en {rel}")
            defectos += 1

    # --- la asercion que paga la deuda 4: el medidor leyo algo -------------
    if leidos == 0:
        if verbose: print("🔴 EL MEDIDOR NO LEYO NINGUN FICHERO: el 0 de abajo no significa nada")
        defectos += 1
    if filas_totales == 0:
        if verbose: print("🔴 EL MEDIDOR NO VIO NINGUNA FILA DE TABLA")
        defectos += 1

    if verbose:
        print(f"\nficheros leidos = {leidos}/{len(ficheros)}   filas de tabla vistas = {filas_totales}")
        print(f"total_defectos = {defectos}")
    return defectos, leidos, filas_totales


def autotest():
    """Demuestra que la comprobacion NUEVA dispara: positivos FIRE, negativos SILENT."""
    import tempfile, shutil
    P = F = 0
    def check(label, got, want):
        nonlocal P, F
        ok = got == want
        P, F = (P+1, F) if ok else (P, F+1)
        print(("  ok   " if ok else "  FAIL ") + label + ("" if ok else f"  got={got!r} want={want!r}"))

    base = ("---\nindustry: enterprise\nregion: Global\nupdated: 2026-12-18\n---\n\n"
            "# t\n\n## 2026-12-18 — quincuagesimoctavo pase (latest)\n\n"
            "## 2026-12-18 — quincuagesimoséptimo pase\n\n"
            "| a | b |\n| --- | --- |\n| x | y |\n")
    d = tempfile.mkdtemp()
    try:
        def escribe(cuerpo, nombre="agents/trending.md"):
            os.makedirs(os.path.join(d, os.path.dirname(nombre)), exist_ok=True)
            open(os.path.join(d, nombre), "w", encoding="utf-8").write(cuerpo)
            return [nombre]

        # SILENT: el corpus minimo sano no tiene defectos de particion.
        n,_,_ = auditar(d, escribe(base), verbose=False)
        check("SILENT corpus minimo sano", n, 0)

        # FIRE: fila que nombra un particionado SIN marca de particion.
        malo = base + "| microsoft/autogen | MIT | 62007 |\n"
        n,_,_ = auditar(d, escribe(malo), verbose=False)
        check("FIRE  autogen como 'MIT' a secas se marca como defecto", n >= 1, True)

        # SILENT: la MISMA fila CON la marca no dispara.
        bueno = base + "| microsoft/autogen | MIT en LICENSE-CODE, CC-BY-4.0 en docs | 62007 |\n"
        n,_,_ = auditar(d, escribe(bueno), verbose=False)
        check("SILENT la misma fila CON la particion declarada no dispara", n, 0)

        # FIRE: AutoGPT sin nombrar Polyform.
        n,_,_ = auditar(d, escribe(base + "| Significant-Gravitas/AutoGPT | MIT |\n"), verbose=False)
        check("FIRE  AutoGPT como 'MIT' a secas se marca", n >= 1, True)
        n,_,_ = auditar(d, escribe(base + "| Significant-Gravitas/AutoGPT | Polyform + MIT |\n"), verbose=False)
        check("SILENT AutoGPT con Polyform nombrado no dispara", n, 0)

        # FIRE: la deuda 4 -- el medidor debe avisar si NO leyo nada.
        n, leidos, filas = auditar(d, ["no/existe.md"], verbose=False)
        check("FIRE  corpus inexistente: defectos > 0 y NO un 0 silencioso", n >= 2, True)
        check("FIRE  y lo declara: leidos == 0", leidos, 0)

        # FIRE: frontmatter ausente se CUENTA (el fallo exacto de travel 77).
        n,_,_ = auditar(d, escribe(base.split("---\n\n",1)[1]), verbose=False)
        check("FIRE  SIN FRONTMATTER se SUMA a total_defectos", n >= 1, True)

        # FIRE: region fuera del vocabulario cerrado.
        n,_,_ = auditar(d, escribe(base.replace("region: Global", "region: Latam")), verbose=False)
        check("FIRE  'Latam' fuera del vocabulario cerrado", n >= 1, True)

        # FIRE: append-only roto.
        n,_,_ = auditar(d, escribe(base.replace("## 2026-12-18 — quincuagesimoséptimo pase\n\n","")), verbose=False)
        check("FIRE  borrar la historia del 57 rompe append-only", n >= 1, True)
    finally:
        shutil.rmtree(d)
    print(f"\nAUTOTEST PASS={P} FAIL={F}")
    return F


if __name__ == "__main__":
    if "--autotest" in sys.argv:
        sys.exit(1 if autotest() else 0)
    d, _, _ = auditar()
    sys.exit(1 if d else 0)
