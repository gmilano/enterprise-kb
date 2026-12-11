#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta 24 / pase 50 — el deber de MANTENER el acuerdo despues de firmarlo.

Cruza (a) el censo del comentario abierto al Betriebsverfassungsgesetz, (b) la
clase de licencia y la instrumentacion de la fabrica de comentarios legales que
este pase descubrio, y (c) el instrumento del deber region por region.

La pregunta del plano: un acuerdo de codecision se pacta sobre UNA version del
sistema. Cuando el modelo cambia, quien tiene el deber de volver a pactar, y
donde esta escrito?

Solo biblioteca estandar. Sin red. Los tres .tsv se resuelven contra __file__ y
no contra el cwd, asi que se re-ejecuta desde cualquier directorio.

    python3 -I deber_de_mantener.py

NINGUNA constante medida vive en este fichero: todas estan en los .tsv, para que
una mutacion tenga un solo sitio donde morder.

Procedencia
-----------
corpus.tsv   : censo de los 8 ficheros de capitulo de
               LexaurinTheDog/Komentar-DE-BETRVG-1972 (375.380 B, 148 paragrafos),
               clonado por git y leido localmente. Controles positivos, el eje del
               plano, un falso cero corregido por flexion y un control inventado.
repos.tsv    : metadatos de search/repositories + licencias leidas por bytes.
regiones.tsv : instrumento del deber por region. "registro_publico" es la columna
               que decide si la puerta es inspeccionable.
