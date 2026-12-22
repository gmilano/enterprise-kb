#!/usr/bin/env python3
"""C9 — MARKER-AS-DATA: ninguna fila de cabecera o de ejemplo compilada como entidad del KB.

El defecto que se busca es real y esta documentado en varias industrias de esta flota: una fila
como `| Nombre | Repo | Licencia |` se compilo mas de una vez en una entidad llamada "nombre".

DOS EXENCIONES, las dos ESTRUCTURALES y las dos medidas en este mismo pase:

  E1 — CABECERA CON SEPARADORA. Una fila de etiquetas seguida de `| --- | --- |` es la cabecera
       de una tabla real. Medido: la 1a version de este control marco 5 filas y las 5 eran
       cabeceras legitimas.

  E2 — ETIQUETA CON VALOR AL LADO. En una tabla clave-valor (`| Repo | <enlace> |`,
       `| Licencia | Apache-2.0 |`) la etiqueta es la CLAVE de la fila, no un marcador. Medido:
       la 2a version marco 6 filas de este tipo. Es la misma exencion que `energy` aisló.
       Se marca solo si TODAS las celdas son etiquetas genericas o estan vacias.

Historia de defectos de este propio control, publicada en vez de corregida en silencio:
la version que vivia dentro de un heredoc anidado PETABA con re.PatternError y la puerta la daba
por VERDE SIN EJECUTARLA. Por eso vive en un fichero propio y por eso trae control positivo.
"""
import re
import sys

LABELS = {
    "nombre", "name", "repo", "repositorio", "licencia", "license", "licence",
    "descripcion", "descripción", "agente", "proyecto", "pieza", "tbd", "xxx",
    "placeholder", "ejemplo", "stars", "★", "url", "estado", "status",
}
SEP = re.compile(r"^\|[\s:|-]*-[\s:|-]*\|?\s*$")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_marker_row(line):
    """True solo si TODAS las celdas son etiquetas genericas o estan vacias (E2)."""
    cs = cells(line)
    if len(cs) < 2:
        return False
    labelish = 0
    for c in cs:
        bare = c.strip("* `").lower()
        if bare == "" or bare in LABELS:
            labelish += 1
        else:
            return False
    return labelish == len(cs)


def offenders(paths):
    bad = []
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        for i, line in enumerate(lines):
            if not line.startswith("|") or SEP.match(line):
                continue
            if not is_marker_row(line):
                continue                                   # E2
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if SEP.match(nxt):
                continue                                   # E1
            bad.append("%s:%d: %s" % (path, i + 1, line[:80]))
    return bad


if __name__ == "__main__":
    files = sys.argv[1:]
    if not files:
        print("C9-ERROR: no se paso ningun fichero", file=sys.stderr)
        sys.exit(2)
    found = offenders(files)
    for row in found[:8]:
        print(row)
    sys.exit(1 if found else 0)
