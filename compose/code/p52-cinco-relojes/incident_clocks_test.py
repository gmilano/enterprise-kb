"""
Banco de aserciones del pase 52. Offline, sin dependencias, exit 0 si todo
pasa. Ejecutar:  python3 -I incident_clocks_test.py
"""
import sys, os
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures"))

from incident_clocks import (            # noqa: E402
    Deadline, comparable, tighter, due_date, add_business_days, add_months,
    is_business_day, dora_initial_due, earliest_binding, trigger_census,
    collapses_to_single_t0, covers_aggravated, vendorable,
    licence_text_is_complete, is_hex_token, probe_is_discriminating,
    scaled_for_subject, holidays_unmodelled, HOUR,
    PROBE_OK, PROBE_HOST_RECHAZA, PROBE_HOST_NO_EXISTE,
    PROBE_LLAMADA_NO_EMITIDA, PROBE_OUTCOMES,
)
import deadlines as F                    # noqa: E402

PASS = 0
FAIL = 0


def ok(cond, label):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        print("FAIL: %s" % label)


def raises(fn, label):
    try:
        fn()
    except Exception:
        ok(True, label)
        return
    ok(False, label + " (no lanzo)")


def mk(t):
    return Deadline(t[0], t[1], t[2], t[3], t[4], subject=t[5])


# ------------------------------------------------- 1. puerta de comparabilidad
g = mk(F.EU_AI_ACT_73_GENERAL)
d_death = mk(F.EU_AI_ACT_73_DEATH)
d_wide = mk(F.EU_AI_ACT_73_WIDESPREAD)
sec = mk(F.US_SEC_8K)
anpd = mk(F.BR_ANPD_15)
dora_c = mk(F.EU_DORA_INITIAL_CLASS)
dora_a = mk(F.EU_DORA_INITIAL_CAP)
gdpr = mk(F.EU_GDPR_33)
nis2e = mk(F.EU_NIS2_EARLY)
mas = mk(F.SG_MAS_TRM)
certin = mk(F.IN_CERTIN)

ok(comparable(g, d_death), "15d y 10d del art.73 SI son comparables")
ok(tighter(g, d_death).number == 10, "el mas estricto del art.73 es 10 dias")
ok(not comparable(g, sec), "15 dias naturales NO es comparable con 4 habiles")
ok(not comparable(sec, anpd), "SEC y ANPD: misma unidad pero hecho distinto")
ok(not comparable(dora_c, dora_a), "los dos disparadores DORA no son comparables")
ok(not comparable(gdpr, nis2e), "72h GDPR y 24h NIS2: unidad igual, sujeto distinto")
raises(lambda: tighter(g, sec), "comparar incomparables LANZA")
raises(lambda: tighter(dora_c, dora_a), "comparar los dos disparadores DORA LANZA")

# el error que la puerta existe para impedir: 4 < 15 pero no significa nada
ok(sec.number < g.number and not comparable(sec, g),
   "el numero menor NO implica plazo mas estricto si no son comparables")

# ------------------------------------------------- 2. censo de hechos
all_d = [mk(t) for t in F.ALL]
trig = trigger_census(all_d)
ok(len(trig) == 7, "SIETE hechos generadores distintos medidos, no uno (%d)" % len(trig))
ok("awareness" in trig and "classification_as_major" in trig
   and "materiality_determination" in trig and "discovery" in trig
   and "knowledge_data_affected" in trig and "noticing" in trig,
   "los seis hechos de cabecera estan en el censo")
ok(not collapses_to_single_t0(all_d),
   "el plano NO se puede colapsar a un unico t0")
ok(collapses_to_single_t0([g, d_death, d_wide]),
   "los tres subtipos del art.73 SI comparten hecho (awareness)")

# ------------------------------------------------- 3. unidades y direccion
ok(len({d.unit for d in all_d}) == 3, "las tres unidades aparecen en el plano")
ok(all(d.direction == "after" for d in all_d),
   "todo plazo medido en este plano es 'after' (ni uno 'before')")
