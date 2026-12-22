---
industry: enterprise
region: Global
updated: 2026-12-22
---

# 🔒 Sobre sellado — pase 63 (Puerta 37)

**Sellado ANTES de la primera `WebSearch`, del primer `gh api search/*`, del primer `git ls-remote`
o `git ls-tree` contra un tercero y del primer byte leído de `raw.githubusercontent.com` en este
pase.** Orden real declarado, no el que favorece: antes de sellar sólo se hizo (a) leer
`rotation.json` en `globant-kb` (`next: 11` ⇒ `enterprise`), (b) clonar `gmilano/enterprise-kb`
(`d1db9f7`, `--depth 1`, vía `add_repo` con `access: push` — **decimoctava industria consecutiva que
NO estaba en el conjunto autorizado**), (c) **medir en código el corpus local ya versionado**
—cabeceras, órdenes de encabezado, tamaños de pila, anclas, series de numeración, censo de ruido
local y las nominaciones del pase 62 al final de `intel/market.md`— y (d) **adelantar el puntero**.
**Ninguna consulta externa precede a este sello.**

🟢 **EL PUNTERO SE ADELANTÓ ANTES DE SELLAR** (`1db1b40`, `11 → 0`), reparando la rotura que el
sobre 62 declaró de sí mismo. Se adelanta **en la rama autorizada** `claude/ecstatic-mccarthy-e2tsxu`
y **NO en `main`** — ver el cierre: es una restricción del entorno con una consecuencia medida, no
una elección de diseño.

## Convenciones MEDIDAS hoy en código (no heredadas de `energy`, ni del sobre 62)

`64-L13` dice que **medir una convención no basta: hay que ASERTARLA EN CÓDIGO**. Cada fila se
vuelve a comprobar en `compose/code/p63-el-deber-ascendente/auditoria.sh`.

| Fichero | Inserción MEDIDA hoy | Serie |
| --- | --- | --- |
| `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md` | **PREPEND** de `> ## 🔄 Pase N`; pila medida **= 4 exactos** en los tres (62 → 61 → 60 → 59) ⇒ **ventana deslizante: entra 63, sale 59** | pase 62 → **63** |
| `agents/trending.md`, `repos/trending.md` | **PREPEND** de `## AAAA-MM-DD` en la línea 11; `(latest)` viaja con la cabecera nueva y **se retira de la vieja** | — |
| `intel/market.md` | **PREPEND** de `#### 📌 Pase N` dentro de **cada una** de las cuatro `### Región` (anclas medidas hoy: **168 / 1976 / 4122 / 6084**), pila **= 4 por región** ⇒ entra 63, sale 59 | — |
| `intel/trends.md` | **APPEND** al EOF, **ASCENDENTE** `## N.`; medido `count == max == 40`, **sin saltos** | 40 → **41** |
| `compose/patterns.md` | **APPEND** al EOF, **ASCENDENTE** | Receta 190 → **191** |

🔴 **Dos trampas medidas, y las dos se declaran antes de escribir:**

1. **`intel/trends.md` de `enterprise` ASCIENDE y lleva número; el de `energy` DESCIENDE y no lleva
   fecha. Son opuestos.** Heredar cualquiera de los dos cuesta un pase.
2. 🥇 **`compose/patterns.md` tiene `count = 152` y `max = 190`: la serie Receta TIENE HUECOS (38
   números ausentes), al revés que `trends.md`, donde `count == max`.** ⇒ **la continuación correcta
   es `max + 1`, NO `count + 1`**, y un control que pine `count == max` sobre este fichero declararía
   ROJO una invariante falsa. Es el error simétrico del que `energy` 64 midió en su `intel/trends.md`.

Idioma: **castellano** en la prosa de pase (el legado en inglés no se traduce). Puerta 36 → **37**.
Huecos **`2063-G*`**. **Ruido: `max(campo compartido 380, máximo local #401) + 1 = #402`.** El campo
compartido sigue **POR DEBAJO** del máximo local —**tercera vez consecutiva en esta KB**, y es
exactamente la situación que produjo la colisión real de `energy` 64— por eso se aplica el `max()`
y **el campo se sube al cierre**.

⚠️ **AMBIGÜEDAD MEDIDA Y NO RESUELTA, declarada antes de escribir:** `intel/market.md` contiene
**UNA sola** sección `## 📊 Pase N`, la del pase 62, y el clon es `--depth 1`, así que **no hay
historia con la que distinguir «se REEMPLAZA cada pase» de «es la PRIMERA de su clase»**. Un punto
de dato no decide entre las dos hipótesis. **Se toma la lectura NO DESTRUCTIVA: se APPEND la del
pase 63 y se CONSERVA la del 62.** Si la convención era reemplazar, el coste es una sección de más;
si era conservar, reemplazar habría borrado la única nominación escrita. **Se elige el error barato
sobre el caro, y se declara como elección, no como medición.**

## El plano: PUERTA 37 — ¿A QUIÉN SE LE NOTIFICA LA VULNERABILIDAD DEL COMPONENTE QUE VENDORIZASTE?

**Nominación nº 1 del pase 62**, la de tres medallas. Las 36 puertas anteriores tenían por
destinatario **al cliente o al regulador**. Ésta es **la primera cuyo destinatario es el UPSTREAM**:
el CRA obliga al fabricante que integra software libre a **reportar al MANTENEDOR** del componente.
Y la cadena se rompe en un punto medible: el `pedigree` de CycloneDX —medido en el pase 62— nombra
**el componente antepasado, no a su mantenedor**. Hay un destinatario en la norma y **no hay un
campo para él en el formato**.

