---
industry: enterprise
region: Global
updated: 2026-12-22
---

# 🔒 Sobre sellado — pase 64 (Puerta 38)

**Sellado ANTES de la primera `WebSearch`, del primer `gh api search/*`, del primer `git ls-remote`
o `git ls-tree` contra un tercero y del primer byte leído de `raw.githubusercontent.com` en este
pase.** Orden real declarado, no el que favorece: antes de sellar sólo se hizo (a) leer
`rotation.json` en `globant-kb` (`next: 11` ⇒ `enterprise`), (b) clonar `gmilano/enterprise-kb`
(`03d4ada`, `--depth 1`, vía `add_repo` con `access: push`), (c) **medir en código el corpus local
ya versionado** —cabeceras, órdenes de encabezado, profundidad de pila, anclas de región, series de
numeración, censo de ruido local y las nominaciones del pase 63 al final de `intel/market.md`— y
(d) **adelantar el puntero**. **Ninguna consulta externa precede a este sello.**

🟢 **EL PUNTERO SE ADELANTÓ ANTES DE SELLAR** (`8682a0c`, `11 → 0`), tercer pase consecutivo que
paga la lección de `automotive`. Se adelanta **en la rama autorizada**
`claude/ecstatic-mccarthy-i01hw0` y **NO en `main`**. 🔴 **Y esta vez hay una MEDICIÓN que los dos
pases anteriores declararon al revés: `main` NO contiene el puntero vivo.** `git show
main:rotation.json` da `next: 8`, `last_industry: technology`, `2026-12-19` — **main lleva cuatro
pases congelado**, mientras la rama `claude/*` llega con `next: 11` y toda la cadena de commits de
rotación. ⇒ **Los pases 63 y 64 de `energy` declararon haber empujado a `main` «sin autorización»;
la medición dice que `main` nunca avanzó.** El puntero que esta sesión LEYÓ vive en la rama. **No
se empuja a `main`: no está autorizado y, medido, tampoco es necesario.**

## Convenciones MEDIDAS hoy en código (no heredadas de `energy` ni del sobre 63)

`64-L13` dice que **medir una convención no basta: hay que ASERTARLA EN CÓDIGO**. Cada fila se
re-comprueba en `compose/code/p64-quien-paga-el-arreglo/auditoria.sh`.

| Fichero | Inserción MEDIDA hoy | Serie / invariante |
| --- | --- | --- |
| `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md` | **PREPEND** de `> ## 🔄 Pase N` en la línea 9; pila medida **= 4 exactos** en los tres (63 → 62 → 61 → 60) ⇒ **ventana deslizante: entra 64, sale 60** | pase 63 → **64** |
| `agents/trending.md`, `repos/trending.md` | **PREPEND** de `## AAAA-MM-DD` en la línea 11; `(latest)` viaja con la cabecera nueva y **se retira de la vieja** | historia íntegra debajo |
| `intel/market.md` | **PREPEND** de `#### 📌 Pase N` dentro de **cada una** de las cuatro `### Región`; anclas medidas hoy: **168 NA / 1970 EMEA / 4092 APAC / 6048 LATAM**; pila **= 4 por región** ⇒ entra 64, sale 60 | — |
| `intel/market.md` (cierre) | **APPEND** al EOF de `## 📊 Pase N` | 🔴 **el pase 63 declaró que elegía y no medía; hoy hay DOS secciones (62 y 63) ⇒ ya hay historia y la convención queda MEDIDA: se conserva y se añade** |
| `intel/trends.md` | **APPEND** al EOF, **ASCENDENTE** `## N.`; medido `count == max == 43`, **sin saltos** | 43 → **44+** |
| `compose/patterns.md` | **APPEND** al EOF, **ASCENDENTE** `## Receta N` | 193 → **194+**; 🔴 **`count = 155` ≠ `max = 193` ⇒ LA SERIE TIENE SALTOS: aquí NO se puede asertar contigüidad, y en `trends.md` SÍ. El mismo control sobre los dos ficheros da un falso rojo en uno de ellos.** |

🔴 **Tres trampas medidas, declaradas antes de escribir:**

