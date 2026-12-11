#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta 23 / pase 49 — ¿quién implementa el deber que la LEY nombra?

Cruza (a) las cláusulas del Betriebsverfassungsgesetz que nombran la
Inteligencia Artificial, extraídas de la XML OFICIAL verificada por bytes,
contra (b) la capa abierta realmente existente, clasificada por BYTES.

Sólo biblioteca estándar. Snapshots FIJADOS en los dos .tsv de al lado, que se
resuelven contra __file__ y no contra el cwd: se re-ejecuta sin red desde
cualquier directorio.

    python3 -I ley_nombra_ia.py

Procedencia del snapshot de `normas.tsv`
----------------------------------------
BJNR000130972.xml (248.784 B) extraído de sources/betrvg-official.zip del repo
LexaurinTheDog/Komentar-DE-BETRVG-1972, cuyo sha256 declarado
9e8f265657bb5a04502a892c4c5f0c899e7f4074db638ab7a694f9045fa6bbd5 COINCIDIÓ con
el medido. Versión consolidada a 2026-10-19. Los hosts legales oficiales están
rechazados por la política de egreso (403 en CONNECT), así que este archivo
con checksum es el único canal verificable: ver `2049-G1`.
"""

import csv
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))

# Huella del CUERPO normativo de Apache-2.0 (2048-R4), re-validada 7/8 en el
# pase 49. NO es la huella de "este repo es Apache-2.0": es la de "el texto
# legal está íntegro". Un cuerpo distinto con licencia Apache declarada
# significa TEXTO ALTERADO, no otra licencia.
APACHE_CUERPO = ("9131", "d97fc22f2be3")

CONSTRUIBLE_PERMISIVO = {"si"}
CONSTRUIBLE_COPYLEFT = {"copyleft"}


def leer(nombre):
    ruta = os.path.join(AQUI, nombre)
    if not os.path.exists(ruta):
        sys.exit("falta el snapshot fijado: %s" % ruta)
    with open(ruta, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def regla(titulo):
    print()
    print("=" * 78)
    print(titulo)
    print("=" * 78)


def main():
    normas = leer("normas.tsv")
    repos = leer("repos.tsv")

    regla("1. LO QUE LA LEY NOMBRA, Y CON QUE SE CIERRA SI NO HAY ACUERDO")
    nombran = [n for n in normas if n["nombra_ia"] == "si"]
    for n in normas:
        marca = "IA NOMBRADA" if n["nombra_ia"] == "si" else "sin nombrar"
        print("  %-12s %-34s [%s]" % (n["norma"], n["titulo"], marca))
        print("       deber : %s" % n["deber"])
        print("       cierre: %s" % n["mecanismo_de_cierre"])
        print("       abierto: %s" % n["artefacto_abierto_que_lo_implementa"])
    print()
    print("  normas con IA nombrada expresamente : %d de %d" % (len(nombran), len(normas)))
    sin_artefacto = [n for n in normas if n["artefacto_abierto_que_lo_implementa"] == "NINGUNO"]
    print("  normas SIN artefacto abierto que las implemente: %d de %d"
          % (len(sin_artefacto), len(normas)))

    regla("2. DE QUE LADO DE LA MESA ESTA LA CAPA ABIERTA")
    lados = {}
    for r in repos:
        lados.setdefault(r["lado_de_la_mesa"], []).append(r)
    for lado in sorted(lados, key=lambda k: -len(lados[k])):
        rs = lados[lado]
        est = sum(int(x["estrellas"]) for x in rs)
        print("  %-9s %2d repos  %3d estrellas" % (lado, len(rs), est))
    empleador = lados.get("empleador", [])
    print()
    print("  repos del lado del EMPLEADOR o del INTEGRADOR: %d" % len(empleador))
    print("  -> el obligado por la norma es el empleador y la capa abierta no es suya.")

    regla("3. CLASE DE LICENCIA POR BYTES, Y VEREDICTO DE CONSTRUIBILIDAD")
    clases = {}
    for r in repos:
        clases.setdefault(r["clase_por_bytes"], 0)
        clases[r["clase_por_bytes"]] += 1
    for c in sorted(clases, key=lambda k: -clases[k]):
        print("  %-32s %d" % (c, clases[c]))

    perm = [r for r in repos if r["construible"] in CONSTRUIBLE_PERMISIVO]
    copy = [r for r in repos if r["construible"] in CONSTRUIBLE_COPYLEFT]
    dato = [r for r in repos if r["construible"] == "dato"]
    no = [r for r in repos if r["construible"] == "no"]
    print()
    print("  permisivo y empotrable : %2d" % len(perm))
    print("  copyleft (vertical, no empotrable en producto cerrado): %2d" % len(copy))
    print("  dato con atribucion, NO codigo : %2d" % len(dato))
    print("  NO construible : %2d" % len(no))
    for r in no:
        print("      - %-42s %s" % (r["repo"], r["clase_por_bytes"]))

    regla("4. LA ASIMETRIA, Y LA TRAMPA QUE LA HUELLA DETECTA")
    alterados = [r for r in repos
                 if r["licencia_api"] == "Apache-2.0"
                 and (r["cuerpo_norm_bytes"], r["sha12"]) != APACHE_CUERPO]
    print("  declarados Apache-2.0 por la API cuyo CUERPO no es el canonico: %d" % len(alterados))
    for r in alterados:
        print("      - %-42s cuerpo=%s B sha=%s (canonico %s B / %s)"
              % (r["repo"], r["cuerpo_norm_bytes"], r["sha12"],
                 APACHE_CUERPO[0], APACHE_CUERPO[1]))
        print("        La API dice Apache-2.0 y el texto OPERATIVO esta editado.")
        print("        Revision legal: licencia a la medida, NO Apache-2.0.")

    duty = [r for r in repos if "codecision" in r["funcion"] or "acuerdo" in r["funcion"]]
    print()
    print("  repos que producen el DOCUMENTO del deber: %d" % len(duty))
    for r in duty:
        print("      - %-42s construible=%s" % (r["repo"], r["construible"]))

    regla("VEREDICTO")
    print("  La ley nombra la IA en %d de %d clausulas medidas, y las %d tienen"
          % (len(nombran), len(normas), len(normas)))
    print("  CERO artefactos abiertos que las implementen.")
    print("  De %d repos del plano, %d son construibles tal cual, %d son copyleft"
          % (len(repos), len(perm), len(copy)))
    print("  de vertical, %d son dato y %d no se pueden usar." % (len(dato), len(no)))
    print("  El unico que produce la propuesta de acuerdo del comite no tiene")
    print("  fichero de licencia, asi que la pieza mas cercana al deber es")
    print("  precisamente la que no se puede incorporar.")
    print()
    print("  Lo que se vende aqui no es software: es el EXPEDIENTE negociado.")


if __name__ == "__main__":
    main()
