#!/usr/bin/env python3
"""p51 — detector de conflicto SUELO/TECHO de la Puerta 25.

Invariante central (Receta 163):  expiry_dias >= suelo_dias_del_objeto.
Se evalua POR OBJETO y POR REGION, porque los tres suelos del mundo
gobiernan tres objetos distintos (T141) y un solo numero no sirve.

Solo biblioteca estandar. Sin red. Ejecutar:  python3 -I suelo_y_techo.py
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)          # necesario bajo python3 -I

def leer_tsv(nombre):
    filas = []
    with open(os.path.join(HERE, nombre), encoding="utf-8") as fh:
        for linea in fh:
            linea = linea.rstrip("\n")
            if not linea or linea.startswith("#"):
                continue
            filas.append(linea.split("\t"))
    return filas

def cargar_suelos():
    s = {}
    for region, objeto, dias, instrumento, verificado in leer_tsv("suelos.tsv"):
        s[(region, objeto)] = {"suelo": int(dias), "instrumento": instrumento,
                               "verificado": verificado}
    return s

# --- el nucleo: un veredicto por configuracion -----------------------------

def veredicto(cfg, suelos):
    """Devuelve una lista ORDENADA de hallazgos. Lista vacia = OK."""
    escenario, region, objeto, expiry, lock, hash_pii, sector = cfg
    expiry = int(expiry)
    fila = suelos.get((region, objeto))
    if fila is None:
        return ["OBJETO_DESCONOCIDO"]
    suelo = fila["suelo"]
    out = []
    if suelo < 0:
        out.append("SIN_SUELO")
    else:
        # El art. 19(2) / 26(6)-II DELEGAN el plazo al derecho financiero
        # sectorial: para una entidad financiera el suelo del AI Act no manda.
        if sector == "financiero" and region == "EMEA":
            out.append("PLAZO_DELEGADO")
        elif expiry < suelo:
            out.append("SUELO_PERFORADO")
    # Object Lock COMPLIANCE no cede ante ningun principal: si el objeto
    # guarda PII en claro, el art. 17 RGPD no se puede satisfacer borrando.
    if lock == "COMPLIANCE" and hash_pii == "no":
        out.append("ART17_IMPOSIBLE")
    return sorted(out)

# --- pruebas ---------------------------------------------------------------

ESPERADO = {
    "c1-eu-sano":                          [],
    "c2-eu-techo-perfora-suelo":           ["SUELO_PERFORADO"],
    "c3-eu-art17-imposible":               ["ART17_IMPOSIBLE"],
    "c4-eu-banco-plazo-delegado":          ["PLAZO_DELEGADO"],
    "c5-korea-default-180-insuficiente":   ["SUELO_PERFORADO"],
    "c6-colorado-default-180-insuficiente":["SUELO_PERFORADO"],
    "c7-latam-sin-suelo":                  ["SIN_SUELO"],
    "c8-eu-compliance-con-hash":           [],
}

def mutar(fila, campo, valor):
    """Cambia un campo y EXIGE que el cambio aterrice.

    Si el valor nuevo es igual al viejo, la mutacion no prueba nada y una
    prueba que 'pasa' seria indistinguible de un resolutor que no mira.
    Por eso aqui se lanza excepcion en vez de devolver la fila intacta.
    (Guarda importada de `energy` pase 47, donde cazo un anclaje mal escrito.)
    """
    idx = {"escenario":0,"region":1,"objeto":2,"expiry":3,
           "lock":4,"hash_pii":5,"sector":6}[campo]
    nueva = list(fila)
    if str(nueva[idx]) == str(valor):
        raise AssertionError(
            f"mutacion inerte: {campo} ya valia {valor!r} en {fila[0]!r}")
    nueva[idx] = str(valor)
    return nueva

def main():
    suelos = cargar_suelos()
    cfgs = {c[0]: c for c in leer_tsv("configs.tsv")}
    ok = fail = 0

    def check(nombre, got, want):
        nonlocal ok, fail
        if got == want:
            ok += 1
        else:
            fail += 1
            print(f"  FAIL {nombre}: got {got} want {want}")

    print("== veredictos de las 8 configuraciones ==")
    for nombre, cfg in cfgs.items():
        got = veredicto(cfg, suelos)
        check(nombre, got, ESPERADO[nombre])
        print(f"  {nombre:<38} {got if got else ['OK']}")

    print("== invariantes de los suelos ==")
    # El suelo europeo es el MAS SOMERO de los tres existentes (T141).
    vivos = {k: v["suelo"] for k, v in suelos.items() if v["suelo"] > 0}
    check("emea_es_el_suelo_mas_somero",
          min(vivos, key=vivos.get)[0], "EMEA")
    check("apac_es_el_suelo_mas_profundo",
          max(vivos, key=vivos.get)[0], "APAC")
    check("tres_suelos_vivos", len(vivos), 3)
    check("tres_objetos_distintos", len({k[1] for k in vivos}), 3)
    # Korea / Colorado son multiplos del suelo europeo: el error de "subir
    # el numero" se mide aqui.
    check("korea_es_10x_emea", vivos[("APAC","expediente_gobernanza")] //
          vivos[("EMEA","traza_ejecucion")], 10)
    check("colorado_es_6x_emea", vivos[("North America","historia_cambio")] //
          vivos[("EMEA","traza_ejecucion")], 6)

    print("== controles de mutacion (M1..M6) ==")
    base = cfgs["c1-eu-sano"]
    # M1: bajar expiry por debajo del suelo DEBE perforar.
    check("M1_expiry_bajo_perfora",
          veredicto(mutar(base,"expiry",30), suelos), ["SUELO_PERFORADO"])
    # M2: COMPLIANCE sin hash DEBE romper el art. 17.
    m2 = mutar(mutar(base,"lock","COMPLIANCE"),"hash_pii","no")
    check("M2_compliance_sin_hash", veredicto(m2, suelos), ["ART17_IMPOSIBLE"])
    # M3: el MISMO expiry que es sano en EMEA debe perforar en APAC.
    m3 = mutar(mutar(base,"region","APAC"),"objeto","expediente_gobernanza")
    check("M3_mismo_numero_otra_region",
          veredicto(m3, suelos), ["SUELO_PERFORADO"])
    # M4: los dos hallazgos pueden coexistir.
    m4 = mutar(mutar(mutar(base,"expiry",30),"lock","COMPLIANCE"),"hash_pii","no")
    check("M4_dos_hallazgos_a_la_vez",
          veredicto(m4, suelos), ["ART17_IMPOSIBLE","SUELO_PERFORADO"])
    # M5: sector financiero DELEGA el plazo (no perfora aunque expiry baje).
    m5 = mutar(mutar(base,"sector","financiero"),"expiry",1)
    check("M5_banco_delega_plazo", veredicto(m5, suelos), ["PLAZO_DELEGADO"])
    # M6: la guarda de mutacion inerte debe DISPARAR.
    try:
        mutar(base, "lock", "GOVERNANCE")   # ya valia GOVERNANCE
        check("M6_guarda_mutacion_inerte", "no lanzo", "AssertionError")
    except AssertionError:
        check("M6_guarda_mutacion_inerte", "AssertionError", "AssertionError")

    print(f"\nPASS={ok} FAIL={fail}")
    return 1 if fail else 0

if __name__ == "__main__":
    sys.exit(main())