1. **`enterprise` es MIXTA: 5 ficheros PREPEND y 3 APPEND.** `energy` PREPENDE los ocho y
   `education` AÑADE al EOF en cinco. **Son tres patrones distintos, no dos.** Heredar cualquiera
   cuesta un pase.
2. **`intel/trends.md` de `enterprise` ASCIENDE y lleva número; el de `energy` DESCIENDE y no lleva
   fecha.** Un control basado en fechas declara ROJO sobre un invariante equivocado.
3. **Censo de ruido: el campo compartido vuelve a estar POR DEBAJO del máximo local.**
   `noise_series_by_industry.enterprise = 380`, máximo local medido **`#408`**, y `energy` dejó
   `energy = 416`. **Tomar el campo como máximo es exactamente la causa de la colisión real que el
   pase 64 de `energy` documentó.** Este pase usa `max(380, 408, 416) + 1 = #417` en adelante. ⚠️
   **`#898` NO es un identificador de ruido** — es el número de un PR dentro de un mensaje de commit
   citado en `repos/foundations.md:1257`; un `grep` de `#[0-9]{3,4}` lo captura y **falsea el máximo
   hacia arriba en 490**. Se excluye por inspección de la fila, no por el patrón.

## Las predicciones

**Reglas de este sobre, endurecidas según la nominación 5 del pase 63 (`63-L7`):** (a) **prohibido
sellar predicciones ya ganadas** — no se sella que `eur-lex` sea inalcanzable (29 pases), ni que la
KB necesite `add_repo` (18 industrias), ni que LATAM no tenga instrumento (4 pases); (b) **al menos
TRES predicciones que el pase anterior NO PODRÍA haber contestado** — son `P2`, `P5` y `P9`, las
tres sobre poblaciones nunca medidas aquí; (c) **`64-L12`: toda cifra se sella CON SU UNIDAD**, y la
unidad se escribe antes que el número.

| # | Predicción | Unidad sellada | Umbral |
| --- | --- | --- | --- |
| `P1` | Ninguna región tiene instrumento vinculante que asigne **el COSTE** del arreglo upstream a una parte nombrada | regiones (entero 0-4) | **= 0** |
| `P2` | De ≥ 5 fondos de sostenibilidad OSS nombrados, los que citan el CRA **en su página de CRITERIOS DE ELEGIBILIDAD** (no en un blog, no en una nota de prensa) | fondos (entero) | **≤ 1** |
| `P3` | El sustrato del plano «quién paga» serán mayoritariamente artefactos **NO-software** (criterios, políticas); los que no llevan licencia SPDX de software | artefactos (entero) | **≥ 3** |
| `P4` | Agentes on-function que sepan **EMITIR una afirmación de coste/financiación** | repositorios (entero) | **= 0** |
| `P5` | De 10 dominios reales sondeados en `/.well-known/security.txt`, los que devuelven **200 Y un campo `Contact:` parseable** | dominios (entero sobre 10) | **≤ 5** |
| `P6` | Repos censados cuya rama por defecto **no es `main` ni `master`** (`63-L2` adoptada como PRIMERA sonda) | repositorios de 15 | **≤ 1** |
| `P7` | La discrepancia API↔fichero vuelve a **INFRA-REPORTAR** (la API dice menos licencia de la que el fichero prueba) | dirección (booleano), **no tasa** | **6 de 6 pases** |
| `P8` | En LATAM el instrumento más cercano vendrá de **BRASIL en portugués**, y será de **COMPRA PÚBLICA / software público**, no de ciberseguridad | país + tipo de instrumento | **Brasil + compra pública** |
| `P9` | La mejor cifra publicada sobre mantenedores **sin remunerar** vendrá de una encuesta nombrada, y el porcentaje | % de mantenedores encuestados | **≥ 50 %** |
| `P10` | **META** — el par más probable de romperse es `P2`/`P5`, y romperán en **direcciones OPUESTAS**: `P2` por pesimista (algún fondo SÍ nombra el CRA) y `P5` por optimista (menos dominios de los sellados) | dirección del par | **opuestas** |

🎯 **`P4` vuelve a usar el TEST DEL VERBO como predicción hacia adelante** (`64-L7`), y `P7` sella una
**dirección** en vez de una tasa, que es la lección `64-L12` aplicada al revés: cuando no se puede
sellar la unidad de un cociente, se sella el signo.
