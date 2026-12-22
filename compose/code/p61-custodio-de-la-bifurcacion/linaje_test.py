"""Pruebas de linaje.py contra los BYTES reales medidos el 2026-12-22.

Se ejecuta sin dependencias externas y sin ejecutar codigo de terceros:
los ficheros de `fixtures/` son DATOS leidos de raw.githubusercontent.com,
no programas.  El parser de YAML es minimo y propio a proposito (basta para
los campos de identidad, que es lo unico que esta prueba mira).
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import linaje  # noqa: E402

FIX = pathlib.Path(__file__).parent / "fixtures"


def yaml_minimo(texto: str) -> dict:
    """Lee solo `header:` y `repository:` de primer nivel. Suficiente y honesto."""
    doc: dict = {}
    seccion = None
    for linea in texto.splitlines():
        if linea.startswith("#") or not linea.strip():
            continue
        if not linea.startswith((" ", "\t")) and linea.rstrip().endswith(":"):
            seccion = linea.rstrip()[:-1]
            doc[seccion] = {}
            continue
        if seccion and linea.startswith("  ") and not linea.startswith("    "):
            if ":" in linea:
                k, _, v = linea.strip().partition(":")
                doc[seccion][k.strip()] = v.strip().strip('"').strip("'")
    return doc


def main() -> int:
    fallos = []

    def check(nombre, condicion, detalle=""):
        marca = "ok  " if condicion else "FALLO"
        print(f"  [{marca}] {nombre}" + (f" :: {detalle}" if detalle else ""))
        if not condicion:
            fallos.append(nombre)

    print("== 1. El padre habla de si mismo ==")
    padre = yaml_minimo((FIX / "ossf_scorecard_security-insights.yml").read_text())
    v, quien = linaje.sujeto_de_la_declaracion("ossf/scorecard", padre)
    check("padre -> PROPIO", v == linaje.PROPIO, f"{v} / {quien}")
    check("padre no hereda", not linaje.hereda_por_copia("ossf/scorecard", padre))

    print("== 2. La copia habla del padre (el defecto de la Puerta 35) ==")
    copia = yaml_minimo((FIX / "ydnmu_scorecard_security-insights.yml").read_text())
    v2, quien2 = linaje.sujeto_de_la_declaracion("ydnmu/scorecard", copia)
    check("copia -> AJENO", v2 == linaje.AJENO, f"{v2} / {quien2}")
    check("copia nombra al padre", quien2 == "ossf/scorecard", str(quien2))
    check("copia hereda por copia", linaje.hereda_por_copia("ydnmu/scorecard", copia))
    check(
        "y declara `active` del padre",
        copia.get("repository", {}).get("status") == "active",
        repr(copia.get("repository", {}).get("status")),
    )

    print("== 3. Las dos difieren en 20 bytes y en NINGUN identificador ==")
    b_padre = (FIX / "ossf_scorecard_security-insights.yml").read_bytes()
    b_copia = (FIX / "ydnmu_scorecard_security-insights.yml").read_bytes()
    check("delta = 20 bytes", len(b_copia) - len(b_padre) == 20,
          f"{len(b_padre)} -> {len(b_copia)}")
    check("header.url identico", padre["header"]["url"] == copia["header"]["url"])
    check("repository.url identico",
          padre["repository"]["url"] == copia["repository"]["url"])

    print("== 4. FMS se contradice a si mismo en el mismo fichero ==")
    spec = (FIX / "SAP_fork-metadata-standard.md").read_text()
    d = linaje.fms_defecto_de_clave(spec)
    check("formato dice upstream_project", d["upstream_project"] >= 1, str(d))
    check("ejemplo dice original_project", d["original_project"] >= 1, str(d))
    check("contradictorio", d["contradictorio"])
    check("maintainer es obligatorio", "maintainer:" in spec)
    check("y es una PERSONA, no una persona juridica",
          "Max Mustermann <max.mustermann@example.com>" in spec)

    print("== 5. Los dos vocabularios de abandono comparten UN token ==")
    check("interseccion == ('abandoned',)",
          linaje.INTERSECCION == ("abandoned",), str(linaje.INTERSECCION))
    check("SI tiene 8 valores", len(linaje.SI_STATUS) == 8)
    check("FMS tiene 3 valores", len(linaje.FMS_STATUS) == 3)

    print("== 6. Ningun esquema data el PRIMER ACTO de custodia ==")
    check("la copia no lo trae", linaje.primer_acto_de_custodia(copia) is None,
          str(linaje.primer_acto_de_custodia(copia)))
    ejemplo_fms = {"fork": {"details": {"created": "2025-05-21"}}}
    check("FMS data el FORK, no la custodia",
          linaje.primer_acto_de_custodia(ejemplo_fms) == "2025-05-21")

    print()
    if fallos:
        print(f"🔴 {len(fallos)} FALLO(S): {fallos}")
        return 1
    print("🟢 VERDE — todas las comprobaciones pasan contra los bytes medidos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