# contraste explicito con `energy`, donde SI habia plazos 'before'
before = Deadline("SYN-before", 30, "calendar_days", "before", "awareness")
t0 = datetime(2026, 12, 12, 12, 0)
ok(due_date(before, t0) < t0, "un plazo 'before' vence ANTES del hecho")
ok(due_date(g, t0) > t0, "un plazo 'after' vence DESPUES del hecho")
ok((due_date(g, t0) - due_date(before, t0)).days == 45,
   "mismo orden de numeral, 45 dias de horquilla por el signo")

# ------------------------------------------------- 4. dias habiles
# viernes 11-dic-2026
fri = datetime(2026, 12, 11, 9, 0)
ok(is_business_day(fri), "11-dic-2026 es viernes, habil")
ok(not is_business_day(datetime(2026, 12, 12)), "12-dic-2026 es sabado")
r = add_business_days(fri, 3)
ok(is_business_day(r), "3 habiles desde viernes NO cae en fin de semana")
ok(r.date().isoformat() == "2026-12-16",
   "3 habiles desde el viernes 11 = miercoles 16 (dio %s)" % r.date())
# el dia de partida no se consume
ok(add_business_days(datetime(2026, 12, 7, 9, 0), 1).date().isoformat() == "2026-12-08",
   "1 habil desde lunes = martes, el lunes no se consume")
# partir en fin de semana
sat = datetime(2026, 12, 12, 9, 0)
ok(add_business_days(sat, 1).date().isoformat() == "2026-12-14",
   "1 habil desde sabado = lunes")
ok(add_business_days(sat, 3).date().isoformat() == "2026-12-16",
   "3 habiles desde sabado = miercoles")
# SEC: 4 habiles desde la determinacion de materialidad, no desde el hallazgo
sec_due = due_date(sec, fri)
ok(sec_due.date().isoformat() == "2026-12-17",
   "SEC: 4 habiles desde viernes 11 = jueves 17 (dio %s)" % sec_due.date())
# y la diferencia con contar naturales, que es el bug comercial
naive = fri + timedelta(days=4)
ok(naive.date().isoformat() == "2026-12-15" and sec_due > naive,
   "contar 4 NATURALES adelanta el vencimiento 2 dias: falso incumplimiento")
raises(lambda: add_business_days(fri, 0), "n=0 en dias habiles LANZA")

# ------------------------------------------------- 5. el sujeto (aporte LATAM)
small = scaled_for_subject(anpd, "small_processing_agent")
ok(small.number == 6, "ANPD: el plazo se DUPLICA a 6 habiles por pequeno porte")
ok(not comparable(anpd, small),
   "el plazo del pequeno agente NO es comparable con el general: cambia el sujeto")
ok(due_date(small, fri) > due_date(anpd, fri),
   "y vence mas tarde, medido sobre el calendario")
unchanged = scaled_for_subject(sec, "small_processing_agent")
ok(unchanged.number == 4, "la duplicacion es de la ANPD, no se aplica a la SEC")

# ------------------------------------------------- 6. DORA: dos disparadores
aware = datetime(2026, 12, 12, 8, 0)
# clasificacion rapida: manda la clasificacion
due, why = dora_initial_due(aware, aware + 2 * HOUR)
ok(due == aware + 6 * HOUR and "clasificacion" in why,
   "clasificado a las 2h -> vence a las 6h desde el conocimiento")
# clasificacion lenta pero dentro de 24h: manda el tope
due, why = dora_initial_due(aware, aware + 23 * HOUR)
ok(due == aware + 24 * HOUR and "tope" in why,
   "clasificado a las 23h -> el tope de 24h es lo que manda")
# clasificacion tardia: vuelve a mandar la clasificacion
due, why = dora_initial_due(aware, aware + 30 * HOUR)
ok(due == aware + 34 * HOUR and "tardia" in why,
   "clasificado a las 30h -> 4h desde la clasificacion")
