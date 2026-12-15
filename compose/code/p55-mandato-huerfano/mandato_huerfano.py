#!/usr/bin/env python3
"""p55-mandato-huerfano — instrumentos del pase 55 (Puerta 29) de la KB `enterprise`.

Sin dependencias, sin red, sin leer el repositorio. `python3 -I mandato_huerfano.py`.
Las aserciones del final son los datos realmente medidos en el pase 55.
"""
import re

# --------------------------------------------------------------------------- 1
OK, FUENTE, NORMALIZADOR = "OK", "FUENTE", "NORMALIZADOR"

def control_negativo_par(crudo, normalizado, controles):
    """Control negativo de TRES estados.

    La nominacion n.5 del pase 54 pide una cadena canonica que el normalizador no
    debe alterar, pero medida solo sobre la salida NO distingue un normalizador
    destructivo de una fuente que nunca tuvo la cadena. El veredicto es el par.
    """
    out = {}
    for c in controles:
        en_crudo, en_salida = c in crudo, c in normalizado
        if en_crudo and en_salida:
            out[c] = OK
        elif not en_crudo:
            out[c] = FUENTE          # la fuente nunca lo tuvo: no es culpa nuestra
        else:
            out[c] = NORMALIZADOR    # estaba y lo destruimos: defecto propio
    return out

def normalizador_es_fiable(veredictos):
    """Solo el estado NORMALIZADOR invalida una convergencia."""
    return NORMALIZADOR not in veredictos.values()

# --------------------------------------------------------------------------- 2
PRIMARIA_CONSOLIDADA = "PRIMARIA_CONSOLIDADA"
PRIMARIA_ORIGINAL    = "PRIMARIA_ORIGINAL"
OJ_SIN_CONSOLIDAR    = "OJ_SIN_CONSOLIDAR"
SECUNDARIO           = "SECUNDARIO"
UNDATED              = "UNDATED"

_HOSTS_PRIMARIOS = ("publications.europa.eu", "eur-lex.europa.eu")

def clase_de_procedencia(cabecera):
    """Clasifica un espejo por lo que DECLARA, nunca por con quien coincide (T357).

    El prefijo del CELEX es la distincion que importa y que esta KB no habia leido
    en doce pases: `3...` es el ACTO ORIGINAL, `0...` el TEXTO CONSOLIDADO.
    """
    h = cabecera.lower()
    m = re.search(r"celex[:\s]*([03])(\d{4}[a-z]\d{4})(-(\d{8}))?", h)
    if m:
        if m.group(1) == "0":
            return PRIMARIA_CONSOLIDADA
        return PRIMARIA_ORIGINAL
    if "oj l" in h or "doue" in h:
        return OJ_SIN_CONSOLIDAR
    if any(x in h for x in _HOSTS_PRIMARIOS):
        return PRIMARIA_ORIGINAL
    if "http" in h:
        return SECUNDARIO
    return UNDATED

def es_citable(clase):
    return clase in (PRIMARIA_CONSOLIDADA, PRIMARIA_ORIGINAL)

def puede_medir_vigencia(clases):
    """Hace falta AL MENOS UN consolidado para poder hablar de vigencia.

    `energy`/pase 50: la convergencia mide acuerdo, no vigencia. El pase 55 anade
    COMO se mide: diferenciando un espejo consolidado contra el original.
    """
    return PRIMARIA_CONSOLIDADA in clases and PRIMARIA_ORIGINAL in clases

# --------------------------------------------------------------------------- 3
def recuento(texto, termino):
    """Devuelve (subcadena, palabra, es_cota_superior).

    El entrecomillado de `search/code` es subcadena literal sin anclaje de frontera
    (T361): `"andatory"` == `"mandatory"` == 25.886.720. Por eso todo POSITIVO es una
    cota superior; el CERO es exacto, porque si la subcadena falta, la palabra tambien.
    """
    sub = texto.lower().count(termino.lower())
    pal = len(re.findall(r"(?<![A-Za-z])" + re.escape(termino) + r"(?![A-Za-z])", texto, re.I))
    return sub, pal, sub > 0

def formatea(texto, termino):
    sub, pal, cota = recuento(texto, termino)
    return f"{termino} = 0 (exacto)" if sub == 0 else f"{termino} <= {sub} (subcadena); {pal} con frontera"

# --------------------------------------------------------------------------- 4
def custodia_sobrevive(mandato_thru, placed_on_market_at, anios=10):
    """El deber del art. 22(3)(b) NO pende del mandato: pende de la puesta en el mercado.

    Devuelve el vencimiento de la custodia. Que `mandato_thru` no aparezca en el
    calculo ES el hallazgo del pase, hecho ejecutable: si tu esquema necesita el
    mandato para responder, tu esquema reprodujo el hueco del Reglamento.
    """
    return placed_on_market_at + anios

