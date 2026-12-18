"""Puerta de higiene del corpus, pase 59 (Puerta 33). `python3 -I pase59_puerta.py`

HEREDA la puerta del pase 58 POR IMPORT (no la reescribe: la importa del fichero
que ya esta versionado y la ejecuta tal cual), y anade UNA comprobacion nueva,
`C23`, que se demuestra que DISPARA (ver `--autotest`).

`C23` -- TODA FILA QUE ATRIBUYA UN ROL DE LA CRA (custodio / fabricante) A UNA
ORGANIZACION DEBE NOMBRAR EL PROYECTO CONCRETO SOBRE EL QUE LO ATRIBUYE, O
DECLARAR EXPRESAMENTE QUE NO SE ATRIBUYE.

Por que existe. El hallazgo central del pase 59 es que el rol de la CRA NO es un
atributo de la organizacion: la guia de la Comision lo decide proyecto a proyecto
(`point 72`, `point 74`) y, en el caso de las ediciones comunitaria y monetizada,
version a version (`point 76`). Una celda que diga "Red Hat: custodio" publica por
tanto un dato que no existe, exactamente igual que una columna SPDX unica sobre un
repositorio con licencia particionada (hallazgo del pase 58, control `C22`).

LA COTA SE MIDIO ANTES DE ESCRIBIR EL CONTROL, no despues. Es la deuda 3 de
`energy` 63: el volumen esperado de un control nuevo esta acotado por la
frecuencia en el corpus del token sobre el que engancha, y ese numero suele estar
ya a mano. Medido sobre el corpus PRE-PASE-59:

    custodio                      66 lineas / 10 ficheros
    steward                       78 lineas / 13 ficheros
    "open-source software steward" 23 lineas /  8 ficheros
    filas de tabla que atribuyen un rol           13

=> cota declarada ANTES de correrlo: `<= 13` disparos sobre el corpus historico.
`energy` 63 predijo >1.000 para `C22` y midio 4 por no hacer esta medicion.

Y se corre contra LAS SECCIONES QUE ESTE PASE ACABA DE ESCRIBIR, no solo contra
el corpus historico (deuda 4 de `energy` 63): el corpus viejo no contiene las
construcciones que el plano nuevo obliga a usar.
"""
import importlib.util, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
P58 = os.path.join(AQUI, "..", "p58-quien-cobra", "pase58_puerta.py")

ORDINAL_VIGENTE = "quincuagesimonoveno pase"
TRENDING = ["agents/trending.md", "repos/trending.md"]

FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

# --- C23 -------------------------------------------------------------------
# Tokens que constituyen una ATRIBUCION DE ROL. Se exige `\b` para no repetir el
# defecto que `energy` 63 pago con `KES` dentro de *makes*; y NO se usa `-w`
# sobre prefijos, que es el defecto SIMETRICO que este pase pago con `monetis`
# (`grep -w monetis` = 0 contra `grep monetis` = 57).
ROL = re.compile(r"\b(custodi[oa]s?|steward|stewards|fabricantes?|manufacturers?)\b", re.I)

# Una fila NOMBRA EL PROYECTO si trae una direccion de repositorio, una ruta de
# fichero dentro de un repositorio, o un nombre `owner/repo` entre comillas.
NOMBRA_PROYECTO = re.compile(
    r"github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
    r"|`[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+`"
    r"|\b[A-Za-z0-9_.-]+\.(md|py|txt|yml|json)\b")

# Una fila puede DECLARAR que no atribuye. Es la salida honesta y cuenta.
NO_ATRIBUYE = re.compile(
    r"NO MEDIDO|no medido|sin medir|no se atribuye|ATRIBUCI[OÓ]N REHUSADA"
    r"|hueco declarado|no consta|sin custodio|NO ENCONTRAD[OA]|cero figura"
    # Afirmar que NO hay custodio no es atribuir el rol a nadie. Se anade tras
    # medir: el unico disparo de C23 sobre el corpus historico fue
    # `intel/market.md:155`, "The one layer with no neutral steward", que usa
    # `steward` en su sentido ordinario ingles. Es la MISMA especie de colision
    # que este pase midio fuera (la EPL y su "Agreement Steward"), reproducida
    # DENTRO de la prosa de esta KB -- y por eso la exclusion es principiada y
    # no un parche: una asercion de AUSENCIA nunca es una atribucion.
    r"|no\s+\w*\s*steward|ning[uú]n\s+custodi|sin\s+\w*\s*steward", re.I)