# falta un hecho
due, why = dora_initial_due(aware, None)
ok(due == aware + 24 * HOUR, "sin clasificacion -> 24h desde el conocimiento")
due, why = dora_initial_due(None, aware)
ok(due == aware + 4 * HOUR, "sin conocimiento -> 4h desde la clasificacion")
raises(lambda: dora_initial_due(None, None), "sin ningun hecho LANZA")
# y el motivo SIEMPRE viene, porque es lo que se audita
ok(all(isinstance(dora_initial_due(aware, aware + k * HOUR)[1], str) and
       dora_initial_due(aware, aware + k * HOUR)[1] != ""
       for k in (1, 5, 23, 25, 40)), "el motivo del vencimiento nunca es vacio")

# ------------------------------------------------- 7. el plazo que vence antes
events = {
    "awareness": datetime(2026, 12, 12, 8, 0),
    "classification_as_major": datetime(2026, 12, 12, 9, 0),
    "discovery": datetime(2026, 12, 12, 8, 0),
    "noticing": datetime(2026, 12, 12, 8, 0),
    "materiality_determination": datetime(2026, 12, 14, 8, 0),
    "knowledge_data_affected": datetime(2026, 12, 14, 8, 0),
    "initial_notification": datetime(2026, 12, 12, 13, 0),
}
first = earliest_binding(all_d, events)
ok(first is not None and first[1].norm == "SG-MAS-TRM",
   "el que vence primero en todo el plano es MAS (1 h), no el de numeral menor")
ok(first[0] == datetime(2026, 12, 12, 9, 0), "y vence a las 09:00")
# sin el hecho, el plazo no entra
partial = earliest_binding([sec], {"awareness": events["awareness"]})
ok(partial is None,
   "un plazo cuyo hecho generador no ha ocurrido NO tiene vencimiento")
# el de numeral MAYOR puede vencer antes que el de numeral menor
ok(due_date(mk(F.SG_MAS_ROOTCAUSE), events["discovery"])
   > due_date(certin, events["noticing"]),
   "14 dias vence despues de 6 horas: obvio, y por eso hay que calcular, no comparar")

# ------------------------------------------------- 8. subtipos agravados
full, missing = covers_aggravated(F.ART73_SUBTYPES_REQUIRED,
                                  F.ART73_SUBTYPES_REQUIRED)
ok(full and missing == [], "cobertura completa se reconoce como completa")
for repo, impl in F.ART73_COVERAGE_MEASURED.items():
    full, missing = covers_aggravated(impl, F.ART73_SUBTYPES_REQUIRED)
    ok(not full, "%s NO cubre los tres subtipos del art.73" % repo)
    ok("death_10d" in missing, "%s omite el plazo de 10 dias por fallecimiento" % repo)
ok(all("death_10d" not in impl for impl in F.ART73_COVERAGE_MEASURED.values()),
   "CERO repos medidos implementan el plazo de fallecimiento")
ok(sum(1 for impl in F.ART73_COVERAGE_MEASURED.values() if "general_15d" in impl) == 2,
   "solo dos repos implementan incluso el plazo general")

# ------------------------------------------------- 9. licencias
ok(vendorable("MIT") and vendorable("Apache-2.0"), "MIT y Apache son empotrables")
ok(not vendorable("AGPL-3.0"), "AGPL no es empotrable")
ok(not vendorable("CC-BY-4.0"),
   "CC BY 4.0 NO es licencia de software: no es empotrable")
ok(not vendorable("NOASSERTION"), "NOASSERTION no es empotrable")
ok(not licence_text_is_complete(F.INCIDENTORACLE_LICENCE),
   "el MIT de 214 B esta MUTILADO: no concede derechos enumerados")
ok(F.LICENCE_BYTES_MEASURED["ToolOracle/incidentoracle"] == 214,
   "y son 214 B, leidos por bytes")
mit_real = ("MIT License\n\nCopyright (c) 2026 X\n\nPermission is hereby granted, "
            "free of charge, to any person obtaining a copy of this software and "
            "associated documentation files (the \"Software\"), to deal in the "
            "Software without restriction, including without limitation the rights "
            "to use, copy, modify, merge, publish, distribute, sublicense, and/or "
            "sell copies of the Software, and to permit persons to whom the Software "
            "is furnished to do so, subject to the following conditions:\n\n"
            "The above copyright notice and this permission notice shall be included "
            "in all copies or substantial portions of the Software.\n")