"""

import csv
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))

def leer(nombre):
    with open(os.path.join(AQUI, nombre), encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))

OK = []
FALLO = []

def comprobar(cond, etiqueta, diagnostico=""):
    (OK if cond else FALLO).append(etiqueta)
    print(("  PASS  " if cond else "  FAIL  ") + etiqueta + ("" if cond else "  <-- " + diagnostico))

def seccion(t):
    print("\n" + t)
    print("-" * len(t))

def main():
    corpus = leer("corpus.tsv")
    repos = leer("repos.tsv")
    regiones = leer("regiones.tsv")

    por_clase = {}
    for r in corpus:
        por_clase.setdefault(r["clase"], []).append(r)

    seccion("1. El instrumento discrimina (sin esto, ningun cero es publicable)")
    pos = por_clase.get("CONTROL_POSITIVO", [])
    comprobar(len(pos) >= 8, "hay al menos 8 controles positivos (n=%d)" % len(pos))
    comprobar(all(int(r["hits"]) > 0 for r in pos),
              "TODOS los controles positivos son > 0",
              "un control positivo a 0 invalida la bateria entera")
    inv = por_clase.get("CONTROL_INVENTADO", [])
    comprobar(len(inv) >= 1, "hay control inventado (n=%d)" % len(inv))
    comprobar(all(int(r["hits"]) == 0 for r in inv),
              "el control inventado da 0",
              "si el termino inventado puntua, el censo mide ruido")

    seccion("2. El cero del plano: la ley trata la MODIFICACION y no el SOFTWARE")
    ceros = por_clase.get("CERO_PUBLICABLE", [])
    comprobar(len(ceros) >= 5, "al menos 5 ceros publicables (n=%d)" % len(ceros))
    comprobar(all(int(r["hits"]) == 0 for r in ceros), "todos valen 0")
    maq = {r["termino"]: int(r["hits"]) for r in pos}
    comprobar(maq.get("Aenderung", 0) > 0 and maq.get("Nachwirkung", 0) > 0
              and maq.get("Kuendigungsfrist", 0) > 0,
              "la maquinaria de modificacion SI esta (Änderung/Nachwirkung/Kündigungsfrist > 0)")
    tecnicos = {r["termino"]: int(r["hits"]) for r in ceros}
    comprobar(all(v == 0 for v in tecnicos.values()),
              "y el vocabulario de version/software esta a cero",
              "si algo aqui sube de 0, el plano deja de estar virgen")
    comprobar(maq.get("Aenderung", 0) > sum(tecnicos.values()),
              "ASIMETRIA: modificacion juridica (%d) > vocabulario tecnico (%d)"
              % (maq.get("Aenderung", 0), sum(tecnicos.values())))

    seccion("3. El falso cero por flexion, que es un hallazgo de METODO")
    fz = por_clase.get("FALSO_CERO_CORREGIDO", [])
    comprobar(len(fz) >= 1, "se declara al menos un falso cero corregido")
    comprobar(all(int(r["hits"]) > 0 for r in fz),
              "el falso cero, bien flexionado, es > 0",
              "si sigue a 0 no era un falso cero")
    comprobar(all(r["variante_medida"] != r["termino"] for r in fz),
              "la variante medida difiere del termino ingenuo")

    seccion("4. La ley nombra la IA, y eso no basta")
    eje = por_clase.get("EJE_DEL_PLANO", [])
    comprobar(len(eje) == 1, "un solo eje declarado (n=%d)" % len(eje))
    ki = int(eje[0]["hits"]) if eje else 0
    comprobar(ki > 0, "la IA esta nombrada (%d apariciones)" % ki)
    comprobar(ki < maq.get("Betriebsvereinbarung", 0),
              "pero mucho menos que el instrumento que deberia mantenerla (%d < %d)"
              % (ki, maq.get("Betriebsvereinbarung", 0)))

    seccion("5. La fabrica: licencia construible, instrumentacion desigual")
    comprobar(len(repos) >= 8, "al menos 8 repos en el censo (n=%d)" % len(repos))
    permisivos = [r for r in repos if r["licencia"] in ("Apache-2.0", "MIT", "BSD-3-Clause")]
    comprobar(len(permisivos) >= 7,
              "al menos 7 permisivos y construibles (n=%d)" % len(permisivos))
    copyleft = [r for r in repos if r["licencia"].startswith("AGPL")]
    comprobar(len(copyleft) >= 1,
              "y al menos un AGPL declarado como NO construible (n=%d)" % len(copyleft))
    huella = [r for r in repos if r["lic_sha12"] != "no_medido"]
    comprobar(len(huella) >= 2, "al menos dos licencias leidas por bytes (n=%d)" % len(huella))
    comprobar(len({r["lic_sha12"] for r in huella}) == 1,
              "las licencias medidas comparten huella de CUERPO (2048-R4)",
              "si divergen, el texto operativo esta editado en alguna")
    comprobar(len({r["lic_cuerpo_bytes"] for r in huella}) == 1,
              "y comparten longitud de cuerpo")

    seccion("6. El hallazgo incomodo: tamano ANTI-correlacionado con verificabilidad")
    inst = {r["repo"]: r for r in repos}
    betrvg = inst.get("LexaurinTheDog/Komentar-DE-BETRVG-1972")
    aia = inst.get("LexaurinTheDog/Komentar-AIA-2024-1689")
    comprobar(betrvg is not None and aia is not None, "ambos repos estan en el censo")
    if betrvg and aia:
        comprobar(betrvg["instrumentado"] == "si" and aia["instrumentado"] == "no",
                  "el BetrVG esta instrumentado y el AI Act NO")
        comprobar(int(aia["tamano_kb"]) < int(betrvg["tamano_kb"]),
                  "y el repo del AI Act pesa MENOS en disco (%s < %s KB) pese a tener"
                  " 1,66 MB de capitulos: la instrumentacion del BetrVG es lo que pesa"
                  % (aia["tamano_kb"], betrvg["tamano_kb"]))

    seccion("7. La puerta es de derecho PRIVADO y no es inspeccionable")
    comprobar(len(regiones) >= 10, "al menos 10 filas de region (n=%d)" % len(regiones))
    cubiertas = {r["region"] for r in regiones}
    comprobar(cubiertas == {"EMEA", "APAC", "NORTH_AMERICA", "LATAM"},
              "las cuatro regiones del vocabulario cerrado estan cubiertas: %s"
              % sorted(cubiertas))
    privados = [r for r in regiones if "contrato privado" in r["naturaleza"]]
    comprobar(len(privados) >= 4,
              "el deber vive en contrato privado en al menos 4 filas (n=%d)" % len(privados))
    # "ley + contrato privado" TAMBIEN es ley: subcadena, no pertenencia exacta.
    # La prueba por pertenencia dejaba pasar la fila alemana (mutacion M7).
    leyes = [r for r in regiones
             if "ley" in r["naturaleza"] or "reglamento" in r["naturaleza"]]
    # ⚠️ startswith("SI") tambien captura "SIN_...": en castellano la negacion
    # prefija como la afirmacion. Se exige el separador.
    def dispara(r):
        return r["dispara_al_cambiar"].startswith("SI_")
    comprobar(not any(dispara(r) for r in leyes),
              "NINGUNA fila de LEY dispara por el cambio tecnico (n_leyes=%d)" % len(leyes),
              "si una ley dispara, la puerta deja de ser solo privada")
    disparan = [r for r in regiones if dispara(r)]
    comprobar(len(disparan) >= 2,
              "y al menos 2 instrumentos PRIVADOS si disparan (n=%d)" % len(disparan))
    comprobar(all("ley" not in r["naturaleza"] and "reglamento" not in r["naturaleza"]
                  for r in disparan),
              "ninguno de los que disparan es ley ni reglamento")

    seccion("8. El registro, preguntado antes que la regla (leccion de energy p46)")
    con_registro = [r for r in regiones if r["registro_publico"].startswith("SI")]
    sin_registro = [r for r in regiones if r["registro_publico"] == "NO"]
    comprobar(len(sin_registro) >= 6,
              "la mayoria de instrumentos no tiene registro publico (n=%d)" % len(sin_registro))
    comprobar(len(con_registro) >= 1,
              "pero NO es un cero: hay registro en al menos una jurisdiccion (n=%d)"
              % len(con_registro))
    comprobar(all(r["region"] == "LATAM" for r in con_registro),
              "y todas las filas con registro son LATAM: %s"
              % sorted({r["jurisdiccion"] for r in con_registro}),
              "si aparece registro fuera de LATAM, la inversion regional se cae")
    emea = [r for r in regiones if r["region"] == "EMEA"]
    comprobar(all(r["registro_publico"] == "NO" for r in emea),
              "EMEA, que tiene la mejor REGLA, no tiene NINGUN registro")

    seccion("9. Lo que NO se afirma (controles negativos declarados)")
    propuestas = [r for r in regiones if r["naturaleza"] == "PROPUESTA_no_vigente"]
    comprobar(len(propuestas) >= 1,
              "al menos una fila esta marcada como PROPUESTA y no como derecho vigente")
    comprobar(any(r["dispara_al_cambiar"] == "no_medido" for r in regiones),
              "al menos una fila se declara NO MEDIDA en vez de rellenarse")
    comprobar(any(r["jurisdiccion"] == "Canada" for r in regiones),
              "Canada figura como hueco declarado y no se omite")
    comprobar(any("2 casos" in r["fuente_tipo"] for r in regiones),
              "la fuente japonesa lleva su n=2 pegado al dato")

    print("\n" + "=" * 62)
    print("PASS=%d  FAIL=%d" % (len(OK), len(FALLO)))
    if FALLO:
        print("fallos: " + "; ".join(FALLO))
    print("=" * 62)
    return 1 if FALLO else 0

if __name__ == "__main__":
    sys.exit(main())