def titular_tras_terminacion(_mandato_thru):
    """El Reglamento no nombra titular tras la terminacion: `successor` x0 en 12 espejos.

    Por eso devolvemos la ORGANIZACION explicitamente. Devolver None seria fiel a la
    norma y catastrofico en codigo.
    """
    return "ORGANIZACION"

# --------------------------------------------------------------------------- tests
if __name__ == "__main__":
    n = 0
    def check(cond, msg):
        global n
        assert cond, msg
        n += 1

    # (1) control negativo de tres estados, con los datos reales del pase 55
    crudo_xerj = "... referred to in Article 74(10), for a period of 10 years ... point (b) of this subparagraph ..."
    v = control_negativo_par(crudo_xerj, crudo_xerj, ["Article 74(10)", "point (b) of this subparagraph"])
    check(all(x == OK for x in v.values()), "xerj debe dar OK en los dos controles")
    check(normalizador_es_fiable(v), "sin estado NORMALIZADOR el normalizador es fiable")

    # msidhartha7/eu-ai-act: la cadena falta YA EN EL CRUDO -> FUENTE, no NORMALIZADOR
    crudo_msid = "... referred to in [Article 74](https://artificialintelligenceact.eu/article/74)(10) ..."
    v2 = control_negativo_par(crudo_msid, crudo_msid, ["Article 74(10)"])
    check(v2["Article 74(10)"] == FUENTE, "ausente en crudo => FUENTE")
    check(normalizador_es_fiable(v2), "FUENTE no invalida el normalizador")
    v3 = control_negativo_par(crudo_xerj, "texto ya sin la cadena", ["Article 74(10)"])
    check(v3["Article 74(10)"] == NORMALIZADOR, "presente en crudo y ausente en salida => NORMALIZADOR")
    check(not normalizador_es_fiable(v3), "NORMALIZADOR si invalida")

    # (2) procedencia: los ocho espejos realmente medidos
    check(clase_de_procedencia("celex: 02024R1689-20260727 source_url: http://publications.europa.eu/...")
          == PRIMARIA_CONSOLIDADA, "mleiwe es consolidado")
    check(clase_de_procedencia("Regulation (EU) 2024/1689 | CELEX:32024R1689 fetched 2026-10-04")
          == PRIMARIA_ORIGINAL, "xerj es el acto original")
    check(clase_de_procedencia('OJ L, 2024/1689, 12.7.2024') == OJ_SIN_CONSOLIDAR, "mcekikj cita el DOUE")
    check(clase_de_procedencia('source_url: "https://artificialintelligenceact.eu/article/22/"')
          == SECUNDARIO, "msidhartha es agregador secundario")
    for vacio in ("", "# Article 22", "Authorised representatives of providers"):
        check(clase_de_procedencia(vacio) == UNDATED, "sin declaracion => UNDATED")
    check(es_citable(PRIMARIA_CONSOLIDADA) and es_citable(PRIMARIA_ORIGINAL), "los primarios son citables")
    check(not es_citable(UNDATED) and not es_citable(SECUNDARIO), "UNDATED y SECUNDARIO no son citables")

    # la mayoria de la convergencia del art.22 era 3/7 y DOS de los tres eran UNDATED
    mayoria = [PRIMARIA_ORIGINAL, UNDATED, UNDATED]
    check(sum(1 for c in mayoria if es_citable(c)) == 1, "solo 1 de los 3 convergentes era citable")
    check(not puede_medir_vigencia(mayoria), "sin consolidado no se puede hablar de vigencia")
    check(puede_medir_vigencia(mayoria + [PRIMARIA_CONSOLIDADA]), "con el consolidado si")

    # (3) recuentos: ceros exactos, positivos como cota
    art22 = ("the mandate shall empower the authorised representative ... providers established in "
             "third countries ... the provider shall enable ... terminate the mandate")
    for cero in ("successor", "handover", "transfer of mandate", "Article 73", "incident"):
        sub, pal, cota = recuento(art22, cero)
        check(sub == 0 and pal == 0 and not cota, f"{cero} debe ser cero exacto")
        check("exacto" in formatea(art22, cero), "el cero se publica como exacto")
    sub, pal, cota = recuento("provider providers provider", "provider")
    check((sub, pal, cota) == (3, 2, True), "provider: 3 por subcadena, 2 con frontera")
    check("<=" in formatea("provider providers", "provider"), "los positivos se publican como cota")

    # (4) la custodia no pende del mandato
    check(custodia_sobrevive(mandato_thru=2028, placed_on_market_at=2026) == 2036,
          "la custodia vence en puesta_en_mercado + 10, no en la terminacion")
    check(custodia_sobrevive(mandato_thru=2027, placed_on_market_at=2026)
          == custodia_sobrevive(mandato_thru=2035, placed_on_market_at=2026),
          "el instante de la terminacion NO altera el vencimiento: ese es el hallazgo")
    check(titular_tras_terminacion(2028) == "ORGANIZACION", "la norma no nombra titular; el codigo si debe")

    print(f"p55-mandato-huerfano: {n} aserciones OK")