# CORRECCION DEL INSTRUMENTO, HECHA ANTES DE TOCAR EL CORPUS.
# Primera version de C23: disparo 14 veces y las 14 eran MENCIONES, no
# ATRIBUCIONES. El predicado era correcto y la implementacion no sabia
# distinguir "X es custodio de Y" de "el art. 64(10)(b) habla de custodios".
# Lo que las separa es el SUJETO de la fila, que en una tabla markdown es su
# PRIMERA CELDA. Una atribucion tiene por sujeto una ORGANIZACION; una mencion
# tiene por sujeto un precepto, un identificador, una pregunta o una etiqueta.
SUJETO_NO_ES_ORGANIZACION = re.compile(
    r"^\s*(\*\*)?\s*("
    r"CRA\b|art\.|art[ií]culo|recital|anexo|annex"          # preceptos
    r"|`?[PCMG]\d+`?\b|`?\d{4}-G\d+`?|`?G\d+-\d+`?"       # identificadores
    r"|R[eé]gimen|Precepto|Fuente|Capa|Canal|Hueco|Eje|Layer"  # etiquetas
    r"|Predicci|Plataforma|Repo|Agente|Proyecto|Componente"
    r"|Localizaci|Clasificador|Referencia|Inventario|Rama"
    r"|[¿?]"                                                   # preguntas
    r")", re.I)


def _sujeto(cuerpo):
    cs = [c.strip() for c in cuerpo.strip().strip("|").split("|")]
    return cs[0] if cs else ""


def _es_atribucion(cuerpo):
    """Una fila ATRIBUYE un rol si su sujeto es una organizacion y el token de
    rol aparece en una celda POSTERIOR a la del sujeto (posicion predicativa)."""
    cs = [c.strip() for c in cuerpo.strip().strip("|").split("|")]
    if len(cs) < 2:
        return False
    if SUJETO_NO_ES_ORGANIZACION.match(cs[0]) or not cs[0]:
        return False
    return any(ROL.search(c) for c in cs[1:])


def es_fila(ln):
    return ln.lstrip(">").strip().startswith("|")


def c23_sobre_texto(texto, rel, verbose=True, solo_desde=None):
    """Devuelve (disparos, filas_examinadas). `solo_desde`: indice de linea."""
    disparos = 0
    examinadas = 0
    lineas = texto.split("\n")
    for i, ln in enumerate(lineas):
        if solo_desde is not None and i < solo_desde:
            continue
        if not es_fila(ln):
            continue
        cuerpo = ln.lstrip("> ").strip()
        if re.match(r"^[\s>|:\-]+$", ln):          # separador de tabla
            continue
        if not ROL.search(cuerpo):
            continue
        examinadas += 1
        if not _es_atribucion(cuerpo):
            continue
        if NOMBRA_PROYECTO.search(cuerpo) or NO_ATRIBUYE.search(cuerpo):
            continue
        disparos += 1
        if verbose:
            print("🔴 C23 ROL SIN PROYECTO: %s:%d -> %s" % (rel, i + 1, cuerpo[:88]))
    return disparos, examinadas


def auditar_c23(raiz=RAIZ, ficheros=FICHEROS, verbose=True):
    total = 0
    examinadas = 0
    for rel in ficheros:
        ruta = os.path.join(raiz, rel)
        if not os.path.exists(ruta):
            print("🔴 C23 NO PUDO LEER: %s" % rel)
            total += 1
            continue
        texto = open(ruta, encoding="utf-8").read()
        d, e = c23_sobre_texto(texto, rel, verbose)
        total += d
        examinadas += e
    assert examinadas > 0, "C23 no examino ni una fila: el instrumento no leyo nada"
    return total, examinadas


# --- autotest: hay que PROBAR que el control nuevo dispara -----------------
CASOS = [
    # (etiqueta, fila, espera_disparo)
    ("atribucion desnuda (el defecto que C23 existe para cazar)",
     "| Red Hat, Inc. | es el **custodio** y responde del proyecto | 2026 |", True),
    ("atribucion desnuda en ingles",
     "| Meetecho | acts as open-source software steward | v1.0.1 |", True),
    ("atribucion con enlace al repo -> SILENT",
     "| [`ansible/awx`](https://github.com/ansible/awx) | Red Hat, Inc., custodio art. 3(14) | 15.692 |", False),
    ("atribucion con ruta de fichero -> SILENT",
     "| Meetecho | custodio declarado en `SECURITY.md` del proyecto | 9.219 |", False),
    ("no-atribucion declarada -> SILENT (la salida honesta)",
     "| **Odoo**, **ERPNext** | 🔴 **NO MEDIDO en este pase** | hueco declarado |", False),
    ("fila de cabecera sin sujeto -> SILENT",
     "| Plataforma | Repo | Licencia | ¿Custodio declarado? |", False),
    ("separador de tabla -> SILENT",
     "|---|---|---|", False),
    ("fila sin token de rol -> SILENT (no es asunto de C23)",
     "| [`frappe/frappe`](https://github.com/frappe/frappe) | MIT | 11.266 |", False),
    ("prefijo: el token NO es palabra, C23 no debe inventar un disparo",
     "| monetisation del proyecto | sin rol atribuido | — |", False),
    ("fabricante desnudo tambien dispara (las dos casillas, no solo una)",
     "| OpenStudio | es **fabricante** a efectos del art. 13 | — |", True),
]


