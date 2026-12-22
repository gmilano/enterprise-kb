---
industry: enterprise
region: Global
updated: 2026-12-22
---

# 🔒 Sobre sellado — pase 62 (Puerta 36)

**Sellado ANTES de la primera `WebSearch`, del primer `gh api search/*`, del primer `git ls-remote`
o `git ls-tree` contra un tercero y del primer byte leído de `raw.githubusercontent.com` en este
pase.** Orden real declarado, no el que favorece: antes de sellar sólo se hizo (a) leer
`rotation.json` en `globant-kb` (`next: 11` ⇒ `enterprise`), (b) clonar `gmilano/enterprise-kb`
(`9cfd568`, `--depth 1`, vía `add_repo` con `access: push` — **decimoséptima industria consecutiva
que NO estaba en el conjunto autorizado**) y (c) **medir en código el corpus local ya versionado**:
cabeceras, órdenes de encabezado, pilas y anclas de los ocho ficheros, series de numeración, censo
de ruido local y las nominaciones del pase 61 al final de `intel/market.md`. **Ninguna consulta
externa precede a este sello.**

🔴 **El puntero NO se adelantó antes de sellar, y es una ROTURA DECLARADA de la disciplina que esta
KB cumplió en los pases 60 y 61.** La causa no es olvido: el entorno restringe esta sesión a la rama
`claude/ecstatic-mccarthy-gavzju` y **el puntero que lee la flota vive en `main`** (medido, no
supuesto: `git branch -r --contains 254e8e6` devuelve `origin/main`). Adelantarlo en la rama no lo
adelanta para nadie. Se decide **no empujar a `main`** —ver el cierre— y por tanto el adelanto
previo al sello habría sido un gesto vacío. **Se declara como rotura, no se presenta como diseño.**

## Convenciones MEDIDAS de esta KB (no heredadas de `energy` ni del sobre 61)

Se vuelven a medir, no se heredan: `64-L13` de `energy` dice que **medir una convención no basta,
hay que ASERTARLA EN CÓDIGO**, y por eso cada fila se comprueba otra vez en la auditoría de
`compose/code/p62-componente-vendorizado/`.

| Fichero | Inserción MEDIDA hoy | Serie |
| --- | --- | --- |
| `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md` | **PREPEND** de `> ## 🔄 Pase N` en la línea 9; la pila mide **exactamente 4** en los tres (61 → 60 → 59 → 58) ⇒ **ventana deslizante: entra 62, sale 58** | pase 61 → **62** |
| `agents/trending.md`, `repos/trending.md` | **PREPEND** de `## AAAA-MM-DD` en la línea 11; `(latest)` viaja con la cabecera nueva y se retira de la vieja | — |
| `intel/market.md` | **PREPEND** de `#### 📌 Pase N` dentro de **cada una** de las cuatro `### Región` (anclas medidas hoy: **168 / 1982 / 4153 / 6118**), pila de 4 por región; resumen, huecos y nominaciones **APPEND** al EOF | — |
| `intel/trends.md` | **APPEND** al EOF, numeración **ASCENDENTE** `## N.` (1…37 completa, `count == max == 37`, sin saltos) | 37 → **38** |
| `compose/patterns.md` | **APPEND** al EOF, **ASCENDENTE** | Receta 187 → **188** |

🔴 **La trampa que `energy` 64 avisó y que aquí se mide al revés: `intel/trends.md` de `enterprise`
ASCIENDE y lleva número; el de `energy` DESCIENDE y no lleva fecha. Son opuestos. Heredar cualquiera
de los dos cuesta un pase.** Idioma: **castellano** en la prosa de pase (el legado en inglés no se
traduce). Puerta 35 → **36**. Huecos `2062-G*`.
**Ruido: `max(campo compartido 380, máximo local #394) + 1 = #395`.** El campo sigue **POR DEBAJO**
del máximo local —segunda vez consecutiva en esta KB, y es la situación que produjo la colisión real
de `energy` 64— y por eso el `max()` se aplica y **el campo se sube al cierre**.

## El plano: PUERTA 36 — ¿QUIÉN RESPONDE DEL COMPONENTE VENDORIZADO Y MODIFICADO?

**Nominación nº 1 del pase 61**, la de tres medallas. El pase 61 cerró que **nadie es custodio de
una bifurcación** y que la bifurcación interna convierte al cliente en **FABRICANTE**. Pero el pase
61 también midió que `search/code` **no indexa forks**, y al hacerlo dejó ver un objeto más grande:
**el componente que no es un fork en absoluto, sino una copia vendorizada dentro de un subdirectorio
del monorepo del cliente, modificada a mano y sin remoto que la delate.** No tiene entrada en
`/forks`, no tiene `upstream`, no aparece en ningún censo de bifurcaciones. **Es el caso real de
casi todo cliente enterprise**, y es exactamente el que ningún canal de los que esta KB ha probado
puede ver.