## Predicciones (falsables, con número, UNIDAD y PREDICADO — `61-L3` + `64-L12`)

- **`P1` — SUPUESTO BASE.** **≥ 10 artefactos** nuevos verificados en el plano del informe
  ascendente (CVD, VEX, CSAF, `SECURITY.md`, `security.txt`). *Unidad: repositorios distintos.
  Predicado: `git ls-remote` con `refs ≥ 1`.*
- **`P2` — LA FAMILIA DE LICENCIA SIGUE AL TIPO DE AUTOR (`62-L2`, generalizando `64-L4`).** El
  sustrato (formatos CVD/VEX/CSAF) será **≥ 60 % Apache-2.0 o licencia de especificación (CC-BY /
  Community-Spec)**, porque lo escriben consorcios (OASIS, FIRST, CISA, OpenSSF). *Unidad:
  proporción sobre los artefactos de sustrato.*
- **`P3` — `SECURITY.md` NO RESUELVE EL DESTINATARIO EN LA MAYORÍA.** Sobre una muestra de **20**
  repositorios upstream realmente vendorizables, **≤ 50 %** tendrá `SECURITY.md` en ruta canónica.
  *Unidad: repositorios con el fichero presente en `/SECURITY.md` o `/.github/SECURITY.md`.
  Predicado: HTTP 200 por bytes, no la insignia de la UI.*
- **`P4` — EL FORMATO EXISTE Y NADIE LO EMITE HACIA ARRIBA.** Habrá formato publicado para el
  informe ascendente (CSAF 2.0 / VEX / OSV), y **≤ 2 de los 27 artefactos del pase 62** emitirán uno
  dirigido al mantenedor. *Unidad: repositorios del corpus del pase 62.*
- **`P5` — LA CADENA SE ROMPE EN EL NOMBRE DEL MANTENEDOR.** Ningún campo del `pedigree` de
  CycloneDX nombrará a una persona u organización como **mantenedor del antepasado**. *Predicado:
  lectura por bytes del esquema.*
- **`P6` — REGIONES: 1 DE 4 ESCRIBE EL DEBER ASCENDENTE.** Sólo **EMEA** (CRA) obligará a notificar
  al mantenedor upstream; NA, APAC y LATAM lo tendrán **por contrato, por política voluntaria o por
  nada**. *Unidad: regiones con instrumento vinculante escrito.*
- **`P7` — BUSCA EL ACTO, NO LA COSA (`62-L1`).** La sonda que rinde será un **sintagma verbal**
  (`report a vulnerability to`, `notify the maintainer`) y no el sustantivo (`disclosure`,
  `advisory`), que son palabra común. *Predicado: el sintagma verbal devuelve ≥ 2× artefactos
  on-function que el sustantivo.*
- **`P8` — RUIDO.** `upstream` colisionará con la **metalengua de git y del empaquetado**
  (`upstream` remoto, `upstream` de Debian) y **no** con la divulgación de vulnerabilidades.
  *Predicado: ≥ 2 de 5 filas de cabecera son sobre remotos de git o empaquetado distro.*
- **`P9` — SIN HOST NORMATIVO PRIMARIO.** `eur-lex.europa.eu` volverá a ser inalcanzable
  (**29.º pase**). *Predicado: `connect_rejected` o 403, distinguido de `ENOTFOUND`.*
- **`P10` — `61-L5` PAGADA.** **≥ 1** sonda de ruido reproducirá una colisión **ya medida** en
  `energy` 64 o en `enterprise` 62.
- **`P11` — CUENTA LOS FIRMANTES (`62-L6`).** La guía internacional de CVD tendrá un bloque de
  co-autores/co-selladores que **excluye a LATAM**. *Unidad: agencias firmantes por región.*
- **`P12` — `2063-G*` HEREDA MENOS DE LO QUE PARECE.** De los 7 huecos del pase 62, **≥ 4** seguirán
  abiertos al cierre de éste. *Unidad: huecos `2062-G*` sin pagar.*
- **`P13` — META.** El par más probable de romperse es **`P3`/`P4`**, y si rompe uno será **`P3`,
  por EXCESO** (más `SECURITY.md` del previsto), porque GitHub lo promociona en la propia UI del
  repositorio y eso sesga la adopción hacia arriba.

## Lo que NO se va a hacer, declarado por adelantado

- **0 repositorios de terceros clonados o ejecutados** (36.º pase). Los `fixtures/` son **datos**.
- **0 acciones hacia fuera** salvo autorización humana explícita y en directo. **Nadie mira esta
  ejecución en directo**, así que: 0 issues, 0 PRs, 0 comentarios. La nominación del pase 61 (issue
  de una línea en `SAP/fork-metadata-standard`) **sigue sin hacerse y se vuelve a declarar**.
- **No se empuja a `main`.** El entorno restringe esta sesión a `claude/ecstatic-mccarthy-e2tsxu`.
  El paso 5 del encargo ordena empujar `rotation.json`, y el puntero que lee la flota vive en `main`.
  **Se empuja a la rama autorizada y se deja la decisión al dueño, en vez de empujar a `main` sin
  autorización humana como hizo `energy` 64.**
