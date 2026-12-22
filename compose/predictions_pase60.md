---
industry: enterprise
region: Global
updated: 2026-12-22
---

# 🔒 Sobre sellado — pase 60 (Puerta 34)

**Sellado ANTES de la primera `WebSearch`, del primer `gh api search/*`, del primer `git ls-remote`
contra un tercero y del primer byte leído de `raw.githubusercontent.com` en este pase.** Orden real
declarado, no el que favorece: antes de sellar sólo se hizo (a) **adelantar el puntero** de
`rotation.json` de 11 a 0 en `globant-kb` y empujarlo **a la rama autorizada de esta sesión**
(`claude/ecstatic-mccarthy-t8i62s`, commit local verificado), (b) clonar `gmilano/enterprise-kb`
(`29c5020`, `--depth 1`) y (c) **medir en código el corpus local ya versionado**: cabeceras y
órdenes de encabezado de los ocho ficheros, series de numeración, censo de ruido local y las
secciones `intel/market.md:8817`-`9104` (huecos y nominaciones de los pases 57, 58 y 59).
**Ninguna consulta externa precede a este sello.**

## Convenciones MEDIDAS de esta KB (no heredadas de `energy`)

Se escriben en el sobre porque el pase 64 de `energy` demostró que **medir una convención no basta:
hay que ASERTARLA EN CÓDIGO** (`64-L13`, tras escribir una serie `T` ascendente en el único fichero
que la escribe descendente).

| Fichero | Inserción medida | Serie |
| --- | --- | --- |
| `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md` | **PREPEND** de `> ## 🔄 Pase N` en la línea 9; la pila desciende 59 → 58 → 57 | pase **60** |
| `agents/trending.md`, `repos/trending.md` | **PREPEND** de `## AAAA-MM-DD` en la línea 11 | — |
| `intel/market.md` | **PREPEND** de `#### 📌 Pase N` dentro de **cada una** de las cuatro `### Región`; resumen/huecos/nominaciones **APPEND** al EOF | — |
| `intel/trends.md` | **APPEND** al EOF, numeración **ASCENDENTE** `## N.` | 30 → **31** |
| `compose/patterns.md` | **APPEND** al EOF, **ASCENDENTE** | Receta 181 → **182** |

Idioma: **castellano**. Puerta 33 → **34**. Huecos `2060-G*`. Directorio `compose/code/p60-*`.
**Ruido: `max(campo compartido 380, máximo local #345) + 1 = #381`** — aquí el campo está POR ENCIMA
del máximo local, que es **la situación inversa a la colisión que `energy` 64 tuvo que reparar**, y
por eso el `max()` se aplica igual: es la operación que sirve en los dos sentidos.

## El plano: PUERTA 34 — ¿QUÉ PASA CUANDO EL CUSTODIO SE VA?

Nominación nº 1 del pase 59. El pase 59 estableció que el rol de *open-source software steward* **no
se pide, no se concede, no se registra y es del par (organización, proyecto)**. Queda el hueco
exacto que eso deja: **el cese**. La guía `C(2026) 5252 final` dice que quien deja de dar soporte
sistemático *«may no longer be a steward for that project»* (punto 83). Vocabulario del hub:
`stewards/duties/inactive`, `stewards/duties/old-projects`, `stewards/duties/obsolete-versions`,
`maintainers/scope/hand-to-steward`.

📌 **Es el «asiento huérfano» del pase 56 reaplicado a una categoría que YA SABEMOS que no tiene
padrón — y sin padrón, un cese es indistinguible de un abandono.**

## Predicciones falsables

**Mecanismos (`M`) y conclusiones (`C`) se puntúan POR SEPARADO** — deuda 12 de `energy` 51, pagada
por tercera vez consecutiva en el pase 59, donde `M3` sobrevivió a la caída de su propio `C3`.

