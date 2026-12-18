---
industry: enterprise
region: Global
updated: 2026-12-17
---

# `p56-el-asiento-huerfano` — el instrumento de la Puerta 30

**Qué decide.** Dado un régimen y un asiento registral, si al extinguirse el mandato el
campo «identidad del representante» queda **falso** y **sin titular del deber de
corregirlo**. Ese estado se llama aquí **asiento huérfano**.

**Por qué existe.** La Puerta 30 preguntó quién responde por el periodo sin representante.
La respuesta medida no está en el derecho de mandato: está en el **registro**. El deber de
mantener el asiento al día es, en la UE, una **tarea del mandato** (art. 22(3)(e)), de modo
que **lo extingue el mismo acto que lo vuelve falso** (art. 22(4)).

## Ejecución

```
python3 -I asiento_huerfano.py        # el informe de los tres regímenes
python3 -I asiento_huerfano_test.py   # PASS=18 FAIL=0
```

`asiento_huerfano_test.py` repone `sys.path` a mano: `-I` (modo aislado) quita el
directorio del script, y esas dos líneas son toda la fontanería del fichero.

## Lo medido que sostiene cada constante

| Constante | Evidencia | Canal |
| --- | --- | --- |
| `EU_AI_ACT.update_duty_is_mandate_task = True` | art. 22(3): «the mandate shall empower … to carry out the following tasks», y (e) es una de ellas | 6 espejos / 6 dueños, `HTTP 200` |
| `EU_AI_ACT.interval_deadline_days = None` | `without undue delay`=0, `withdraw`=0, `cease`=0, `successor`=0, `handover`=0 — **exactos** | `grep` de frontera sobre bytes clonados |
| ubicación del deber = Anexo VIII | `thereafter kept up to date` ×3 y el campo A.1.3 es el representante; `update`/`immediately`/`undue` = **0** en el Anexo | 3 espejos / 3 dueños |
| art. 49 no lo repone | `update`=0, `correct`=0, `accurate`=0 | 2 espejos |
| `BR_LGPD_RES18.update_duty_bearer = ORGANISATION` | art. 8: «O agente de tratamento deverá divulgar e manter atualizadas …» | DOU, vía `manfredjr/legal-br` (MIT) |
| `BR_LGPD_RES18.requires_standing_substitute = True` | art. 4: «Nas ausências, impedimentos e vacâncias … substituto formalmente designado» | ídem |
| `interval_deadline_days = None` **en los tres** | `prazo`=0, `15 dias`=0, `30 dias`=0 en la Res. 18/2024; ninguna fuente fija plazo coreano | mixto, declarado |

## La aserción que delata el error de modelado

> Si alguien «arregla» el modelo haciendo que el deber europeo sobreviva al mandato,
> cae `UE: el deber ES tarea del mandato` y con ella la asimetría de tres regímenes.
> El hallazgo del pase está escrito como **prueba**, no como prosa.

## Lo que el instrumento NO sabe

- **No dictamina.** Es lectura literal de texto medido (`G56-1`); un despacho decide.
- **Corea entra con el procedimiento de sustitución SIN medir** (`2056-G4`): la fuente
  revisada no fija plazo de designación ni regla de relevo.
- **No modela la responsabilidad civil** del despacho que actúa de representante — la
  segunda clase que el sobre nombró como ausente y que sigue sin medirse.