ok(licence_text_is_complete(mit_real), "un MIT con la concesion intacta SI pasa")
ok(F.LICENCE_BYTES_MEASURED["NISD2/nis2-incident-notification-schema"] == 3133,
   "la licencia dual de NISD2 son 3.133 B")

# ------------------------------------------------- 10. hex y sondas
ok(is_hex_token("EBA"), "EBA es hexadecimal valido: su recuento NO es fiable")
ok(all(not is_hex_token(a) for a in ("DORA", "NIS2", "CERT", "CSIRT", "ANPD", "MAS", "METI")),
   "DORA/NIS2/CERT/CSIRT/ANPD/MAS/METI NO son hex: comprobado, no supuesto")
ok(all(is_hex_token(a) for a in ("ADA", "CAB", "DBA", "FAB", "ACED", "BEAD", "DECAF")),
   "los siete acronimos hex del aviso de `energy` siguen siendo hex")
ok(probe_is_discriminating(F.RAW_PROBE_REAL, F.RAW_PROBE_INVENTED),
   "raw.githubusercontent.com SI discrimina (200 reales / 404 inventados)")
ok(not probe_is_discriminating(F.GITHUB_HEAD_PROBE_REAL, F.GITHUB_HEAD_PROBE_INVENTED),
   "curl -sI a github.com NO discrimina: 403 a todo, no vale como verificacion")
ok(len(PROBE_OUTCOMES) == 4 and PROBE_LLAMADA_NO_EMITIDA in PROBE_OUTCOMES,
   "la sonda tiene CUATRO desenlaces, incluida la llamada no emitida")
ok(PROBE_HOST_RECHAZA != PROBE_HOST_NO_EXISTE != PROBE_OK,
   "y los desenlaces son distinguibles")

# ------------------------------------------------- 11. censo y controles
ok(F.CENSUS["ZZQX-palabra-inventada-incidente"] == 0
   and F.CENSUS["qqxz-no-existe-notificacion-grave"] == 0,
   "los dos controles inventados valen 0: el instrumento esta sano")
ok(F.CENSUS["ai act article 12 logging"] == 14,
   "el control positivo del pase 51 re-mide 14: identico")
ok(5 <= F.CENSUS["nis2 incident reporting"] <= 60
   and 5 <= F.CENSUS["dora incident reporting"] <= 60,
   "la capa del deber esta POBLADA, en el rango predicho")

# ------------------------------------------------- 12. meses (herencia energy)
ok(add_months(datetime(2026, 1, 31), 1).date().isoformat() == "2026-02-28",
   "31-ene + 1 mes = 28-feb, recortado")
ok(add_months(datetime(2024, 1, 31), 1).date().isoformat() == "2024-02-29",
   "y 29-feb en bisiesto")
ok(add_months(datetime(2026, 12, 12), 1).date().isoformat() == "2027-01-12",
   "el informe final de NIS2/DORA a 1 mes cruza el ano correctamente")
# el bug de energy T348: conteo truncado deja pasar casi dos meses
start, late = datetime(2026, 1, 15), datetime(2026, 3, 1)
truncated_months = (late.year - start.year) * 12 + (late.month - start.month)
ok(truncated_months == 2 and late > add_months(start, 1),
   "un conteo truncado de meses deja pasar un retraso real: por eso se construye la fecha")

# ------------------------------------------------- 13. limites declarados
ok(holidays_unmodelled(), "los festivos nacionales NO estan modelados, y se declara")
raises(lambda: Deadline("X", 5, "semanas", "after", "awareness"),
       "una unidad fuera del vocabulario LANZA")
raises(lambda: Deadline("X", 5, "hours", "durante", "awareness"),
       "una direccion fuera del vocabulario LANZA")
raises(lambda: Deadline("X", 0, "hours", "after", "awareness"),
       "un plazo de 0 LANZA")
raises(lambda: due_date(Deadline("X", 3, "business_days", "before", "awareness"), t0),
       "dias habiles hacia atras: no medido, LANZA en vez de inventar")

print("\nPASS=%d FAIL=%d" % (PASS, FAIL))
sys.exit(1 if FAIL else 0)
