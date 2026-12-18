---
industry: enterprise
region: Global
updated: 2026-12-11
---

# `p50-deber-de-mantener` — ¿quién tiene el deber de volver a pactar cuando el modelo cambia?

Producido en el **pase 50 (Puerta 24)**. Un acuerdo de codecisión se pacta sobre
**una** versión del sistema. Cuando el modelo se actualiza —modelo nuevo, *prompt*
nuevo, herramienta nueva— el sistema **sale del perímetro pactado**. Este
directorio mide quién tiene el deber de volver a pactar, y **dónde está escrito**.

```
python3 -I deber_de_mantener.py
```

- **Sólo biblioteca estándar.** Sin red, sin dependencias.
- **Snapshots fijados** en `corpus.tsv` (20 términos), `repos.tsv` (9 repos) y
  `regiones.tsv` (11 instrumentos por región).
- **Ninguna constante medida vive en el `.py`**: todas están en los TSV, para que
  una mutación tenga **un solo sitio** donde morder.
- **Re-ejecutable desde cualquier directorio**: los TSV se resuelven contra
  `__file__`, nunca contra el cwd. Verificado desde `/` antes de dar el commit
  por bueno.

**Resultado: `PASS=38  FAIL=0`.**

## Procedencia

`corpus.tsv` es el censo de los **ocho ficheros de capítulo** de
[`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972)
(Apache-2.0), **375.380 B, 148 parágrafos**, clonado por `git` y leído en local.
Los dos *sha256* que el repo declara **se midieron y coincidieron**:
`sources/betrvg-official.zip` → `9e8f265657bb5a04…` (el que el pase 49 ya había
verificado) y `sources/BJNR000130972.xml` → `5fdf7c393c9a7b7d…` (el que declara
su propio `REVIEW.md`). **Dos cadenas de custodia independientes, ambas
confirmadas.**

`regiones.tsv` lleva una columna que es la que decide el plano:
**`registro_publico`**. Es la pregunta que `energy` aprendió a hacer en su pase
46 —*¿dónde vive el registro?*, antes de *¿qué dice la regla?*— y aquí vuelve a
pagar: **la región con la mejor REGLA (EMEA) no tiene NINGÚN registro, y la única
que tiene registro es LATAM.**

## Las tres trampas de instrumento que este directorio codifica

1. **La flexión alemana fabrica ceros falsos.** `technische Einrichtung` da **0**
   en los 148 parágrafos; el texto real dice **`technischen Einrichtungen`**
   (dativo plural) y da **1**. Igual con `Künstliche Intelligenz`: **1** sin
   flexionar, **4** contando `Künstlicher`. El fichero guarda *la variante
   medida* al lado del término, y el test exige que difieran.
   ⚠️ **Nunca publiques un cero alemán medido sobre la forma de diccionario.**
2. **En castellano `startswith("SI")` también captura `SIN`.** La fila
   `NLRA / NLRB` valía `SIN_RESOLVER` y el test la contaba entre las que **sí**
   disparan: **la negación prefija como la afirmación.** El código exige ahora el
   separador (`SI_`) y la mutación **M9**, que reinstala el valor colisionante,
   **ya no lo rompe** — eso es la prueba de que la corrección es real y no una
   evitación del valor.
3. **La pertenencia exacta no es la prueba de «es una ley».** La fila alemana
   vale `ley + contrato privado`; con `naturaleza in ("ley","reglamento")`
   quedaba fuera y la mutación **M7** se escapaba intacta. Ahora se prueba por
   subcadena. **Lo encontró la prueba de mutación, no la lectura.**

## Prueba de mutación — 9 inyecciones, 8 rompen, 1 debe no romper

| # | Mutación | Resultado |
| --- | --- | --- |
| **M1** | `Software` 0 → 3 | `FAIL=2` |
| **M2** | un control positivo → 0 | `FAIL=2` |
| **M3** | control inventado → 7 | `FAIL=1` |
| **M4** | el falso cero se queda en 0 | `FAIL=1` |
| **M5** | huella de licencia divergente | `FAIL=1` |
| **M6** | EMEA gana un registro público | `FAIL=2` |
| **M7** | una **ley** dispara por cambio técnico | `FAIL=2` |
| **M8** | el comentario del AI Act pasa a instrumentado | `FAIL=1` |
| **M9** | vuelve `SIN_RESOLVER` (colisión `SIN_`/`SI_`) | **`FAIL=0`, y así debe ser** |

Los TSV se restauraron **byte a byte** tras la batería
(`772fb654c4eb` → `772fb654c4eb`) y el suite vuelve a `38/0`.

⚠️ **Una observación de robustez, declarada en vez de escondida:** una mutación
que **rompe la tabulación** del TSV no produce `FAIL`, produce `TypeError`. El
suite distingue dato equivocado de fichero corrupto, pero sólo el primero da
diagnóstico legible.

## Lo que este directorio NO demuestra

- **No** lee ningún acuerdo de empresa real: mide la **ley** y el **censo de
  oferta**, no la práctica contractual (hueco `2050-G4`, heredado de `2049-G8`).
- **No** mide Canadá, que figura en `regiones.tsv` como hueco declarado y es el
  **quinto** pase consecutivo sin pagarse.
- La fila japonesa lleva pegado su **n=2** y la brasileña su condición de
  **pauta no vigente**. El test exige que ambas marcas sigan ahí.