| # | Aserto | Cómo se falsa |
| --- | --- | --- |
| **`C1`** | El rol **NO se transmite**: no existe acto jurídico de traspaso. Un `hand-to-steward` es una **RECONSTITUCIÓN por conducta** del nuevo, no una cesión del viejo. | Cualquier texto de la CRA, de la guía o del hub que describa transferencia, cesión o subrogación del estatus. |
| **`C2`** | **CERO jurisdicciones** obligan a comunicar el CESE a autoridad alguna. Corolario del «no hay padrón»: sin alta no hay baja. | Una sola norma, en cualquiera de las cuatro regiones, con deber de notificar el cese o el abandono. |
| **`C3`** | Las obligaciones sobre las **versiones ya publicadas** al cesar están **SIN RESOLVER en el texto**: saldrá hueco informado, no respuesta. | Un punto de la guía o artículo que diga expresamente qué pasa con las versiones vivas tras el cese. |
| **`C4`** | **Regiones: 1 de 4.** Sólo EMEA tiene la figura. Pero **NA, APAC y LATAM NO darán cero en el plano ADYACENTE**: predigo **≥ 1 jurisdicción fuera de EMEA con un deber de avisar el fin de soporte / EOL** de un producto conectado (candidatas: ley de IoT de California/Oregón, CERT-In India, Japón, Corea, Brasil). | Cero en las tres regiones también en el plano adyacente. |
| **`C5`** | **Suministro abierto del cese ≤ 1 artefacto.** Predigo **0 repositorios permisivos** con un campo legible por máquina de *handover*/cese de custodio. | ≥ 2 artefactos permisivos con el campo. |
| **`C6`** | `maintainers/scope/hand-to-steward` como token literal → **0 resultados** fuera de `orcwg/cra-hub` y de esta propia KB. | Cualquier tercero que lo escriba. |
| **`M1`** | **Mecanismo del ruido:** `inactive` colisiona con el vocabulario de **bots de staleness** (`stale`, `probot`, `actions/stale`). Predigo **≥ 3 de 5** filas de cabecera de ese registro. | ≤ 2 de 5. |
| **`M2`** | **Mecanismo del cese:** lo que hace indistinguible cese de abandono **NO es la falta de registro, es la falta de un ACTO DATABLE**. Aunque hubiera padrón, la conducta cesa gradualmente. ⇒ Cualquier producto de cumplimiento necesita **un umbral convenido**, no un dato. | Encontrar un umbral ya fijado en norma o guía (p. ej. «N meses sin commit»). |
| **`M3`** | **LÍNEA DECLARADA PERDIBLE.** La «declaración de cese» será **más legible en el árbol del repositorio** (`SECURITY.md`, `ARCHIVED`, flag de archivado de GitHub) que en cualquier registro — misma forma que el hallazgo 1 del pase 59. | Que el árbol no lo diga y sí lo diga un registro. |
| **`C7`** | **26.º pase sin host normativo primario.** `eur-lex.europa.eu` seguirá en `403 connect_rejected` y la guía `C(2026) 5252` seguirá sin leerse en PDF (`2059-G2`). | Que resuelva alguno. |
| **`C8`** | **El seguro (`2059-G8`, QUINTO pase) seguirá SIN MEDIR** por presupuesto de canal. | Medirlo. |

**Orden de sacrificio declarado POR ADELANTADO** (nominación nº 6 del pase 57, que el pase 58
estrenó): si el presupuesto de canal se agota, se cae **primero `C8`, luego `M1`, luego `C6`**.
Nunca `C1`-`C4`, que son el plano.

**Cota del control nuevo de este pase, escrita ANTES de escribirlo** (nominación nº 6 del pase 59):
`C24` = «ninguna fila atribuye un CESE sin fecha o sin umbral declarado». Medido en el árbol
pre-pase: `cese` = 0 líneas, `custodio` = 66 líneas / 10 ficheros. Cota histórica: **0 firmas**.