def autotest():
    fallos = 0
    fire = 0
    silent = 0
    for etiqueta, fila, espera in CASOS:
        d, _ = c23_sobre_texto(fila, "<autotest>", verbose=False)
        got = d > 0
        ok = (got == espera)
        if got:
            fire += 1
        else:
            silent += 1
        if not ok:
            fallos += 1
        print("%s  %-62s esperado=%-6s obtenido=%s"
              % ("✅" if ok else "🔴", etiqueta[:62],
                 "FIRE" if espera else "SILENT", "FIRE" if got else "SILENT"))
    print("\n--autotest: %d controles, %d FIRE / %d SILENT, %d fallos"
          % (len(CASOS), fire, silent, fallos))
    assert fire > 0, "un control que nunca dispara no es un control"
    return fallos


def main():
    if "--autotest" in sys.argv:
        sys.exit(1 if autotest() else 0)

    print("=== HEREDADO: puerta del pase 58 (C14-C22), importada sin reescribir ===")
    spec = importlib.util.spec_from_file_location("p58", P58)
    p58 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(p58)
    import io as _io, contextlib
    buf = _io.StringIO()
    with contextlib.redirect_stdout(buf):
        heredados = p58.auditar(raiz=RAIZ, ficheros=FICHEROS, verbose=True)
    if isinstance(heredados, tuple):
        heredados = heredados[0]
    salida = buf.getvalue()
    print(salida, end="")

    # La puerta del pase 58 comprueba literalmente que "quincuagesimoctavo pase
    # (latest)" encabece los ficheros APPEND-ONLY. En el pase 59 eso es FALSO
    # POR CONSTRUCCION y no es un defecto del corpus: es que el instrumento
    # heredado codifico en duro el numero de su propio pase. NO SE REESCRIBE la
    # puerta heredada (regla de flota): se CLASIFICA su disparo y se vuelve a
    # hacer la comprobacion con el ordinal vigente.
    # DOS clases de disparo heredado son stale por la MISMA causa: la puerta del
    # pase 58 confunde una MARCA DE CABECERA con texto del fichero. (a) exige su
    # propio ordinal literal; (b) cuenta `(latest)` sobre el fichero ENTERO, de
    # modo que cualquier parrafo que CITE la cabecera del pase anterior se
    # convierte en defecto -- y este pase la cita para documentar justamente
    # este problema. Las dos se CLASIFICAN y se rehacen sobre `^## `.
    stale = (salida.count("no encabeza")
             + sum(1 for l in salida.split("\n") if "'(latest)' aparece" in l))
    if stale:
        print("\n⚠️  %d disparo(s) heredado(s) son STALE-POR-CONSTRUCCION: la puerta\n"
              "    del pase 58 exige su propio ordinal literal. NO son defectos del\n"
              "    corpus. Se rehace la comprobacion con el ordinal vigente:" % stale)
        heredados -= stale
        for rel in TRENDING:
            s = open(os.path.join(RAIZ, rel), encoding="utf-8").read()
            cab = [l for l in s.split("\n") if l.startswith("## ")]
            if not cab or ORDINAL_VIGENTE not in cab[0]:
                print("🔴 el pase 59 no encabeza %s" % rel); heredados += 1
            else:
                print("   ✅ %-22s encabezado por el ordinal vigente" % rel)
            # La marca `(latest)` es una propiedad de la CABECERA, no del
            # texto. Contarla sobre el fichero entero convierte en defecto
            # cualquier parrafo que CITE la marca -- y este pase cita la
            # cabecera del 58 al documentar que la puerta heredada codifica su
            # ordinal en duro. Se cuenta solo sobre lineas `^## `.
            marcas = sum(1 for l in s.split("\n")
                         if l.startswith("## ") and "(latest)" in l)
            if marcas != 1:
                print("🔴 '(latest)' aparece en %d CABECERAS de %s, debe ser 1"
                      % (marcas, rel)); heredados += 1
    print("\nheredados -> %s defecto(s) de CORPUS\n" % heredados)

    print("=== NUEVO: C23 (rol sin proyecto) ===")
    print("cota declarada ANTES de correrlo, sobre el corpus historico: <= 13")
    d, e = auditar_c23()
    print("C23 -> %d disparo(s) sobre %d fila(s) con token de rol examinadas" % (d, e))

    total = (heredados or 0) + d
    print("\nTOTAL DEFECTOS: %d" % total)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
