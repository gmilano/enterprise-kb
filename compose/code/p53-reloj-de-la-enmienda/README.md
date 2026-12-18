---
industry: enterprise
region: Global
updated: 2026-12-13
---

# `p53-reloj-de-la-enmienda` — el ancla de la corrección (Puerta 27)

Arnés del **pase 53** de `enterprise`. Modela el deber de **RECTIFICAR un informe ya
presentado** y demuestra que los ejes que la flota venía usando **no lo pueden expresar**.

## Qué refuta

- La **Puerta 26** (pase 52) parseó todo plazo a `(número, unidad, dirección, hecho_generador)`.
- `energy` (pase 49) añadió un cuarto eje: `RELATIVO | ABSOLUTO | SIN NUMERAL`.
- 🔴 **Ninguno de los dos sirve para la enmienda**, porque en 7 de 9 instrumentos medidos
  el ancla **no es un hecho del mundo**: es un artefacto del **procedimiento** — otro
  plazo, otra presentación, o un papel recibido de un tercero.

## Quinto eje — `AnchorClass` (8 clases medidas, 9 instrumentos, 4 regiones)

| Clase | Qué | Instrumento medido |
| --- | --- | --- |
| `PRIOR_FILING` | la presentación anterior, fija | ANPD §3: 20 días hábiles desde la comunicación |
| `PRIOR_FILING_ROLLING` | la **última** presentación: **se rearma** | DORA art. 5(1)(c) Reg. Del. 2025/301 |
| `NORM_DEADLINE` | la **fecha en que vencía** el original | SEC 8-K item 9.01(b)(2): 71 días naturales |
| `NEW_AVAILABILITY` | que el dato pase a estar disponible | SEC 8-K item 5.02(c)/(d): 4 días hábiles |
| `THIRD_PARTY_RECEIPT` | recibir el papel de un tercero | SEC 8-K: carta del auditor, 2 días hábiles |
| `UNNUMBERED` | el deber existe **sin numeral** | AI Act art. 73(5); RGPD art. 33(4) |
| `UNRESOLVED_ANCHOR` | **hay** numeral y **no se sabe** de qué pende | JP Active Cyber Defense: 30 días |
| `PERIODIC_SUPERSEDES` | no hay enmienda: la absorbe el ciclo | KR Ley Marco de IA + Decreto 36053 |

## Los dos defectos que el modelo hace imposibles

1. **Un mes natural NO son 30 días.** Las guías de DORA lo advierten expresamente.
   `31-ene + 1 mes` = **28-feb**; `31-ene + 30 días` = **2-mar**. 🔴 **La versión ingenua
   vence DOS DÍAS MÁS TARDE, así que te hace presentar fuera de plazo creyendo que vas bien.**
2. **El ancla rearmable.** Bajo DORA cada intermedio **actualizado** mueve el vencimiento
   del final. Un sistema que lo calcula **una vez**, con el primer intermedio, queda mal en
   cuanto se presenta una actualización. Por eso `rolling_due()` ancla en `max(filings)`.

## Dos negativas deliberadas

- `due()` **lanza** sobre `UNRESOLVED_ANCHOR`: tener el numeral sin el ancla y calcular
  igualmente es **inventar** el vencimiento.
- `due()` devuelve `None` para los deberes **sin numeral**, y `requires_action()` sigue
  siendo `True`. 🔴 `None` significa **«el deber existe y no tiene numeral»**, nunca
  «no hay deber» — el modo de fallo que `energy` midió en su pase 49.

## Ejecutar

```
python3 -I amendment_clocks_test.py        # PASS=46 FAIL=0
```

`python3 -I` quita del `sys.path` el directorio del propio script, de ahí el
`sys.path.insert` de la cabecera (convención de `p47`/`p48`/`p49`, no se reinventa).

**Mutaciones comprobadas (3/3 ponen rojo):** ancla rearmable → `min(filings)` (3 rojas);
mes natural → `timedelta(days=30)` (6 rojas); `due()` deja de negarse sobre
`UNRESOLVED_ANCHOR` (1 roja).

🔴 **El arnés cazó DOS recuentos de su propio autor**: el *docstring* decía «4 regiones»
con 3 en el censo, y «5 instrumentos que no anclan en un hecho» cuando eran **7**.
Ninguno de los dos habría tenido quien lo refutara en la prosa.

**Limitación declarada:** `add_business_days` cuenta lunes-viernes **sin calendario de
festivos**, así que toda fecha que salga de aquí es un **límite superior** del plazo real.
Se declara porque un festivo no modelado produce un vencimiento **optimista**.

**Cero código de terceros ejecutado: política de la casa, 18.º pase.**