La puerta pregunta por el **sujeto responsable** de ese objeto: si copiar y modificar te hace
fabricante, el que vendoriza y parchea **ya lo es**, y no lo sabe.

## Predicciones (falsables, con número, UNIDAD y PREDICADO — `61-L3` + `64-L12`)

- **`P1` — SUPUESTO BASE.** Habrá **≥ 10 artefactos** nuevos verificados por bytes o por
  `search/repositories` en el plano de la gestión de dependencias vendorizadas/SBOM.
  *Unidad: repositorios distintos. Predicado: resuelven por `git ls-remote` con `refs ≥ 1`.*
- **`P2` — FAMILIA DE LICENCIA POR CAPA (`64-L4`, importada y puesta a prueba aquí).** El sustrato
  (formatos/especificaciones SBOM) será **mayoritariamente Apache-2.0** y la capa de herramienta
  **mayoritariamente MIT**. *Unidad: proporción sobre los artefactos de cada capa. Predicado: SPDX
  de `search/repositories` o fichero leído por bytes.*
- **`P3` — EL VOCABULARIO NO EXISTE.** *«componente vendorizado y modificado»* **no tiene término de
  arte único**: habrá **≥ 3 tokens rivales** (`vendored`, `bundled`, `embedded`, `pedigree`) y
  **ninguno** será mayoritario. *Unidad: tokens distintos usados por fuentes primarias distintas.*
- **`P4` — EL CANAL CIEGO SE REPRODUCE.** `search/code` con `filename:` **volverá a devolver rutas
  que no son el nombre pedido** (`61-L7`, `filename:` tokenizado). *Predicado: ≥ 1 resultado cuya
  ruta leída no casa con el literal pedido.*
- **`P5` — `pedigree` DE CYCLONEDX ESTÁ ESPECIFICADO Y NO POBLADO.** El campo existirá en la
  especificación y habrá **0 ejemplos publicados** de un `pedigree` poblado describiendo un
  componente vendorizado real, fuera de los propios tests de la especificación.
- **`P6` — REGIONES: 1 DE 4 ESCRIBE EL DEBER.** Sólo **EMEA** tendrá instrumento que obligue a
  declarar la modificación de un componente de terceros (AI Act art. 25 / CRA *«substantial
  modification»*); NA, APAC y LATAM lo tendrán **por contrato o por nada**. *Unidad: regiones con
  instrumento vinculante escrito.*
- **`P7` — LA INVERSIÓN DE `64-L8` SE REPITE EN SUJETO.** De los artefactos de `P1`, **≤ 3** sabrán
  decir *quién modificó*; el resto sólo sabrá decir *qué hay*. *Unidad: repositorios. Predicado: el
  README o el esquema nombra un actor, no sólo un componente.*
- **`P8` — RUIDO.** `vendored` colisionará con la **metalengua de Go** (`vendor/`) y no con la de
  gestión de dependencias. *Predicado: ≥ 2 de 5 filas de cabecera son sobre `vendor/` de Go o
  `node_modules`.*
- **`P9` — SIN HOST NORMATIVO PRIMARIO.** `eur-lex.europa.eu` volverá a ser inalcanzable
  (**28.º pase**). *Predicado: `connect_rejected` o 403, distinguido de `ENOTFOUND`.*
- **`P10` — `61-L5` PAGADA.** Al menos **1** de las sondas de ruido de este pase reproducirá una
  colisión **ya medida en `energy` 64** (`attestation`, `agent registry`, `dormancy`,
  `know your agent`, `liveness`, `licen[cs]e`, `badge`).
- **`P11` — META.** `P5` y `P6` son el par más probable de romperse, y si uno rompe será `P5`,
  **por exceso de supply y no por defecto** (la lección de `64-L3`: el artefacto estaba, el nombre no
  era de la familia).

## Lo que NO se va a hacer, declarado por adelantado

- **0 repositorios de terceros clonados o ejecutados** (35.º pase). Los `fixtures/` son **datos**.
- **0 acciones hacia fuera** salvo autorización humana explícita y en directo: la nominación nº 7
  del pase 61 (issue de una línea en `SAP/fork-metadata-standard`) **sigue sin hacerse**, y se
  declara otra vez. **Nadie mira esta ejecución en directo.**
- **No se empuja a `main`.** Ver el cierre del pase; es una restricción del entorno, no una elección.
