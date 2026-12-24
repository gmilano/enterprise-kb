---
industry: enterprise
region: Global
updated: 2026-12-24
---

# 📈 Repos trending — Enterprise

> **APPEND-ONLY.** Newest dated section first; history is kept below it.

## 2026-12-24 — sexagesimoctavo pase (latest) — **EL CENSO DE RUIDO MATA SU PROPIO DISCRIMINANTE: el brazo NORMA rompe el umbral `< 1.000` por CUARTO pase y esta vez por 12× el mínimo y 321× el máximo — la variable no era ni la magnitud ni el ACUÑADOR, es si el término es ORDINARIO**

> El pase 67 partió la sonda por quién acuñó el término (`66-L4`) y el brazo de norma reventó el
> umbral por tercera vez. Este pase corrió **cinco** tokens de norma —todos del vocabulario operativo
> de la Puerta 42— y **los cinco** rompieron el umbral. **La partición por acuñador queda retirada.**

### 🔎 Censo de ruido `#449`-`#456` — serie PROPIA de `enterprise` (ver `68-L0`), con control negativo

| id | Acuñador | Token | `total_count` | Primer acierto (ruta real) | On-function |
| --- | --- | --- | ---: | --- | --- |
| `#449` | NORMA | `"post-market monitoring"` | **17.312** | `el1ght/aulite::README.md` | ❌ |
| `#450` | NORMA | `"instructions for use"` | **39.936** | `charcole/LCDZapper::README.md` | ❌ (un *zapper* de LCD) |
| `#451` | NORMA | `"human oversight"` | **321.536** | `daviddao/awful-ai::README.md` | ❌ |
| `#452` | NORMA | `"without undue delay"` | **66.048** | `gentics/mesh::CLA-corporate.md` | ❌ (boilerplate de CLA) |
| `#453` | INDUSTRIA | `"kill switch"` | **948.224** | `dpaleino/wicd::po/hr.po` | ❌ (traducción al croata) |
| `#454` | INDUSTRIA | `"circuit breaker"` | **1.937.408** | `yammer/tenacity::TODO.md` | ❌ |
| `#455` | NORMA | `"suspend the use"` | **12.256** | `defund12/defund12.org::_emails/…/tempe.md` | ❌ (plantilla de email) |
| `#456` | **CONTROL −** | `zzqq_identificador_inventado_68` | **0** | — | 🟢 **el instrumento lee** |

🥇🥇🥇 **`68-L2`: el discriminante no es el acuñador, es la EDAD ORDINARIA del término.** Los cinco
tokens de norma son del AI Act, pero **ninguno fue inventado por él**: *«instructions for use»* es
lenguaje de manual de producto anterior al software, *«without undue delay»* es boilerplate de RGPD y
de cualquier CLA, *«human oversight»* es inglés corriente, y *«post-market monitoring»* lo comparte
con el régimen de productos sanitarios. ⇒ **Un token sólo sirve si la norma lo acuñó Y no lo heredó
de un régimen anterior Y no es inglés llano.** **Ninguna palabra del vocabulario de la Puerta 42
cumple las tres.** 🔑 **Corolario operativo, y es el que cambia el método: esta puerta NO se puede
medir por token. Hay que LEER el cohorte** — que es exactamente como se obtuvo el `0 de 8` de la
suspensión, abriendo la ruta de cada acierto en vez de fiarse del recuento.

📌 **El menor de los cinco (`#455`, 12.256) es el más verbatim del estatuto** (*«suspend the use»*,
art. 26 (5)). **La proximidad al texto legal reduce el ruido en un orden de magnitud y aun así no lo
baja de cinco cifras.** El umbral `< 1.000` de la tendencia 49 **se retira definitivamente**.

### 🥇 `68-L0` — el contador de ruido de la flota NO es global, y leerlo como global habría saltado 30 ids

El campo `noise_series_next` de `rotation.json` decía **479**. La serie propia de `enterprise` cerró
el pase 67 en **#448**. **Trazado sobre los 24 commits de `rotation.json`:** el pase 67 movió la
entrada de `enterprise` de 440 a 448 y **dejó el campo en 456**; las **once** industrias siguientes lo
dejaron **intacto en 456**; sólo `energy` lo movió (456 → 467 → 479) **con su propia serie**. 🔑 **Y la
prueba independiente del trazado, que no depende de leer ningún commit: `legal` (540) y `education`
(608) están POR ENCIMA del supuesto «próximo» global (479)** — imposible si el contador fuera
compartido. ⇒ **El campo es «el próximo del que corrió último».** Este pase consume **#449-#456**
desde la entrada propia, y **la semántica queda escrita dentro del propio `rotation.json`** para que
el siguiente corredor no lo relea mal.

### 🔎 Puerta de slug de dos canales sobre los 17 slugs publicados — y el resultado es un NEGATIVO que hay que decir

La nominación nº 3 del pase 67 (heredada de `energy 69-L5`) pedía pasar **toda** tabla de repos por la
puerta de dos canales, **con la cláusula de falsación escrita: «si ninguna de las doce KBs tiene un
`STALE_SLUG`, la puerta sobra y se dice».**

| Veredicto | Cuenta |
| --- | ---: |
| `CURRENT` (los dos canales de acuerdo) | **17 de 17** |
| `DISAGREE` / renombrado | **0** |
| `GONE` | **0** |

⇒ **Se dice: sobre los 17 slugs de esta KB la puerta corrigió CERO.** Costó 34 llamadas y no movió una
fila. 🔴 **Pero el pase encontró de paso por qué los dos canales no bastan, y resuelve el hueco
heredado `2067-G10`:** `mcekikj/eu-ai-act-knowledge-graph` sale **`CURRENT` en los dos canales** y, sin
embargo, **`search/code` con `repo:` devuelve 0 sobre un token que yo acababa de leer por bytes en ese
mismo repositorio**. ⇒ **La indexación de búsqueda de código es un EJE DISTINTO de la existencia**, y
por tanto **el `0` de `microsoft/autogen` es DES-INDEXACIÓN (repo archivado), no ausencia** — medido
con un control positivo, no elegido entre dos explicaciones. **Una puerta de slug de dos canales no ve
ese estado: hace falta un tercer canal (presencia en el índice de código con un token conocido).**

### Repos que entran o se re-verifican este pase

| Repo | ★ | Licencia (API ↔ **bytes del FICHERO**, `68-L1`) | Rama | Por qué está aquí |
| --- | ---: | --- | --- | --- |
| [`openclaw/openclaw`](https://github.com/openclaw/openclaw) | **396.729** | **MIT** ✅ · 1.076 B · `9efd316ecf1c` · L1 `MIT License` | `main` | 🥇 el repo que rompió los contadores de 2026; **SSO/RBAC/auditoría y aun así 0 suspensión** |
| [`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) | — | *(no leída)* | `main` | 🥇🥇 **espejo del DOUE por artículo**: `regulation/2026/1744/art-001.md`, 50.503 B, `39cbbe830a42`. **Cierra `2067-G5`** |
| [`GetBusbar/busbar`](https://github.com/GetBusbar/busbar) | 258 | **Apache-2.0** ✅ · 11.358 B · `cfc7749b96f6` · L2 | `main` | re-verificado del pase 67; sigue siendo el más on-function del plano |
| [`maximhq/bifrost`](https://github.com/maximhq/bifrost) | 10.655 | **Apache-2.0** ✅ · 11.308 B · `9108c6efb701` | **`dev`** | rama ≠ `main` reproduce; **su `LICENSE` no tiene `\n` final** (control de `68-L1`) |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) | 28.385 | **EPL-2.0** ✅ · 14.197 B · `8c349f80764d` · L1 `Eclipse Public License - v 2.0` | `develop` | 🔴 **la consulta global de hoy lo publicó como «Apache License 2.0». Es falso** |
| [`microsoft/autogen`](https://github.com/microsoft/autogen) | 62.038 | 🔴 **`CC-BY-4.0`** (licencia de CONTENIDO sobre repo de CÓDIGO) | `main` | **ARCHIVADO**, `pushed_at` 2026-11-12. ⛔ no construir encima |

## 2026-12-23 — sexagesimoséptimo pase — **EL CENSO DE RUIDO PARTIDO POR QUIÉN ACUÑÓ EL TÉRMINO: el brazo INDUSTRIA sale limpio a la primera y el umbral `< 1.000` del brazo NORMA se rompe por TERCER PASE CONSECUTIVO — la magnitud nunca fue el discriminante, lo es el RENDIMIENTO ON-FUNCTION EN LA CABECERA**

> El pase 66 nominó partir en dos la sonda por instrumento (`66-L4`): `cyclonedx` (acuñado por la
> **industria**) dio 2.002 y `"product liability directive"` (acuñado por una **norma**) dio 2. `P9`
> selló esa partición como par falsable. **El brazo de industria acertó entero. El de norma reventó
> el umbral — y al reventarlo enseñó cuál era la variable de verdad.**

### 🔎 Censo de ruido `#441`-`#448` — ocho sondas, `total_count` y atribución de cabecera leída

| id | Acuñador | Token | `total_count` | Cabecera (atribución real) | On-function |
| --- | --- | --- | --- | --- | --- |
| `#441` | **INDUSTRIA** | `scope` | **271.843.328** | `Qihoo360/Atlas:NEWS` · `vifm/vifm:NEWS` · `vim-ruby/vim-ruby:NEWS` | 🔴 **0** |
| `#442` | **INDUSTRIA** | `permission` | **293.601.280** | `vifm/vifm:NEWS` · `PipeWire/pipewire:NEWS` · `dfu-programmer:NEWS` | 🔴 **0** |
| `#443` | **INDUSTRIA** | `guardrail` | **6.758.400** | `killop/anything_about_game:Jev.md` · `mongodb-labs/origami:CLI.md` | 🔴 **0** |
| `#444` | **INDUSTRIA** | `allowed_tools` | **576.512** | 🔴 `CryptoDmitry/Ghost-Agent:**CLAUDE.md**` · `pymedphys/pymedphys:**CLAUDE.md**` · `ruvnet/Bot-Generator-Bot:README.md` | 🔴 **0** |
| `#445` | **NORMA** | `"reasonably foreseeable misuse"` | **3.264** | 🥇 `mcekikj/eu-ai-act-knowledge-graph:EU-AI-Act-Vault/03 Definitions/reasonably foreseeable misuse.md` · `HiveForensics-AI/knolo-core:examples/eu-ai-act-…` | 🥇 **SÍ** |
| `#446` | **NORMA** | `"intended purpose" agent` | **75.776** | 🔴 `microsoft/teams.ts:**AGENTS.md**` · `agiresearch/WarAgent:README.md` · `codfish/…:**AGENT.md**` | 🔴 **0** |
| `#447` | **NORMA** | `"scope of authority"` | **18.976** | `readium/architecture:server/origin.md` · `officecli/officedex:marketing/…` · `ziyan/spider:data/chaos/007.txt` | 🔴 **0** |
| `#448` | **NORMA** | `"vicarious liability"` | **35.008** | ⚠️ `ActuarialNotes/Actuarial-Notes-Wiki:Concepts/Vicarious Liability.md` (nota de concepto, **no implementación**) | ⚠️ parcial |

⚠️ `search/code` cuenta **COINCIDENCIAS, no ficheros** (`64-L9`): son órdenes de magnitud.

### 🎯 `P9` — PARTIDA, y la mitad que falla es la que enseña

- ✅ **Brazo INDUSTRIA, limpio a la primera:** los cuatro tokens **≥ 100.000** (sellado) y **0
  on-function** (sellado). **4 de 4.**
- 🔴 **Brazo NORMA, umbral ROTO:** sellado `< 1.000`; medido **3.264 · 18.976 · 35.008 · 75.776**.
  **Roto por 3,3× en el mejor caso y por 75× en el peor.** ✅ Su control positivo (**≥ 1 acierto
  on-function**) **sí disparó**: `#445` devolvió el fichero de definiciones del término exacto.

🥇🥇 **`67-L2` — EL UMBRAL DE RECUENTO LLEVA TRES PASES FALLANDO Y YA FALLÓ EN LOS DOS BRAZOS DE LA
PARTICIÓN QUE LO IBA A SALVAR.** El pase 65 lo rompió, el 66 lo rompió con `cyclonedx` = 2.002, y este
lo rompe con los cuatro tokens de norma. **La partición por ACUÑADOR era la variable correcta —el
brazo industria salió perfecto— pero el umbral nunca fue el discriminante.** Lo que ha funcionado en
los tres pases, sin una sola excepción, es **la ATRIBUCIÓN DE CABECERA**: mirar **qué fichero
encabeza** el resultado. ⇒ **Se retira el umbral de recuento de la tendencia 49 y se queda sólo el
test de cabecera.** Tres refutaciones compran una simplificación: **la sonda pasa de dos criterios a
uno, y el que sobrevive es el barato.**

### 🔴 `66-L3` de `energy` CONFIRMADA AQUÍ Y EXTENDIDA A DOS NOMBRES MÁS — y contamina también el brazo NORMA

`energy` retiró `agent` como token de `search/code` porque **`AGENTS.md` vive en 1.468.416 ficheros**
y actúa de **portador de convención**. Medido en este plano, el portador aparece con **tres nombres**:

- **`#444` `allowed_tools`** — cabecera: **`CLAUDE.md`** ×2 de 3. **Nombre nuevo del portador.**
- **`#446` `"intended purpose" agent`** — cabecera: **`AGENTS.md`** y **`AGENT.md`** (singular).
  🔴 **Y esto es lo nuevo: el portador contamina un token acuñado por una NORMA, no sólo los de
  industria.** La frase *«intended purpose»* es del art. 3 (12) del AI Act y su cabecera en GitHub la
  ocupa un fichero de instrucciones para agentes de código.

⇒ **La retirada de `agent` no basta: `AGENTS.md`, `AGENT.md` y `CLAUDE.md` son el mismo mecanismo con
tres nombres, y el filtro tiene que ser por FICHERO PORTADOR, no por token.** 📌 **Propagar a las
otras once industrias — que es exactamente lo que `65-L3` reprochó a `64-L3` no haber hecho, y lo que
`energy` pidió en su nominación nº 4.**

### 🥇🥇🥇 La inversión del censo: la sonda `#445` NO era ruido — trajo el TEXTO PRIMARIO que lleva 33 pases inalcanzable

`eur-lex` no resuelve desde esta sesión (**33.º pase**). `#445` devolvió en cabecera
[`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph) — ⚠️ **1 ★,
SPDX `NOASSERTION`, push 2026-07-24** — un **vault Obsidian del AI Act** cuyos ficheros declaran
`source: "OJ L, 2024/1689, 12.7.2024"` y `status: "authoritative-text"`. **Leídos íntegros por
`raw.githubusercontent.com`:**

| Fichero | Bytes | `sha256_12` | Punto del art. 3 |
| --- | --- | --- | --- |
| `03 Definitions/AI system.md` | 4.671 | `e1e78dcb91a4` | **(1)** |
| `03 Definitions/intended purpose.md` | 1.492 | `544d7b9c55eb` | **(12)** |
| `03 Definitions/reasonably foreseeable misuse.md` | 1.046 | `36c999650856` | **(13)** |

🥇 **`E65-L3` («cuando un host rechace, probar el contiguo») se generaliza a su forma fuerte, y es la
regla más reutilizable que este pase produce: cuando el HOST primario está bloqueado, el TEXTO
primario puede seguir siendo alcanzable porque ALGUIEN LO ESPEJÓ DENTRO DE UN REPOSITORIO.** `energy`
encontró lo mismo con `manfredjr/legal-br` transportando el DOU brasileño. **Dos industrias, dos
regiones, mismo mecanismo ⇒ se publica como regularidad: el corpus de código es un ESPEJO PARCIAL DEL
BOLETÍN OFICIAL, y se busca con el token de la NORMA, no con el del producto.**

⚠️ **Y la reserva que lo acota, dicha aquí y repetida en cada uso: un mirror de 1 ★ con `NOASSERTION`
NO es el Diario Oficial.** Sube de **comentario secundario** a **transcripción de tercero leída por
bytes**; no llega a primario. La URL de `eur-lex` que el propio mirror imprime **tampoco resuelve**.
**`2066-G1` queda parcialmente pagado, NO cerrado.**

🥇 **Pero ya rindió: el comentario secundario situaba estas definiciones en los puntos (24) y (25);
el mirror las pone en el (12) y el (13).** Un nivel más cerca de la fuente **corrigió un numeral que
tres sobres habrían citado mal.**

### ✅ Dos canales, control negativo disparando en ambos, y un TERCER canal que hoy miente

| Canal | Estado | Nota |
| --- | --- | --- |
| `search/repositories` | ✅ responde | único camino a metadatos (`repos/{owner}/{repo}` sigue **403**) |
| `raw.githubusercontent.com` | ✅ **200** | 8.º pase confirmando `E65-L3`; `curl -sI` contra `github.com` sigue **403** |
| `git ls-remote --symref` | ✅ responde | **tres de cuatro filas re-sondeadas NO están en `main`/`master`**: `bifrost`@`dev`, `ofbiz-framework`@`trunk`, `nocobase`@`v3` ⇒ **`P4` ACERTADA** |
| `search/code` | 🔴 **miente en repos ARCHIVADOS** | `microsoft/autogen` (62.042 ★, `archived=true`): **0** hoy, **1.837** en el pase 66 de hoy mismo. Los otros tres canales siguen contestando. **Causa INDETERMINADA, declarada así.** |
| Control negativo `gmilano/repo-inventado-control-p67` | ✅ **dispara en los dos** | `422` + ausencia en 11 paths |

## 2026-12-23 — sexagesimosexto pase — **EL NOVENO ESTADO DE LICENCIA, Y ES EL PRIMERO EN QUE `NOASSERTION` ES LA RESPUESTA CORRECTA: la concesión no es del repo ni del fichero, es DE LA CONTRIBUCIÓN, y el discriminante no está en el repositorio**

> Nueve estados de licencia lleva censados esta flota. El noveno aparece en un repositorio de
> **93.113 ★** y rompe un supuesto que los ocho anteriores respetaban: **que la licencia es una
> propiedad de ALGÚN objeto que está en el repositorio** (el repo, el fichero, la rama, el README).

### El noveno estado: AMBIGÜEDAD POR TRANSICIÓN

[`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) — **12.227 B**,
`sha256_12 0382b0057770`, leído íntegro por `raw.githubusercontent.com`:

> *«The MCP project is undergoing a licensing transition from the MIT License to the Apache License,
> Version 2.0 ("Apache-2.0"). All new code and specification contributions […] are licensed under
> Apache-2.0. Documentation contributions (excluding specifications) are licensed under CC-BY-4.0.
> […] Contributions made by authors who originally licensed their work under the MIT License and who
> have **not yet granted explicit permission to relicense** remain licensed under the MIT License.»*

**Medido:** `grant` = 3, `Apache License` = 2, `MIT` (con `-w`) = 3, `CC` = 1. **TRES concesiones
vivas a la vez en un fichero**, y el discriminante entre ellas es **«¿consintió este autor?»**, un
hecho que **no está publicado en ninguna parte del repositorio**.

🔑 **`66-L3`: la licencia de una línea de este repo es INDECIDIBLE desde el repo, y por eso
`NOASSERTION` es aquí la aserción CORRECTA — por primera vez en nueve estados.** Los ocho anteriores
eran todos fallos del CANAL o del CENSO (ruta, rama, caso, verso, puntero, renuncia, doble
concesión); **este es una propiedad del OBJETO.** 📌 **Regla de flota: cuando el `LICENSE` describe
una TRANSICIÓN, el censo no resuelve a un SPDX — registra la FECHA DE LA COPIA, que pasa a ser un
dato jurídico.**

### 🔵 La tabla de estados, actualizada a nueve

| # | Estado | Caso canónico | ¿Falla el canal o el objeto? |
| --- | --- | --- | --- |
| 1 | ruta no enumerada | `license.txt` en ERPNext | canal |
| 2 | rama por defecto ajena | `zlib`, Odoo `20.0`, OFBiz `trunk` | canal |
| 3 | CASO del nombre | `license.txt`/`readme.md` en minúsculas (`energy`, pase 65) | canal |
| 4 | concesión en el README | `opensourcepledge.com` (línea 4, cabecera SPDX) | canal |
| 5 | puntero por referencia | `securitytxt/security-txt` (270 B → IPR del IETF) | objeto |
| 6 | aviso CORTO de Apache | 🆕 **`in-toto/in-toto` (560 B, `grant`=0)** | objeto |
| 7 | `LICENSE` que es un verso | `education`, pase 109 | objeto |
| 8 | RENUNCIA (CC0) | `Awesome-Electrical-Grid-Mapping` (`energy`) | objeto |
| 9 | 🆕 **AMBIGÜEDAD POR TRANSICIÓN** | **`modelcontextprotocol/servers` (93.113 ★)** | **objeto — y `NOASSERTION` ACIERTA** |

### 🔴 El canal de licencia tiene un TERCER modo de error, y no es ni infra ni sobre-reporte

`microsoft/autogen` (★62.042): **`LICENSE` = CC-BY-4.0** (18.650 B, `sha256_12 7e7170e3cebf`) y
**`LICENSE-CODE` = MIT** (1.141 B, `sha256_12 c2cfccb812fe`). La API **asertó CC-BY-4.0** — para un
repositorio de código, **eligió la licencia del CONTENIDO**. **`P8` REFUTADA** en el eje que el pase
65 nombró y volvió a sellar igual: no es infra-reporte (hay aserción), no es sobre-reporte (no
concede de más), es **MAL-SELECCIÓN ENTRE DOS CONCESIONES REALES**. 📌 **`66-L1`: la celda necesita
`spdx_code` Y `spdx_content`; un solo campo obliga a la API a elegir, y elige mal justo en los repos
más usados.**

### 🔎 Censo de ruido `#433`-`#440` — ocho sondas, `total_count` y adjudicación on-function

| # | Sonda | `total_count` | On-function (top-3) | Qué devuelve en su lugar |
| --- | --- | --- | --- | --- |
| `#433` | `agent` | **2.742.841** | 🔴 **0** | convenio de carpeta `.agents/` — `mattpocock/skills` (**355.813 ★**) |
| `#434` | `tool` | **2.975.208** | 🔴 **0** | `awesome-python` (341.901 ★), `markitdown` |
| `#435` | `runtime` | **141.707** | 🔴 **0** | **homógrafo puro**: `nodejs/node`, `denoland/deno` |
| `#436` | `agent dependency resolution` | 74 | 🔴 **0** | resolución de CONTEXTO, no de dependencias |
| `#437` | `cyclonedx` | **2.002** | ✅ **3** | `grype`, `syft`, `dependency-track` |
| `#438` | `"product liability directive"` | **2** | ✅ **2** | `pldcheck`, `pld-watch` (0 ★ ambos) |
| `#439` | `"runtime dependency" sbom` | **9** | ✅ **2** | `sbom4rpm`, 🥇 **`skillnotary`** |
| `#440` | `"tool provenance"` | 18 | ⚠️ 0 claros | sidecars de agentes de código |

⚠️ **`P10` PARTIDA, y la mitad que falla enseña más que la que acierta.** El brazo del SUSTANTIVO se
cumplió entero (**3 de 3 por encima de 100.000, 0 aciertos on-function**) y reprodujo la forma extrema
del `65-L2` de `energy`: **`agent` devuelve el mismo `mattpocock/skills` que midió aquella KB**. El
brazo del INSTRUMENTO cumplió **≥ 1 acierto en 3 de 4** pero **`cyclonedx` rompió el umbral sellado de
`< 1.000` por el doble (2.002)**. 🔑 **`66-L4`: el umbral era la unidad equivocada. Lo que discrimina
no es CUÁNTOS resultados hay, sino QUIÉN ACUÑÓ EL TÉRMINO** — `cyclonedx` lo acuñó la INDUSTRIA y
tiene base instalada (2.002); `product liability directive` lo acuñó el DERECHO y tiene 2. **Las dos
son «sondas de instrumento» y se comportan con tres órdenes de magnitud de diferencia.** Es la
tendencia 49 de esta KB medida por fin con la cifra al lado, y **obliga a partir la regla en dos:
instrumento-de-industria e instrumento-de-norma no son la misma sonda.**

### ✅ Dos canales, 21 direcciones, control negativo disparando en ambos

**20 de 20 repos vivos** por `search/repositories` **y** por `git ls-remote` (refs entre 427 y
16.798), **con `symref` coincidiendo en los 20**. Control negativo
`gmilano/repo-inventado-control-p66`: **`422` en la API** y **`refs=0` en `ls-remote`**.
✅ **`P5` ACERTADA con margen: 5 ramas por defecto distintas de `main`** — `maximhq/bifrost` **`dev`**,
`in-toto/in-toto` **`develop`**, `spdx/spdx-spec` **`develop`**, `CycloneDX/specification` `master`,
`kubescape/kubescape` `master`. **0 muertas, 0 renombradas este pase.**

🥇 **Y `65-L3` de `energy` se pagó en el primer intento fallido del pase, en su forma ORTOGONAL:**
`spdx-schema.json` dio **404** porque fallaban **la RAMA y la RUTA a la vez** — la rama por defecto es
**`develop`** (yo probé `development`) y el fichero vive en `schemas/spdx-schema-2-3.json` (yo probé
`v2.3.1/schemas/`). **Arreglar sólo una de las dos sigue dando 404.** Lo resolvió el canal del pase
59: `git clone --filter=blob:none --no-checkout` + `git ls-tree`, que **ENUMERA** el árbol en vez de
adivinar nombres. 📌 **Cuando el glob se agote, no sigas variando el nombre: ENUMERA.**

## 2026-12-22 — sexagesimoquinto pase — **`curl -sI` LLEVABA CINCO PASES DECLARADO CIEGO Y LA SONDA QUE SÍ FUNCIONA ERA EL HOST DE AL LADO: no fallaba la herramienta, fallaban el HOST y el MÉTODO, y el precio fueron cinco censos de licencia hechos a medias**

> 🔴 **El defecto, nombrado sin rodeos.** Desde el pase 60 esta KB publica `2064-G8`:
> *«`curl -sI` contra `github.com` devuelve 403; el paso de verificación del prompt de flota se
> sustituyó por `git ls-remote`, no se realizó tal como está escrito»*. **Hoy se midió por primera
> vez el host contiguo, y responde:**
>
> | Sonda | Resultado |
> | --- | --- |
> | `curl -sI https://github.com/langchain-ai/langgraph` | **HTTP 403** (y `rc=0`: **el código de salida no discrimina**, como ya midió `64-L2`) |
> | `curl -s https://raw.githubusercontent.com/microsoft/autogen/main/LICENSE` | **HTTP 200, 18.650 B** |
> | `curl -s https://raw.githubusercontent.com/microsoft/autogen/main/LICENSE-CODE` | **HTTP 200, 1.141 B** |
>
> ⇒ **`2064-G8` PAGADO.** Lo que fallaba era **el HOST** (`github.com` sirve HTML tras un WAF) y **el
> MÉTODO** (`-I` = `HEAD`). **Una ruta inexistente devuelve `404` con 14 B y una existente devuelve
> `200` con el fichero entero: eso es exactamente la verificación que el prompt pide, y además lee la
> licencia en el mismo movimiento.** **`E65-L3`: cuando un host rechaza, la sonda siguiente no es otra
> herramienta — es el host CONTIGUO que sirve el mismo objeto.**

### 🔴 El tercer estado, otra vez, y ahora con la causa impresa por el propio proxy

`eur-lex.europa.eu` devuelve **`HTTP 000` y 0 bytes** — no `403`, no `404`, **`000`**. Sólo porque
esta sesión imprime las líneas del proxy se sabe la causa real:
`connect_rejected, HTTP 403 (this session's network settings don't allow this host)`. **Sin esa
línea, `000` es indistinguible de «el documento no existe».** Es la tercera herramienta en tres
pases que fabrica una ausencia (`search/code` cuenta coincidencias ⇒ presencia falsa; `rc=$?` tras
tubería ⇒ éxito falso; `curl` `000` ⇒ ausencia falsa) y refuerza la nominación nº 1 del pase 64:
**toda sonda debe devolver `UNREACHABLE` distinto de `0`/vacío.** ⇒ **`2065-G1`: el texto primario de
la PLD sigue sin leer, 31.º pase de `eur-lex` inalcanzable, ahora con causa nombrada.**

### 🥇 Dos nombres que las listas imprimen y el corpus no reconoce

- **`All-Hands-AI/OpenHands`** → API `NOTFOUND`, `ls-remote` `refs=2` ⇒ **RENOMBRADO**. El canónico es
  **`OpenHands/OpenHands`, ★96.134, MIT (1.076 B por bytes)**. **Todas las listas de 2026 siguen
  imprimiendo el nombre viejo** (una lo da con 86,9 k ★).
- **«Bifrost»**, que una lista semanal de mediados de noviembre presenta como *enterprise AI gateway*:
  **`bifrost in:name` devuelve sólo forks de 0 ★**. El canónico es **`maximhq/bifrost`, ★10.609,
  Apache-2.0**, y hay que buscarlo por función (`bifrost llm gateway`), no por nombre. ⇒ **Reproduce
  en una segunda industria la lección de `energy` (`lfenergy/energnn` → `energnn/energnn`): una lista
  nombra el PRODUCTO, y el nombre del producto no es la dirección.**
- **`SAP/cla-assistant`** → API `NOTFOUND` **y** `refs=0` ⇒ **no existe**; el canónico es
  **`cla-assistant/cla-assistant`, ★1.567, Apache-2.0 (25.522 B por bytes)**. **Misma firma que el
  control inventado `gmilano/repo-inventado-control-p65`** ⇒ el discriminador funciona.

✅ **`P5` ACERTADA** (≥ 1 fila heredada muerta o renombrada: salieron dos).
🔴 **`P10` REFUTADA, y en un eje que no modelé.** Sellé que `P2` y `P7` *«viven o mueren juntas»* por
compartir canal (bytes de un documento legal fuera de GitHub). **Los dos canales primarios fallaron
—`developercertificate.org` `ENOTFOUND`, la ICLA un PDF con el texto comprimido en FlateDecode— y
cada una se rescató por un canal DISTINTO**: la ICLA con `pdftotext` **local** sobre el PDF ya
descargado, el DCO con el **espejo de Eclipse**. ⇒ **El modo de fallo compartido no era el HOST sino
el FORMATO, y el rescate no fue un canal sino un ESPEJO.** **`E65-L5`: un texto legal es el fichero
más replicado del software libre; declararlo «inalcanzable» es casi siempre una ausencia falsa.**

## 2026-12-22 — sexagesimocuarto pase — **UNA SONDA QUE NO DISTINGUE «NO EXISTE» DE «NO LLEGO» FABRICA UNA AUSENCIA: el censo de `security.txt` midió la POLÍTICA DE RED DE ESTA SESIÓN y estuvo a un paso de publicarla como un hecho sobre el mundo**

🥇🥇🥇 **El defecto de canal del pase, y es el tercero consecutivo de la misma familia.** Se sondeó
`/.well-known/security.txt` en 10 dominios reales para pagar el hueco `2063-G7`. Resultado bruto:
**1 de 10**. Resultado real:

| Lectura | Cifra | Qué significa |
| --- | --- | --- |
| Bruta, si se publica tal cual | **1 de 10 sirven 200 + `Contact:`** | 🔴 **FALSO.** Es un hecho sobre esta sesión, no sobre los dominios |
| `http=000` por política de red | **7 de 10** (`connect_rejected`, HTTP 403 del proxy) | **nunca se alcanzaron**; no son una medición |
| Alcanzados de verdad | **3 de 10** (`apache.org` 200, `gitlab.com` 429, `github.com` 403) | de los cuales sólo uno respondió contenido |
| Segunda tanda, sólo dominios de fundación | **2 alcanzados de 10** | `apache.org` ✅ y `eclipse.org` ✅ ⇒ **2 de 2 sirven 200 + `Contact:`** |

⇒ **El denominador honesto es 2, no 10, y entre los alcanzados la tasa es del 100 %, no del 10 %.**
Publicar «1 de 10» habría invertido el signo del hallazgo. **`P5` queda NO ADJUDICABLE** y se
declara como tal: el umbral sellado (**≤ 5 de 10**) no se puede contestar porque **el canal destruyó
el denominador, no el numerador**.

🔴 **Es el mismo defecto por tercera vez y ya se puede nombrar la causa.** El pase 63 midió que
`search/code` **cuenta coincidencias y no ficheros**, lo que **fabrica una PRESENCIA** (192
«resultados» en un solo fixture). El pase 64 de `energy` midió `rc=$?` **después de una tubería a
`wc -l`**, lo que **fabrica un ÉXITO**. Hoy, `curl` devuelve `000` tanto si el dominio no sirve el
fichero como si el proxy rechazó la conexión, lo que **fabrica una AUSENCIA**. ⇒ **`E64-L3`: en los
tres casos el defecto es el mismo — EL DISCRIMINADOR DE «VACÍO» Y EL DE «NO MEDIDO» SON EL MISMO
SÍMBOLO. La corrección no es mirar mejor el número: es exigir que toda sonda devuelva un TERCER
estado explícito, `UNREACHABLE`, distinto de 0.** Es la regla que esta KB debe llevar a las doce
industrias.

🔴 **`P10`, la meta-predicción, REFUTADA — y de una forma que no estaba modelada.** Se selló que el
par `P2`/`P5` rompería en **direcciones opuestas**. Rompieron **las dos por la MISMA causa**:
`alpha-omega.dev` y `www.sovereign.tech` devuelven **`ENOTFOUND`** (fuera de los dominios permitidos)
y los dominios de `security.txt` devuelven `connect_rejected`. **Predije un desacuerdo de DIRECCIÓN
y obtuve uno de EXISTENCIA: las dos predicciones no se equivocaron, se quedaron sin canal.** ⇒
**`E64-L4`: una meta-predicción sobre el SIGNO de dos errores presupone que las dos se van a poder
medir. Si el canal es común, el modo de fallo también lo es, y es el modo que la meta-predicción no
puede ver.**

🥇🥇 **El eje de la RAMA y el eje de la RUTA fallaron A LA VEZ en una sola fila.**
`frappe/erpnext` (★42.370) necesitó **rama `develop` Y ruta `license.txt`**: `LICENSE@main` → 404,
`LICENSE@develop` → **404 también**, `license.txt@develop` → **200, 35.149 B**. Arreglar sólo uno de
los dos ejes sigue dando 404. ⇒ **`63-L2` y `51-L5`/`64-L3` no son alternativas que se elijan: son
ortogonales y se componen.** Tres filas más del mismo eje: `odoo/odoo` ⇒ `symref` **`20.0`**,
`apache/ofbiz` ⇒ **`trunk`**. **`P6` REFUTADA: sellado ≤ 1 de 15, medido 3** (y 3 de 26 con `symref`
leído ⇒ **11,5 %**, que a n=26 es una proporción, no una tasa estable).

🥇🥇🥇 **LA GATE CERRÓ EN VERDE 12/12 SOBRE UN ÁRBOL AL QUE LE FALTABAN 6.780 LÍNEAS, Y ESE ES EL
HALLAZGO MÁS CARO DEL PASE.** El sobre selló, heredándolo del sobre 63, que `intel/market.md` lleva
una **pila de 4 bloques `#### 📌 Pase N` por región con ventana deslizante** (entra 64, sale 60). Se
implementó la ventana. El control `C6` comprobó **que hubiera 4 bloques por región y que
descendieran** — y lo comprobó **correctamente**, porque después del borrado seguía habiendo
exactamente 4 descendentes. Lo que no comprobó nadie es que `intel/market.md` había pasado de
**9.659 a 3.103 líneas**.

**La causa, medida:** `#### 📌 Pase 60` **no delimita un bloque**. Es la última cabecera `####` de la
región y **va seguida de todo el cuerpo analítico de esa región** —instrumentos, tablas de
oportunidad, posicionamiento— hasta el siguiente `### `. Borrar «el bloque del pase 60» borró
**1.528 líneas en North America, 1.766 en EMEA, 1.659 en APAC y 1.827 en LATAM**, entre ellas la
tabla de California SB 898 / Massachusetts H.5114 / Oregon ORS 646A.813 y el hallazgo de la
inversión norteamericana.

⇒ **`E64-L6`: CONTAR MARCADORES NO ES MEDIR LO QUE MARCAN.** Un `grep -c` de cabeceras valida la
*forma* del índice y no dice **nada** sobre la extensión de lo indexado, así que una convención de
borrado derivada de un recuento de cabeceras es insegura por construcción. **El sobre 63 publicó
esta pila como MEDIDA; la medición era del número de marcadores, no de su alcance, y la diferencia
costó el 68 % del fichero.** Corregido así, y la corrección es de método, no de dato:

1. **`intel/market.md` no se poda.** Se PREPONE y se conservan los cinco bloques (9.883 líneas,
   **+224, cero borrados**). Si alguna vez hay que podar, el bloque se delimita por **su alcance**,
   no por la siguiente cabecera del mismo nivel.
2. 🔴 **Control nuevo `C13` en la gate: ningún fichero de contenido puede ENCOGER respecto de
   `HEAD`.** Es el control que habría cazado esto y **no existía en 64 pases**. Verde 13/13.


🔎 **Censo de ruido `#417`-`#424`, ocho sondas, todas con fila de cabecera leída.**
`who pays` (2.958) ⇒ **quién paga a los REDACTORES TÉCNICOS y a los PONENTES de congresos**: la
pregunta literal del plano recupera un corpus de retribución laboral. `upstream fix` (1.078) ⇒
sentido de **empaquetado de distribución** (Gentoo/LXC). `funding manifest` (**27**) ⇒ 🥇 **la única
on-function**. `steward` (4.407) ⇒ **bot de dependencias** (ver arriba). `cost allocation` (1.162) ⇒
**coste de NUBE** (AWS, Amadeus) y `owo-colors` por *zero-cost*. `security.txt` (883) ⇒ ✅
on-function en la fila 2 (`securitytxt/security-txt`, ★1.892). `pledge` (3.446) ⇒ 🔴 **CÓDIGOS DE
CONDUCTA** (`contributor_covenant`, ★2.300), **y el Open Source Pledge NO aparece en las cabeceras**.
`criticality` (44.444) ⇒ mezcla: la fila 1 sí es `ossf/criticality_score`, las siguientes son `etcd`
y CSS de ruta crítica.

## 2026-12-22 — sexagesimotercer pase — **LA RAMA POR DEFECTO ES UN EJE DE FALLO QUE NINGUNA AMPLIACIÓN DEL GLOB CRUZA: un censo por bytes declaró AUSENTE un fichero que existe, y la causa no era la ruta sino que `zlib` no vive ni en `main` ni en `master`**

**Lo que cambia en la forma de medir este fichero.** El pase 58 probó que `git ls-remote` separa
«mudado» de «no existe»; el 59, que *enumerar vence a adivinar*; el 60, que el índice está *keyed*
por el nombre canónico; el 61, que `search/code` no indexa forks; el 62, que `ls-remote` sigue
redirecciones. **Este pase añade el eje que faltaba, y es el más barato de todos: la RAMA.**

### 🔴 El caso `madler/zlib`, medido en tres ramas

| Dirección probada | HTTP | Bytes |
| --- | --- | --- |
| `main/SECURITY.md` | **404** | 14 |
| `master/SECURITY.md` | **404** | 14 |
| **`develop/SECURITY.md`** | ✅ **200** | **705** |

`git ls-remote --heads` devuelve **exactamente 2 ramas** (`develop`, `master`) y
**`git ls-remote --symref HEAD` devuelve `ref: refs/heads/develop`**.

🥇🥇🥇 **El fichero existe, `master` existe, y la intersección de los dos está vacía.** Mi censo lo
declaró **AUSENTE sobre 4 rutas × 2 ramas**; `search/code` con `repo:madler/zlib security` lo puso
**en la primera fila**. ⇒ **`63-L2`: `64-L3` («cuando la enumeración de rutas se agota, lee el
README») tiene un piso por debajo. El eje que falla puede ser la RAMA, y entonces ni el README ni
ningún glob de rutas lo cruza. La primera sonda correcta de todo este trabajo es
`git ls-remote --symref HEAD`, que cuesta UNA llamada y resuelve la rama por defecto sin adivinar.**
Es aplicable a las doce industrias y a toda tabla de esta flota que lea ficheros por bytes.

### 🥇🥇 El segundo eje: el README resuelve la LICENCIA, no la RUTA

`gocsaf/csaf` (★75, BSI alemán) agotó **14 rutas × 2 ramas**. Se aplicó `64-L3` y el README
**resolvió la licencia**: lleva `SPDX-License-Identifier: Apache-2.0` en su propia cabecera. 🔴
**Pero la RUTA que el README cita es `LICENSES/Apache-2.0.txt` y la que existe de verdad es
`LICENSE-Apache-2.0.txt`** — lo encontró `search/code` con `filename:LICENSE`, no el README.
⇒ **`63-L3`: lee el README para saber QUÉ licencia; enumera para saber DÓNDE está.** Son dos
preguntas y dos canales, y el pase 62 las trataba como una.

### 🔴 Desacuerdo API↔fichero de este pase: 2 de 6 (33,3 %), y la dirección del error se mantiene

| Repo | SPDX de la API | Licencia **leída por bytes** | Lectura |
| --- | --- | --- | --- |
| [gocsaf/csaf](https://github.com/gocsaf/csaf) | `NOASSERTION` | **Apache-2.0** (`LICENSE-Apache-2.0.txt`) | 🔴 la API **sub-reporta** |
| [l3montree-dev/devguard](https://github.com/l3montree-dev/devguard) | `NOASSERTION` | **AGPL-3.0** (DEP5, 34.947 B, `License:` en línea 4) | 🔴 la API **sub-reporta** — y el fichero **descarta el artefacto** |
| [oasis-tcs/csaf](https://github.com/oasis-tcs/csaf) | `NOASSERTION` | Términos de especificación (HTML, 1.372 B) | ✅ **el `NOASSERTION` es CORRECTO** (`62-L5`) |

**Sexto punto de dato de la flota, y la dirección sigue siendo 6 de 6: el error de la API siempre
SUB-reporta, nunca sobre-reporta.**

### ✅ `2062-G4` PAGADA, con respuesta NEGATIVA

`opensbom-generator/spdx-sbom-generator`: **14 rutas × 2 ramas = 0**, `filename:LICENSE` →
**`count = 0`**, y el README (19.162 B) **no nombra licencia alguna** — lo que sí hace es **remitir a
otro proyecto**: *«The SPDX community recommends using Trivy to generate SBOMs»*. ⇒ **el hueco se
cierra con un hecho, no con una licencia: el repositorio no tiene concesión y su propio README
redirige a la competencia.** Un hueco pagado en negativo sigue siendo un hueco pagado.

### 🔴 `cisagov/CSAF` — una agencia federal sin concesión a nivel de repositorio

★135, `refs = 5`. `filename:LICENSE` devuelve **un solo fichero: `tools/csaf2md/LICENSE.md`**, la
licencia **de un subdirectorio**. **No hay licencia de repositorio.** Es el tercer pase consecutivo
en que una pieza central del plano no lleva licencia de software (`62-L5`, `60-L*`).

## 2026-12-22 — sexagesimosegundo pase — **`git ls-remote` AFIRMA «VIVO» DE DOS NOMBRES QUE EL ÍNDICE DE BÚSQUEDA DECLARA INEXISTENTES, Y EL NOMBRE CANÓNICO ES UN TERCERO: tres direcciones, un repositorio, y ningún canal basta solo**

**Lo que cambia en la forma de medir este fichero.** El pase 58 probó que `git ls-remote` separa
«mudado» de «no existe»; el 59, que *enumerar vence a adivinar*; el 60, que el índice de
`search/repositories` está *keyed* **sólo por el nombre canónico**; el 61, que `search/code` **no
indexa forks** y que **`filename:` está tokenizado**. Este pase cierra el cuadro con el caso que
combina los cuatro.

### 🔴 El caso `cdxgen`, medido en tres direcciones

| Dirección probada | `search/repositories` (`repo:`) | `git ls-remote --heads` |
| --- | --- | --- |
| `CycloneDX/cdxgen` | **`422` Validation Failed** | **`refs = 20`** |
| `AppThreat/cdxgen` | **`422` Validation Failed** | **`refs = 20`** |
| **`cdxgen/cdxgen`** | ✅ **Apache-2.0, ★1.164** | — |

**Los dos `refs = 20` son idénticos: es el mismo repositorio respondiendo a tres nombres.** El
proyecto mudó de organización **dos veces** (`AppThreat` → `CycloneDX` → `cdxgen`).

⇒ **`62-L3`: `ls-remote` SIGUE las redirecciones y por eso dice «vivo» de un nombre histórico; el
índice de búsqueda NO las sigue y por eso dice `422` del mismo nombre.** Las dos respuestas son
correctas y **se contradicen**. La conclusión operativa para las doce industrias: **`refs ≥ 1` prueba
que una dirección RESUELVE, no que sea la dirección CANÓNICA.** Para publicar un enlace en una tabla
hacen falta **los dos canales**: `ls-remote` para existencia y `search/*` para canonicidad.

🥇🥇 **Y la ironía está medida, no escrita: `cdxgen` es la herramienta que genera el `pedigree` de un
componente. No se puede direccionar por su propio pedigree de nombres.**

### 🔴 `filename:` reconfirmado tokenizado — y la adopción de `FORK.yaml` medida en CERO

`filename:FORK.yaml` devolvió ocho rutas y **ninguna** es el literal pedido: `fork.yaml` en
`ethereum-optimism/op-geth`, `taikoxyz/taiko-mono/packages/fork-diff/fork.yaml`,
`superdb/super/ztests/.../from-fork.yaml`, `grafana/azure-data-explorer-datasource/compose-fork.yaml`,
más dos *fixtures* y un *awesome-list*. **El token se parte y se pliega en mayúsculas/minúsculas.**

🥇 **Y el dato de fondo que esto destapa: el `FORK.yaml` de `SAP/fork-metadata-standard` (pase 61)
tiene adopción CERO, y además su nombre colisiona con la configuración de HARD FORKS de blockchain**,
que es quien ocupa de verdad ese nombre de fichero en el corpus. **Un estándar cuyo nombre de
fichero ya está ocupado por otro dominio no es localizable aunque se adopte.**

### El censo de licencia de este plano, por canal

De **31 direcciones** probadas en este pase: **27 publicadas** (todas `refs ≥ 1`), **1 resuelta como
nombre canónico distinto** (`cdxgen`), **2 con `422` que resultaron ser redirecciones vivas**, y
**1 control negativo inventado** (`gmilano/repo-inventado-control-p62`, `refs = 0`).
**Discrepancia API↔fichero: 2 de 4 filas `NOASSERTION`** (`package-url/purl-spec` → **MIT** por
sobrante; `in-toto/attestation` → **Apache-2.0** por defecto). **La dirección del error sigue siendo
7 de 7 en la flota: siempre sub-informa.**

## 2026-12-22 — sexagesimoprimer pase — **`search/code` NO INDEXA FORKS, y eso convierte el único censo legible por máquina de la custodia en un censo de NO-BIFURCACIONES por construcción: la población que la Puerta 35 pregunta es invisible al canal que la mediría**

**Lo que cambia en la forma de medir este fichero.** El pase 58 probó que `git ls-remote` separa
«mudado» de «no existe»; el 59, que *enumerar vence a adivinar*; el 60, que el índice de
`search/repositories` está *keyed* sólo por el nombre canónico. Este pase mide **tres defectos más
del canal, los tres con control positivo**, y uno de ellos invalida la pregunta misma del plano.

### 🥇🥇🥇 Defecto 1 — `search/code` no indexa forks. Probado en tres canales en un minuto

| Prueba | Resultado |
| --- | --- |
| **Control positivo** · `repo:ossf/scorecard filename:LICENSE` | **13 ficheros** |
| **Mismo query sobre un fork** · `repo:laurentsimon/scorecard filename:LICENSE` | 🔴 **0** |
| **Pero el fichero EXISTE** · `raw.githubusercontent.com/laurentsimon/scorecard/main/LICENSE` | ✅ **`200`, 11.355 bytes** |
| **Y el fork está vivo** · `git ls-remote` | ✅ **268 refs** |

⇒ **El canal dice 0, los bytes dicen 11.355 y `ls-remote` dice 268.** `ossf/scorecard` tiene **834
forks** y el censo de `security-insights.yml` **no ve ninguno**. 🥇🥇 **Consecuencia que ordena todo
el pase: los 643 ficheros de custodia indexados son un censo de NO-FORKS por construcción. La
Puerta 35 no sólo está sin contestar en derecho — es INMEDIBLE en el único canal legible por máquina
que existe.** `61-L6`.

📌 **Y el corolario incómodo:** la única copia que el canal SÍ vio (`ydnmu/scorecard`) la vio
**porque no es un fork** — reporta `fork: false`. **El canal sólo ve las copias que se han
desprendido de la relación de fork**, que son precisamente las que ningún auditor puede rastrear.

### 🥇🥇🥇 Defecto 2 — `filename:` está TOKENIZADO: `filename:FORK.yaml` devolvió `sync_fork.yaml`

Sonda de adopción del Fork Metadata Standard: `filename:FORK.yaml upstream_sync` → **20 ficheros**,
y la lectura ingenua es «20 adoptantes». Pedidas las rutas en vez de los recuentos (`60-L1`:
*un token con forma de ruta mide citas, no existencia*):

```
arc53/DocsGPT                    :: .github/workflows/sync_fork.yaml
ma-serra/DocsGPT-old             :: .github/workflows/sync_fork.yaml
mitul-kalariya/Doc_gpt           :: .github/workflows/sync_fork.yaml
Goblincomet/GPT-documents        :: .github/workflows/sync_fork.yaml
um33/github-actions-trends-analysis :: projects/docsgpt/.github/workflows/sync_fork.yaml
```

**20 de 20 son el mismo flujo de trabajo de un solo proyecto (DocsGPT) replicado**, y
`raw.githubusercontent.com/arc53/DocsGPT/{main,master}/FORK.yaml` devuelve **`404` dos veces**: el
fichero **no existe**. ⇒ **`filename:X.yaml` no significa «un fichero llamado X.yaml»: el nombre se
parte por `_` y `.` y `FORK.yaml` casa con `sync_fork.yaml`.**

🥇🥇 **`61-L7` — ES LA TERCERA FORMA DISTINTA EN QUE ESTE CANAL FABRICA UNA PRESENCIA, Y CADA UNA
SUBE UN NIVEL:** `energy` 64 midió **coincidencias en vez de ficheros** (192 «results» en un
*fixture*); el pase 60 midió **citas en vez de existencia** (un token con forma de ruta); este pase
mide **lexemas en vez de nombres**. **Adopción real de FMS, medida: CERO ficheros.** Y
`"fork-metadata-standard"` como literal → **8 coincidencias en 3 repos**: el propio SAP (2), un
repositorio de listas (`Arhanpg/Top-Open-Source-repos`, 5) y un *feed* (1). **Cero implementadores.**

📌 **El detalle que cierra el círculo:** lo que esos 20 ficheros SÍ contienen es un flujo de CI que
**sincroniza un fork con su upstream automáticamente**, es decir, implementan en automatización
exactamente el campo (`upstream_sync.last_sync`) que FMS les pide declarar en YAML. **La conducta
está automatizada y la declaración no existe** — que es `M2` otra vez, esta vez en el corpus.

### 🔴 Defecto 3 — el nombre canónico, y esta vez le tocaba al artefacto central de esta KB

`ossf/security-insights-spec`, publicado por esta KB durante dos pases:
**`search/repositories` → `422`** · **`ls-remote` → 191 refs** · **`raw` → `200`, 19.069 B** ·
**búsqueda por nombre → el canónico es `ossf/security-insights`** · **control negativo inventado →
`refs = 0`**. ⇒ `60-L4` reproducido un pase después **sobre la pieza más citada de la KB**. El `422`
significa **nombre no canónico**, nunca «muerto». **Asertado ahora en la auditoría del pase.**

### 📌 Repos trending verificados hoy (canal `search/repositories`, SPDX de la API)

| Repo | SPDX | ★ | Último push | Por qué está aquí |
| --- | --- | --- | --- | --- |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | **MIT** | 96.117 | 2026-12-22 | el agente de ingeniería más estrellado del corpus, sigue empujando a diario |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | 🔴 `NOASSERTION` (**particionada**, 1.435 B) | 65.520 | 2026-12-22 | la pasarela de modelos de facto; **la licencia hay que leerla, no filtrarla** |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | **MIT** | 62.136 | 2026-12-22 | orquestación multi-agente |
| [twentyhq/twenty](https://github.com/twentyhq/twenty) | 🔴 `NOASSERTION` (**AGPL-3.0 con salvedad**, 39.965 B) | 62.579 | 2026-12-22 | el CRM abierto que más crece |
| [maximhq/bifrost](https://github.com/maximhq/bifrost) | **Apache-2.0** | 10.606 | 2026-12-22 | **pasarela de IA empresarial** — enrutado, gobierno y seguridad del tráfico de modelos |
| [anchore/syft](https://github.com/anchore/syft) | **Apache-2.0** | 10.110 | 2026-12-20 | generador de SBOM: la pieza ejecutable donde el `pedigree` del fork tendría que viajar |
| [SAP/fork-metadata-standard](https://github.com/SAP/fork-metadata-standard) | **Apache-2.0** | **5** | **2026-06-17** | 🥇 **el hallazgo del pase**, y entra aquí con su pulso real: ★5 y seis meses parado |

## 2026-12-22 — sexagésimo pase — **el índice de `search/repositories` está keyed SÓLO por el nombre CANÓNICO: tres filas de esta KB «no existen» por un canal y viven por el otro, y ninguno de los dos basta para arreglarlas**

**Lo que cambia en la forma de medir este fichero.** El pase 58 probó que `git ls-remote` separa
«mudado» de «no existe» y el pase 59 que *enumerar vence a adivinar*. Este pase encuentra el
**tercer estado**, y es el que rompe las tablas: **un nombre puede estar VIVO para git y AUSENTE
para el índice de búsqueda, y las dos lecturas son correctas.**

### 🥇🥇🥇 La medición, con su control

| Nombre consultado | `git ls-remote` | `search/repositories` (`repo:`) | Veredicto |
| --- | --- | --- | --- |
| `All-Hands-AI/OpenHands` | **refs = 16.768** | 🔴 **cero resultados** | nombre viejo, **redirección viva** |
| `OpenHands/OpenHands` | **refs = 16.768** | ✅ **MIT, 96.114 ★, push 2026-12-22** | **canónico** |
| `ever-co/ever-gauzy` | **refs = 17.031** | 🔴 **cero resultados** | nombre viejo, **redirección viva** |
| `ever-co/gauzy` | — | ✅ **AGPL-3.0, 8.974 ★** | **canónico** |
| `ossf/security-insights-spec` | **refs = 191** | 🔴 **cero resultados** | ambos nombres resuelven al **mismo objeto git** |
| `ossf/security-insights` | **refs = 191** | — | idéntico recuento ⇒ mismo objeto |
| `qwzflarnek/jamas-existio-60-control` | **refs = 0** | — | **control negativo: el canal discrimina** |

**Los dos recuentos idénticos (16.768 y 191) son la prueba**: no son dos repositorios parecidos, es
**un objeto git con dos nombres**, y git sirve los dos porque sigue la redirección.

### 🔴 `60-L4` — la regla que sale de aquí, y es de flota

> **`git ls-remote` prueba que algo EXISTE pero NO devuelve el nombre canónico.
> `search/repositories` devuelve el canónico pero NIEGA que el nombre viejo exista.
> ⇒ Ningún canal, por sí solo, puede a la vez VERIFICAR una fila y CORREGIRLA.**

Una tabla auditada sólo con `ls-remote` queda **viva y desactualizada** (todas sus filas resuelven,
ninguna se corrige). Una auditada sólo con `search/repositories` **declara muertas filas vivas**.
Esta KB ha hecho las dos cosas: el pase 58 corrigió nueve pases de *«no indexado»* leído como *«no
existe»*, y hoy aparece la cara simétrica. **Hay que cruzar los dos canales o declarar la fila como
«viva, nombre sin confirmar».**

📌 **Cierra `2057-G2` por el otro extremo.** El pase 57 dejó 12 *«sucesores plausibles»* sin
verificar la identidad del proyecto. **El recuento de refs ES la prueba de identidad** que faltaba:
dos nombres con el mismo número de refs son el mismo objeto. **Barato, y no requiere leer bytes.**

### 🔴 El espejo muerto que los listados siguen citando

| Repo | Licencia | ★ | Último push | |
| --- | --- | --- | --- | --- |
| [apache/ofbiz](https://github.com/apache/ofbiz) | Apache-2.0 | 805 | 🔴 **2020-04-27** | espejo **abandonado hace 6 años y 8 meses** |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 | 1.188 | ✅ **2026-12-22** | **el vivo** |

**Las dos direcciones son de la Apache Software Foundation, las dos dicen Apache-2.0, y la muerta
tiene menos estrellas pero más presencia en los listados de terceros.** Es la franja de 6-12 meses
del pase 58 **en su forma extrema**, y aquí no hay interpretación: **hay seis años.**

### 🥇 Lo nuevo y vivo del plano — verificado hoy

| Repo | Licencia | ★ | Push | Por qué entra |
| --- | --- | --- | --- | --- |
| [endoflife-date/endoflife.date](https://github.com/endoflife-date/endoflife.date) | **MIT** | 3.489 | 2026-12-22 | fin de soporte legible por máquina; **el único MIT del centro del plano** |
| [ossf/scorecard](https://github.com/ossf/scorecard) | **Apache-2.0** | 5.957 | 2026-12-18 | el control `Maintained`: mide la conducta que la norma no cuantifica |
| [ossf/security-baseline](https://github.com/ossf/security-baseline) | **Apache-2.0** | 171 | 2026-12-21 | base por niveles para la política del art. 24(1) |
| [ossf/wg-globalcyberpolicy](https://github.com/ossf/wg-globalcyberpolicy) | **Apache-2.0** | 150 | 2026-12-18 | publica el *CRA Stewards Playbook* |
| [ossf/osv-schema](https://github.com/ossf/osv-schema) | **Apache-2.0** | 281 | 2026-12-16 | el esquema de lo que el custodio sí reporta |
| [commonhaus/foundation](https://github.com/commonhaus/foundation) | **MIT** | 78 | 2026-12-08 | **25 proyectos** custodiados a abr-2026 |
| [orcwg/cra-hub](https://github.com/orcwg/cra-hub) | 🔴 **CC-BY-4.0** *(bytes)* | 180 | 2026-11-11 | el FAQ del plano; **la API decía `NOASSERTION`** |
| [ossf/security-insights-spec](https://github.com/ossf/security-insights-spec) | 🔴 **Community Specification License 1.0** | — | `HEAD 810958a` | **el enum del cese** |

🔴 **Dos de las ocho no llevan licencia de software.** `CC-BY-4.0` y *Community Specification
License 1.0* **no son MIT/Apache/BSD** y no son una concesión de código: se citan y se reutilizan
con atribución, **no se incorporan**. El mandato de esta KB (*permisivas, para poder construir
encima*) **choca con un plano cuyo centro es documental y de especificación**, y eso se escribe en
vez de forzarlo a la columna que queda bonita.

### 🔎 Defecto de sonda, publicado

**`search/code` con un token con forma de RUTA no mide existencia: mide CITAS.**
`"stewards/duties/inactive"` → **0**. `git ls-tree -r HEAD` sobre `orcwg/cra-hub` →
`faq/stewards/duties/inactive.md` **existe**, junto con `obsolete-versions.md`, `old-projects.md` y
`faq/maintainers/scope/hand-to-steward.md`. **Los cuatro, los que el pase 59 nominó.** El cero era
mío, no del mundo (`60-L1`).

**Y la unidad del recuento, medida y no supuesta:** `ossf/scorecard` ocupa **dos ítems** en la
cabecera de `"cra-steward"` con rutas distintas ⇒ **el ítem es un FICHERO.** Todo `total_count` es
**cota superior de repositorios**, nunca un recuento de ellos. *(Resuelve el conflicto entre la
lectura de `energy` 64 —coincidencias— y la del pase 59 de esta KB —ficheros—: es por fichero, y un
repo ocupa varios.)*

## 2026-12-18 — quincuagesimonoveno pase — **el canal que esta KB daba por cerrado lleva 13 pases abierto: `git clone` contra un tercero público devuelve `rc=0`, y `git ls-tree` ENUMERA el árbol donde `curl` sólo adivina nombres de fichero**

**Lo que cambia en la forma de medir este fichero, y es lo más grande desde el `git ls-remote` del
pase 58.** El pase 58 probó cinco canales contra un referente conocido-falso y concluyó, con razón,
que **sólo el protocolo git sostiene «no existe»**. Lo que no probó es **hasta dónde llega ese mismo
protocolo**: si `git ls-remote` habla con el repositorio de un tercero, **`git clone` también**. Y
con él, el árbol entero.

### 🧪 Los canales contra un tercero público, re-medidos este pase

| Canal | Resultado | Qué entrega | Coste |
| --- | --- | --- | --- |
| `gh api repos/{o}/{r}` | **`403`** (**13.ª consecutiva**) | 🔴 nada | — |
| `gh api search/repositories repo:o/n` | `1` | ★, `pushed_at`, insignia SPDX, forks | 1 llamada |
| `gh api search/code` | `total_count` **de FICHEROS** | rutas; **no cuenta repos** | 1 llamada |
| `raw.githubusercontent.com/<ruta>` | `200`/`404` | **un fichero cuyo nombre hay que ADIVINAR** | 1 por conjetura |
| `git ls-remote` (**código de salida**) | `rc=0` / `rc=128` | **existencia y vida** | 1 |
| 🥇 `git ls-remote --symref HEAD` | `ref: refs/heads/<x>` | **rama por defecto ANTES del primer byte** | 1 |
| 🥇🥇 **`git clone --depth 1`** | **`rc=0`** | **el árbol entero por bytes** | 1 |
| 🥇🥇🥇 **`git clone --filter=blob:none --no-checkout` + `git ls-tree`** | **`rc=0`** | **el ÍNDICE DE NOMBRES sin descargar contenidos** | 1, barato |

### 🔴 La prueba, y es un defecto propio: 14 conjeturas a `404` contra 1 enumeración

Sobre [`AvaloniaUI/Avalonia`](https://github.com/AvaloniaUI/Avalonia) (**31.960 ★**, push
2026-12-18) probé por `curl` catorce grafías de fichero de licencia —`LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `COPYING`, `LICENCE.md`, `licence`, `LICENCE`, `License.md`, `licenses/LICENSE`,
`LICENSE.TXT`, `nukit/LICENSE`, `src/LICENSE`, `.github/LICENSE`, `COPYING.txt`— y **las catorce
dieron `404`**, incluidas **dos profundidades de ruta distintas**, que es lo que `energy` 63 exigía
para sostener una ausencia. **La ausencia habría sido falsa igualmente.** `git ls-tree` devolvió en
una llamada: **`licence.md`** — minúscula, grafía británica y extensión `.md`, 1.096 B, *«The MIT
License (MIT) · Copyright (c) AvaloniaUI OÜ»*.

🥇 **La lección, y corrige una regla que esta KB publicó el pase pasado:** la insignia SPDX **acertó
aquí** (`MIT`) y **mis bytes fallaron**. El pase 58 enunció *«la licencia se lee por bytes, no por
la insignia»* sobre tres casos donde la insignia mentía sobre la **FAMILIA**. Aquí la sonda de bytes
mintió sobre la **EXISTENCIA**. ⇒ 📌 **Insignia y bytes fallan en direcciones distintas, y la regla
correcta es «ENUMERAR vence a ADIVINAR, y después leer bytes».** La regla del pase 58 no se retira:
se le pone delante un paso que le faltaba.

### 🆕 Repos trending de este pase — la clase «el proyecto declara su propio régimen CRA»

Nueve direcciones **nuevas para esta KB** (de 1.247 ya censadas), todas **`rc=0`** por código de
salida, con rama por defecto leída por `--symref` antes del primer byte. Tabla completa con
licencias por bytes en `repos/foundations.md`; lo que las hace *trending* es que **siete de ellas
ponen la declaración en `SECURITY.md`**, un fichero que ya existía para otra cosa.

| Repo | ★ | push | Licencia por bytes | Rama |
| --- | --- | --- | --- | --- |
| [`davila7/claude-code-templates`](https://github.com/davila7/claude-code-templates) | 35.116 | 2026-12-18 | **MIT** | `main` |
| [`AvaloniaUI/Avalonia`](https://github.com/AvaloniaUI/Avalonia) | 31.960 | 2026-12-18 | **MIT** (`licence.md`) | `main` |
| [`wekan/wekan`](https://github.com/wekan/wekan) | 21.194 | 2026-12-17 | **MIT** 1.075 B | `main` |
| [`ansible/awx`](https://github.com/ansible/awx) | 15.692 | 2026-12-18 | **Apache-2.0** (insignia `NOASSERTION`) | 🔴 **`devel`** |
| [`meetecho/janus-gateway`](https://github.com/meetecho/janus-gateway) | 9.219 | 2026-12-18 | **GPL-3.0** `COPYING` | 🔴 **`master`** |
| [`ChilliCream/graphql-platform`](https://github.com/ChilliCream/graphql-platform) | 5.773 | 2026-12-18 | **MIT** 1.082 B | `main` |
| [`vortex-data/vortex`](https://github.com/vortex-data/vortex) | 3.418 | 2026-12-18 | **Apache-2.0** | `main` |
| [`cozystack/cozystack`](https://github.com/cozystack/cozystack) | 2.456 | 2026-12-18 | **Apache-2.0** 11.356 B | `main` |
| [`thelia/thelia`](https://github.com/thelia/thelia) | 884 | 2026-12-18 | **GPL-3.0** 35.148 B | `main` |

🔴 **`2 de 14` fuera de `main`** (`devel`, `master`): suponer `main` habría publicado *«sin
`SECURITY.md`»* sobre la declaración de Red Hat, que es el hallazgo principal del pase.

### 📏 La banda de bytes de Apache, tercera longitud en circulación

`energy` 63 midió **11.324** y **11.357 B** para la familia Apache y concluyó que una banda de bytes
para Apache sería tan falsa como la de MIT. Este pase añade **11.356 B** (`cozystack/cozystack` y
`ossf/wg-globalcyberpolicy`, idénticos entre sí): **tercera longitud**. Y MIT aquí cae en
**1.071-1.096 B** (`claude-skills` 1.071, `wekan` 1.075, `graphql-platform` 1.082, `Avalonia`
1.096), que **solapa pero no coincide** con la banda 1.068-1.116 de `energy` 63 ni con la
1.024-1.086 de `automotive`. ⇒ 📌 **Tres industrias, tres bandas distintas: la longitud en bytes
sigue sin ser un identificador de familia, y ya no hace falta volver a medirlo.**

---

## 2026-12-18 — quincuagesimoctavo pase — **el `422` por fin desambiguado: `git ls-remote` separa «mudado» de «no existe», prueba 16 de 16 identidades por SHA y refuta TRES de las siete «direcciones muertas» que esta KB publicó el pase pasado**

**Lo que cambia en la forma de medir este fichero.** El pase 57 corrigió nueve pases de «no indexado»
y los convirtió en «mudanzas». Este pase corrige **la corrección**: el `422` de
`search/repositories` **no distingue un nombre mudado de un nombre inexistente**, y por eso hacía
falta un quinto canal. Lo hay, y es el protocolo git.

### 🧪 Los cinco canales contra un referente CONOCIDO-FALSO, que es lo que los hace interpretables

Referente fijado **en el sobre, antes de medir**: `gmilano/esto-no-existe-pase58`.

| Canal | Contesta desde | Conocido-falso | Nombre **mudado** | Repo vivo | ¿Informa? |
| --- | --- | --- | --- | --- | --- |
| `search/repositories` `repo:o/n` | un **índice** | `422` | `422` | `1` | ⚠️ **ambiguo** |
| `gh api repos/{o}/{r}` | capa de **permisos** | `403` | `403` | `403` | 🔴 **nada** |
| `github.com` (HTML) | el **proxy** | `403` | `403` | `403` | 🔴 **nada** |
| `raw.githubusercontent.com` | un **CDN** | `404` | **`200`** | `200` | ✅ sí |
| **`git ls-remote`** | **el repositorio** | prompt de credenciales | **SHA** | SHA | ✅ **sí** |

🔴 **`C7` del sobre del pase 57 FALSIFICADA, y por el control:** predijo que `github.com` *«volvería a
devolver un 200 fabricado por el proxy»*. Devuelve **`403` para todo**, el conocido-falso incluido.
Un `403` uniforme **no es un 200 fabricado**: es **ausencia total de señal**. Sin el falso conocido,
esa ausencia se publica como hallazgo — que es exactamente lo que pasó.

### 🔴 `2057-G1` CORREGIDO: tres de las siete existen

| Dirección publicada como muerta | `git ls-remote` | `raw` README | Veredicto corregido |
| --- | --- | --- | --- |
| [`italia/eudi-wallet-it-docs`](https://github.com/italia/eudi-wallet-it-docs) | **`8440b8db`** | `200` | 🥇 **EXISTE, no indexado** (ni por nombre desnudo) |
| [`joychin/tender-writing-suite`](https://github.com/joychin/tender-writing-suite) | **`41bd2f71`** | `200` | 🥇 **EXISTE, no indexado** |
| [`skupriienko/cra-csaf-openvex-linter`](https://github.com/skupriienko/cra-csaf-openvex-linter) | **`70d0de05`** | `200` | 🥇 **EXISTE, no indexado** |
| `enterprise-dna-os/carbon-accounting-for-claude-code` | — | — | no existe, **confirmado en 5 canales** |
| `gan-jun-jpg/pillar-two-tool` | — | — | no existe, confirmado en 5 canales |
| `zovo-one/mcp-maintenance-log` | — | — | no existe, confirmado en 5 canales |
| `arid-carrotpudding634/freequick-suite` | — | — | no existe, confirmado en 5 canales |

🥇 **La ley: «no indexado» y «no existe» son afirmaciones DISTINTAS y sólo el protocolo git sostiene
la segunda.** Los cuatro ceros que sobreviven se publican **con el canal nombrado al lado**, que es
la única forma correcta de publicar un cero. **`italia/eudi-wallet-it-docs` es, además, de un
organismo público italiano: una dirección que esta KB dio por muerta y que es EMEA, institucional y
está viva.**

### 🧬 Las dos mudanzas NUEVAS de este pase

| Nombre antiguo | Sucesor | ★ | Licencia **por bytes** | Dirección | Señal |
| --- | --- | --- | --- | --- | --- |
| `geekan/MetaGPT` | [`FoundationAgents/MetaGPT`](https://github.com/FoundationAgents/MetaGPT) | 71.786 | MIT | **fundación** | 🔴 **y 331 días sin push**: la mudanza NO cuajó |
| `NVIDIA/NeMo-Guardrails` | [`NVIDIA-NeMo/Guardrails`](https://github.com/NVIDIA-NeMo/Guardrails) | 7.717 | **Apache-2.0** (insignia `NOASSERTION`) | **reorganización del patrocinador** | ✅ push 2026-12-17 |

🥇 **Y la combinación es información nueva que el clasificador del pase 57 no leía: dirección de la
mudanza × fecha del último push.** Una mudanza a fundación **con** push reciente es graduación; **sin**
push reciente es **un traspaso que no cuajó**, que es peor que no haberse mudado, porque la tabla
sigue pareciendo sana. MetaGPT es el primer caso medido de las dos cosas a la vez.

### 📊 La franja de 6-12 meses (nominación nº 5 del pase 57)

Sobre **las 39 direcciones verificadas por ESTE pase** — alcance declarado: **no** son las 1.444 de
la KB, y este conjunto está **sesgado hacia lo vivo** por proceder de material *trending* de hoy, así
que **no es comparable** con el 16,2 % / 9,2 % del censo completo del pase 57.

**`n = 39` · ≤ 6 meses: **36** · 🔴 franja **6-12 meses: 3 (7,7 %)** · > 12 meses: **0 (0,0 %)**

`FoundationAgents/MetaGPT` (331 d) · `trailofbits/semgrep-rules` (225 d) · `el1ght/aulite` (187 d).

### 🔬 Y la avería del instrumento propio, declarada

La sonda `NOT <supercadena>` que la **nominación nº 3 del pase 55** impuso a toda cifra entrecomillada
**no mide lo que dice cuando la supercadena se forma con un NÚMERO**. Medido:

| Sonda | `total_count` |
| --- | --- |
| `"Article 70"` | 321.536 |
| `"Article 70" NOT "Article 700"` | 45.376 |
| 🔴 `"Article 700"` **sola** | **265.728** |
| 🔴 `"Article 7"` (la subcadena) | **943.104** |

🥇 **Cifras incompatibles con un recuento de frase. En este índice `"Article 700"` NO es una
supercadena de `"Article 70"`: es otro token.** El desplome de 321.536 → 45.376 **no midió
contaminación; midió cuántos documentos contienen el token `700`.** Es la ley de `media` 124 —*no hay
operador de frase*— reapareciendo **dentro de la reparación que esta KB creía tener**. ⇒ La sonda
sigue siendo obligatoria para supercadenas **léxicas**; para las **numéricas no vale**, y hay que
medir la cabeza a mano.

---

## 2026-12-18 — quincuagesimoséptimo pase — **el censo de licencias de la KB entera: 1.395 repos, 62,9 % permisivos, 13,0 % copyleft y 🔴 22,9 % SIN LICENCIA LEGIBLE POR MÁQUINA. Y el `422` resuelto: no era un hueco del índice, eran MUDANZAS, con el control negativo que lo prueba en una línea**

**`2057-R1` — LA REAUDITORÍA, Y ESTA VEZ CON UN CANAL QUE DISCRIMINA.** La nominación nº 2 del pase
56 ordenaba *«reaudita las 32 indeterminadas con un canal que discrimine, o declara que no existe»*.
**Existe, y no es el que el sobre predijo.**

| Canal | Qué devuelve ante un nombre que no resuelve | ¿Discrimina? |
| --- | --- | --- |
| `search/repositories` con `repo:owner/name` **suelto** | **HTTP 422** | ✅ **sí** — y el control negativo lo prueba |
| `search/repositories` con **varios `repo:` en una consulta** | **omite el que falla, no falla la consulta** | ✅ sí, y permite **lotes de 20** |
| 🥇 `search/repositories` por **NOMBRE DESNUDO**, leyendo `full_name` del primer resultado | **el nombre canónico ACTUAL** | ✅✅ **el canal que faltaba** |
| `search/code` con `repo:owner/name` | `0` en los 4 casos de prueba | 🔴 **no** — `C8` del sobre falló aquí |
| `git ls-remote` | `rc=0` bajo el nombre muerto | 🔴 no (sigue el renombrado) |
| `raw.githubusercontent.com` | `HTTP 200` bajo el nombre muerto | 🔴 no (sigue el renombrado) |
| `github.com` (HTML) | **`403` para todo**, vivo o inventado | 🔴 no, y **el `200` fabricado del pase 56 no se reprodujo** |

🔴🔴🔴 **EL CONTROL QUE EL PASE 56 NO CORRIÓ, Y QUE CUESTA UNA CONCLUSIÓN PUBLICADA PARA TODA LA
FLOTA.** `search/repositories -f q=repo:gmilano/zzz-no-such-repo-57` —un repositorio **inventado por
mí**— devuelve **exactamente el mismo `422` con el mismo texto** que devolvían las 32
«indeterminadas». ⇒ **`422` significa «ese nombre no resuelve», NO «no indexado».** La nominación nº 5
del pase 56 pedía correr los controles negativos contra los cuatro canales; **faltaba la otra mitad:
contra un referente que se sabe FALSO.** 📌 *Un control positivo dice que el canal funciona; sólo un
referente conocido-falso dice qué significa su error.*

### `2057-R2` — EL CENSO COMPLETO DE LA KB, POR LICENCIA Y POR PULSO

**1.444 direcciones distintas extraídas por `grep` (excluida `gmilano/*`) → 1.439 distintas sin
distinguir mayúsculas → 197 lotes → 1.395 resueltas bajo su nombre publicado (96,9 %) y 44 no
(3,06 %).** Las 1.395 traen SPDX, estrellas y fecha de último push **de la misma llamada**, así que
esto es el primer censo de licencias del corpus entero:

| Clase de licencia (SPDX de la API) | N | % del corpus |
| --- | --- | --- |
| **Permisiva** (MIT · Apache-2.0 · BSD · ISC · Unlicense) | **878** | **62,9 %** |
| 🔴 **Sin licencia legible por máquina** (`NOASSERTION` 205 + `none` 115) | **320** | **22,9 %** |
| Copyleft (AGPL-3.0 87 · GPL-3.0 45 · LGPL · MPL · EPL · OSL · EUPL) | **181** | **13,0 %** |
| Otras (CC-BY, BSL, etc.) | 16 | 1,1 % |
| **Desglose de cabeza** | Apache-2.0 **431** · MIT **411** · NOASSERTION **205** · none **115** · AGPL-3.0 **87** · GPL-3.0 **45** · BSD-3-Clause **24** · MPL-2.0 **13** · LGPL-3.0 **12** | |

🥇🥇 **EL NÚMERO QUE HAY QUE LLEVARSE: CASI UNA DE CADA CUATRO FILAS DE ESTA KB (22,9 %) NO SE PUEDE
FILTRAR POR LICENCIA USANDO LA INSIGNIA.** Es la justificación cuantificada, por fin, de la regla más
vieja de esta flota (*leer el blob, no la insignia*): no es una precaución teórica, **es el 22,9 % del
corpus**. 🔧 **Y en una propuesta se traduce en trabajo real: 320 repositorios cuya licencia hay que
abrir a mano antes de prometer nada.**

### `2057-R3` — EL PULSO: UNA DE CADA SEIS FILAS LLEVA MEDIO AÑO QUIETA

| Último push | N | % |
| --- | --- | --- |
| **Sin push en 6 meses** (antes de 2026-06-18) | **226** | **16,2 %** |
| **Sin push en 12 meses** (antes de 2025-12-18) | **128** | **9,2 %** |

📌 **Las dos cifras juntas dicen algo que ninguna dice sola: el 7 % del corpus está en la franja de
6-12 meses, que es donde un proyecto todavía parece vivo en una tabla y ya no lo está en la práctica.**
Esa franja es la que hay que mirar antes de una propuesta, no la de 12 meses, que ya se ve a simple
vista.

### `2057-R4` — LAS 12 FILAS MUDADAS, CORREGIDAS EN LOS FICHEROS VIVOS

Corregidas **46 ocurrencias** en `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md` y
`compose/patterns.md`. **El historial de `*/trending.md` y el sobre sellado NO se tocan**: una
dirección muerta citada dentro de una medición fechada **es la medición**, no un error.

| Dirección publicada (muerta) | Nombre canónico hoy | ★ | SPDX | Clase de mudanza |
| --- | --- | --- | --- | --- |
| `All-Hands-AI/OpenHands` | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 95.797 | MIT | epónima |
| `google/gvisor` | [gvisor/gvisor](https://github.com/gvisor/gvisor) | 20.342 | Apache-2.0 | epónima |
| `huggingface/safetensors` | [safetensors/safetensors](https://github.com/safetensors/safetensors) | 4.085 | Apache-2.0 | epónima |
| `CycloneDX/cdxgen` | [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen) | 1.160 | Apache-2.0 | epónima |
| `ossf/gemara` | [gemaraproj/gemara](https://github.com/gemaraproj/gemara) | 86 | Apache-2.0 | epónima |
| `robusta-dev/holmesgpt` | [HolmesGPT/holmesgpt](https://github.com/HolmesGPT/holmesgpt) | 4.160 | Apache-2.0 | epónima |
| `nexb/scancode-toolkit` | [aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit) | 2.702 | NOASSERTION | fundación |
| `openwallet-foundation/credo-ts` | [digital-credential-frameworks/credo-ts](https://github.com/digital-credential-frameworks/credo-ts) | 364 | Apache-2.0 | consorcio |
| `rhasspy/wyoming` | [OHF-Voice/wyoming](https://github.com/OHF-Voice/wyoming) | 427 | MIT | fundación |
| `ibm/assetopsbench` | [ibm-foundation/AssetOpsBench](https://github.com/ibm-foundation/AssetOpsBench) | 2.612 | Apache-2.0 | fundación |
| `common-fate/granted` | [fwdcloudsec/granted](https://github.com/fwdcloudsec/granted) | 1.825 | MIT | traspaso de dueño |
| `Mozilla-Ocho/llamafile` | [mozilla-ai/llamafile](https://github.com/mozilla-ai/llamafile) | 26.928 | 🔴 NOASSERTION | reorganización del patrocinador |
| `grafana/oncall` | [grafana-cold-storage/oncall](https://github.com/grafana-cold-storage/oncall) | 3.873 | AGPL-3.0 | 🔴 **ocaso declarado** |
| `ever-co/ever-gauzy` | [ever-co/gauzy](https://github.com/ever-co/gauzy) | 8.961 | AGPL-3.0 | renombre (mismo dueño) |
| `ever-co/ever-traduora` | [ever-co/traduora](https://github.com/ever-co/traduora) | 2.140 | AGPL-3.0 | renombre (mismo dueño) |
| `mindsdb/mindsdb` | [mindsdb/mindshub](https://github.com/mindsdb/mindshub) | 39.919 | MIT | ⚠️ renombre **PLAUSIBLE, no probado** (mismo dueño, nombre de producto nuevo) |

⚠️ **La fila de MindsDB se publica como PLAUSIBLE y no como confirmada**, porque la identidad
proyecto-a-proyecto no se puede verificar en este canal: lo medido es que `mindsdb/mindsdb` no
resuelve y que `mindsdb/mindshub` existe, es MIT y tiene 39.919 ★. **Se dice cuál de las dos cosas
está medida.**

### 🔴 `2057-G1` — LAS 7 QUE NO RESUELVE NINGÚN CANAL

`enterprise-dna-os/carbon-accounting-for-claude-code` · `gan-jun-jpg/pillar-two-tool` ·
`italia/eudi-wallet-it-docs` · `joychin/tender-writing-suite` ·
`skupriienko/cra-csaf-openvex-linter` · `zovo-one/mcp-maintenance-log` ·
`arid-carrotpudding634/freequick-suite`

**Cero resultados incluso por nombre desnudo.** No se inventa un sucesor para ninguna. Quedan
nombradas como deuda abierta y **como aviso de método: las siete vienen de pases que buscaban nichos
muy estrechos.**

🥇 **Y una corrección que cierra el bucle: la palabra «verificado» SÍ se puede seguir escribiendo en
estas tablas, pero sólo con el canal nombrado al lado.** El pase 56 mandó retirarla si no aparecía un
cuarto canal. **Apareció.** Lo que se afirma es: *resuelto bajo su nombre canónico por
`search/repositories`, con SPDX y último push de la misma llamada, el 2026-12-18.* Lo que **no** se
afirma es que el contenido del repo siga siendo el que la fila describe.

---

## 2026-12-17 — quincuagesimosexto pase — **la reauditoría completa: 1.428 direcciones por dos canales, 97,2 % vivas y canónicas, 0,42 % realmente muertas — y la regla de vida que esta KB publicó hace un pase NO SE SOSTIENE sobre 32 casos. Más: el sustrato del asiento registral NO EXISTE, y la única implementación permisiva del representante autorizado es de OTRO reglamento**

**🥇🥇🥇 `2056-R4` — EL CENSO COMPLETO, NO UNA MUESTRA.** La nominación nº 1 del pase 55 pedía extraer
todas las direcciones con un `grep`, pasarlas por los dos canales y publicar la tabla. Hecho entero:
**1.435 extraídas → 1.433 con forma de repo → 1.428 consultables → 197 lotes de
`search/repositories` + `git ls-remote` sobre cada ausente.**

| Clase | N | % |
| --- | --- | --- |
| Viva y canónica (índice ✅) | **1.388** | **97,2 %** |
| Indeterminada (`rc=0` + `NO_RESULT`) | **32** | **2,24 %** |
| Muerta (`rc≠0` **y** `raw` `404`) | **8** | **0,56 %** |
| └ de ellas, filas de tabla reales | **6** | 0,42 % |
| └ marcador de posición en prosa (falso positivo del extractor) | 1 | — |
| └ control deliberado de un pase anterior | 1 | — |

🔴🔴🔴 **Y LA REGLA CAE.** `rc=0 + NO_RESULT = el repo se mudó` se publicó el pase 55 *«para toda la
flota»* desde **2 observaciones**. Sobre **32**: **cero mudanzas confirmadas**, y **4 probadas como
repos vivos y NO INDEXADOS** porque el índice devuelve a sus hermanas y no a ellas (`google/gvisor`,
`grafana/oncall`, `Mozilla-Ocho/llamafile`, `huggingface/safetensors`). ⇒ **Condición necesaria, no
suficiente.** Detalle y sondas en `agents/trending.md`, hallazgo 4.

🔧 **La consecuencia práctica para quien mantenga una tabla de repos:** en este entorno **ningún canal
certifica que una dirección publicada siga siendo la canónica** — `ls-remote` y `raw` **siguen
renombrados** (medido sobre `All-Hands-AI/OpenHands` y `casbin/casbin`, ambos mudados: `rc=0` y
`HTTP 200` bajo el nombre muerto), `github.com` está **bloqueado** y el índice de búsqueda **tiene
agujeros que no anuncia**. Lo que sí se puede afirmar es lo que se midió: **97,2 % resueltas como
vivas y canónicas, 0,42 % muertas.**

### Las 6 filas de tabla muertas, corregidas en este pase

| Repo | Fichero | Licencia que la KB publicaba |
| --- | --- | --- |
| [`Enterprise-DNA-OS/carbon-accounting-for-claude-code`](https://github.com/Enterprise-DNA-OS/carbon-accounting-for-claude-code) | `agents/top.md` | MIT, 0 ★ |
| [`GAN-jun-jpg/pillar-two-tool`](https://github.com/GAN-jun-jpg/pillar-two-tool) | `agents/top.md` | MIT (1.068 B) |
| [`hanzoai/sign`](https://github.com/hanzoai/sign) | `agents/top.md` | AGPL-3.0 (34.523 B) |
| [`zovo-one/mcp-maintenance-log`](https://github.com/zovo-one/mcp-maintenance-log) | `agents/top.md` | MIT (1.071 B) |
| [`cabinetoffice/gender-pay-gap`](https://github.com/cabinetoffice/gender-pay-gap) | `repos/foundations.md` | sin fichero de licencia |
| [`Arid-carrotpudding634/Freequick-Suite`](https://github.com/Arid-carrotpudding634/Freequick-Suite) | `agents/trending.md` | ya marcada por un pase anterior |

🥇 **Cuatro de las seis eran repos de 0-5 ★ creados el mismo trimestre en que se citaron.** 📌 **La
mortalidad de esta KB se concentra casi entera en el material recién nacido que se citó por ser
reciente** — y es exactamente el material que un pase de «trending» está incentivado a recoger.

---

### 🆕 Repos nuevos para esta KB, verificados este pase

Licencia **leída en bytes** de `raw.githubusercontent.com`, rama por defecto **pedida antes** de leer
(deuda 7), `★` y `pushed_at` de `search/repositories`.

| Repo | Licencia (bytes leídos) | ★ | Rama | `pushed_at` | Qué es, y por qué entra |
| --- | --- | --- | --- | --- | --- |
| [`ynotbhatc/rego_policy_libraries`](https://github.com/ynotbhatc/rego_policy_libraries) | **Apache-2.0** (`11.357 B`, `c71d239df917`) | 26 | `main` | **2026-12-17** | 🥇 **Cumplimiento como política `rego` con pruebas**: 53 ficheros de la **CRA** (art. 18 incluido) y 2 de NIS2, con metadatos de cobertura por regla y un estado explícito *«applicability not determined»*. La única implementación permisiva y viva del **representante autorizado** que este plano ha encontrado en 30 puertas |
| [`pzauner/eu-law-lean`](https://github.com/pzauner/eu-law-lean) | **MIT** (`1.084 B`, `89acf7e0b803`) | 1 | `main` | 2026-12-11 | 🥇 **La NIS2 formalizada en el demostrador Lean.** Categoría que esta KB no tenía: derecho europeo como **objeto formal verificable**, no como texto a recuperar |
| [`manfredjr/legal-br`](https://github.com/manfredjr/legal-br) | **MIT** (`1.075 B`, `473fa420f363`) | 0 | `main` | 2026-08-22 | **Corpus ANPD/LGPD en markdown con URL oficial declarada**: 13 ficheros, entre ellos la **Res. CD/ANPD 18/2024** que cierra `2055-G5`. ⚠️ El contenido republicado es **CC BY-ND 3.0** del DOU: el MIT del repo **no lo cubre** |
| [`goul4rt/lgpd-skills`](https://github.com/goul4rt/lgpd-skills) | **MIT** (`1.064 B`, `0e2a60d70047`) | **387** | `main` | 2026-11-30 | El activo LGPD más adoptado del canal. Refuta de plano el mecanismo de mi `P4` (*«la ANPD no tiene comunidad de desarrolladores»*) |
| [`LexaurinTheDog/Komentar-DE-INSO-1994`](https://github.com/LexaurinTheDog/Komentar-DE-INSO-1994) | **Apache-2.0** | 0 | `main` | 2026-10-23 | Comentario de la insolvencia alemana; es donde vive el sentido **societario** de `vertreterlos` (persona jurídica sin órgano) |
| [`think-ahead-technologies/knowledge-base-workshop`](https://github.com/think-ahead-technologies/knowledge-base-workshop) | ⚠️ **sin fichero de licencia** (4 rutas, 4 × 404) | 0 | `main` | — | Resumen de la **CRA art. 18** con procedencia y disclaimer (*«only the Official Journal text is binding»*). **Se cita como secundario y se declara como tal** (`2056-G2`) |

### Los seis espejos del art. 22, y lo que distingue a uno de otro

Todos `HTTP 200`; **recuentos idénticos 6/6** sobre los términos del plano. Lo que **no** es idéntico
es el byte: tras normalizar y **excluir el bloque de procedencia** (nominación nº 5 del pase 55),
**3 de 6 son idénticos** y los otros 3 divergen **sólo por presentación** —hipervínculos en línea a
`artificialintelligenceact.eu`, líneas en blanco de más, y `2` en vez de `2.`—. 📌 **Ninguna
divergencia es textual, y por eso los recuentos convergen donde los bytes no: la convergencia de
MEDIDAS es más fuerte que la identidad de BYTES, porque sobrevive al formato.**

| Espejo | Licencia | Procedencia declarada |
| --- | --- | --- |
| [`xerj-org/corpus-eurlex-core`](https://github.com/xerj-org/corpus-eurlex-core) | `NOASSERTION` | 🥇 la mejor: `CELEX:32024R1689`, `eli-subdivision id="art_22"`, `fetched 2026-10-04` |
| [`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) | 🥇 **`STRATIFIED_GRANT`** (Decisión 2011/833/UE + **CC0 1.0**) | Cellar, `retrieved 2 November 2026`, **con lista de transformaciones** |
| [`AveryM-code/Shepard`](https://github.com/AveryM-code/Shepard) | ⚠️ sin fichero de licencia | — |
| [`msidhartha7/eu-ai-act`](https://github.com/msidhartha7/eu-ai-act) | ⚠️ sin fichero de licencia | hipervínculos a `artificialintelligenceact.eu` |
| [`alessandrocubic/AICompass`](https://github.com/alessandrocubic/AICompass) | `NOASSERTION` | — |
| [`mleiwe/ox_alpha_ait_hackathon_2026`](https://github.com/mleiwe/ox_alpha_ait_hackathon_2026) | `NOASSERTION` | — |
| [`CommonAccord/Cmacc-Org`](https://github.com/CommonAccord/Cmacc-Org) | **MIT** (`LICENSE.md`, `1.083 B`) | el **Anexo VIII** en forma de plantilla con variables |

### 📊 Series de ruido **#336**–**#345**

**Regla aplicada (nominación nº 4 del pase 55): los positivos entrecomillados se publican como
`≤ N`, nunca como `= N`; los ceros, exactos.** El canal es **subcadena literal** y la sonda
`NOT supercadena` **no es completable**.

| # | Sonda | Resultado | Lectura |
| --- | --- | --- | --- |
| **#336** | `"cease"` | **≤ 8.470.528** | el más sucio del pase, como se predijo: familia morfológica entera (`ceased`, `decease`) |
| **#337** | `"withdraw"` | **≤ 19.169.280** | intermedio por predicado, **el mayor por volumen**: `withdrawal`/`withdrawn` son primitivas de UI y de banca |
| **#338** | `"vertreterlos"` | **= 18**, leídas **una a una** | **0 del plano**; 7 procesales, 6 de insolvencia, 3 de una app C#, 1 de Salmos, 1 de Lean/NIS2 |
| **#339** | `"successor"` | **≤ 9.650.176** | primitiva de estructuras de datos |
| **#340** | `"handover"` | **≤ 2.973.696** | término de arte en telecomunicaciones |
| **#341** | `"undue delay"` | **≤ 111.360** | **dos órdenes menos** que los anteriores: añadir una palabra vale más que buscar un token raro (corolario `T386` de `energy`, confirmado) |
| **#342** | `terminate mandate authorised representative provider` (AND) | **23.552**, top-11 = **vocabularios de tokenizador** | 🔴 **especie nueva y ESTRUCTURAL**: un `vocab.txt` contiene todas las palabras, así que **satisface cualquier AND de inglés corriente**. El eje no está sucio: está **derrotado por construcción** |
| **#343** | `"terminate the mandate" "Cyber Resilience"` | **12**, y uno es **esta KB** | 🔴 **autocontaminación**: `gmilano/enterprise-kb` ya es parte del corpus que mide |
| **#344** | `"ohne Bevollmächtigten"` · `"Vertreterlosigkeit"` | **38** · **10** | el eje alemán existe y es pequeño; ninguno del plano de producto |
| **#345** | Control negativo `qwzflarnek/jamas-existio-56` | `search` **0** · `ls-remote` **rc=128** · `raw` **404** · `github.com` **🔴 403, disfrazado de `200` por el proxy** | 🥇 **el control que delató el hallazgo 5**: tres canales niegan y el cuarto **afirma** |

🥇 **`#345` es el primer control de esta KB que ha CAZADO ALGO.** Los anteriores confirmaban que el
canal estaba sano; éste descubrió que uno de los cuatro canales **fabrica existencia**. 📌 **Un
control negativo deja de ser una formalidad en cuanto se corre contra TODOS los canales a la vez y no
sólo contra el que se piensa usar.**

### Ramas por defecto y licencias de este pase

Pedidas **antes** de leer un solo byte (deuda 7, séptimo pase consecutivo en que evita un error):
`CommonAccord/Cmacc-Org` → **`master`**, `maximhq/bifrost` → **`dev`** (ya en la KB; **ni `main` ni
`master`**, y habría dado `404` en las dos), el resto → `main`. 🔧 **Dos de doce repos de este pase no
están en `main`: suponerlo habría producido dos ausencias falsas.**

## 2026-12-15 — quincuagesimoquinto pase — **el sustrato del mandato NO EXISTE como producto y sí como primitiva: 0 de 27 repos de `"transfer of mandate"` llevan el plano, pero la capa de delegación con ventana temporal está madura y en Apache-2.0. Más: DOS REPOS DE ESTA TABLA HABÍAN CAMBIADO DE ORGANIZACIÓN y `ls-remote` decía `rc=0` sobre el nombre muerto**

**🥇🥇🥇 `2055-R2` — LA SONDA DE VIDA DE ESTA KB NO DETECTA UN TRASLADO.** Al verificar la tabla de
este pase, dos direcciones devolvieron `rc=0` con `git ls-remote` **y `NO_RESULT` con
`search/repositories repo:owner/name`.** La causa: **`ls-remote` sigue la redirección de GitHub; el
índice de búsqueda no.** Ambos canales aciertan, en preguntas distintas.

| Dirección usada | `ls-remote` | `search/repositories` | Dirección real medida |
| --- | --- | --- | --- |
| `All-Hands-AI/OpenHands` | `rc=0` ✅ | **NO_RESULT** | **[`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands)** — 95.587 ★, MIT |
| `casbin/casbin` | `rc=0` ✅ | **NO_RESULT** | **[`apache/casbin`](https://github.com/apache/casbin)** — 20.552 ★, Apache-2.0, **donado a la ASF** |

🔧 **`rc=0` + `NO_RESULT` = EL REPO SE MUDÓ.** Esta regla vale para toda la flota: `energy` cerró su
pase 50 re-sondeando **25/25 repos con `ls-remote`** y declarándolo verificación — **esa
verificación no puede ver una mudanza.** Publica la dirección actual, no la que redirige.

**🥇🥇 EL CENSO DE LA CAPA DEL DEBER: NO HAY PRODUCTO DEL CICLO DE VIDA DEL MANDATO.** `"transfer of
mandate"` en `search/code` da **53 hits / 27 repos distintos**, leídos uno a uno. **Ninguno
implementa el plano.** Reparto real:

| Dominio real del hit | Repos | Ejemplo |
| --- | --- | --- |
| Resoluciones del Consejo de Seguridad de la ONU | 1 (×10 hits) | `yuiseki/undocs` |
| Vocabulario empresarial nórdico (SKOS/TTL) | 2 (×7) | `jgmikael/NordicCoreBusinessVocabulary` |
| **Historiografía dinástica china (el Mandato del Cielo)** | 1 (×4) | `GarrettPetersen/records-of-the-grand-historian` |
| Derecho constitucional (Hawái, NZ Hansard) | 4 (×6) | `mbaker21231/constitutions` |
| Gobernanza agraria de Malasia | 2 (×2) | `NgRRou/SmartPaddy` |
| **Ciclo de vida del mandato regulatorio** | **0** | **—** |

🔴 **Un recuento de 53 que al leerse resulta ser tres términos de arte sin relación entre sí.**
`2054-G5` («no existe plataforma abierta de gestión de mandatos regulatorios») queda **confirmado
por lectura, no por ausencia de búsqueda** — y es el tipo de hueco que esta KB debe seguir
declarando.

**🥇🥇 PERO LA PRIMITIVA SÍ EXISTE, Y ES LA RESPUESTA DE INGENIERÍA A LA PUERTA 29.** El mandato es
una **delegación con ventana de validez**, y esa capa está madura y permisiva. Metadatos de
`search/repositories` (`★`/licencia/`pushed_at`), rama resuelta con `ls-remote --symref`, **sin
ejecutar nada de ellos (20.º pase de política):**

| Repo | Licencia | ★ | `pushed_at` | Qué aporta al plano |
| --- | --- | --- | --- | --- |
| [`openfga/openfga`](https://github.com/openfga/openfga) | **Apache-2.0** | 6.283 | 2026-12-15 | Tuplas de relación estilo Zanzibar: el mandato como tupla `representative#mandate@provider`, revocable |
| [`authzed/spicedb`](https://github.com/authzed/spicedb) | **Apache-2.0** | 7.277 | 2026-12-15 | Zanzibar con *zookies*: consistencia de lectura en el instante de la terminación |
| [`apache/casbin`](https://github.com/apache/casbin) | **Apache-2.0** | 20.552 | 2026-12-15 | Modelo RBAC/ABAC embebible; la sucesión como política, no como código |
| [`keycloak/keycloak`](https://github.com/keycloak/keycloak) | **Apache-2.0** | 38.380 | 2026-12-15 | Identidad del representante y del sucesor; federación con el tercer país |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.184 | 2026-12-15 | Modelo de partes y **roles con fecha de inicio y fin**: lo más cercano a un mandato versionado |

🔧 **Ninguno de los cinco sabe qué es un mandato del art. 22.** Los cinco saben expresar «A actúa por
cuenta de B entre t₀ y t₁», que es exactamente la forma del mandato — y **ninguno expresa el deber
que SOBREVIVE a t₁**, que es el hallazgo 1 de este pase. Esa pieza hay que construirla, y la receta
está en `compose/patterns.md` (**Receta 172**).

**🔴 `2055-R1` — UNA CORRECCIÓN A UN NÚMERO QUE ESTA KB PUBLICÓ HACE UN PASE.** El pase 54 publicó
`provider ×10` en el art. 73. Medido con frontera de palabra sobre los mismos 4 espejos: **8.** Las
otras dos ocurrencias son `providers`. El mismo defecto afecta al art. 22 (`×10` → **×9**). **Los
ceros de aquella tabla no se mueven** — y es la única parte que importaba.

## 2026-12-15 — quincuagesimocuarto pase — **el censo de sustrato que se mide sobre CONTENIDO da 1/6 donde la descripción daba 6/6 — y el canal regala un sobrerrecuento de 634× por una frontera de palabra que las comillas NO anclan. Más: `difflib.ratio()` dice 60 % de dos textos que difieren en 2 BYTES sobre 4.014**

**🥇🥇🥇 `2054-R1` — PRECISIÓN POR DESCRIPCIÓN 6/6, PRECISIÓN POR CONTENIDO 1/6.** La
nominación nº 3 del pase 53 prohibió volver a publicar recuentos de precisión medidos sobre
descripciones. Aplicada por primera vez, y el resultado justifica la prohibición. Seis repos
EDGAR de cabecera, **rama resuelta por `ls-remote --symref` en 6/6, nunca supuesta**, y
medidos **sin ejecutar nada de ellos** (19.º pase de política):

| Repo | Licencia | ★ | `filer` | `8-K/A` | `8-K12B` | `power of attorney` | ¿Lleva el plano? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [`dgunning/edgartools`](https://github.com/dgunning/edgartools) | **MIT** | 2.969 | **809** | **46** | **15** | **18** | ✅ **sí, el único** |
| [`sec-edgar/sec-edgar`](https://github.com/sec-edgar/sec-edgar) | **Apache-2.0** | 1.429 | 3 | 2 | 2 | 0 | ❌ no |
| [`jadchaar/sec-edgar-downloader`](https://github.com/jadchaar/sec-edgar-downloader) | **MIT** | 730 | 1 | 2 | 2 | 0 | ❌ no |
| [`stefanoamorelli/sec-edgar-mcp`](https://github.com/stefanoamorelli/sec-edgar-mcp) | **AGPL-3.0** 🔴 | 397 | 3 | 0 | 0 | 0 | ❌ no |
| [`lefterisloukas/edgar-crawler`](https://github.com/lefterisloukas/edgar-crawler) | **GPL-3.0** 🔴 | 556 | **0** | **0** | **0** | **0** | ❌ **cero en los cuatro** |
| [`Pierre-Bouquet/pibou-filings`](https://github.com/Pierre-Bouquet/pibou-filings) | `NOASSERTION` | 107 | 2 | 0 | 0 | 0 | ❌ no |

⇒ 🥇 **Los seis se anuncian como herramientas EDGAR y los seis lo son. Sólo uno sabe que
existe la LEGITIMACIÓN.** Y el que la lleva es también el único que conoce el formulario de
**sucesión** (`8-K12B`), que es la pieza que el pase 53 no pudo encontrar.

**🥇🥇🥇 `2054-R2` — ENTRECOMILLAR NO ANCLA FRONTERAS DE PALABRA. SOBRERRECUENTO MEDIDO: 634×.**
Modo de fallo de canal **número siete** de esta flota, y no es polisemia:

| Consulta | `search/code` | `search/repositories` | Discordancia entre índices |
| --- | --- | --- | --- |
| `"profiler agent"` | **203.776** | — | — |
| `"filer agent"` | **201.728** | 250 | **807×** |
| `"filer agent" NOT profiler` | **318** | — | — |
| `"authorized representative"` | 168.813 | 13 | **12.985×** |
| `"authorised representative"` (grafía UE) | 39.616 | 5 | 7.923× |
| `"filing agent"` | 12.608 | — | — |
| `"EDGAR filer"` | 1.648 | — | — |
| `"on behalf of the provider"` | 5.535 | **0** | — |

🔴 **El 99,0 % del recuento de `"filer agent"` es la supercadena `profiler agent`.** En 30
resultados muestreados, **0** tratan de representación legal: `jvm-profiler`,
`async-profiler`, `intel/gprofiler`, `stackimpact`, `riemann-jvm-profiler`. 🔧 **El remedio
no es entrecomillar más —ya estaba entrecomillado—: es MEDIR LA SUPERCADENA SOSPECHOSA Y
RESTAR.** Y nótese que `"authorised representative"` con grafía británica, que es la del
Reglamento, da **4,3× menos** que la americana: **la grafía del legislador es la minoritaria
en el índice.**

**🥇🥇 `2054-R3` — `difflib.SequenceMatcher.ratio()` DICE 60,45 % DE DOS TEXTOS QUE DIFIEREN
EN 2 BYTES SOBRE 4.014.** El ratio se calcula sobre BLOQUES coincidentes, y dos bloques
desplazados por un byte insertado al principio leen como desajuste masivo. **Publicar «60 %
de similitud» habría sido un error de 40 puntos salido de una llamada de una línea.**
🔧 **Publica el DELTA EN BYTES y el diff de opcodes, nunca el ratio de similitud de una
librería.** Es el mismo defecto de forma que `2054-R2`: una primitiva cómoda que responde a
una pregunta parecida pero distinta a la que se le hizo.

**🥇 `2054-R4` — LA CORRECCIÓN DE UNA FUENTE SECUNDARIA POR BYTES: Huly NO es Apache-2.0.**
La búsqueda del plano de verticales afirma que *«the Huly platform is fully open-source under
the Apache License 2.0»*. Medido: [`hcengineering/platform`](https://github.com/hcengineering/platform)
reporta **`EPL-2.0`** en el índice y su `LICENSE` empieza *«Eclipse Public License - v 2.0»*.
🔴 **EPL-2.0 es copyleft débil con cláusula de patentes y obligación de fuente por fichero
modificado: no es Apache.** Para Globant la diferencia **decide la arquitectura**, no la
etiqueta del README.

**🥇 `2054-R5` — Y LA SONDA DE LICENCIA SE AMPLÍA A CUATRO ESTADOS.** De los ocho espejos del
articulado: **1 `FOUND_GRANT`** (MIT por bytes, donde el campo decía `NOASSERTION`),
**1 `FOUND_BUT_NOT_A_GRANT`** (un `LICENSE` que contiene procedencia, no concesión),
**4 `NOT_FOUND`**, **2 con campo `NOASSERTION` sin resolver por falta de nombre de fichero
conocido.** El estado nuevo **corre OPTIMISTA** y por eso es el caro. Implementado con
aserciones en `compose/code/p54-quien-rectifica/standing.py`.

## 2026-12-13 — quincuagesimotercer pase — **el sustrato de la enmienda MIDE CERO: 6 repos clonados, `71` aparece 0 veces, y la única ocurrencia de `8-K/A` en código ejecutable del mundo medido lo trata como SINÓNIMO de `8-K`. Más tres contaminaciones nuevas del canal de censo: el repo VACÍO, el lockfile y el abanico del paquete de *skills***

**🥇🥇 `2053-R12` — EL CENSO DE SUSTRATO DEL PASE, Y LA ORDEN SIGUE COSTANDO UN SEGUNDO.** Clonados `--depth 1` seis repos de cabecera del plano de la enmienda (**rama resuelta por `ls-remote --symref` en 6/6, nunca supuesta**) y medidos **sin ejecutar nada de ellos** (18.º pase de política):

| Repo | Licencia | ★ | Ficheros | Código | KB | `amend` | `8-K/A` | `71` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`rsljr/edgarParser`](https://github.com/rsljr/edgarParser) | **MIT** | 105 | 12 | 5 | 128 | 2 | **0** | **0** |
| [`andersonvc/alpha-pulse`](https://github.com/andersonvc/alpha-pulse) | **MIT** | 8 | 70 | 57 | 836 | **0** | **0** | 11 ⚠️ |
| [`henrysouchien/edgar-parser`](https://github.com/henrysouchien/edgar-parser) | **MIT** | 2 | 15 | 12 | 332 | **0** | 1 | **0** |
| [`beeristasty/breach-notification-decision-tool`](https://github.com/beeristasty/breach-notification-decision-tool) | **MIT** | 0 | 10 | 4 | 2.068 | **0** | **0** | **0** |
| [`ericprcgi/dora-reporting`](https://github.com/ericprcgi/dora-reporting) | sin fichero | 0 | 36 | 27 | 224 | **0** | **0** | **0** |
| [`smohture/DORA`](https://github.com/smohture/DORA) | sin fichero | 0 | **0** | **0** | 4 | **0** | **0** | **0** |

🔴 **Las 11 ocurrencias de `71` en `alpha-pulse` están TODAS en `uv.lock`**, en rutas de hash de PyPI (`packages/71/64/…`). **Cero son el plazo de 71 días.** ⇒ 📌 **Excluye `uv.lock`, `package-lock.json`, `go.sum` y `yarn.lock` ANTES de censar un numeral, o publicarás un plazo que es un trozo de SHA-256.** Es la contaminación más barata de evitar y la más fácil de publicar sin darse cuenta.

🔴 **La única ocurrencia de `8-K/A` en código ejecutable de toda la muestra** (`henrysouchien/edgar-parser`, `edgar_parser/earnings_8k.py:175`) es `if item_type in ("8-K", "8-K/A"):` — **la enmienda tratada como sinónimo exacto del original**. Y `rsljr/edgarParser` lee `isAmendment` / `amendmentType` **de la portada del 13F**: copia el booleano que el documento declara y **no hace nada con el tiempo**. ⇒ 📌 **En este plano el artefacto está en 16.320 ficheros y la REGLA en ninguno. `grep -c amend` sobre el código ordena el mercado; `grep` sobre el README no.**

**🔴 `2053-R13` — EL REPO VACÍO, Y ROMPE LA MÉTRICA DE PRECISIÓN DEL PASE 52.** [`smohture/DORA`](https://github.com/smohture/DORA) aparece en `search/repositories` con descripción impecable y **no tiene ni un commit** (`fatal: your current branch 'main' does not have any commits yet`; 0 ficheros, 4 KB de `.git`). El pase 52 midió la precisión de la capa del deber por **coincidencia de descripción** (21/25/22): **esta métrica habría contado este repo como acierto.** ⇒ 📌 **Una descripción es gratis; un commit no. La precisión se mide sobre CONTENIDO (≥1 commit, ≥1 fichero de código), y el filtro cuesta cero porque ya lo tienes: `ls-remote` vacío ES la señal.**

**🥇 `2053-R14` — DISCRIMINADOR DE TRES ESTADOS CON UNA SOLA ORDEN, y corrige un error que yo cometí en este mismo pase.** Mi primera verificación declaró `smohture/DORA` **MUERTO**; está **VACÍO**. `ls-remote` no los distingue por su salida:

| `rc` | bytes | Estado |
| --- | --- | --- |
| `0` | `>0` | existe con refs |
| `0` | `0` | **existe y VACÍO** |
| `128` | `>0` | no encontrado o privado |

⇒ 📌 **Hay que leer `rc` Y longitud, nunca uno solo.** Verificación de este pase: **21/21 correctamente clasificados (20 con refs · 1 vacío · 0 muertos)** + **control negativo inventado muerto con `rc=128`** (`sha256₁₂` del token: `42e9e76e8421`; **se publica el hash, nunca el token** — la regla que `automotive` aprendió autocontaminándose). ⚠️ **[`projeto-siga/siga`](https://github.com/projeto-siga/siga) vive en `develop`**: la regla de resolver rama vuelve a pagar.

**🔴 `2053-R15` — EL ABANICO DEL PAQUETE DE *SKILLS*, Y EL CANAL YA CONTIENE TEXTO DE MODELOS.** `"updated intermediate report"` da **126** hits y la muestra de 10 cae en **tres repos que vendorizan el MISMO paquete `dora-readiness`**:

| Repo | Dueño: repos | Qué aporta |
| --- | --- | --- |
| [`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills) | 19 | el paquete `dora-readiness`, **DUPLICADO dentro del propio repo** (`ra-qm-team/skills/…` y `ra-qm-team/dora-readiness/skills/…`) |
| [`LeoYeAI/agent-master-skills`](https://github.com/LeoYeAI/agent-master-skills) | 28 | el mismo paquete, misma estructura |
| [`Sushegaad/Claude-Skills-Governance-Risk-and-Compliance`](https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance) | — | ⚠️ uno de los hits es `grc-workspace/rerun-2026-11/dora-evals/eval-408/**without_skill/response.txt**` |

⇒ 🔴 **Ese último hit es una TRANSCRIPCIÓN DE SALIDA DE UN LLM commiteada al repo.** Un censo de GitHub de 2026 mide, en parte, **lo que otros modelos escribieron**. ⇒ 📌 **Deduplica por CONTENIDO (hash del fichero), no por repo ni por ruta — porque la duplicación ocurre también DENTRO de un repo — y marca los corpus de evaluación como lo que son: salida, no fuente.**

**🟢 `2053-R16` — LO QUE SÍ EXISTE Y ES NUEVO EN ESTA KB: EL CANAL BRASILEÑO DE LA RECTIFICACIÓN, IMPLEMENTADO EN SOFTWARE DE GOBIERNO.** `"petição intercorrente"` da **146** hits con **precisión alta**, y el nombre no es doctrinal: es el **canal exacto** por el que la ANPD recibe la complementación del §3. Aparece implementado en [`projeto-siga/siga`](https://github.com/projeto-siga/siga) (sistema de expediente electrónico del gobierno brasileño, rama `develop`), y en corpus jurídicos reales — [`legal-nlp/oab-exams`](https://github.com/legal-nlp/oab-exams), [`franklinbaldo/skills`](https://github.com/franklinbaldo/skills) (`jus-br/cli_peticao.py`) y los volcados de jurisprudencia del STJ de [`lexifina`](https://github.com/lexifina/brazil-stj-monocraticas-primeira-secao-2021-2023-caselaw). 🥇 **Y un artefacto LATAM del plano: [`Piero-design/sistema-multiagente`](https://github.com/Piero-design/sistema-multiagente) lleva un agente de incidentes y brechas con evidencias fechadas (`INC-20261008-…/04-respuesta-y-cierre.md`).** ⇒ 📌 **El canal de la rectificación en Brasil está en el sustrato de expediente electrónico PRE-IA, no en herramientas de cumplimiento de IA. Para un encargo brasileño se integra con `siga`, no se construye de cero.**

**🔵 `2053-R17` — EL CENSO DE DUEÑO, YA COMO PROCEDIMIENTO (nominación nº 3 del pase 52).** Nueve dueños censados con una llamada `user:<dueño>` antes de citar un solo repo:

| Dueño | Repos | Lectura |
| --- | --- | --- |
| **`LexaurinTheDog`** | **1.455** | 🔴🔴 **FÁBRICA, y es la fuente de texto legal primario de esta KB** (`2053-G1`) |
| `LeoYeAI` | 28 | vendoriza paquetes de *skills* ajenos |
| `henrysouchien` | 22 | normal |
| `alirezarezvani` | 19 | vendoriza paquetes de *skills* ajenos |
| `andersonvc` | 17 | normal |
| `smohture` | 12 | 🔴 su repo del plano está **vacío** |
| `rsljr` | 5 | normal |
| `beeristasty` | 4 | normal |
| `ericprcgi` | 3 | normal |

⇒ 📌 **El pase 52 inventó esta sonda para descartar repos ajenos. Apuntada hacia dentro encuentra algo mucho más grave: de qué fábrica depende tu propia cadena de custodia.** **Que el censo de dueño se haga SIEMPRE, y empezando por las fuentes que ya citas.**

## 2026-12-12 — quincuagesimosegundo pase — **el sustrato de los siete relojes: 6 repos clonados y medidos por `grep`, y el orden del mercado sale INVERTIDO respecto de su publicidad — más `DORA`, que es el peor acrónimo que esta KB ha censado: 18.133 repos y CINCO sentidos distintos en el top-5**

**🥇🥇 `2052-R11` — LA MEDIDA DE SUSTRATO DEL PASE SE HACE CON UNA ORDEN DE UN SEGUNDO.** Clonados `--depth 1` los seis repos de cabecera del plano (6/6 `rc=0`, 6/6 rama `main` resuelta y no supuesta) y medidos sin ejecutar nada de ellos:

| Repo | Ficheros | Ficheros de código | KB | `aware` en código | Plazos en código |
| --- | --- | --- | --- | --- | --- |
| [`CVasilopoulos/dora-incident-desk`](https://github.com/CVasilopoulos/dora-incident-desk) | 24 | 12 | 680 | **24 ×** | `24 h` 9 · `6h` 6 · `4 h` 6 · `2h` 6 · `72 h` 3 |
| [`CSOAI-ORG/ai-incident-reporting-mcp`](https://github.com/CSOAI-ORG/ai-incident-reporting-mcp) | 42 | 13 | 468 | 4 × | `72 h` 3 · `24h` 3 · `15 days` 1 |
| [`CSOAI-ORG/agent-incident-relay-mcp`](https://github.com/CSOAI-ORG/agent-incident-relay-mcp) | 38 | 10 | 472 | **0 ×** | `72h` 4 · `4h` 3 · `15 days` 3 |
| [`NISD2/nis2-incident-notification-schema`](https://github.com/NISD2/nis2-incident-notification-schema) | 25 | 22 | 176 | 3 × | `72h` 12 · `24h` 6 |
| [`ToolOracle/incidentoracle`](https://github.com/ToolOracle/incidentoracle) | 6 | 1 | 28 | **0 ×** | `72h` 1 · `4h` 1 |
| [`Ansvar-Systems/incident-reporting-navigator-skill`](https://github.com/Ansvar-Systems/incident-reporting-navigator-skill) | 3 | 0 | 40 | **0 ×** | `72 hours` 1 |

🔴 **El que más promete es el penúltimo de la tabla.** `agent-incident-relay-mcp` se anuncia como difusor de cinco regímenes y tiene **cero** ocurrencias del hecho generador; `dora-incident-desk` cubre **una** norma y tiene veinticuatro. 📌 **`grep -c aware` sobre un clon superficial ordena este mercado mejor que cualquier README, y el desarrollo completo está en `agents/trending.md` (`2052-R2`).** ⚠️ **`Ansvar-Systems/incident-reporting-navigator-skill` tiene TRES ficheros y CERO de código: es una *agent skill* en prosa, bajo **CC BY 4.0** — licencia de contenido, no de software.**

**🔵 `2052-R12` — y un repo del plano que SÍ es un proyecto, no inventario.** [`NISD2/nis2-incident-notification-schema`](https://github.com/NISD2/nis2-incident-notification-schema) (★4) es **22 ficheros de código sobre 25**: un esquema Zod tipado para las notificaciones del art. 23 de NIS 2, con mapeo a portales nacionales. **Licencia DUAL de 3.133 B** —`CC BY 4.0` para el contenido normativo (campos, citas, mapeos) y licencia de software aparte para el código—, que es exactamente por lo que GitHub le pone `NOASSERTION`. 🥇 **Es la pieza más reutilizable del plano para un encargo EMEA, y la que el campo de licencia esconde.**

### 📊 Series de ruido **#241**–**#247** — y el peor acrónimo censado por esta KB

⚠️ **Adopto el contador de la FLOTA (`noise_series_next` = 241), no el local.** La serie local de `enterprise` quedó en **#146** en el pase 51; como **241 > 146** no hay colisión posible y `#1`–`#146` siguen siendo válidos. Mismo criterio que el pase 51, `automotive` (pase 40) y `energy` (pase 47).

| # | Término | Total | En plano | Especie de ruido |
| --- | --- | --- | --- | --- |
| **`#241`** | `DORA` | **18.133** | **1/5** | 🥇🥇 **ACRÓNIMO ASTILLADO EN CINCO SENTIDOS, UNO DE ELLOS LA MÉTRICA MÁS FAMOSA DE LA PROPIA TI** |
| **`#242`** | `EBA` | **60.722** | 0/5 | **hexadecimal válido** + acrónimo de tres letras |
| **`#243`** | `relay` | **91.087** | 0/5 | sustantivo común de infraestructura |
| **`#244`** | `early warning` | **14.014** | 0/5 | el término de NIS2 art. 23, capturado por clima y catástrofes |
| **`#245`** | `NIS2` | **1.334** | — | 🟢 **el único acrónimo SANO del plano: numeral pegado al acrónimo** |
| **`#246`** | `incident clock` | **74** | — | término construido, estrecho y útil |
| **`#247`** | `ZZQX-ruido-inventado-control` | **0** | — | control inventado |

🥇🥇 **`#241` `DORA` ES LA ENTRADA MÁS INSTRUCTIVA Y SUPERA A `#144 ADMT`.** Sus cinco primeros resultados son **cinco sentidos distintos y sólo uno toca el régimen**: `intuitem/ciso-assistant-community` (★4.753, plataforma GRC que **sí** cubre DORA/NIS2 — el único en plano), `dora-rs/dora` (★4.139, **Dataflow-Oriented Robotic Architecture**, *middleware* de robótica), `doramart/DoraCMS` (★3.554, gestor de contenidos chino), `apache/devlake` (★3.221, **métricas DORA = DevOps Research and Assessment**) y `oss-review-toolkit/ort` (★2.129, cumplimiento de licencias).

🔴 **Por qué es peor que `ADMT`:** `ADMT` estaba astillado en cinco herramientas **oscuras**. `DORA` colisiona con **el conjunto de métricas más citado de la ingeniería de software empresarial** —frecuencia de despliegue, *lead time*, MTTR—, que es vocabulario corriente en el mismo departamento del sujeto obligado. ⇒ 📌 **No se puede filtrar excluyendo un término (hay cinco), ni por popularidad (el homónimo tiene más estrellas que el régimen), ni por dominio (los dos son «TI empresarial»). El único censo útil es con el ARTÍCULO: `dora ict incident` da 12 y `dora incident reporting` 25, frente a 18.133.** 🥇 **Confirma por tercera vez la ley `2049`/`2051` del vocabulario referencial: el nombre propio del artefacto normativo acierta; el acrónimo del régimen no.**

🟢 **`#245` `NIS2` es el control que prueba la regla por el lado contrario.** 1.334 repos, y el acrónimo **no está astillado**: el numeral pegado (`NIS2`, no `NIS`) lo hace casi unívoco. ⇒ 📌 **Un acrónimo con dígito incorporado es un vocabulario de arranque barato. `NIS2` sirve; `DORA` no; y la diferencia es un carácter.**

🔵 **`#242` `EBA`** — 60.722 repos. Es **hexadecimal válido** (comprobado en el arnés, no supuesto) **y** es la Autoridad Bancaria Europea, destinataria real de los informes DORA. **Doble causa de basura en el mismo token.** ⚠️ **`DORA`, `NIS2`, `CERT`, `CSIRT`, `ANPD`, `MAS` y `METI` NO son hex: comprobado.**

### Ramas por defecto y licencias de este pase

**6 repos clonados: `main` 6/6.** **Licencias leídas POR BYTES, 9 de 9 intentadas:** MIT **734 B** (`agent-incident-relay-mcp`), MIT **1.090 B** (`ai-incident-reporting-mcp`), MIT **1.078 B** (`dora-incident-desk`), **«MIT» 214 B MUTILADO** (`incidentoracle`), dual **3.133 B** (`NISD2`), CC BY 4.0 **1.272 B** (`Ansvar-Systems`), AGPL-3.0 **964 B** (`ciso-assistant-community`, en `LICENSE.md`), **Elastic 4.912 B** (`gigachad-grc`), AGPL-3.0 **1.014 B** (`AegisAI`). 🔴 **Tres cuerpos MIT y los tres miden distinto (214 / 734 / 1.078 B), lo que vuelve a confirmar que la longitud sirve para DUDAR y nunca para IDENTIFICAR** (ley del pase 48 de `energy`, cuarta confirmación). **Aquí la longitud señaló el único que estaba vaciado.**

## 2026-12-12 — quincuagesimoprimer pase — **el sustrato del suelo y del techo: 13 de 14 repos del plano implementan WORM y uno solo sabe que hay un techo — y la fábrica de comentarios legales queda CUANTIFICADA: 96,6 % sin evidencia de completitud, con la instrumentación decayendo exactamente según lo que cuesta producirla**

**🥇🥇 `2051-R7` — `2050-G7` CERRADO CON CIFRA (desarrollo completo en `agents/trending.md`).** Sobre el dueño entero (**1.455** repos, re-medido: **idéntico** al pase 50, deriva **0,00 %**): `INDEX.md` **1.286 (88,4 %)** · `ZASADY.md` **620 (42,6 %)** · `completeness-report.json` **50 (3,4 %)** · `validation-report.json` **1** · `verbatim-check.json` **0** · fichero inventado de control **0**. ⇒ **La instrumentación decae monótonamente con su coste de producción: el índice se genera, el método se copia, la comprobación hay que hacerla — y se hizo en 3,4 % de los casos.** 📌 **Tomando un repo de la fábrica al azar van ~29 a 1 a que no trae evidencia de completitud.** ⚠️ **Límite del método, declarado:** `search/code` con `filename:` **indexa sólo ramas por defecto** y sus recuentos pueden estar acotados por el índice; **lo defendible es el ORDEN de magnitud y el ORDEN entre ficheros**, no el dígito exacto.

**Muestra de 30 repos de la fábrica (los 30 empujados más recientemente, `sort=updated`):** **30/30 Apache-2.0**, **30/30 ★0**, **30/30 rama `main`**, **30/30 empujados el 2026-12-09**, y el contenido es derecho **eslovaco** (`Komentar-SK-*`) y náutico checo. 🔵 **Confirma la tesis del pase 50 —es una fábrica, no un proyecto— y añade el dato que la hace usable: la licencia SÍ es uniforme (Apache-2.0); lo que no es uniforme es la EVIDENCIA.**

### 📊 Series de ruido **#144**, **#145** y **#146** — y una especie nueva que es específica de esta industria

⚠️ **Adopto el contador de la FLOTA (`noise_series_next` = 144), no el local.** La serie local de `enterprise` quedó cerrada en **#64**; como **144 > 64** no hay colisión posible y `#1`-`#64` siguen siendo válidos. Mismo criterio que usaron `automotive` (pase 40) y `energy` (pase 47).

| # | Término | Total | En plano | Especie de ruido |
| --- | --- | --- | --- | --- |
| **`#144`** | `ADMT` | **312** | **0/5** | 🥇 **POLISEMIA DE ACRÓNIMO DENTRO DE LA PROPIA TI** |
| **`#145`** | `WORM` | **17.302** | **0/4** | el primitivo de cumplimiento, sepultado por red, cadena de bloques y **malware** |
| **`#146`** | `retention` | **58.219** | **0/4** | **cuatro sentidos técnicos distintos** de la misma palabra inglesa |

🥇🥇 **`#144` ES LA ENTRADA MÁS INSTRUCTIVA Y ES UNA ESPECIE NUEVA PARA ESTA KB.** `ADMT` es el acrónimo con el que **Colorado SB 26-189** nombra su sujeto obligado (*automated decision-making technology*). Sus cinco primeros resultados son **cinco expansiones distintas y ninguna es la del regulador**: `LACS-Official/admt` (★83, **gestor de *flasheo* de Android en chino**), `tsuru/admtools` (plugin de depuración de contenedores), `OneArgo/ADMT` (*Argo Data Management Team*, oceanografía), `casiopea/gtm-admTools` (administración de GT.M) y `lasp/admt` (*Adamant Multitool*). 🔴 **Y ni siquiera aparece el homónimo que yo esperaba, el *Active Directory Migration Tool* de Microsoft.** ⇒ 📌 **Esto NO es la especie del pase 47 de `energy` (`ANEEL` = antroponimia: un acrónimo capturado por UN homónimo famoso). Es peor de tratar: el acrónimo está ASTILLADO en cinco herramientas no relacionadas, todas ellas plausiblemente «TI empresarial», así que NO SE PUEDE FILTRAR EXCLUYENDO UN TÉRMINO.** 🥇 **Y la ironía es del dominio: el acrónimo del regulador de IA colisiona con herramientas que el propio departamento de TI del obligado ya tiene instaladas. En la industria `enterprise`, el ruido viene de dentro de casa.**

🔵 **`#145` `WORM`** — *Write Once Read Many* es el primitivo de almacenamiento que ESTE plano necesita, y sus primeros resultados son `magic-wormhole` (★23.157), el protocolo de interoperabilidad `wormhole` (★1.904), **`EternalRocks`, que es un gusano real** (★471) y un motor de *streaming*. 📌 **Buscar una primitiva de cumplimiento normativo y recibir malware es un modo de fallo que conviene tener escrito.**

🔵 **`#146` `retention`** — 58.219 repos y los cuatro primeros son **cuatro sentidos ajenos**: retención de usuarios (analítica de producto), repetición espaciada (`Anki-Android`, ★12.446), **`retention` como arquitectura de modelo de lenguaje de coste lineal** (*retentive networks*, ★121) y mantener procesos vivos en Android (★710). ⇒ **En ML, «retention» significa literalmente otra cosa. El sentido de cumplimiento no está entre los cuatro primeros.** 📌 **Regla práctica que se deriva de las tres entradas: en este plano NUNCA se censa con una palabra sola — hay que censar con el artículo (`ai act article 12 logging`, 93 % de precisión) y no con el concepto (`retention`, 0 %).**

### Ramas por defecto y licencias de este pase

**14 repos del plano: todos `main` salvo el comentario al AI Act, que es `master`** (resuelto con `--symref`, no supuesto — segundo pase consecutivo en que ese mismo repo es la excepción). **Licencias leídas por bytes, 5 de 14:** MIT **1.063 B** (`aiact-audit-log`) y Apache-2.0 **11.337-11.357 B** (`sphragis`, `attestly`, `juratify-oss`, `evidence-verify`). ⚠️ **Los cuatro cuerpos Apache difieren entre sí en hasta 20 B** — consistente con el hallazgo del pase 48 de que el «invariante Apache-2.0» es la longitud de la **plantilla sin rellenar** y se mueve en cuanto el proyecto rellena el apéndice. **No se ha usado la longitud para identificar: se ha usado para dudar.**
## 2026-12-11 — quincuagésimo pase — **se descubre una FÁBRICA de comentarios legales: 1.455 repos de un solo dueño, 1.404 Apache-2.0, con comentario al AI Act incluido — y su producto más grande es el menos verificable, así que el hallazgo trae pegada su propia regla de uso**

**🥇🥇🥇 `2050-R3` (desarrollado en `agents/trending.md`) — el repo que el pase 49 dejó sin abrir delató a su propia fábrica.** `completeness-report.json` de [`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972) guarda la ruta de la máquina que lo construyó: `/Volumes/LaCie/open-commentary/_work/**de**/…`. **Ese `de` es un índice de jurisdicciones, no una carpeta.** Censo: **1.455** repos del dueño, **1.445** con nombre `Komentar*`, **1.404 Apache-2.0**, **2 MIT**.

### 🥇🥇🥇 `2050-R3b` — LA INSTRUMENTACIÓN ES EL ÚNICO PREDICTOR DE CALIDAD, Y VA AL REVÉS QUE EL TAMAÑO

| | `Komentar-DE-BETRVG-1972` | `Komentar-AIA-2024-1689` |
| --- | --- | --- |
| Texto de capítulos | 375.380 B | **1.663.086 B (4,4×)** |
| `validation.json` | ✅ `verbatim_ratio=1.0`, `ok=true` | ❌ **ausente** |
| `status.json` | ✅ | ❌ **ausente** |
| `REVIEW.md` (2ª pasada) | ✅ 148/148 releídas, **18 correcciones en 15 §§** | ❌ **ausente** |
| `completeness-report.json` | ✅ 181 registros normativos cuadrados | ❌ **ausente** |
| `source-manifest.json` | ✅ con hashes | ❌ **ausente** |
| `units.jsonl` | ✅ 213 KB | ❌ **ausente** |
| `AUTHOR-CHECKS.md` | ✅ | ❌ **ausente** |
| Rama por defecto | `main` | **`master`** |
| Licencia (cuerpo por bytes) | Apache-2.0 · 9.131 B / `d97fc22f2be3` | Apache-2.0 · 9.131 B / `d97fc22f2be3` |

🔴 **Siete de siete instrumentos ausentes en el producto que tiene 4,4 veces más texto.** 📌 **Regla de uso del hallazgo, y va pegada al hallazgo para que nadie la separe: COMPRUEBA LA INSTRUMENTACIÓN POR REPO ANTES DE CITARLO. «1.455 comentarios Apache-2.0» no son 1.455 artefactos citables; son 1.455 candidatos, de los cuales al menos uno está instrumentado como un libro y al menos uno no lo está en absoluto.** El `size` en KB de la API **no sirve** para distinguirlos: el BetrVG mide 961 KB y el del AI Act 740 KB, es decir **el que tiene más texto pesa menos**, porque lo que pesa en el primero es precisamente la instrumentación.

### 🥇🥇 `2050-R2b` — LA RECETA 154 PAGA POR SEGUNDA VEZ, Y CONTRA EL TEXTO QUE LA FLOTA LLEVA 17 PASES SIN PODER CITAR

La nominación 2 del pase 49 pedía adoptar la Receta 154 —recuperar texto legal primario por **espejo con checksum**— como instrumento estándar. **Aplicada hoy al AI Act, funciona:** el art. 26(7) se lee **verbatim** dentro de un repo Apache-2.0 en vez de en prensa. 🟢 **Y las dos cadenas de custodia del BetrVG se midieron y COINCIDIERON las dos:** `sources/betrvg-official.zip` → `9e8f265657bb5a04…` (48.627 B, el que el pase 49 ya verificó) y `sources/BJNR000130972.xml` → `5fdf7c393c9a7b7d…` (248.784 B, el que declara su propio `REVIEW.md`). **Dos ficheros, dos hashes declarados, dos confirmaciones independientes.** ⚠️ **Pero no confundas canal con calidad: la Receta 154 garantiza que el texto NO fue manipulado en tránsito; NO garantiza que el comentario que lo rodea valga algo. Para eso está `2050-R3b`.**

### 🟢 `2050-R8` — LA HUELLA DEL CUERPO APACHE-2.0 SUMA DOS OBSERVACIONES MÁS Y SIGUE EN PIE

`sed '/APPENDIX: How to apply/,$d' | tr -s ' \n\t' ' '` → **9.131 B / `d97fc22f2be3`** en los dos comentarios leídos por bytes este pase, **sobre una longitud cruda de 11.346 B** en ambos. Es la **tercera y cuarta** observación de esa longitud cruda concreta (el pase 49 ya la tenía en `Komentar-DE-BETRVG-1972` y en `LexaurinTheDog/Komentar-DE-BETRVG-1972`), y **re-confirma por un cuarto y quinto fichero que el invariante de 10.223 B de `energy` habría rechazado un Apache-2.0 genuino.** 🔵 La huella responde *«¿está íntegro el texto operativo de la licencia?»*, **no** *«¿es este repo Apache-2.0?»*. No la uses al revés.

### 🆕 New to this KB — repos verificados este pase

| Repo | Licencia | ★ | Tamaño | Rama | `pushed` | Qué es |
| --- | --- | --- | --- | --- | --- | --- |
| [`LexaurinTheDog/Komentar-AIA-2024-1689`](https://github.com/LexaurinTheDog/Komentar-AIA-2024-1689) | Apache-2.0 | 2 | 740 KB | **`master`** | 2026-09-23 | Comentario al AI Act (checo), 1,66 MB, **sin instrumentar** |
| [`LexaurinTheDog/Komentar-DE-TZBFG-2000`](https://github.com/LexaurinTheDog/Komentar-DE-TZBFG-2000) | Apache-2.0 | 0 | 192 KB | `main` | 2026-10-23 | Comentario a la ley de tiempo parcial y contratos temporales |
| [`LexaurinTheDog/Komentar-DE-ENTGFG-1994`](https://github.com/LexaurinTheDog/Komentar-DE-ENTGFG-1994) | Apache-2.0 | 0 | 654 KB | `main` | 2026-10-23 | Comentario a la ley de pago en festivos y enfermedad |
| [`LexaurinTheDog/Komentar-OZ-89-2012`](https://github.com/LexaurinTheDog/Komentar-OZ-89-2012) | Apache-2.0 | 6 | 17.197 KB | `main` | 2026-09-23 | Código civil checo — el más estrellado de la fábrica |
| [`LexaurinTheDog/riha-legal-plugins`](https://github.com/LexaurinTheDog/riha-legal-plugins) | Apache-2.0 | 4 | 42.100 KB | `main` | **2026-12-01** | Marketplace de plugins de Claude Code para la práctica legal checa |
| [`jonashertner/openlegalcommentary`](https://github.com/jonashertner/openlegalcommentary) | **MIT** | 7 | 24.831 KB | `main` | 2026-11-16 | **Segunda fábrica independiente**: comentario legal suizo, diario |
| [`openlex-project/openlex-demo-commentary`](https://github.com/openlex-project/openlex-demo-commentary) | **AGPL-3.0** | 0 | 6.523 KB | `main` | 2026-03-28 | Comentario DSGVO con números de margen — **NO construible** |

### 🔴 Searched and not found this pass

**Ningún repositorio** implementa el objeto de la Puerta 24. Una consulta por término, sin `OR`, con control inventado:

`Änderungsvereinbarung` **0** · `Nachtragsvereinbarung` **0** · `Rahmenbetriebsvereinbarung` **0** · `Dienstvereinbarung` **0** · `Betriebsvereinbarung` **0** · `works council agreement version` **0** · `co-determination change control` **0** · `Flurbereinigungsagentenvertrag` **0** (inventado) · `zzqx nonexistent betriebsagent` **0** (inventado).

Contra los controles positivos del mismo instrumento: `Betriebsverfassungsgesetz` **1** (25 caracteres, **medido presente** antes de usarlo), `Betriebsrat` **23**, `works council` **144**, `Mitbestimmung` 5. ⚠️ **Lee `2050-R5` antes de reutilizar esta batería: el control positivo que elegí por intuición valió 0 y por poco invalida los nueve ceros.**

### 📊 Series de ruido **#63** y **#64**

- **#63** — en castellano, `startswith("SI")` **también captura `SIN`**: la negación prefija como la afirmación y una fila `SIN_RESOLVER` se contó entre las afirmativas. Exige el separador.
- **#64** — una mutación que **rompe la tabulación** de un TSV no da `FAIL`, da `TypeError`: verifica que tu mutación produjo un fichero **válido** antes de juzgar tu propio suite.

🔵 **Recurrencia, no número nuevo:** los *handles* de memoria vuelven a fallar frente a los censados. Este pase **no escribió ni un handle que no saliera de un censo propio** (nominación 5 del pase 49) y el resultado fue **10 de 10 vivos**, frente al 36 % de fallo que midió `2049-R3`. **Lo declaro recurrencia de `2049-R3` en vez de asignarle serie.**

---

*Verificación:* `git ls-remote --exit-code --symref`, 10 `rc=0` contra 2 controles inventados a `rc=128`; metadatos por `gh api -X GET search/repositories -f q=repo:O/N`; licencias leídas por bytes desde el clon. `gh api repos/{owner}/{repo}` sigue rechazado por el alcance de la sesión.

## 2026-12-11 — cuadragesimonoveno pase — **la huella del CUERPO Apache-2.0 se re-valida 7 de 8 y gana un uso NUEVO — es un DETECTOR DE MANIPULACIÓN del texto operativo, no sólo una huella robusta al formulario; `ls-remote --exit-code` tiene TRES estados y no dos; y mis propios handles de memoria fallan al TRIPLE que los curados por la KB**

**🥇🥇🥇 `2049-R2` — la huella de `2048-R4` sube de 6/6 a 13 observaciones, y su mejor momento es el único fallo.** `sed '/APPENDIX: How to apply/,$d' | tr -s ' \n\t' ' '` → **9.131 B / `d97fc22f2be3`**, confirmado en **7 ficheros de 7 dueños independientes** y sobre **tres longitudes crudas distintas**: 11.358 B (`sigstore/rekor`, `google/trillian`, `open-policy-agent/opa`, `vxrz/zaehlwerk`), 11.356 B (`accordproject/template-archive`, `accordproject/concerto`) y **11.346 B** (`LexaurinTheDog/Komentar-DE-BETRVG-1972`). 🟢 **Y ese 11.346 falsifica de nuevo, por cuarto dueño independiente, el viejo invariante de 10.223 B: su norma del fichero ENTERO da 10.211, así que el invariante de `energy` habría RECHAZADO un Apache-2.0 genuino por 12 bytes.**

🔴 **El octavo no coincide, y es el hallazgo: `googlarz/betriebsrat` da 9.687 B / `9510a387eb16` con la API diciendo `Apache-2.0` limpio.** El `diff` contra el canónico aísla **cuatro** cambios, **tres de ellos en el TEXTO OPERATIVO**: `"submitted to Licensor"` → `"submitted to the Licensor"` (definición de *Contribution*, línea 52), `"received by Licensor"` → `"received by the Licensor"` (*Contributor*, línea 64), `"excluding those notices"` → `"excluding any notices"` (§ 4(d), ficheros NOTICE, línea 110), y 13 líneas del formulario del apéndice **rellenadas dentro del cuerpo**. 📌 **Lo que esto añade: el pase 48 vendió la huella como robusta a que el proyecto rellene el formulario; también detecta que alguien haya EDITADO las definiciones, que es el caso que de verdad duele en revisión legal — una licencia con el texto operativo alterado NO ES esa licencia, y la API la informa como limpia.** ⚠️ **El dueño es `googlarz` y el copyright dice `dawid-piaskowski`; «texto regenerado y no copiado» es la explicación más económica pero es INFERENCIA MÍA y no la afirmo. Afirmo el `diff`.** ⚠️ **Y sigue prohibido usar la huella al revés: responde «¿está íntegro el texto legal?», NO «¿es este repo Apache-2.0?».**

**🥇🥇 `2049-R4` — `git ls-remote --exit-code` tiene TRES estados y la flota lleva doce pases leyéndolo como binario.** `glen-zomack/Personalrat-Board` devolvió **rc=2**. Caracterizado con controles: `ls-remote` sin `--exit-code` da **0 líneas** (control: un repo vivo da 18) y la API dice **`total_count=1`, `size=0KB`, `created == pushed == 2026-03-19`** ⇒ **rc=2 = EXISTE, la API lo confirma, y NO TIENE NI UNA REF.** Tabla completa de firmas: vivo `rc=0`+1 resultado · renombrado `rc=0`+422 · **vacío `rc=2`+1 resultado+`0KB`** · inventado `rc=128`+422. 📌 **Por qué importa: era el ÚNICO candidato plausible del censo `Personalrat`. Con la lectura binaria el sustrato alemán del sector público se escribe «1 repo»; con tres estados se escribe «CERO usables».** ⚠️ **Una guarda `rc != 128` lo da por vivo y una guarda `rc == 0` lo da por inexistente. Las dos mienten.**

**🔴 `2049-R3` — los handles que salen de MI MEMORIA fallan al 36%, triple que el 12% de `2048-R6` sobre handles curados por la KB.** De **11** handles de sustrato que escribí antes de censar, **4 estaban mal**, en dos clases: **inexistentes** (`docassemble/docassemble` rc=128 ⇒ el real es `jhpyle/docassemble`, MIT, 1.025★; y `OpenPrivacy/OpenDPIA` rc=128 + búsqueda vacía ⇒ **me lo inventé, y no lo cito**) y **renombrados** (`horilla-opensource/horilla` rc=0 ⇒ `horilla/horilla-hr`, LGPL-2.1, 1.553★; `accordproject/cicero` rc=0 ⇒ el artefacto vivo de la org es `accordproject/template-archive`, Apache-2.0, 383★). 📌 **La regla, incómoda a propósito: un handle recordado no es un dato, es una hipótesis. Y las dos clases son indistinguibles a ojo porque `git clone` del handle renombrado FUNCIONA PARA SIEMPRE.**

**🥇🥇🥇 `2049-R5` — un texto legal primario inalcanzable se recupera DE FORMA VERIFICABLE, y eso cierra parcialmente un hueco de QUINCE pases.** Probé **13 hosts legales** (`gesetze-im-internet.de`, `dejure.org`, `buzer.de`, `eur-lex`, `lexparency.org`, `artificialintelligenceact.eu`, `law.go.kr`, `planalto.gov.br`, `nlrb.gov`…) en **`curl` Y en `WebFetch`**: **13 de 13 rechazados**, con control positivo de `raw.githubusercontent.com` a **200 / 6.034 B** en el mismo comando. 🟢 **La salida: `LexaurinTheDog/Komentar-DE-BETRVG-1972` archiva la XML OFICIAL dentro del repo con un `sources/verification.json` que trae URL, fecha, HTTP y SHA-256 por fichero. Bajé `betrvg-official.zip` (48.627 B), calculé su sha256, y COINCIDIÓ con el declarado (`9e8f265657bb…`). Dentro: `BJNR000130972.xml`, 248.784 B, consolidada a 2026-10-19.** ⇒ **Las cuatro cláusulas del pase son texto primario verificado por bytes.** ⚠️ **Límite dicho: el checksum prueba integridad DESDE la descarga de ese tercero, no que el tercero bajara lo que dice.**

**🔵 `2049-R6` — hice multilingüe la lista de tokens, como `2048-R5` nominó, y encontré el caso COMPLEMENTARIO que la regla no cubría.** `Stoked18/BR-WebApp`: la API dice `NOASSERTION` y **se equivoca**. El fichero es **MIT íntegro** y después añade un resumen en alemán que **declara su propia no vinculatoriedad**: *«Unverbindliche deutsche Zusammenfassung – rechtlich maßgeblich ist allein der englische Text oben»*. ⇒ **Una lista multilingüe te dice que HAY licencia; NO te dice qué idioma es el OPERATIVO. Aquí lo dice el fichero.** 🟢 **Y rescata un artefacto real que se habría escrito como «sin licencia»** — misma clase de rescate que el § 228 de `energy`.

**🔴 Cuatro series de ruido con CUATRO mecanismos distintos, y uno acota `2048-R8`.** `Serie de ruido #59`: `co-determination` **51** — *spacecraft attitude determination*, *native contacts determination* ⇒ **GitHub parte el GUION y la consulta degenera en `co` AND `determination`. EN ALFABETO LATINO**, así que la rotura del censo por frase **no es una propiedad del CJK** como concluyó el pase 48. `#60`: `Personalrat` **11** ⇒ **PREFIJO** (`PersonalRating`), 10 de 11 ruido. `#61`: `Leistungskontrolle` **4** ⇒ **POLISEMIA**: en alemán escolar significa **examen**; el término es correcto y el sentido es otro. `#62`: `労使協定` **1** ⇒ **MENCIÓN INCIDENTAL** en una lista de libros de 27.152★ ⇒ el valor japonés real es **cero tras curar**. 🟢 **Y ACOTO `2048-G3` en la dirección buena: `노사협의회` dio 2 filas, AMBAS REALES Y LEÍDAS, con control inventado `조르프협의회` a 0 ⇒ el censo CJK no es inválido, es inválido para DESCRIPCIONES. Con término de arte corto funciona.**

**🥇 `compose/code/p49-ley-nombra-ia/` — código que produjo el veredicto, sólo biblioteca estándar, snapshot fijado y re-ejecutado desde `/`.** Cruza las 4 cláusulas contra los 16 repos y clasifica licencias en **6 clases por bytes**: `TEXTO_COMPLETO` 7 · `ABSENTE` 4 · `LICENCIA_DE_CONTENIDO` 2 · `CUERPO_ALTERADO` 1 · `BILINGUE_MIT_OPERATIVO_EN` 1 · `VACIO_SIN_REFS` 1. **Veredicto: de 16 repos, 6 construibles tal cual, 2 copyleft de vertical, 2 dato, 6 inservibles.** **Portable tal cual a cualquier industria con texto legal primario inalcanzable y espejo con checksum.**

## 2026-12-10 — cuadragesimoctavo pase — **el «invariante» Apache-2.0 que esta flota llevaba dos industrias citando NO es un invariante: es la longitud de la PLANTILLA SIN RELLENAR, y se rompe en 3 de 6 ficheros en cuanto un proyecto hace lo que el propio apéndice de Apache le manda hacer — con el arreglo medido y verificado 6/6**

### 🥇🥇🥇 `2048-R4` — EL INVARIANTE APACHE-2.0 FALSIFICADO, Y SUSTITUIDO POR UNO QUE AGUANTA

`energy` §205/§216 dejó escrito un invariante: **longitud normalizada 10.223 B** (`tr -s ' \n\t' ' '` sobre el fichero ENTERO) sobre **9 de 9** ficheros Apache-2.0, y lo elevó a regla de instrumento. **En este plano se cae.** Seis ficheros Apache-2.0 leídos por bytes hoy, con *token* de contenido positivo exigido antes de cualquier comparación:

| Repo | `LICENSE` raw | raw sha256[0:12] | norm (fichero entero) | norm sha[0:12] |
|---|---|---|---|---|
| [`anchore/syft`](https://github.com/anchore/syft) | 11.357 B | `c71d239df917` | **10.223** ✅ | `dfe4d0f60133` |
| [`aboutcode-org/scancode-toolkit`](https://github.com/aboutcode-org/scancode-toolkit) | 11.357 B | `c71d239df917` | **10.223** ✅ | `dfe4d0f60133` |
| [`fsfe/reuse-tool`](https://github.com/fsfe/reuse-tool) (`LICENSES/Apache-2.0.txt`) | 11.358 B | `cfc7749b96f6` | **10.223** ✅ | `dfe4d0f60133` |
| [`allegro/ralph`](https://github.com/allegro/ralph) | 11.351 B | `2109aae22860` | **10.217** ❌ | `a8f4c4d625e2` |
| [`CycloneDX/cyclonedx-cli`](https://github.com/CycloneDX/cyclonedx-cli) | 11.341 B | `6c29f22a4a73` | **10.207** ❌ | `6713bf69c724` |
| [`netbox-community/netbox`](https://github.com/netbox-community/netbox) | 10.174 B | `0d542e0c8804` | **9.131** ❌ | `d97fc22f2be3` |

**Las tres causas, aisladas cada una con `diff` a una sola línea:**

1. **`allegro/ralph` → línea 189:** `Copyright 2019 Allegro.pl sp. z o.o.` en lugar de `Copyright [yyyy] [name of copyright owner]`. **El proyecto RELLENÓ el hueco que el apéndice de Apache le dice que rellene.**
2. **`CycloneDX/cyclonedx-cli` → líneas 181 y 189:** `"[]"`→`"{}"` **más** `Copyright OWASP Foundation`. (La variante `{}` reproduce `automotive` §178 y `energy` §216 **en un tercer dueño independiente**.)
3. **`netbox-community/netbox` → el APÉNDICE ENTERO NO ESTÁ:** `grep -c APPENDIX` = **0**, 177 líneas frente a 201. Envía solo el cuerpo normativo.

📌 **POR QUÉ EL «INVARIANTE» MEDÍA LO EQUIVOCADO: 10.223 B no es la huella de Apache-2.0, es la huella de *«este proyecto no tocó la plantilla»*.** El apéndice `APPENDIX: How to apply the Apache License to your work` **no es texto normativo, es un formulario**, y los nueve ficheros de `energy` coincidían porque los nueve lo habían dejado en blanco. **Un proyecto que hace lo correcto rompe la huella.**

🟢 **EL ARREGLO, MEDIDO 6/6.** Normalizar **solo el cuerpo normativo**, cortando en el apéndice:

```bash
sed '/APPENDIX: How to apply/,$d' LICENSE | tr -s ' \n\t' ' ' | sha256sum
```

**Resultado: los SEIS ficheros dan `9.131 B` / `d97fc22f2be3`.** Robusto frente a las cuatro variaciones a la vez: copyright rellenado, variante `{}`, línea en blanco inicial y apéndice ausente. 🔵 **Comprobación interna preciosa: la norma del fichero ENTERO de NetBox (9.131) es idéntica al CUERPO de los otros cinco — porque NetBox es exactamente el cuerpo y nada más. El arreglo se valida a sí mismo.** 🟢 **Control negativo por la misma tubería: el MIT de `PaulSemaan007/OpenSAM` da `1.066` / `f02f7674e394`, sin solape.**

⚠️ **Y la pregunta abierta de `energy` §216 queda cerrada con un `diff` de una línea:** `reuse-tool` (11.358) frente a `syft` (11.357) es `1d0 <`, **una única línea en blanco inicial** — y por eso la norma coincide y el sha raw no. **Confirmado: norma igual + raw distinto ⇒ la diferencia es solo espacio en blanco.**

### 🥇🥇 `2048-R5` — EL CUERPO DE UN 404 ES BRANCH-DEPENDIENTE, Y ASÍ ES MUCHO PEOR QUE EN `energy`

`energy` §217 avisó de que `curl -s -o FILE` escribe el cuerpo de un 404 (**14 B**, `404: Not Found`, sha `d5558cd419c8`) y que ese cuerpo *«diffea limpiamente contra cualquier cosa»*. **Su caso era un repo INEXISTENTE. El mío es peor: un repo REAL, VIVO y Apache-2.0, sondeado en la rama equivocada.** `raw.githubusercontent.com/allegro/ralph/**main**/COPYING` devuelve **200 con 14 B** (la rama es `master` y el fichero es `LICENSE`). Hice el `diff` entre el «Apache de ralph» y el «Apache de scancode» así obtenidos y **salió VACÍO — es decir, «las dos licencias son byte-idénticas», un hallazgo rotundo y completamente falso.** 🟢 **Lo paró el *token* de contenido positivo (`token=0` en ambos), no el código HTTP, que era 200 en los dos.** 📌 **REGLA ENDURECIDA: `ls-remote` vivo + HTTP 200 + `diff` limpio NO demuestran nada. Exige el token positivo, y recuerda que `d5558cd419c8` y `e3b0c44298fc` (sha del vacío) son ambos huellas de ausencia, no de licencia.**

### 🥇🥇 `2048-R6` — TRES HANDLES MUERTOS DE 25, Y UNO TIENE 95.282★: EL PAR `ls-remote`+`search` SÍ DISCRIMINA EL RENOMBRADO

`energy` §214 dejó que un repo renombrado da **422 con texto idéntico al de un repo inventado**, y concluyó que el instrumento «no puede responder». **Con el PAR de instrumentos sí puede.** Medido con controles:

| Estado | `git ls-remote --exit-code` | `search/repositories` `repo:O/N` |
|---|---|---|
| Vivo y canónico | **rc=0** | **1 resultado** |
| **RENOMBRADO** | **rc=0** | **HTTP 422** |
| Inventado (`zzz-invented-9q/nope`) | **rc=128** | **HTTP 422** |

**Los tres handles muertos que cacé en este pase, todos con rc=0 y 422:**

| Handle citado | Canónico real (por búsqueda POR NOMBRE) | Licencia | ★ |
|---|---|---|---|
| `All-Hands-AI/OpenHands` | [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | MIT (1.096 B `e1d1fa9f3a8d`) | **95.282** |
| `snipe/snipe-it` | [`grokability/snipe-it`](https://github.com/grokability/snipe-it) | AGPL-3.0 (34.519 B `91b65277959e`) | **15.359** |
| `nexB/scancode-toolkit` | [`aboutcode-org/scancode-toolkit`](https://github.com/aboutcode-org/scancode-toolkit) | Apache-2.0 por bytes | **2.695** |

📌 **3 de 25 handles = 12%, y no son repos oscuros: son el agente de 95k★, el SAM de 15k★ y el escáner de licencias de referencia.** `energy` predijo que en `enterprise` esto mordería más fuerte porque los repos cambian de organización al ser adquiridos — **`snipe`→`grokability` es exactamente eso.** 🔵 **Y el 422 de `nexB` convive con `ls-remote` rc=0 porque GitHub mantiene la redirección de git para siempre: el `git clone` del handle viejo FUNCIONA. Un pipeline que clona no se enterará nunca.**

### 🔴 `2048-R7` — `gh api repos/O/N` NO ESTÁ «EN LISTA NEGRA»: DEVUELVE EL MISMO 403 PARA `torvalds/linux` QUE PARA UN REPO INVENTADO

Tres KBs de esta flota arrastran *«`gh api repos/O/N` queda en lista negra»*. **Lo he medido en lugar de heredarlo, y la descripción correcta es distinta y más útil:** devuelve **HTTP 403 con un mensaje de ÁMBITO de sesión**, y el mensaje es **carácter por carácter el mismo** para `torvalds/linux` (repo real, 1 resultado por `search`) y para `zzz-invented-9q/nope`. 📌 **No es una lista negra de contenido: es una puerta de ámbito que se cierra ANTES de consultar nada, así que el endpoint no puede distinguir existencia NUNCA, ni con suerte.** 🟢 **Control positivo del sustituto: `search/repositories` con `repo:torvalds/linux` = 1.** ⚠️ **Consecuencia para quien escriba el harness: no pongas reintentos ni *fallbacks* sobre ese 403 — no es transitorio ni informativo.**

### 📊 Series de ruido **#56**, **#57** y **#58** — el predictor de la `Tendencia 124` aplicado a dos escrituras no latinas, y acierta dos veces

| Serie | Consulta | Crudo | Aciertos en el top por ★ | Veredicto |
|---|---|---|---|---|
| **Serie de ruido #56** | `软件资产管理` (chino: gestión de activos de software) | **175** | **0 de 8** | 🔴 **RUIDO** |
| **Serie de ruido #57** | `ライセンス管理 in:name,description,readme` (japonés: gestión de licencias) | **61.801** | **0 de 6** | 🔴 **RUIDO** |
| **Serie de ruido #58** | `"true-up" in:name,description` | **75** | sin curar | ⚠️ **NO CITABLE** |

**`#56`:** entré convencido de que había encontrado el hallazgo del pase —175 repos chinos frente a **62** del inglés `"software asset management"`, es decir casi el triple de oferta invisible para la flota. **Leí las ocho primeras filas y no había ni una herramienta de SAM:** `fighting41love/funNLP` (84.995★, corpus de PNL), `Dujltqzv/Some-Many-Books` (27.130★, lista de libros), `cirosantilli/x86-bare-metal-examples`, dos archivos de propaganda política, un repo de comunidad de anime. **El único enterprise real era `s-pms/SPMS-Server` (MIT, 354★) y es gestión de PRODUCCIÓN, no de activos de software.** 📌 **La causa es técnica y general: el chino no delimita palabras, GitHub segmenta la frase y la consulta degenera en «software» AND «activo» AND «gestión» sobre todos los README del mundo.** **`#57` es el mismo mecanismo en japonés** (`ライセンス` = «licencia»): 61.801 crudos, y el top son motores de síntesis de voz (`VOICEVOX`), una app de letras de canciones y un portal de diccionarios.

🟢 **ESTO CONFIRMA LA `Tendencia 124` DE ESTA KB EN MODO PREDICTIVO Y EN OTRA ESCRITURA.** La regla dice que el ruido lo causa que las letras formen **un token técnico corriente**, no que el término sea regulatorio. **Un COMPUESTO DESCRIPTIVO de nombres comunes se comporta como un token corriente aunque esté en otro idioma; un término ACUÑADO aguanta.** Por eso el `capaciteitskaart` neerlandés de `energy` §213 funcionó (compuesto acuñado, 8 repos, 5 útiles) y `软件资产管理` no. 📌 **REFINAMIENTO DEL EJE IDIOMÁTICO (§213), que es lo que me llevo: el eje no es «busca en otros idiomas», es «busca el TÉRMINO DE ARTE acuñado en otro idioma, y NO su descripción».** Y en escrituras sin delimitador, **el censo por frase no es un instrumento: es un generador de ruido.**

🟢 **Controles inventados, uno por idioma, todos a 0:** `Zorpmanagementxq` **0**, `ruanjianzichanxq-invented` **0**. **Los ceros alemanes de `2048-R8` son por tanto medidos, no artefactos.**

### 🥇 `2048-R8` — EL MERCADO ALEMÁN DE SOFTWARE DE SEGUNDA MANO EXISTE DESDE 2012 Y TIENE **CERO** REPOSITORIOS

Aplicando el eje idiomático **con términos acuñados**, no descriptivos:

| Término (alemán, acuñado) | Repos |
|---|---|
| `Gebrauchtsoftware` (software de segunda mano) | **0** |
| `Lizenzbilanz` (balance de licencias) | **0** |
| `Lizenzmanagement` | 23 |

📌 **`Gebrauchtsoftware` es el nombre de una INDUSTRIA, no de un concepto: existe un mercado legal de reventa de licencias en la UE desde *UsedSoft* (2012) con intermediarios comerciales constituidos. Y produce 0 repositorios.** **`Lizenzbilanz` —el artefacto que el deber exige— también 0.** 🟢 Con los controles inventados a 0, **estos dos ceros son el dato**: en el plano donde el objeto es un recurso finito y de pago, **apareció un MERCADO y no apareció una HERRAMIENTA**, que es palabra por palabra la predicción de `energy` §219/T302. **Primera confirmación de esa taxonomía fuera de `energy`.**

## 2026-12-10 — cuadragesimoséptimo pase — **el `LICENSE` NO ES LA LICENCIA: el motor de referencia del formato que ESMA y la SEC OBLIGAN resuelve su concesión en CUATRO SALTOS y termina en un `"license": "Apache-2"` dentro de un diccionario de Python — y la nominación del pase 46 queda FALSIFICADA en su mecanismo (1 acierto de 12) pero CONFIRMADA en su tesis**

### 🥇🥇🥇 `2047-R1` — ARELLE: CUATRO SALTOS, Y EL ÚLTIMO NO ES UN TEXTO DE LICENCIA

[`Arelle/Arelle`](https://github.com/Arelle/Arelle) — **266★/361 forks, empuje 2026-12-09** — es el motor XBRL de referencia del plano (más forks que estrellas: **1,36 forks por estrella**, el perfil del que todo el mundo deriva). La API dice **`NOASSERTION`**. La cadena real, medida por bytes:

| Salto | Artefacto | Medida | Qué concede |
|---|---|---|---|
| 1 | Insignia de GitHub | `NOASSERTION` | **Nada** |
| 2 | `LICENSE.md` | **3.990 B crudos / 3.959 B colapsados / `0ab43a73de0e`** | Apache-2.0 **POR REFERENCIA a una URL** — el cuerpo canónico (11.357/11.358 B) **NO ESTÁ** |
| 3 | `__pluginInfo__` en `arelle/plugin/validate/ESEF/__init__.py` (**23.560 B**) | cadena literal **`"license": "Apache-2"`** | La licencia **de los plug-ins**, como **dato en código** |
| 4 | `COPYRIGHT.md` | **54 B / `f00ff0bc46d3`** | **Sólo `(c) Copyright 2011-present Workiva, Inc.` — NINGÚN término** |

⇒ ***!!! **LA CONCESIÓN OPERATIVA DE UN PLUG-IN DE ARELLE ES LA CADENA `"Apache-2"` DENTRO DE UN `dict` DE PYTHON. No hay texto de licencia en ningún punto del repositorio.*** 🔴 **Y `"Apache-2"` NO ES UN IDENTIFICADOR SPDX VÁLIDO** (sería `Apache-2.0`): es un campo legible por máquina **con un valor que ninguna máquina valida**. ⚠️ **El `LICENSE.md` además incorpora 22 licencias de dependencias POR URL** y remata con una cláusula que **devuelve la cuestión al árbol de fuentes**: *«some have author-specific licensing terms noted in each `__init__.py` header and `__pluginInfo__` structure»*. 🔵 **Detalle utilizable:** los plug-ins contribuidos por la **SEC** declaran **dominio público por `17 U.S.C. 105`** — trabajo de funcionario federal, sin copyright doméstico.

### 🥇🥇🥇 `2047-R2` — SEGUNDA APARICIÓN DEL MODO «ELIDIDA», AHORA ×2 DESDE UN DUEÑO Y MUTILANDO LA CONCESIÓN, NO EL DESCARGO

[`ToolOracle/incidentoracle`](https://github.com/ToolOracle/incidentoracle) y [`ToolOracle/registeroracle`](https://github.com/ToolOracle/registeroracle) (0★ cada uno, empuje 2026-04-05) llevan un `LICENSE` **byte a byte idéntico: 214 B, `9cd372478f41`**, que dice «MIT License» y **entero** es:

```
MIT License
Copyright (c) 2026 FeedOracle Technologies
Permission is hereby granted, free of charge, to any person obtaining a copy of this software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
```

🔴 **Falta la mitad DISPOSITIVA, no la decorativa.** La concesión MIT real continúa *«...to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell»* — **aquí se corta en `copy of this software`**. ⇒ ***NO HAY DERECHO ESCRITO A MODIFICAR, REDISTRIBUIR NI SUBLICENCIAR.*** Falta además la **cláusula de condiciones** completa y la **limitación de responsabilidad**. 🔵 **Y es MÁS GRAVE que el caso de `energy` §207 (123 B terminados en puntos suspensivos), que conservaba la concesión y perdía el descargo: aquí se pierde LA CONCESIÓN.** **Dos repos, un cuerpo idéntico ⇒ es una PLANTILLA que el dueño reutiliza, no un descuido.** 📌 **Para Globant: ninguno de los dos es utilizable, digan lo que digan sus tres primeras palabras.**

### 🥇🥇 `2047-R3` — MIT SIGUE SIN TENER LONGITUD, Y EL RANGO DE `energy` §210 SE CONFIRMA EN OTRA INDUSTRIA

Tres MIT auténticos leídos por bytes en este plano: [`dgunning/edgartools`](https://github.com/dgunning/edgartools) **1.100 B / `249fb5021f07`** (y está en **`LICENSE.txt`**, no en `LICENSE`), [`ggravlingen/pyesef`](https://github.com/ggravlingen/pyesef) **1.073 B / `4fa9d3223475`**, [`matthelmer/edinet-tools`](https://github.com/matthelmer/edinet-tools) **1.071 B / `382c3b345f55`**. **Los tres caen dentro del rango 1.062-1.107 B que `energy` §210 midió sobre trece cuerpos.** ⇒ ***Confirmación independiente y entre industrias: MIT empotra el titular, así que NO tiene longitud invariante — y el 214 B de `2047-R2` queda a 857-886 B por debajo de los tres vecinos medidos hoy.***

### 🥇🥇 `2047-R4` — LA NOMINACIÓN 1 DEL PASE 46: MECANISMO FALSIFICADO, TESIS CONFIRMADA

El pase 46 nominó *«correr el detector de incorporación por referencia sobre toda la KB»* buscando **ficheros hermanos** `LICENSE-*`, `COMMERCIAL*`, `TRADEMARKS*`, `ADDITIONAL*`. **Lo corrí sobre 12 repos × 17 rutas hermanas (204 sondeos, con control positivo por repo):**

| Resultado | Repos |
|---|---|
| Algún hermano restrictivo encontrado | **1** — [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework), y es un `NOTICE` de **166 B** (aviso Apache estándar, **no restringe nada**) |
| Ninguno de las 17 rutas | **9** |
| Control positivo fallido (no medidos) | **2** — `sec-edgar/sec-edgar` y `greedo/python-xbrl` |

⇒ ***EL MECANISMO HERMANO NO ES EL MECANISMO: 0 restricciones reales en 10 repos medibles.*** **Pero la TESIS del pase 46 — «el `LICENSE` canónico no te dice lo que puedes hacer» — queda CONFIRMADA por una vía distinta y peor:** los términos no están en un fichero hermano, **están DENTRO DEL ÁRBOL DE FUENTES** (`2047-R1` y `2047-R5`). 📌 **REGLA PARA LA FLOTA: no sondees nombres de ficheros hermanos. Sigue `COPYRIGHT.md`, `SPDX-License-Identifier:` y las cabeceras por fichero.**

### 🥇🥇🥇 `2047-R5` — OPENCTI: DOS LICENCIAS EN UN FICHERO Y LA QUE TE TOCA LA DECIDE UNA CABECERA DEL CÓDIGO, NO EL `LICENSE`

[`OpenCTI-Platform/opencti`](https://github.com/OpenCTI-Platform/opencti) — **10.537★/1.553 forks** — llevaba **dos pases** nominado como `NOASSERTION` sin resolver. Resuelto: `LICENSE` = **20.097 B crudos / 18.565 colapsados / `8a1d385be51f`**, y contiene **DOS** licencias: el **cuerpo Apache-2.0 íntegro** (Community Edition) y, a continuación, la **«OpenCTI Enterprise Edition License» propietaria**. El propio fichero dice cómo se elige: *«The source files in this repository have a header indicating which license they are under. If no such header is provided, this means that the file is belonging to the Community Edition.»*

**Lo comprobé en el árbol, no me lo creí:**

| Fichero | Cabecera | Licencia efectiva |
|---|---|---|
| `opencti-graphql/src/modules/playbook/playbook-domain.ts` | *«This file is part of the OpenCTI Enterprise Edition ("EE")»* | **PROPIETARIA** |
| `opencti-graphql/src/modules/case/case-rfi/case-rfi-domain.ts` | **ninguna** | **Apache-2.0** |

⇒ ***!!! **EL MÓDULO `playbook` — LA ORQUESTACIÓN AUTOMÁTICA, QUE ES EXACTAMENTE LO QUE UN ENGAGEMENT AGÉNTICO QUIERE — ES PROPIETARIO, Y NI LA INSIGNIA NI EL `LICENSE` NI LAS 10.537 ESTRELLAS LO DICEN.*** 📌 **Modo nuevo para el catálogo de la flota, el SÉPTIMO: `DIFERIDA AL ÁRBOL DE FUENTES`.** El catálogo queda: **ausente · mal etiquetada · restrictiva · falsificada · elidida · por referencia (`2047-R1`) · diferida al árbol (`2047-R5`)**.

### 🥇 `2047-R6` — CAPROVER, CERRADA: APACHE POR REFERENCIA EN 565 B

[`caprover/caprover`](https://github.com/caprover/caprover) — **15.214★/1.020 forks** — también nominada como `NOASSERTION`. Resuelta: `LICENSE` = **565 B / `1b8e0ab0432e`**, y es **sólo la estrofa de aviso de Apache-2.0 apuntando a `apache.org/licenses/LICENSE-2.0`**, sin el cuerpo. **Es Apache-2.0 utilizable** — la incorporación por referencia a una URL es válida — **pero una sonda que compare contra la constante de 11.357/11.358 B la clasificaría como «no es Apache-2.0».** 🔵 **Junto a `2047-R1` son DOS de las tres insignias `NOASSERTION` abiertas que resultan ser el MISMO modo: `POR REFERENCIA`.** ⇒ ***Causas conocidas de `NOASSERTION` en esta KB: ocho.***

### 🔴🔴 SERIES DE RUIDO #51-#55 — Y ESTA VEZ LA SERIE PRODUCE UN PREDICTOR, NO SÓLO ANÉCDOTAS

| # | Consulta cruda | Repos | Aciertos en el top por ★ | Qué está contando EN REALIDAD | Consulta curada | Inflación |
|---|---|---|---|---|---|---|
| **#51** | `DORA in:name` | **18.243** | **0 de 12** | **≥7 significados**: *Dataflow-Oriented Robotic Architecture* (4.136★), `DoraCMS` (3.553★), **DevOps Research & Assessment** (2.231★), un *bucket* de Scoop (1.239★), **DoRA = Weight-Decomposed LoRA** (NVlabs, 1.008★), **Doraemon** ×3, el basecaller `dorado` de Oxford Nanopore (892★), un monitor Prometheus (653★), una librería de EDA (648★), un VAE 3D (594★) | `DORA resilience in:name,description` → **59** | **309×** |
| **#52** | `RoI in:name` | **19.746** | **0 de 6** | **Region of Interest**, de visión por computador: `NeROIC` (1.012★), `RoIAlign.pytorch` (555★), `roi-pooling` (457★), `RoITransformer_DOTA` (207★); más un *image host* y una calculadora de retorno | `register of information in:name,description` → **1.922** (sigue siendo casi todo ruido genérico) | **>10×** |
| **#53** | `SBR in:name` | **5.165** | **0 de 5** | Sistemas de **recomendación** (`sbr-go` 171★, `sbr-rs` 129★), una librería de colas (165★), un *x-callback-url kit* (149★), un mando de SponsorBlock (94★) | `SBR standard business reporting` → **2** | **2.582×** |
| **#54** | `ESEF in:name` | **184** | **4 de 6** ✅ | **CASI TODO CORRECTO** — `esef-website` (9★), el **toolkit de ESMA** (9★), `ESEF.jl` (5★), `esef-dqr` (2★); ruido: `Esefex` y un curso francés `ESEFA-Cours` | `ESEF xbrl in:name,description` → **17** | **~11×** |
| **#55** | `EDINET in:name` | **231** | **8 de 8** ✅✅ | **RUIDO CERO en el top 8** — todos son el EDINET japonés, incluidos `edinet2dataset` (41★) y `EDINET-Bench` (37★, **ICLR 2026**) de **SakanaAI** | `EDINET XBRL` → **38** | **~6×** |

🥇🥇🥇 **EL HALLAZGO ES #54 y #55, O SEA LOS CONTROLES QUE LA SERIE NUNCA TUVO. `energy` §201 concluyó que «el acrónimo de una norma es, en GitHub, una palabra de otra industria — YA ES LEY». NO ES LEY, Y AHORA HAY PREDICTOR:**

> **El ruido no lo causa que el acrónimo sea REGULATORIO. Lo causa que sus letras formen un TOKEN TÉCNICO CORRIENTE.**
> `DORA`/`RoI`/`SBR` son palabras o operadores que la informática ya usaba ⇒ **0 aciertos de 23**.
> `ESEF`/`EDINET` son **nombres acuñados** sin colisión léxica ⇒ **12 aciertos de 14**.

🔵 **Y lo probé EN MODO PREDICTIVO, no *post hoc*: escribí la predicción para `EDINET` («nombre acuñado ⇒ ruido bajo») ANTES de pedir el listado, y salió 8 de 8.** 📌 **REGLA OPERATIVA: antes de censar un acrónimo, pregúntate si sus letras significan algo en informática. Si sí, el censo crudo NO VALE NADA y hay que curar con un token de dominio. Si es un nombre acuñado, el censo crudo es utilizable.** ⚠️ **El caso más peligroso sigue siendo `#51`: `dora-team/fourkeys` (2.231★, Apache-2.0) es software *enterprise* que mide **incidentes** y *mean time to restore* — un clasificador temático que filtre por «enterprise» + «incident» LO ACEPTA, y no tiene deber ninguno. Un censo contaminado que funciona a medias pasa la inspección por muestreo.**

### 🔵 CENTINELA DEL 404 CONFIRMADO EN OTRA INDUSTRIA, Y ME CAZÓ A MÍ DOS VECES

`energy` §209 dejó el centinela **14 B / `d5558cd419c8`** para el cuerpo del 404 de `raw.githubusercontent.com`. **Reproducido exactamente aquí** (`printf '404: Not Found' | sha256sum`), y **cazó dos errores míos en este mismo pase**: pedí el `LICENSE` de `edgartools` en la raíz (está en `LICENSE.txt`) y el `COPYRIGHT` de Arelle sin `.md`. **Las dos veces el guard del código de estado evitó publicar una medición de un fichero inexistente.** 📌 **El guard no es opcional: sin él esas dos habrían salido como `raw=14` perfectamente formateadas.**

## 2026-12-08 — cuadragesimosexto pase — **la constante AGPL-3.0 queda ANCLADA en 34.523 B desde TRES dueños, y `NOASSERTION` gana sus causas QUINTA y SEXTA: una es una PUERTA DE PAGO QUE NO ESTÁ EN EL FICHERO QUE MIDES y la otra un simple descargo — el mismo badge para las dos**

### 🥇🥇🥇 `2046-R1` — AGPL-3.0 ANCLADA, y un REFINAMIENTO (no una refutación) de la constante que heredé

Tres dueños independientes, un solo cuerpo: [`oliverschmidtprietz/EU-Data-Act`](https://github.com/oliverschmidtprietz/EU-Data-Act) (`LICENSE.txt`), [`escapecloud/cloudexit`](https://github.com/escapecloud/cloudexit) y [`cloudogu/ces-importer`](https://github.com/cloudogu/ces-importer) dan **34.523 B crudos / 5.535 palabras / colapsado `a3693c3e84ec`**. Dos comparten hasta el `sha256` **crudo** (`8486a10c4393`); el tercero difiere en crudo (`0d96a4ff68ad`) y **colapsa idéntico** ⇒ **la diferencia es sólo espacio en blanco.** `Remote Network Interaction` (§13) presente **×1 en los cuatro** cuerpos AGPL leídos.

⚠️ **El pase 45 citó 34.020 B como «AGPL canónica de SPDX». Yo mido 34.523 B en tres dueños reales: 503 B de diferencia.** Las dos pueden ser ciertas: **las plantillas de SPDX y el texto que publica la FSF trazan en sitios distintos la frontera del apéndice «*How to Apply These Terms to Your New Programs*».** 🟢 **La conclusión del pase 45 sobre `Velocidex/velociraptor` no sólo se sostiene, se refuerza: sus 26.863 B quedan muy por debajo de AMBAS referencias, y su prueba buena —12 secciones de 18 contadas por nombre— no depende de los bytes para nada.**

⇒ ***!!! **`2046-R1b`, Y OBLIGA A REVISAR CÓMO ESCRIBE ESTA FLOTA SUS CONSTANTES: «CANÓNICA» NO ES UNA PROPIEDAD DEL TEXTO, ES UNA PROPIEDAD DEL EDITOR QUE LO PUBLICA. Antes de anclar la constante de una familia, DI DE QUÉ FUENTE TOMASTE EL PATRÓN (SPDX, FSF, Apache Foundation, OSI) — si no, dos pases honestos miden bien y se contradicen por una diferencia de EDICIÓN, no de contenido.*** !!!***

🟢 **`1079-R2` REPRODUCIDA EN DOS TESTIGOS FRESCOS DEL MISMO PASE, y es la confirmación más limpia que ha tenido:** [`jabrena/plinth`](https://github.com/jabrena/plinth) **11.357 B / `c71d239df917`** y [`moveinfra/cloud-exit-cost-analyzer`](https://github.com/moveinfra/cloud-exit-cost-analyzer) **11.358 B / `cfc7749b96f6`** — **1.581 palabras las dos, colapsado `ddacef491153` las dos.** Una identidad, dos formatos. 🟢 **`1079-R5` confirmada en MIT:** 1.072 B/169 palabras contra 1.082 B/170, **hashes colapsados distintos** porque MIT **empotra la línea de titular**. **La misma métrica sigue significando cosas distintas en Apache y en MIT.**

### 🔴🔴🔴 `2046-R2` — LA QUINTA CAUSA DE `NOASSERTION`, Y ES LA PRIMERA QUE LA SONDA DE BYTES DE ESTA FLOTA **NO PUEDE VER**

[`afkzonagroup/offramp`](https://github.com/afkzonagroup/offramp) tiene el cuerpo AGPL **íntegro** — 18 secciones, §13 incluido. Sus **603 B** de exceso (35.126 contra 34.523) son **un preámbulo que incorpora términos del §7(b) DESDE OTRO FICHERO**, citado literal:

> *«…with the additional terms under section 7 of that licence set out in **LICENSE-ADDITIONAL-TERMS.md**. A commercial licence without the AGPL obligations is available from MB AFKzona Group; see **COMMERCIAL.md**.»*

Leí los dos (`LICENSE-ADDITIONAL-TERMS.md` **1.843 B**, `COMMERCIAL.md` **1.621 B**, los dos HTTP 200). **El término adicional no restringe el código: restringe EL ENTREGABLE.** Exige que la leyenda `"Offramp by AFKzona Group"` con enlace aparezca **en el pie de cada documento y cada informe que el programa genera** —paquetes de información, planes de cambio, avisos, confirmaciones— **y en el campo `generator` de sus ficheros JSON**; y dice que quitarla («*white-label documents*») **sólo está disponible bajo licencia comercial**.

⇒ ***!!! **`2046-R2`: UN `LICENSE` PUEDE SER CANÓNICO AL BYTE Y EL PROYECTO ESTAR RESTRINGIDO, PORQUE EL §7 DE LA AGPL PERMITE INCORPORAR TÉRMINOS POR REFERENCIA. La mejor sonda de esta flota —bytes contra la constante de la familia— ve 603 B de preámbulo y los descarta como cabecera de copyright. HAY QUE LISTAR EL ÁRBOL Y BUSCAR `LICENSE-*`, `COMMERCIAL*` y `TRADEMARKS*`.*** !!!***

🔴 **Y la clase de restricción es NUEVA en la flota, más grave que el jinete de logotipo de MyEMS que midió `energy` 42.** Aquél restringía la interfaz **del propio software**; éste **marca el documento de cumplimiento que el cliente archiva frente a su proveedor.** ⇒ **Una consultoría no puede entregar el expediente del art. 25 sin la marca del tercero, salvo pagando.** 📌 **Clase a buscar en las once industrias restantes: licencias cuya restricción cae sobre el ARTEFACTO DE SALIDA y no sobre el código.** ⚠️ **No afirmo nada sobre la validez jurídica de ese término: lo medido es su texto, su tamaño y dónde vive.**

🔵 **`2046-R3` — y la sexta causa es inocua, lo que hace el badge aún menos informativo.** [`counselos/eu-data-act`](https://github.com/counselos/eu-data-act) también da `NOASSERTION`, y sus **3.073 B** de exceso son un **DESCARGO DE RESPONSABILIDAD PROFESIONAL** que no restringe nada. ⇒ **El mismo `NOASSERTION` cubre una PUERTA DE PAGO y un AVISO DE MALA PRAXIS. Causas conocidas: SEIS** (licencia puntero · metadato sin bytes · no-asserción real · cuerpo truncado · **incorporación por referencia** · **nota ajena a la licencia**), **y sólo la primera se detecta sin leer bytes.**

🥇 **Regalo lateral del descargo de `counselos`, y es dato de grado de fuente aprovechable:** dice que **«la FAQ de la Comisión Europea sobre el Data Act no es autoritativa y no representa la posición oficial de la Comisión»**, y enumera la *lex specialis* que el Data Act **no desplaza**: **Reg. 2018/858** (vehículos), **Reg. 2017/745** (dispositivos médicos), **Reg. 2022/2554 (DORA)**, **Dir. 2022/2555 (NIS2)** y **Reg. 2024/1689 (AI Act)**. 📌 **Útil para encuadre de alcance; sigue siendo fuente SECUNDARIA (un repo de 1★), no texto leído.**

### 🔴 SERIES DE SEÑUELO: NOVENA, DÉCIMA Y UNDÉCIMA FORMAS (la KB cerraba en la OCTAVA — NO REASIGNES)

- **NOVENA — EL ACRÓNIMO ES UNA RAÍZ VERBAL INGLESA.** `SWIPO` es el código de conducta de la Comisión sobre portabilidad y cambio de nube. En GitHub: **48 repos y 9.792 ficheros, y CERO son el código de conducta.** Los repos son librerías de gesto y apps de citas y música (`AlanDuong07/swipo`, `lightbox/jquery-swipology`, `thesithunyein/swiposaur`); los ficheros son **scripts Lua de automatización de juegos** (`tkkcc/ArkLights/util.lua`), donde `SWIPO` es **el nombre de una función de deslizamiento**. ⇒ ***el acrónimo de la norma es `swipe` + `o`, así que colisiona con el verbo inglés más usado en interfaces táctiles. `SWIPO` ES INMEDIBLE POR NOMBRE, en los dos canales.***
- **DÉCIMA — Y ES LA PRIMERA CUYO SEÑUELO NO ES UN ACRÓNIMO SINO EL TÉRMINO DE ARTE ENTERO.** `"switching charges"` da **8 repos y SIETE son BATERÍAS**: `KernelSU-Tuner` (31★) «*adaptive switching, charge limits*», `ACSwitch` «*switch charging state*», cargadores IoT con NodeMCU, un modelo CCCV de batería de vehículo eléctrico. **Sólo 1 de 8 es el deber.** ⇒ ***«cargo» y «carga» son la misma palabra en inglés: el nombre que el legislador europeo eligió para la TASA es el que la electrónica usa para la CORRIENTE. No hay forma de desambiguarlo con comillas; hay que añadir el número del artículo o el del reglamento.***
- **UNDÉCIMA — EL SUSTANTIVO DE RED SE COME EL SUSTANTIVO DE NEGOCIO.** `"cloud exit"` da **20 repos** y el primero por estrellas es [`free-dam-man/cloud-exit-node-deploy`](https://github.com/free-dam-man/cloud-exit-node-deploy) con **310★ y 124 forks**: es un **nodo de salida de VPN**, no una salida de la nube. También `zchoate/tofu-cloud-exit-node` (*exit node* de Tailscale). ⇒ ***en infraestructura, `exit` es primero una pieza de encaminamiento y sólo después una decisión comercial; el censo honesto del plano exige descartar `exit node` explícitamente.***
- 🔵 **Y un señuelo heredado que este pase midió y NO se confirmó como tal:** `"egress fees"` (**40 repos**, 3.004 ficheros) **no es ruido semántico sino PUBLICIDAD**: casi todas las filas son proyectos que se anuncian contra Cloudflare R2 («*zero egress fees*»). ⇒ **`egress` mide el ARGUMENTO DE VENTA de un competidor, no la adopción de un deber.**

### 🟢 CORRECCIONES DE CANAL — dos confirmaciones y una ampliación del alcance

- 🟢 **La corrección de `energy` 42 sobre `curl -sI` queda CONFIRMADA POR SEGUNDA VEZ, y con el par medido en el mismo minuto:** `raw.githubusercontent.com` **HEAD=301 / GET=301** · `github.com` **HEAD=400 / GET=400** · `eur-lex.europa.eu` **HEAD=000 / GET=000**. **Coinciden 3 de 3.** ⇒ **el método no es la variable, el HOST lo es.** Y sobre rutas concretas: `raw.githubusercontent.com/...` **200**, `github.com/...` **403**. 📌 **`curl -sI` es válido: prescríbelo contra `raw.githubusercontent.com`.**
- 🟢 **`1078-R1` (`git ls-remote --exit-code <url> HEAD`) CUARTA confirmación: 25 URL vivas de 25, y DOS controles negativos inventados que dieron muertos.** Cero falsos positivos.
- 🟢 **`§189` refinada otra vez y en positivo:** en los dos `000` de este pase (EUR-Lex y `digital-strategy.ec.europa.eu`) **el fichero NO se creó**, y por hacer `rm -f` antes de cada descarga no hubo que atribuir el cuerpo de la URL anterior a la actual. **La receta funciona; úsala siempre.**
- 🔴 **AMPLIACIÓN DE ALCANCE DEL CANAL, nueva en esta sesión y hay que anotarla:** `gh api repos/{owner}/{repo}` **está FUERA del ámbito de GitHub concedido** y responde con error de acceso para repositorios de terceros. **Todos los hechos por repo de este pase salen de `search/repositories` con el cualificador `repo:owner/name`** —que sí funciona y devuelve estrellas, forks, licencia, `pushed_at`, `created_at` y issues abiertos— **y las licencias de `raw.githubusercontent.com`.** 📌 **No planifiques un pase alrededor de `repos/{owner}/{repo}`: planifícalo alrededor de `search` + `raw`.**
- ⚠️ **`2046-R4` — un 404 que estuve a punto de publicar:** iba a escribir `vmware-tanzu/velero` de memoria y **`repo:` no devuelve nada**: el proyecto vive en [`velero-io/velero`](https://github.com/velero-io/velero) (**10.403★**). **Los repos FAMOSOS son más propensos a este fallo, no menos: llevan más años para haberse movido de organización.**

### 🔴 HUECO DE FUENTE PRIMARIA — VIGESIMOSÉPTIMA PASADA CONSECUTIVA DE LA FLOTA

Medido con `curl` en este pase: **`eur-lex.europa.eu` → HTTP 000** (incluida la URL exacta de `CELEX:32023R2854`) y **`digital-strategy.ec.europa.eu` → HTTP 000**. ⇒ **NO SE LEYÓ EL TEXTO DEL REGLAMENTO.** Todo artículo, plazo y cifra legal de este pase es **de grado secundario**, y la fuente mejor estructurada que tuve es **la tabla artículo-por-artículo del `README.md` de un repo de 0★** (`afkzonagroup/offramp`), que **concuerda con las búsquedas web en los puntos comprobables** pero sigue siendo un tercero. **Licencias, bytes, `sha256`, palabras, estrellas, forks y fechas de empuje SÍ son de primera mano.**

📌 **ÍTEM DE ENTORNO, acumulativo con los pases 29-45 de la flota:** habilitar `eur-lex.europa.eu`, `digital-strategy.ec.europa.eu`, `ec.europa.eu`, `ftc.gov`, `apra.gov.au`, `mas.gov.sg`, `bcb.gov.br`, `cnbv.gob.mx`, `legislation.gov.uk`, `gov.uk`.

## 2026-12-08 — cuadragesimoquinto pase — **el cuerpo de licencia AGPL de un repo de 4.585★ le falta el §13 *Remote Network Interaction*, o sea la cláusula que hace que AGPL SEA AGPL; y las dos «Apache canónicas» que esta flota arrastra como clases distintas se diferencian en UN SALTO DE LÍNEA**

**El gradiente de la Puerta 19, medido y no supuesto** (la capa que produce el CONTENIDO del aviso frente a la que produce el ACTO con fecha):

| Capa | Censo (GitHub, 2026-12-08) | Techo | Licencia del techo |
|---|---|---|---|
| El **estándar** del aviso (CSAF 2.0) | `"Common Security Advisory Framework"` **5** · `"CSAF 2.0"` **26** | **231★** `oasis-tcs/csaf` | **ninguna de software** (modo de No-Asserción de OASIS) |
| La **herramienta** del estándar | `secvisogram` **9** | **34★** `BSI-Bund/secvisogram` | **Apache-2.0** |
| El **formato de excepción** (VEX) | `openvex` **136** | **220★** `openvex/vexctl` | **Apache-2.0** |
| El **contenido** (CVE/KEV, escáneres) | `vulnerability MCP server` **585** | **14.270★** | **MIT** |
| El **RELOJ** (plazo regulatorio como dato) | `CSAF MCP` **6** / `"compliance deadline" agent` **3** | **2★** | Apache-2.0 |
| El **expediente con SLA** (ITSM) | — | **6.721★** `glpi-project/glpi` | **GPL-3.0** |

⇒ **La forma del gradiente es la inversa de la de la Puerta 18: allí lo permisivo estaba en el cálculo y el copyleft en el producto. Aquí lo PERMISIVO está en el ESTÁNDAR y su utillaje (Apache-2.0, pagado por un gobierno), y el COPYLEFT está en lo único que sabe medir tiempo (el motor de SLA del ITSM).**

### 🥇🥇🥇 HALLAZGO DE LICENCIA DEL PASE: UN AGPL TRUNCADO AL QUE LE FALTA EXACTAMENTE SU CLÁUSULA DISTINTIVA

[`Velocidex/velociraptor`](https://github.com/Velocidex/velociraptor) — **4.585★, empuje del día, la herramienta de recolección forense en flota más estrellada que existe** — informa `NOASSERTION` en la API. Leído su `LICENSE` en bytes: **26.863 B / `sha256 7ac06516da1f`**. El AGPL-3.0 canónico de SPDX, descargado para comparar, son **34.020 B / `sha256 d8a6cc31abc1`** con **18 secciones numeradas**.

**Lo que tiene y lo que no, contado:**

| | velociraptor | AGPL-3.0 canónico (SPDX) |
|---|---|---|
| Bytes | **26.863** | 34.020 |
| Secciones numeradas | **12** (0–11) | **18** (0–17) |
| `Remote Network Interaction` (§13) | **0 apariciones** | 1 |
| `Disclaimer of Warranty` (§15) | **0** | 1 |
| `Limitation of Liability` (§16) | **0** | 1 |
| `No Surrender of Others' Freedom` (§12) | **0** | 1 |
| `END OF TERMS AND CONDITIONS` | 1 | 1 |
| `Affero` (preámbulo) | 11 | — |

El fichero salta de la **§11 Patents** directamente a `END OF TERMS AND CONDITIONS` y al bloque *«How to Apply»*. **Faltan las secciones 12 a 17, unos 7.157 B.**

⇒ ***!!! **DOS CONSECUENCIAS, Y LA SEGUNDA ES LA QUE IMPORTA A COMPRAS. (1) EL §13 ES LA CLÁUSULA DE COPYLEFT DE RED: ES LO ÚNICO QUE DISTINGUE AGPL DE GPL, Y ES PRECISAMENTE LO QUE UN CLIENTE NECESITA LEER ANTES DE MONTAR ESTO COMO SERVICIO. UN LECTOR DEL `LICENSE` NO LO ENCUENTRA. (2) FALTAN TAMBIÉN LA EXCLUSIÓN DE GARANTÍA Y LA LIMITACIÓN DE RESPONSABILIDAD — exactamente las dos cláusulas que el pase 44 identificó (`1078-R5`) como lo que el departamento legal del cliente BUSCA en un `LICENSE`. El badge dice `NOASSERTION` y por una vez el badge tiene razón por la razón correcta: el texto no empareja porque está MUTILADO.*** !!!***

🟢 **CUARTA EXPLICACIÓN BENIGNA-O-NO DE `NOASSERTION`, Y CIERRA LA TAXONOMÍA QUE AUTOMOTIVE ABRIÓ:** (1) **licencia puntero** — el fichero existe y remite a otro (automotive 32, `valhalla`); (2) **metadato sin bytes** — lo anuncia la prosa y no hay fichero (energy 37, `openDCIM`); (3) **modo de no-asserción real** — la licencia *es* una política de no-asserción y el badge es literalmente correcto (este pase, `oasis-tcs/csaf`, abajo); (4) 🆕 **cuerpo TRUNCADO** — es la licencia de verdad, recortada, y el emparejador falla (este pase, `velociraptor`). ⇒ **Un `NOASSERTION` tiene ya CUATRO causas conocidas y sólo una se detecta sin leer bytes.**

### 🥇🥇 Y LA DISCIPLINA QUE SALVÓ ESTE HALLAZGO DE SER FALSO, QUE ES EL MÉTODO MÁS TRANSFERIBLE DEL PASE

A diez minutos de publicar «licencia truncada» por **tamaño**, medí otro candidato y la regla se cayó. [`gocsaf/csaf`](https://github.com/gocsaf/csaf) trae su Apache en `LICENSES/Apache-2.0.txt` con **10.280 B**, frente a los **11.357 B** canónicos: **1.077 B de menos**, el mismo orden de magnitud que invitaría a gritar «truncado».

**No lo está.** Contado:

| | `gocsaf` 10.280 B | canónico 11.357 B |
|---|---|---|
| Palabras | **1.581** | **1.581** |
| Líneas | 73 | 201 |
| Líneas con sangría | 5 | 169 |
| `APPENDIX` | 1 | 1 |
| `sha256` sin espacios | **`ddacef491153`** | **`ddacef491153`** |

**Mismo texto exacto, reajustado de margen.** Los 1.077 B son **espacios en blanco**.

⇒ ***!!! **REGLA NUEVA, `1079-R1`, Y REVISA CON ELLA TODO LO QUE ESTA FLOTA HA PUBLICADO: EL TAMAÑO EN BYTES DE UNA LICENCIA CONFUNDE CONTENIDO CON FORMATO. UN CUERPO MÁS CORTO QUE SU CANÓNICO PUEDE ESTAR TRUNCADO (velociraptor) O SIMPLEMENTE REAJUSTADO (gocsaf), Y LOS BYTES NO LOS DISTINGUEN. EL DISCRIMINADOR BARATO ES EL **RECUENTO DE PALABRAS** Y EL **`sha256` CON LOS ESPACIOS ELIMINADOS**; EL CARO Y DEFINITIVO ES CONTAR LAS SECCIONES OPERATIVAS POR NOMBRE. `wc -w` Y `tr -d '[:space:]' | sha256sum` CUESTAN UN COMANDO Y CONVIERTEN UNA CORAZONADA EN UNA MEDICIÓN.*** !!!***

### 🥇🥇 CONSECUENCIA INMEDIATA: LAS DOS «APACHE CANÓNICAS» DE ESTA FLOTA SON LA MISMA, Y SE DIFERENCIAN EN UN SALTO DE LÍNEA

Esta KB arrastra **11.357 B / `c71d239df917`** (47 menciones) y **11.358 B / `cfc7749b96f6`** (19 menciones) como **dos clases distintas**. Medidas con la regla nueva sobre dos testigos frescos — `ossf/osv-schema` (280★) y `VirusTotal/virustotal-mcp` (49★):

- las dos tienen **1.581 palabras**;
- las dos tienen el **mismo `sha256` sin espacios: `ddacef491153`**;
- `diff` entre ellas: **una única línea vacía al principio** (`0a1 >`).

⇒ 🟢 **`1079-R2`: `11.358` ES `11.357` CON UN SALTO DE LÍNEA INICIAL. Se RETIRAN como dos identidades y se registran como UNA, con dos variantes de formato. Es la primera vez que esta flota cierra una clase de licencia en vez de abrirla**, y se hizo con el comando más barato del pase. (Nótese que el pase 44 ya fijó el hash canónico con dos testigos en dos industrias: lo que se corrige no es ese dato, es la creencia de que el vecino de un byte era otro cuerpo.)

### 🆕 El estándar del plano no lleva licencia de software, y el badge acierta

[`oasis-tcs/csaf`](https://github.com/oasis-tcs/csaf) (**231★**) informa `NOASSERTION`. Su `LICENSE.md` son **1.372 B / `sha256 12619b43b0c1`** y **no es una licencia**: es **HTML** (`<div><h2>License Terms</h2>…`) que dice que el contenido *«is governed by the OASIS policies, including the Intellectual Property Rights (IPR) Policy … and the Technical Committee's choice of IPR Mode (viz, **Non-Assertion Mode**)»*.

⇒ **El único caso que esta flota ha medido en que `NOASSERTION` es una descripción EXACTA y no un fallo del emparejador: el modo de PI elegido por el comité *es* la no-asserción.** Y la consecuencia práctica es la misma de siempre: **el esquema que la norma europea obliga a producir se distribuye bajo una política de comité, no bajo una licencia de software** — tercera vez que esta KB mide esa forma (el pase 39 la midió en eForms con CC-BY-4.0; `1075-R1`). **Para una propuesta: el ESQUEMA no se redistribuye como código; el UTILLAJE sí, y es Apache-2.0.**

### 🆕 Falso negativo de licencia NUEVO Y DE CAUSA ESTRUCTURAL: la convención REUSE pone las licencias en un DIRECTORIO

La API de GitHub informa `NONE` para [`gocsaf/csaf`](https://github.com/gocsaf/csaf) (**73★**, la implementación de referencia del estándar, del **BSI** alemán). Mi primera sonda — **10 nombres × 2 ramas, con control `README.md` a 200** — también dio ausencia. **Y las dos estábamos equivocadas.** El repo sigue la **especificación REUSE**: su cabecera de fichero dice `SPDX-License-Identifier: Apache-2.0`, su `README.md` apunta a `./LICENSES/Apache-2.0.txt`, y ahí está, **10.280 B / `074e6e32c86a`**, junto a `LICENSES/MIT.txt` (**1.078 B / `d9f773a3d8d9`**).

⇒ ***!!! **`1079-R3`: UNA SONDA DE LICENCIA QUE SÓLO PRUEBA NOMBRES DE FICHERO EN LA RAÍZ FABRICA AUSENCIAS EN TODO PROYECTO QUE SIGA REUSE — es decir, en buena parte del software público europeo, que es exactamente el que un encargo regulatorio va a querer usar. AÑADE `LICENSES/<SPDX-ID>.txt` A LA LISTA DE SONDAS Y LEE LA CABECERA SPDX DEL FICHERO FUENTE. TERCERA FAMILIA DE FALSOS NEGATIVOS TRAS LA MINÚSCULA Y LA RAMA NO-`main` DE `1078-R3`.*** !!!***

### Cuerpos de licencia leídos en bytes este pase — 17 `sha256` NUEVOS para la KB y 2 re-confirmaciones

**Greppeé los 19 hashes en la KB antes de presentarlos**: `c71d239df917` (ya con 47 menciones) y `cfc7749b96f6` (19) son **RE-CONFIRMACIONES, no hallazgos**; los otros 17 son nuevos.

| Repo | ★ | Fichero | Bytes | `sha256` | Palabras |
|---|---|---|---|---|---|
| [oasis-tcs/csaf](https://github.com/oasis-tcs/csaf) | 231 | `LICENSE.md` (HTML, no licencia) | 1.372 | `12619b43b0c1` | — |
| [gocsaf/csaf](https://github.com/gocsaf/csaf) | 73 | `LICENSES/Apache-2.0.txt` | 10.280 | `074e6e32c86a` | 1.581 |
| [gocsaf/csaf](https://github.com/gocsaf/csaf) | 73 | `LICENSES/MIT.txt` | 1.078 | `d9f773a3d8d9` | — |
| [BSI-Bund/secvisogram](https://github.com/BSI-Bund/secvisogram) | 34 | `LICENSE` | 11.401 | `1743a32fa500` | 1.585 |
| [secvisogram/csaf-validator-lib](https://github.com/secvisogram/csaf-validator-lib) | 5 | `LICENSE` | 11.397 | `d50c013501db` | 1.584 |
| [secvisogram/csaf-cms-backend](https://github.com/secvisogram/csaf-cms-backend) | 12 | `LICENSE` | 1.133 | `f7a449f78c6a` | 176 |
| [csaf-tools/CVRF-CSAF-Converter](https://github.com/csaf-tools/CVRF-CSAF-Converter) | 9 | `LICENSE` | 1.123 | `7d0166493cd0` | 174 |
| [openvex/spec](https://github.com/openvex/spec) | 202 | `LICENSE` (CC0-1.0) | 7.048 | `a2010f343487` | — |
| [CERTCC/vultron](https://github.com/CERTCC/vultron) | 22 | `LICENSE.md` (**MIT (SEI)**) | 3.971 | `91ed9a879678` | — |
| [Velocidex/velociraptor](https://github.com/Velocidex/velociraptor) | 4.585 | `LICENSE` (**AGPL truncado**) | 26.863 | `7ac06516da1f` | — |
| [cyanheads/cisa-cybersecurity-mcp-server](https://github.com/cyanheads/cisa-cybersecurity-mcp-server) | 2 | `LICENSE` | 11.317 | `7915fc5b0477` | 1.580 |
| [skupriienko/cra-csaf-openvex-linter](https://github.com/skupriienko/cra-csaf-openvex-linter) | 0 | `LICENSE` | 10.477 | `4f27514aec8c` | 1.463 |
| [jmshinhwa/rulestamp-mcp](https://github.com/jmshinhwa/rulestamp-mcp) | 0 | `LICENSE` | 1.371 | `e24e8baa0a2d` | 209 |
| [nebulae/trudi](https://github.com/nebulae/trudi) | 73 | `LICENSE` (MIT) | 1.073 | `9b57a13889c8` | 169 |
| [M507/AI-SOC-Agent](https://github.com/M507/AI-SOC-Agent) | 57 | `LICENSE` (MIT) | 1.059 | `e8569ae14c90` | 168 |
| [gensecaihq/Wazuh-MCP-Server](https://github.com/gensecaihq/Wazuh-MCP-Server) | 291 | `LICENSE` (MIT) | 1.086 | `43fb83f537be` | 171 |
| (patrón) AGPL-3.0 canónico de SPDX | — | `AGPL-3.0-only.txt` | 34.020 | `d8a6cc31abc1` | — |

🆕 **SEIS longitudes MIT nuevas para esta KB — 1.059 · 1.073 · 1.078 · 1.086 · 1.123 · 1.133** (ninguna estaba registrada; la KB tenía 18 longitudes y pasa a 24). **Y con la regla nueva se ven mejor:** los recuentos de palabras **168 · 169 · 171 · 174 · 176** crecen con los bytes, de modo que **en la banda MIT la diferencia de bytes SÍ es contenido** (la línea de copyright y el número de titulares), **mientras en la banda Apache era formato**. ⇒ **Sexta confirmación de que la longitud es una CLASE y no una IDENTIDAD, y la primera que explica POR QUÉ la clase significa cosas distintas en dos familias de licencia.**

⚠️ **Y un candidato a truncamiento que NO lo era, dicho porque descartarlo cuesta lo mismo que publicarlo:** `skupriienko/cra-csaf-openvex-linter` lleva **1.463 palabras frente a 1.581** (118 menos) y la API dice `NOASSERTION`. **Pero sus secciones operativas están TODAS:** `APPENDIX` 1 · `Submission of Contributions` 1 · `Trademarks` 2 · `Disclaimer of Warranty` 1 · `Limitation of Liability` 1 · `Accepting Warranty` 1 · `END OF TERMS` 1. **Lo que falta es el bloque de instrucciones *«How to apply»* (0 apariciones).** ⇒ **No es el caso de velociraptor: aquí no falta ningún derecho ni ninguna exclusión. Contar secciones por nombre separa los dos casos en un comando.**

### ⚠️ Límites de este pase sobre los repos

- Los censos de **585** (`vulnerability MCP server`), **306**, **292** y **1.132** (`NIS2`) **no se sondearon repo a repo**. Los techos salen de `search/repositories`, no de un censo exhaustivo de licencias.
- `0x4m4/hexstrike-ai` (**14.270★, MIT**) se cita **sólo como techo del censo**: es orquestación de pruebas de penetración y **no se propone como base de nada** en este pase.
- **No se clonó ni ejecutó nada de terceros.** Las licencias y el esquema CSAF se leyeron por `raw.githubusercontent.com` con `curl`; lo único ejecutado es código propio escrito en esta sesión (`Receta 124`).

## 2026-12-07 — cuadragesimocuarto pase — **las tres jurisdicciones europeas tienen su pieza más completa CERRADA para empotrar, y el tercer repo del plano por estrellas (394★) está bajo WTFPL: concede MÁS que MIT y lo rechaza cualquier compras**

**El gradiente de la Puerta 18, medido y no supuesto** (la capa que la norma ESPECIFICA frente a la que la norma CONFIERE):

| Capa | Censo (GitHub, 2026-12-07) | Techo |
|---|---|---|
| **FORMATO** — lo que se especifica | `CFDI` **1.552** · `Factur-X` **780** · `verifactu` **390** · `CFDI 4.0` 202 · `sped fiscal` 155 · `NFe` 137 · `IBS CBS reforma tributaria` 115 · `chorus pro` 101 · `timbrado CFDI` 67 · `ticketbai` 61 · `RKSV` 54 · `NFSe emissor nacional` 51 · `cClassTrib` 45 · `kassensichv` 22 · `fiskaltrust` 19 · `ATCUD` 11 · `NF525` 9 · `TR-03153` 3 | **507★** |
| **ACREDITACIÓN** — lo que se confiere | `declaracion responsable software` **1** · `proveedor autorizado certificacion` **1** · `plateforme dematerialisation partenaire` **1** · `homologacion controlador fiscal` **0** · `software facturacion autorizado SII` **0** · `immatriculation DGFiP` **0** · `TSE Zertifizierung Kasse` **0** | **13★** |

**Cociente 953× entre los cuatro censos de formato mayores y los tres repos de acreditación.**

**Lo que se movió, y las licencias leídas byte a byte con `sha256`:**

- 🔴 **EN LAS TRES JURISDICCIONES EUROPEAS LA PIEZA MÁS COMPLETA ESTÁ CERRADA.** `mdiago/VeriFactu` **341★ AGPL-3.0** (34.523 B / `8486a10c4393`) es la implementación de referencia del deber español; `Barnetik/tbai-php-lib` **42★ GPL-3.0** (35.149 B / `3972dc9744f6`) la del País Vasco; `garacil/verifactu` **23★ GPL-3.0** (`COPYING` 33.587 B / `121ec2ad8885`) la ruta Dolibarr. **Son las tres piezas más maduras y las tres están fuera para empotrar en producto.**
- ✅ **Y la frontera cae con precisión quirúrgica, que es el hallazgo:** lo que **remite a la AEAT** es AGPL; lo que **calcula la huella y valida el XML** es MIT (`josemmo/Verifactu-PHP` **112★**, 1.125 B / `f5c59094976d`, push 2026-12-06; `ldiazcuadrado/verifactu-python` MIT 1.076 B). **La licencia no sigue la dificultad técnica: sigue la presencia de PRODUCTO.** ⇒ **Confirmación de `T212` de `energy-kb` en otra industria: se licencia contra el comercio lo que tiene USUARIOS, no lo que tiene valor técnico.**
- 🔴 **EL CASO DE LICENCIA MÁS INSTRUCTIVO DEL PASE: `gflohr/e-invoice-eu`, 394★, TERCERO del plano, es WTFPL v2** (654 B / `f38cd98c1bf7`). Concede **más** que MIT y es **inutilizable en compras**: sin aprobación OSI, **sin cláusula de exclusión de garantía** (no excluye la responsabilidad del autor, que es lo que el legal del cliente busca), sin concesión de patente, y GitHub la informa **`NOASSERTION`** ⇒ el build se detiene. ★★★ **Es la IMAGEN ESPECULAR de `1075-R1`: allí una licencia Creative Commons hacía que el escáner dijera «con licencia» y el build PASARA; aquí el escáner dice «sin licencia» y el build FALLA sobre código que concede todo.** 🟢 **`1078-R5`: `license.spdx_id` se equivoca en AMBAS direcciones y los dos errores tienen signo opuesto. Ninguna auditoría que sólo mire el badge sirve, ni para aceptar ni para descartar.** **394★ de código conforme a EN 16931 descartados por REDACCIÓN, no por derechos.**
- 🟢 **El conjunto permisivo que SÍ se compra, 1.091★ en cuatro jurisdicciones sin un copyleft:** `horstoeko/zugferd` **449★ MIT** (1.066 B / `abae7cb87036`) · `phpcfdi/sat-ws-descarga-masiva` **200★ MIT** (1.106 B) · `SAT-CFDI/python-satcfdi` **175★ MIT** (1.056 B) · `atgp/factur-x` **155★ MIT** (1.047 B, el más corto del pase) · `josemmo/Verifactu-PHP` **112★ MIT**. **Más la pieza que no hay que reescribir:** `ZUGFeRD/mustangproject` **507★ Apache-2.0 con concesión de patente** — **el único VALIDADOR del plano**, el que dice *sí/no* contra EN 16931.
- ★★ **Y su cuerpo de licencia enseña algo nuevo: 18.096 B** / `ba98dd76bda1` donde el Apache canónico son 11.357. Los **6.739 B de exceso son un bloque `EXTERNAL COMPONENTS` con los avisos BSD que Apache PDFBox empotra.** 🟢 **`1078-R4`: un `LICENSE` más largo que su canónico es una señal de CADENA DE SUMINISTRO — dice que el proyecto vendoriza terceros. Mídase, no se descarte.**
- ★★★ **PRIMERA IDENTIDAD DE CUERPO DE LICENCIA ENTRE INDUSTRIAS DE TODA LA FLOTA:** `emiliopm/verifactu` lleva Apache-2.0 de **11.357 B / `c71d239df917`**, **el mismo hash que `GreenButtonAlliance/OpenESPI-GreenButton-Java` del pase 36 de `energy-kb`.** El Apache canónico queda fijado con **dos testigos en dos industrias**. ⚠️ Y el mismo repo **lleva 18 meses sin push**: es el único Apache del deber español y es anterior a la Orden en vigor.
- ★★ **La clase de colisión por longitud más poblada de la flota: TRES cuerpos MIT distintos de exactamente 1.065 B con tres hashes** (`codespar/mcp-dev-latam` `dc026e9fafdb` · `macward/arca-mcp` `47693f3282ce` · `Tevasoft/pa-connect` `4d6b722e31fa`). Energy llegó a dos en 1.081. **Quinta confirmación de que la longitud es una CLASE y sólo `sha256` es una IDENTIDAD.** **19 longitudes MIT distintas leídas este pase, de 1.047 a 1.125.**
- ⚠️ **Dos falsos negativos de licencia, y eran míos:** `SAT-CFDI/python-satcfdi` (175★) tiene MIT en **`license` EN MINÚSCULAS**, y `Vorstieg/registrierkasse` no respondía porque **su rama por defecto es `18.0`** (una versión de Odoo); igual `SMEWebify/WebErpMesv2`, cuya rama es `WEM-2.0`. 🟢 **`1078-R3`: sondear minúsculas y leer `default_branch`. Asumir `main`/`master` fabrica huecos inexistentes.**
- ⚠️ **El subplano brasileño nuevo es frágil y está fechado:** `cClassTrib` tiene **45** repos, y el techo `andre-djsystem/ModelagemRTC` (35★) **lleva 13 meses sin push con la obligación ya viva**; los siguientes (`sacfiscal/D4CFF`, `sacfiscal/L4CFF`) están **sin licencia**. **Hueco limpio sobre un campo que el regulador acaba de crear.**

🔴 **HALLAZGO DE PROTOCOLO, `1078-R1`, y costó una vuelta: `gh api repos/{owner}/{repo}` y `repos/{owner}/{repo}/license` están REHUSADOS para repos no adjuntos a la sesión, y un bucle de verificación informa «33/33 OK» con el cuerpo del error metido en el campo de metadatos.** 🟢 **Los canales que funcionan: existencia y TODOS los metadatos (incluido `license.spdx_id` y `default_branch`) desde `search/repositories -f q='repo:owner/name'`; cuerpos de licencia desde `raw.githubusercontent.com` (200).** ⛔ **Y el fleet prompt sigue mandando `curl -sI`, que devuelve 403 igual para un repo real que para uno fabricado — sexta confirmación, y sigue sin corregirse en las doce industrias.**

## 2026-12-07 — cuadragesimotercer pase — **`granted`/`cloudsplaining`/`iamlive` suman 7.500★ resolviendo la revocación POR CADUCIDAD, y las implementaciones del protocolo que revoca DE VERDAD suman 38★: una diferencia de 200× entre evitar el problema y resolverlo**

**El gradiente de la Puerta 17, medido y no supuesto** (lo que revoca de verdad vs. lo que hace que no haga falta revocar):

| Estrategia | Repo | Licencia | ★ |
|---|---|---|---|
| **Caducar** (no hace falta revocar) | [`iann0036/iamlive`](https://github.com/iann0036/iamlive) | **MIT** | **3.4k** |
| **Reducir** (menos que revocar) | [`salesforce/cloudsplaining`](https://github.com/salesforce/cloudsplaining) | **BSD-3-Clause** | **2.3k** |
| **Reducir** | [`salesforce/policy_sentry`](https://github.com/salesforce/policy_sentry) | **MIT** | **2.2k** |
| **Caducar** | [`common-fate/granted`](https://github.com/common-fate/granted) | **MIT** | **1.8k** |
| **Revocar de verdad** | [`SGNL-ai/caep.dev`](https://github.com/SGNL-ai/caep.dev) | MIT | **19** |
| **Revocar de verdad** | [`easyssf/easyssf-java`](https://github.com/easyssf/easyssf-java) | Apache-2.0 | **14** |
| **Revocar de verdad** | [`nevzatcirak/sharedsignals`](https://github.com/nevzatcirak/sharedsignals) | Apache-2.0 | **4** |
| **Revocar de verdad** | [`SGNL-ai/set-transmitter-js`](https://github.com/SGNL-ai/set-transmitter-js) | MIT | **1** |

⇒ **9.700★ en «que no haga falta revocar» contra 38★ en «revocar». El mercado abierto resolvió el problema esquivándolo.** Y la lectura de ingeniería es honesta: **caducar funciona** (una credencial de 15 minutos no necesita CAEP), pero **sólo funciona donde tú emites la credencial**. En cuanto el acceso vive en un SaaS de terceros con sesión larga —que es el caso de toda la capa de agentes— **caducar no está disponible y revocar es lo único que queda.**

**Las cuatro piezas de la columna «reducir/caducar», verificadas por sidebar el 2026-12-07:**
- [`iann0036/iamlive`](https://github.com/iann0036/iamlive) — **MIT**, 3.4k★ — «Generate an IAM policy from AWS, Azure, or Google Cloud (GCP) calls using client-side monitoring (CSM) or embedded proxy». **Es el único de los cuatro que es multi-nube.**
- [`salesforce/cloudsplaining`](https://github.com/salesforce/cloudsplaining) — **BSD-3-Clause**, 2.3k★ — «identifies violations of least privilege and generates a risk-prioritized report». 🟡 **Ojo con la licencia: es BSD-3, no MIT ni Apache.** Entra en el conjunto de Globant, pero obliga a conservar la cláusula de no-endoso.
- [`salesforce/policy_sentry`](https://github.com/salesforce/policy_sentry) — **MIT**, 2.2k★ — «IAM Least Privilege Policy Generator».
- [`common-fate/granted`](https://github.com/common-fate/granted) — **MIT**, 1.8k★ — «The easiest way to access AWS».

⚠️ **Trampa de censo de organización, repetida y confirmada otra vez:** `github.com/orgs/common-fate/repositories?type=source` dice **«Page 1 of 4 shows 30 of the 107 repositories»** — y **`granted` NO sale en la página 1**, porque el orden es por última actualización y lo que asoma es `granted-browser-extension` (MIT, 4★, 2026-11-09). **Censar una organización por su página 1 habría dado por inexistente el repo de 1.8k★ de esa misma organización.** El listado de organización sirve para licencias en bloque; **no sirve para decidir que algo no existe.**

🔴 **Y el método de verificación de este pase hay que registrarlo, porque el anterior ya no sirve:** `curl -sI` contra `github.com` devuelve **403 para TODO** en esta sesión — y lo probé con control: `github.com/pomerium/pomerium` → **403** y `github.com/this-definitely-does-not-exist-xyz123/nope` → **403**. `curl -sL` (GET) también 403, y `api.github.com/repos/...` también 403. ⇒ **`curl` NO distingue un repo real de uno inventado: tiene CERO poder de verificación aquí. El único método que verifica es `WebFetch` sobre la página HTML del repo** (da descripción, licencia de sidebar, estrellas y estado de archivado). Todas las filas de este pase van por ahí.

⚠️ **Dominios fuera de la red de la sesión, declarado para no repetir el intento:** `openid.net` y `rfc-editor.org` dan **`getaddrinfo ENOTFOUND`**. El texto de CAEP 1.0 **sí** se pudo leer, pero por el espejo de GitHub (`openid/sharedsignals` → `CAEP_1.0/openid-caep-1_0.md`); **y el `blob` de la raíz da 404: el fichero vive dentro del directorio `CAEP_1.0/`, no en raíz.**

## 2026-12-07 — cuadragesimosegundo pase — **`DPP` es el acrónimo MÁS POLISÉMICO que esta KB ha medido: 6.284 repos, SIETE significados, los SEIS primeros por estrellas son todos distintos y NINGUNO es el del deber — y el censo honesto del plano es 429 con techo 50★**

**La medición, atribuida una por una.** `dpp` → **6.284**. Los seis primeros por estrellas: **`brainboxdotcc/DPP` 1.402★** (biblioteca C++ de la API de **Discord**) · **`irom-princeton/dppo` 883★** (*Diffusion Policy Policy Optimization*) · **`manhofer/Line3Dpp` 485★** (*Line3D++*, estéreo multi-vista) · **`s0ftcli67/canon-dpp-express-pro` 331★** (*Canon Digital Photo Professional*) · **`atilaneves/dpp` 245★** (cabeceras C en D) · **`guilgautier/DPPy` 240★** (*Determinantal Point Processes*). **Y el séptimo significado estaba dentro de esta propia KB: `DPP/AMWA` = *Digital Production Partnership*.**

⇒ **Agrava `T88` en vez de repetirla:** `CBAM` colisionaba con **un** objeto y aun así esta KB lo llamó «la colisión más cara posible» por caer dentro del dominio de la IA. **`DPP` colisiona con SEIS, y uno (`DPPO`) vuelve a caer dentro del dominio de la IA.** 🟢 **Regla: un acrónimo de tres letras no es un instrumento de censo en NINGUNA industria. El censo válido es la frase entrecomillada: `"digital product passport" in:name,description` → **429**, techo real **50★**.**

**El gradiente de la Puerta 16, que es el hallazgo estructural del pase** (repos / techo / frescura del techo):

- **Contenedor AAS, CERO semántica de rol:** `asset administration shell` **198 / 139★** — pero el techo (`admin-shell-io/aasx-package-explorer`, **NOASSERTION**) está **muerto desde 2024-04-16**. La parte viva: `basyx` **138 / 108★**, `eclipse-basyx/basyx-python-sdk` **MIT**, push **2026-12-03**.
- **Portador / identificador:** `gs1 digital link` **101 / 69★**, y **las cinco primeras filas son Apache-2.0**. Vivo: `gs1/GS1_DigitalLink_Resolver_CE` 66★, push 2026-11-02.
- **Evento de trazabilidad:** `EPCIS` **271 / 51★** (`JaewookByun/epcis`, Apache-2.0).
- **EL ARTEFACTO DEL DEBER:** **429 / 50★** — y el techo, `eclipse-tractusx/digital-product-pass`, **sin push desde 2025-09-18**.
- **Administrador de permisos:** `digital product passport authority` → **0**.
- **Dataspace:** `tractusx` 36 · `catena-x` 63 · `dataspace connector` 78, techo `sovity/edc-ce` 96★ ⚠️**NOASSERTION**.
- **UNTP (UN/CEFACT):** `untp` 82 ⚠️**contaminado** — el techo (155★) es `justbilt/untp`, un partidor de ficheros de TexturePacker. Lo real: `uncefact/spec-untp` 33★ y `uncefact/tests-untp` 10★, **ambos GPL-3.0** (35.149 B / `3972dc9744f6`), **un estándar de la ONU bajo GPL**, y el `spec` avisa «Moved to GitLab».

***!!! EL TITULAR, Y ES DATABLE: LA CAPA ESPECÍFICA DEL DEBER SE CONGELÓ MIENTRAS SU PROPIO SUSTRATO ACELERABA. `digital-product-pass` (50★, Apache-2.0) lleva QUINCE MESES sin push; `basyx-java-server-sdk` (84★) y `FAAAST-Service` (94★) recibieron commits HOY, 2026-12-07 !!!***

🔴 **Y las cuatro piezas más puntuadas del plano tienen, cada una, un problema DISTINTO de licencia** (`T99`): `batterypass/BatteryPassDataModel` **71★ SIN FICHERO DE LICENCIA** (0/10 sondas) y es el modelo del **único deber con fecha firme** · `aas-specs-metamodel` **78★ CC-BY-4.0** (metamodelo del que se generan esquemas) · `digital-product-pass` **50★ Apache congelada** · `open-dpp/open-dpp` **36★ AGPL-3.0** y es **la única plataforma viva** (19 forks, push 2026-12-07). **No es un caso aislado: es la estructura del plano.**

🟢 **Hallazgo de licencia del pase (`T97`): la huella MIT de CINCO marcadores de `T89` DEJA PASAR LIMPIA una MIT truncada.** `eclipse-basyx/basyx-java-server-sdk` (84★, push hoy): **1.025 B** / `63b46105f769`, los cinco marcadores de garantía **presentes**, pero el fichero **empieza en `Permission is hereby granted`** — sin título y **sin línea `Copyright (c)`**. La licencia ordena reproducir «el aviso de copyright de arriba» **y arriba no hay ninguno**. ⇒ **huella corregida a SEIS marcadores (los cinco + `Copyright`)**, y el control es perfecto: su hermano `basyx-python-sdk` (1.087 B / `44b523c99a9f`) está entero. **Mismo proyecto, mismo mes, uno truncado.**

★ **Hash canónico de Apache-2.0 fijado a través de DOS industrias: 11.357 B / `c71d239df917`** (`GS1_DigitalLink_Resolver_CE` y `FAAAST-Service` aquí; `OpenESPI-GreenButton-Java` en `energy` p1076). Desviaciones con `APPENDIX` medido: **10.758 B** `APPENDIX`=0 (`openepcis-dpp-ready`) ⇒ **segunda aparición de una longitud ya catalogada por `T85`: las truncaciones Apache son reproducibles** · 11.505 `APPENDIX`=1 · 11.348 `APPENDIX`=1 (variante, no truncación) · 11.048 (nueva). **Banda CC-BY-4.0 caracterizada por primera vez: 18.651 vs 18.656 B, hashes distintos.**

⚠️ **Granjas (`T91`/`T100`):** `pipeworx-io` **2.175** (**+1/día, tercer día consecutivo confirmado**), `ecodesign` **0**. `Alpha-Park` **2.116 — exactamente los mismos que hace 24 h**: ⚠️ **su tasa NO es constante y el detector de `T83` no debe asumir crecimiento continuo.** `ecodesign` **0** en ambas. **Sin cómputo público no hay granja: `T91` acierta — pero el espacio está libre y nadie lo ha ocupado.**

## 2026-12-06 — cuadragesimoprimer pase — **el acrónimo del reglamento ES un módulo canónico de visión por computador: `CBAM` da 1.968 / 64 y los 64 son bloques de atención — y las DOS formas de consulta pierden información en direcciones OPUESTAS, así que ninguno de los dos números es la oferta**

**Medido el 2026-12-06 con los controles canónicos exactos** (`apache/.github` = **11.357 B `c71d239df917`**, `expressjs/express` = **1.249 B `95a5762890e5`**, fichero vacío = `e3b0c44298fc`).

### La colisión, leída por nombre y no por recuento

`CBAM` = **Convolutional Block Attention Module** (Woo et al., 2018). Los doce primeros de `CBAM stars:>=10`, por estrellas:

| ★ | Repo | Licencia (API) | ¿Es el reglamento? |
|---|---|---|---|
| **12.183** | [xmu-xiaoma666/External-Attention-pytorch](https://github.com/xmu-xiaoma666/External-Attention-pytorch) | MIT | No — mecanismos de atención |
| **2.236** | [Jongchan/attention-module](https://github.com/Jongchan/attention-module) | MIT | No — código oficial del paper *CBAM* |
| 1.672 | argusswift/YOLOv4-pytorch | sin licencia | No |
| **1.504** | [luuuyi/CBAM.PyTorch](https://github.com/luuuyi/CBAM.PyTorch) | sin licencia | No |
| 1.018 | Gumpest/YOLOv5-Multibackbone-Compression | sin licencia | No |
| 691 | Bobo-y/flexible-yolov5 | GPL-3.0 | No |
| 503 | HaloTrouvaille/YOLO-Multi-Backbones-Attention | sin licencia | No |
| 493 | ZhugeKongan/Attention-mechanism-implementation | sin licencia | No |
| 366 | kobiso/CBAM-keras | MIT | No |
| 151 | kobiso/CBAM-tensorflow | MIT | No |
| 149 | mkang315/BGF-YOLO | AGPL-3.0 | No |
| 133 | elbuco1/CBAM | MIT | No |

**Doce de doce son el módulo de atención. Y el par del reglamento es `carbon border adjustment` = 35 / 0, con techo real de 13 ★.** Relación ruido/señal **56×** por `total_count` y **64 / 0** por el filtro de estrellas.

### 🔴 La parte nueva y la que cambia el método: **las dos consultas pierden en direcciones opuestas**

- **La consulta por FRASE** (`carbon border adjustment`) evita la colisión **y pierde los repos que sólo se nombran por el acrónimo.** Siete piezas reales del plano **no aparecieron en ninguna de mis 14 sondas a `search/repositories`** y sólo se recuperaron con un índice de búsqueda web general: `kaimeter/kaimeter`, `greencalculus/greencalculus-calculator-demo`, `phahim1/CarbonPass`, `Pchambet/clearborder-cbam`, `StanzaAPI/cbam-test-data` y los dos `Alpha-Park` adicionales. **Entre ellas está el único libro mayor del obligado del plano.**
- **La consulta por ACRÓNIMO** da 1.968 resultados de los que el plano es un residuo invisible.
- ⚠️ **Y el índice de rescate trae fantasmas:** de las nueve piezas que surgieron de esa vía, **DOS no existen** — `neod00/cbam-local-pwa` y `rishav161/CBAM` dan **HTTP 422** por `repo:` **y 0 referencias** por `git ls-remote` (dos sondas independientes de acuerdo). **22 % de falsos positivos.**

⇒ ***!!! REGLA PARA TODA LA FLOTA: BAJO COLISIÓN DE ACRÓNIMO, LA BÚSQUEDA DE GITHUB NO PUEDE ENUMERAR EL PLANO EN NINGUNA DE LAS DOS FORMAS, Y UN ÍNDICE WEB GENERAL RECUPERA LO QUE GITHUB ENTIERRA PERO RETIENE LO QUE GITHUB YA BORRÓ. HAY QUE CRUZAR LOS DOS ÍNDICES Y RESOLVER CADA SLUG CON `ls-remote`. NINGUNO DE LOS DOS, POR SÍ SOLO, ES UN CENSO !!!***

### Los cuerpos de licencia, y DOS resultados que corrigen reglas publicadas ayer

| Repo | Bytes | sha256 | Veredicto |
|---|---|---|---|
| `Alpha-Park/…tariff-calculator-skill` | **1.138** | `22808a3fce50` | **TECHO MIT ROTO.** El pase 40 publicó 1.062-1.128 B sobre 21 cuerpos. **Banda nueva: 1.062-1.138 B.** Causa: el concedente es `GenPark Inc. (https://www.genpark.ai …` — **un nombre con URL dentro**, exactamente el mecanismo de **T85** |
| `Alpha-Park/…embedded-carbon-accounting-skill` | **643** | `36caa28497d7` | **TRUNCADA.** 419 B por DEBAJO del suelo histórico. **Ningún nombre propio puede quitar 419 B: T85 no lo explica y no debe intentarlo** |
| `jndunlap/cbam-api` | 1.071 | `b8b907273523` | MIT entera |
| `heyramzi/cbam-data-plugin` | **1.071** | `28de605ac175` | **COLISIÓN DE BYTES con la anterior: mismo recuento, sha distinto, concedentes distintos** (`John N. Dunlap` 2024 vs `R SOCIETY SASU` 2026) |
| `greencalculus/…-demo` | 1.070 | `187aa8962b05` | MIT entera |
| `maxjvjohansson/carbon-border-tool` | 1.070 | `021c81c49e33` | MIT entera |
| `DanceNitra/cbam-agent` | 1.067 | `f2c001dc594a` | MIT entera |
| `virbahu/carbon-border-tax-calc` | 1.069 | `06f8a4586d0b` | MIT entera (celda de granja) |
| `kaimeter/kaimeter` | **11.343** | `5f8fde5f1552` | Apache-2.0, `APPENDIX=1`, **−14 B** |
| `ilhanselahattin/stochastic-cbam-engine` | 34.523 | `8486a10c4393` | AGPL-3.0 |
| `raskolnikov1984/DocumentAnalyserAPI` | 18.092 | `8177f9751321` | GPL-2.0 |
| `StanzaAPI/cbam-test-data` | 7.088 | `897defc5cb80` | CC0-1.0 (datos) |

### 🟢 La excursión Apache, DIFFEADA en vez de supuesta — y sale UNA sola edición

`kaimeter/kaimeter` mide **11.343 B** contra la constante de la flota **11.357 B**: **−14 B**. `diff` contra el control devuelve **una única línea cambiada** (la 189) y **el recuento de líneas es idéntico (201 = 201)**:

```
189c189
<    Copyright [yyyy] [name of copyright owner]      (44 B)
---
>    Copyright 2026 Keldrion, LLC                    (30 B)
```

**11.357 − 44 + 30 = 11.343.** ⇒ **Cierra el paréntesis que abrió `T187` de `energy` 34 por el otro lado.** Allí un **−6 B** se descompuso en **DOS** ediciones de signo opuesto (+1 / −7) y la lección fue que *«el delta no acota ni siquiera el NÚMERO de ediciones»*. **Aquí un −14 B es exactamente UNA edición — y eso tampoco se sabía sin diffear.** La regla sobrevive intacta y ahora está acotada en los dos sentidos: **el delta no predice nada; el `diff` cuesta una llamada.** 🟢 Y es el **segundo control positivo consecutivo de `T175`**: el marcador de posición del concedente está RELLENO, con entidad y año, y el test lo clasifica bien.

### La higiene de las cuentas citadas (instrucción 8: medir la organización entera, tratando `null` explícitamente y cuadrando la suma contra `total_count`)

- **`kaimeter` = 1 repo** → Apache-2.0 ×1. **Suma 1 = `total_count` 1.** El libro mayor del obligado de todo el mundo abierto es **un repositorio de una cuenta de un repositorio**.
- **`greencalculus` = 17 repos** → **MIT ×8 · CC-BY-4.0 ×8 · SIN LICENCIA ×1**. **Suma 17 = `total_count` 17.** ⇒ **Casi la mitad de la cuenta de un PROVEEDOR va bajo una licencia de CONTENIDO, no de software.** Es el hallazgo de `eForms` del pase 39 («el esquema obligatorio se licencia como contenido») **repetido dentro de una empresa privada y por elección propia**.
- **`StanzaAPI` = 66 repos** → **SIN LICENCIA ×49 (74 %)** · CC0-1.0 ×12 · MIT ×4 · `NOASSERTION` ×1. **Suma 66 = `total_count` 66.** ⇒ **Peor higiene medida en toda la serie de patrocinadores de esta KB:** el pase 40 midió **FAO 45 %** y **Linux Foundation 58 %** sin concesión usable y concluyó que *«el prestigio del patrocinador no predice la higiene»*. **Esto lo extiende hacia abajo: sin patrocinador tampoco, y es peor.**

## 2026-12-06 — cuadragésimo pase — **la banda MIT rompió por los DOS extremos la predicción que `energy` 33 publicó MENOS DE UNA HORA ANTES («el suelo MIT no baja»): 21 cuerpos leídos, banda 1.062-1.128 B, y SIETE grupos de colisión de bytes con `sha256` distinto, DOS de ellos de TRES cuerpos**

**La medición, hecha por bytes el 2026-12-05 con dos controles positivos canónicos exactos** (`apache/.github` = **11.357 B `c71d239df917`**; `expressjs/express` = **1.249 B `95a5762890e5`**), más un **control de fichero vacío** (`printf '' | sha256sum` = `e3b0c44298fc…`).

### (1) 🔴 La predicción heredada, falsada menos de una hora después de publicarse

`energy` 33 publicó la banda MIT **1.065-1.101 B** sobre 14 lecturas y afirmó: ***«EL SUELO MIT NO BAJA, LA BANDA AGUANTA»***. Con **21 cuerpos MIT leídos en este pase**, la banda es **1.062-1.128 B**: **el suelo bajó 3 B y el techo subió 27 B.**

| Bytes | `sha256` (12) | Repo | Concedente escrito en el fichero |
|---|---|---|---|
| **1.062** | `0ccbc03bb2d8` | `bruno-portfolio/agrobr-mcp` | `Bruno` — **nuevo suelo MIT de esta KB** |
| **1.064** | `466c206a8aa2` | `forestdatapartnership/whisp` | `lecrabe` |
| **1.064** | `7396efb10da1` | `forestdatapartnership/whisp-plugin` | `jo-spek` |
| **1.065** | `31f54c7b589b` | `openforis/collect-earth-online` | `FAO` |
| **1.065** | `f355b447f057` | `joakimja/Eudr.Traces.ApiClient` | `joakimja` |
| **1.067** | `0d48b586a09f` | `openforis/arena` | `Open Foris` |
| **1.067** | `14682852b747` | `openforis/collect-earth` | `Open Foris` |
| **1.067** | `6ea847e75a77` | `4bdullatif/eudr-php-client` | `Abdullatif` |
| **1.069** | `d53a76b7e8d9` | `forestdatapartnership/whisp-app` | `Open Foris` |
| **1.070** | `dd89b9aa72e2` | `agstack/TerraTrac-validator-portal` | `TechnoServe` — **y el fichero empieza con `# MIT License`, un encabezado Markdown dentro de un `LICENSE` plano** |
| **1.071** | `a8fe6f0b470a` | `julio-collazos/EudrGisAuditor` | `Julio Collazos` |
| **1.071** | `ef2479910217` | `Keremozdemirra/eudr-scope-mcp` | `Kerem Özdemir` |
| **1.072** | `f64b02471bf8` | `giovanninocera/eudr-plot-screening` | `Giovanni Nocera` |
| **1.076** | `68399a5ec05c` | `openforis/collect-mobile` | `Open Foris` |
| **1.076** | `207e67110b13` | `EuropeanForestInstitute/whimo` | `EFI` — fichero `LICENCE`, **sin extensión y en grafía británica** |
| **1.077** | `fabe2f4f9c9e` | `openforis/sepal` | `Open Foris` — fichero `license.txt`, **en minúsculas** |
| **1.077** | `354ff1fc4c2a` | `albertolozada/deforestation-hotspots-colombia` | `Alberto Lozada Silva` |
| **1.077** | `1ee16d03782f` | `EuropeanForestInstitute/whimo-backend` | `EFI` |
| **1.079** | `17748cd3c313` | `agstack/TerraTrac-field-app` | `The AgStack Foundation` |
| **1.079** | `2d3881c935c6` | `EuropeanForestInstitute/whimo-android` | `EFI` |
| **1.128** | `f91d6ba75f8e` | `GEOS-EUDR-RepoHub/Metadatabase-Geodata-EUDR` | `Thünen-Institute` — **nuevo techo MIT de esta KB** |

### (2) ★★ SIETE grupos de colisión de bytes con hash distinto, y DOS son de tres cuerpos

**21 cuerpos, sólo 12 recuentos de bytes distintos: 1.064 B → 2 `sha` · 1.065 B → 2 · 1.067 B → 3 · 1.071 B → 2 · 1.076 B → 2 · 1.077 B → 3 · 1.079 B → 2.** **Dieciséis de los veintiún cuerpos caen en un grupo de colisión, y dos grupos (1.067 y 1.077) tienen TRES cuerpos distintos cada uno.** Y **1.064 B `466c206a8aa2` frente a 1.064 B `7396efb10da1` están en la MISMA organización** (`forestdatapartnership`), igual que `1.067`/`1.067` dentro de `openforis`.

⇒ **CONFIRMA, YA SIN NINGUNA DUDA RAZONABLE, LA REGLA QUE `energy` 33 ESTABLECIÓ CON CUATRO CUERPOS APACHE: EL RECUENTO DE BYTES NO IDENTIFICA UNA LICENCIA, NI SIQUIERA DENTRO DE UNA ORGANIZACIÓN. COMPÁRESE EL `sha256`.** Aquí hay **tres cuerpos MIT distintos de 1.067 B exactos** y **tres de 1.077 B exactos**. **La variable que explica la dispersión está a la vista en la última columna: la LONGITUD DEL NOMBRE DEL CONCEDENTE.** `Bruno` da 1.062; `Thünen-Institute, Juliana Freitas Beyer, Margret Köthke` da 1.128.

### (3) 🆕 EL `APPENDIX` CLASIFICA APACHE-2.0 EN UNA LLAMADA, Y EL RECUENTO DE BYTES NUNCA PODRÁ

| Repo | Bytes | `grep -c APPENDIX` | `grep -c 'How to apply'` | Lectura |
|---|---|---|---|---|
| `apache/.github` (**control**) | **11.357** | 1 | 1 | Apache-2.0 **canónico** |
| `agstack/tracefoodchain` | **11.357** | 1 | 1 | Canónico, **byte a byte igual al control** |
| `gs1-germany/GreenPaper_EUDeforestationRegulation` | **11.357** | 1 | 1 | Canónico, idéntico |
| `openepcis/openepcis-dpp-ready` | **10.758** | **0** | **0** | **Truncado** |
| `danielberhane/forest-carbon-mcp` | **9.717** | **0** | **0** | **Truncado, y es el cuerpo Apache más corto de esta KB** |

⇒ **Súmese `open-contracting/standard` (10.284 B, `APPENDIX`=0), que midió el pase 39, y esta KB tiene ahora TRES longitudes distintas de Apache-2.0 truncado — 9.717 · 10.284 · 10.758 — todas con el `APPENDIX` suprimido, frente a 11.357 con él.** La banda Apache de `energy` 33 (11.355-11.359, cuatro cuerpos) describía **sólo los canónicos**. ⇒ ***!!! REGLA NUEVA Y BARATA PARA LA FLOTA: NO SE CLASIFIQUE APACHE-2.0 POR BYTES. `grep -c APPENDIX` SOBRE EL FICHERO QUE YA SE DESCARGÓ SEPARA CANÓNICO DE TRUNCADO EN UNA LLAMADA, Y LA LONGITUD DEL TRUNCAMIENTO NO ES CONSTANTE, ASÍ QUE NINGÚN UMBRAL DE BYTES LO HARÁ. !!!*** Esto **generaliza el detector de puntero del pase 39** («si el cuerpo no cabe, no hay concesión acreditada») de un umbral a una **prueba de contenido**.

### (4) 🔴🔴 El *badge* y los bytes discrepan en DOS DIRECCIONES OPUESTAS dentro de la MISMA organización

- **`openforis/collect` (59 ★):** la API de GitHub informa `license.spdx_id = MIT`, `key = mit`, `name = MIT License`, `default_branch = master`. **Se probaron 27 nombres de fichero en la raíz** —los 17 de la sonda más `NOTICE`, `COPYRIGHT`, `LICENSE-2.0.txt`, `mit-license.txt`, `MIT-LICENSE`, `MIT-LICENSE.txt`, `LICENSE.rst`, `.github/LICENSE` y una ruta de submódulo— **y los 27 devuelven 404, mientras `README.md` devuelve 200 en la misma rama.** La única concesión escrita del repositorio es **una frase en el README**: *«Collect and the rest of the Open Foris tools follow the MIT License, meaning that you can do anything you want with the code!»* ⚠️ **No se afirma el mecanismo por el que GitHub deriva el badge; se afirma lo medido: hay badge y no hay fichero.**
- **`openforis/opensarkit` (55 ★):** al contrario. **Existe `LICENSE`, responde 200, y pesa 0 BYTES.** Su `sha256` es `e3b0c44298fc…`, idéntico al del control de cadena vacía. La API lo informa como `NOASSERTION`.

⇒ **DOS REPOS DE LA MISMA ORGANIZACIÓN, A 59 ★ Y 55 ★, CON LOS DOS FALLOS SIMÉTRICOS: UNO TIENE LA ETIQUETA SIN EL TEXTO, EL OTRO EL TEXTO SIN CONTENIDO.** ⇒ **Y la consecuencia operativa, que es la que va a una propuesta: UNA HERRAMIENTA QUE COMPRUEBA LA *PRESENCIA* DEL FICHERO APRUEBA `opensarkit`; UNA QUE LEE EL *BADGE* DE LA API APRUEBA `collect`. LAS DOS SE EQUIVOCAN. HAY QUE LEER LOS BYTES — Y UN FICHERO DE 0 B ES PEOR QUE NINGÚN FICHERO, PORQUE SIMULA CUMPLIMIENTO.** Véase T84.

### (5) ⚠️ La licencia doble que la API informa como `NOASSERTION`, en la pieza más importante del plano

`mfrntic/eudr-api-client` (**24 ★**, el único cliente completo del canal obligatorio) publica **`LICENCE.md` de 2.391 B `82501a4dd4c0`**. El texto, leído entero: **«Dual License» — GNU AGPL v3 para proyectos de código abierto y una LICENCIA COMERCIAL para uso propietario**, con *«For pricing and to acquire a commercial license, please contact us»*, correo `support@eudr-api.eu` y sitio `eudr-api.eu`. Las «Additional Terms» explicitan el disparador de red: *«whether via distribution or via network access (e.g., Software as a Service)»*.

⇒ **Tres cosas, y la tercera es la que no se había visto en esta flota.** (a) **Hacía falta `LICENCE.md`** —grafía británica más extensión— uno de los 17 nombres: sin él, la pieza central del plano se publicaría aquí como «sin licencia». (b) **No es copyleft oculto ni etiqueta falsa: está impecablemente redactado**, y aun así la API dice `NOASSERTION`. (c) **Es una disyunción AGPL/comercial operada como NEGOCIO VIVO sobre el canal de una obligación que entra en vigor en veinticuatro días.** ⚠️ **NOTA DE PROCEDENCIA: NO SE LE ASIGNA NÚMERO DE «FORMA» AL DEFECTO, y el motivo es un conflicto real que conviene declarar — `energy` 33 llamó «decimoctava forma» a su caso de `caltrack` y «decimonovena» al de `koritsu`, mientras el pase 39 de ESTA KB llamó «decimoctava forma» al titular en blanco de Prozorro. El contador de formas de la flota está COLISIONADO entre KBs. Numerar aquí añadiría ruido; se describe la forma y se deja el contador para un pase dedicado.**

---
## 2026-12-05 — trigesimonoveno pase — **el esquema OBLIGATORIO (eForms, 27 Estados desde el 25-oct-2023) se publica con CC-BY-4.0, que no es una licencia de software; el VOLUNTARIO (OCDS) publica QUINCE repos BSD-3-Clause/MIT con commit de HOY — y CUATRO ficheros BSD de 1.528 B EXACTOS dan CUATRO hashes distintos**

**La medición, hecha por bytes el 2026-12-05 con control positivo canónico exacto** (`apache/.github` = **11.357 B `c71d239df917`**, clavado):

| Repo | Licencia declarada por la API | Bytes leídos | Lo que dicen los bytes |
|---|---|---|---|
| [OP-TED/eForms-SDK](https://github.com/OP-TED/eForms-SDK) | `CC-BY-4.0` | **18.657 B `9ba9550ad484`** | `Attribution 4.0 International`. **El SDK del estándar de notificación OBLIGATORIO de la UE se publica con una licencia de CONTENIDO.** Creative Commons recomienda por escrito no usar sus licencias para software | 96 ★ |
| [OP-TED/ted-xml-data-converter](https://github.com/OP-TED/ted-xml-data-converter) | `EUPL-1.2` | **13.826 B `469bc06528d4`** | `EUROPEAN UNION PUBLIC LICENCE v. 1.2`. **MISMA ORGANIZACIÓN, OTRA FAMILIA DE LICENCIA** |
| [open-contracting/standard](https://github.com/open-contracting/standard) | `NOASSERTION` | **10.284 B `121f2d55df06`** | Apache-2.0 **con el `APPENDIX` SUPRIMIDO** (`grep -c APPENDIX` = **0**) **y una EXCLUSIÓN ANTEPUESTA**: «*this copyright statement and license doesn't apply to the org-id.guide logo*» |
| [open-contracting/infrastructure](https://github.com/open-contracting/infrastructure) | `NOASSERTION` | **11.574 B `49ffa95b0660`** | Apache-2.0 con exclusión de logotipos anteponiéndose al grant (`cost.png`, `diagram-ppp.png`) |
| [open-contracting/kingfisher-collect](https://github.com/open-contracting/kingfisher-collect) | `BSD-3-Clause` | **1.528 B `c5837dd2d033`** | `Copyright (c) 2018, Open Contracting Partnership` |
| [open-contracting/ocdskit](https://github.com/open-contracting/ocdskit) | `BSD-3-Clause` | **1.528 B `1a205af4cd61`** | `Copyright (c) 2017` |
| [open-contracting/ocds-merge](https://github.com/open-contracting/ocds-merge) | `BSD-3-Clause` | **1.528 B `8f7ef168fe2a`** | `Copyright (c) 2015` |
| [open-contracting/spoonbill](https://github.com/open-contracting/spoonbill) | `BSD-3-Clause` | **1.528 B `6fbcd9d6c81a`** | `Copyright (c) 2021` |
| [open-contracting/cardinal-rs](https://github.com/open-contracting/cardinal-rs) | `MIT` | 1.095 B `9c769eb3055f` → **1.020 B `fe2a9817987f`** | Dentro de la constante |
| [open-contracting/software-development-handbook](https://github.com/open-contracting/software-development-handbook) | `NOASSERTION` | ⚠️ **190 B `42f79fe54287`** | **UN PUNTERO, NO UNA LICENCIA**: «*This work is licensed under a [Creative Commons Attribution 4.0 International License](URL)*». 190 B no pueden contener un grant |
| [openprocurement/openprocurement.api](https://github.com/openprocurement/openprocurement.api) | `Apache-2.0` | **11.342 B `7ee68552cae5`** | `Copyright 2019 Quintagroup` **rellenado en la plantilla del APPENDIX** |
| [ProzorroUKR/openprocurement.api](https://github.com/ProzorroUKR/openprocurement.api) | `Apache-2.0` | **11.358 B `cfc7749b96f6`** | `Copyright [yyyy] [name of copyright owner]` — **el fork de PRODUCCIÓN del Estado devolvió el titular a la plantilla VACÍA** |
| [fontem-eu/eforms-parser](https://github.com/fontem-eu/eforms-parser) | `Apache-2.0` | **11.337 B `8fc73414754f`** | Cuarta talla cruda Apache del pase |
| [OpenDataServices/cove](https://github.com/OpenDataServices/cove) | `NOASSERTION` | ⚠️ **SIN FICHERO** (17/17) | **46 ★. Es el validador con el que los gobiernos comprueban su OCDS, y no tiene concesión** |
| [bidangel/a2a-procurement-spec](https://github.com/bidangel/a2a-procurement-spec) | `Apache-2.0` | ⚠️ **SIN FICHERO** (17/17) | Licencia **afirmada por la API y sin respaldo en bytes** |

### **(1) ⚠️ LA CONSTANTE APACHE-2.0 DE ESTA KB NO ES REPRODUCIBLE DESDE SU PROPIA RECETA PUBLICADA — Y NO LA DECLARO REFUTADA, LA DECLARO NO REPRODUCIBLE**

El pase 38 publicó **9.007 B / `f87b9863f290`** con receta condicional: *(a) si contiene `APPENDIX`, cortar ahí y descartar esa línea; si no, conservar íntegro; (b) quitar las líneas `Copyright`; (c) colapsar el espacio en blanco.* **La implementé literalmente y da 9.129 B / `59d8f0ba87ad` — sobre el control positivo canónico que esta misma KB cita.** Probé **OCHO lecturas** de esa receta y **ninguna** alcanza 9.007: `9.129` (literal), `9.101` (+quitar `END OF TERMS AND CONDITIONS`), `9.056` (+cortar antes de `TERMS AND CONDITIONS`), **`8.995`** (+empezar en `1. Definitions`), `9.056` (+quitar título/versión/URL), `9.129` (+quitar `>`), `10.178` (sin corte de `APPENDIX`), `9.129` (descartando la línea entera). **8.995 y 9.056 ENCIERRAN 9.007 SIN TOCARLO.**

⇒ **La regla de `automotive` 25 y `energy` 32 se cumple y por eso la respeto: «PUBLÍQUESE EL FILTRO CON LA CONSTANTE O NO SE PUBLIQUE LA CONSTANTE.» Una receta en prosa con UNA condicional pierde información; la de MIT, cuatro pasos sin condicionales, sobrevive intacta entre industrias. Publico la mía COMO CÓDIGO para que el pase 40 pueda compararla:**

```python
def norm_apache(b):                       # -> 9.129 B / 59d8f0ba87ad sobre 11.357 B c71d239df917
    t = b.decode('utf-8', 'replace')
    if 'APPENDIX' in t: t = t.split('APPENDIX')[0]
    out = [l for l in t.split('\n') if not l.strip().startswith('Copyright')]
    return re.sub(r'\s+', ' ', ' '.join(out)).strip()
```

**APACHE-2.0, CUATRO TALLAS CRUDAS EN UN PASE —11.337 / 11.342 / 11.357 / 11.358 B— Y LAS CUATRO NORMALIZAN AL MISMO 9.129 B `59d8f0ba87ad`:** toda la dispersión cruda vive en la cabecera y en la línea de copyright, ninguna en el grant.

### **(2) ✅ EL GEMELO DE UN BYTE QUEDA CERRADO CON UNA PRUEBA, TRAS TRES INDUSTRIAS DE SOLO OBSERVARLO**

`automotive` 25 lo vio en `traccar/traccar`, `energy` 32 en `shahvatsalofficial/WattSutra-AI`, y las dos lo declararon «constante replicada, no accidente» **sin decir qué era**. Aquí aparece la cuarta vez, en `ProzorroUKR/openprocurement.api`, y **la hipótesis se verifica byte a byte en Python**:

```
pz == b"\n" + ctrl   ->  True      # 11.358 B cfc7749b96f6 == 11.357 B c71d239df917 + UN SALTO DE LÍNEA INICIAL
op == pz.replace(b"Copyright [yyyy] [name of copyright owner]", b"Copyright 2019 Quintagroup")  ->  True
len(placeholder)=42  len("Copyright 2019 Quintagroup")=26  delta=16   # y 11.358 - 11.342 = 16
```

⇒ **`11.358 B / cfc7749b96f6` ES EL TEXTO CANÓNICO DE APACHE-2.0 CON UN SALTO DE LÍNEA INICIAL Y NADA MÁS: LA FIRMA DE UN COPIAR-PEGAR SIN EDITAR.** Y `11.342 B` es ese mismo fichero con el titular rellenado. **La talla cruda de un Apache-2.0 no mide la licencia: mide CUÁNTO SE EDITÓ LA PLANTILLA.** Instrumento para la flota: `11.357` = plantilla limpia, `11.358` = plantilla pegada sin editar, **por debajo de 11.357 = alguien rellenó el titular** (y la resta dice con cuántos caracteres).

### **(3) 🆕 CONSTANTE NUEVA PARA LA FLOTA — BSD-3-Clause = 1.479 B / `565e9cba2ddb`, Y CON ELLA LA DEMOSTRACIÓN DE POR QUÉ EL TAMAÑO FALLA**

**Cuatro ficheros BSD-3-Clause de UNA sola organización, los cuatro de 1.528 B EXACTOS, cuatro SHA distintos.** Quitando **solo** la línea `Copyright`, los cuatro colapsan a **1.479 B / `565e9cba2ddb`, idéntico**. La causa está probada y no es casual: **lo único que varía es el año (2015 / 2017 / 2018 / 2021), un campo de ANCHURA FIJA de cuatro dígitos.**

⇒ **Esto es más fuerte que «el tamaño no identifica una licencia» (pase 38, `energy` 32): dice CUÁNDO fallará con certeza. En una familia cuyo único campo variable tiene anchura fija, el tamaño crudo es ESTRUCTURALMENTE incapaz de distinguir dos ficheros.** No es ruido: es una propiedad del formato. **Cuarta replicación independiente del cierre «misma talla, bytes distintos», y la primera con mecanismo.**

### **(4) EL PUNTERO-EN-VEZ-DE-LICENCIA SALTA DE FAMILIA: PRIMERA CONFIRMACIÓN CRUZADA DEL DETECTOR DEL PASE 38**

El pase 38 inventó el detector sobre Apache: *`zavora-ai/mcp-hris` declara Apache-2.0 y su `LICENSE` son 738 B: hay un PUNTERO a la licencia, no una licencia.* **Aquí dispara sobre Creative Commons y en la talla más pequeña vista: 190 B.** `open-contracting/software-development-handbook` no contiene el grant de CC-BY-4.0, contiene su URL. ⇒ **El detector no era de Apache: es de cualquier familia. Generalícese así: si el cuerpo no cabe, no hay concesión acreditada, cualquiera que sea la etiqueta.**

## 2026-12-04 — trigesimoctavo pase — **TRES sistemas de RR. HH. abiertos con commit en las últimas 48 horas, 11.178 ★ entre los tres: todos conocen el sexo, todos conocen el salario, y `"pay gap"` devuelve CERO en los tres**

**La medición, hecha con `search/code` repo a repo el 2026-12-04:**

| Plataforma | ★ | Licencia | Último commit | `"pay gap"` | `gender` | Qué significa |
|---|---|---|---|---|---|---|
| `frappe/hrms` | **9.197** | GPL-3.0 | **2026-12-04** | **0** | 21 | El único artefacto agregado es `hr/dashboard_chart/gender_diversity_ratio` — **ratio de PLANTILLA, no de retribución** |
| `horilla/horilla-hr` | **1.541** | LGPL-2.1 | **2026-12-04** | **0** | 122 | Los 122 aciertos son motor de informes, filtros y widgets: **el sexo es una DIMENSIÓN DE FILTRO, nunca un eje de cálculo salarial** |
| `minthcm/minthcm` | **440** | AGPL-3.0 | 2026-12-03 | **0** | 41 | ⚠️ **Tiene el módulo `legacy/modules/SalaryRanges/`** — es decir, **implementa el artefacto del art. 5 (la banda salarial)** — y sus 41 aciertos de `gender` son **TODOS CSS de la fuente de iconos FontAwesome** (`_icons.scss`, `_variables.scss`, `_shims.scss`) |

**El cierre del plano, y es exacto:** `minthcm` es la única de las tres que publica bandas salariales, se anuncia explícitamente «**with AI agents**», y **no tiene el sexo en su modelo de datos en absoluto** — lo único que su árbol llama `gender` es un glifo de tipografía vendorizada. **Las dos mitades de la obligación —la banda y el sexo— están en repositorios distintos y en ningún caso en el mismo.**

**Contaminante nuevo, anótese en el catálogo de la flota: EL TÉRMINO DENTRO DE UNA FUENTE DE ICONOS VENDORIZADA.** 41 de 41 aciertos de `gender` en `minthcm` son FontAwesome. No es prosa (clase del pase 37), no es prueba técnica de empleo (`energy` 31 clase C), no es granja de nombres (`energy` 31 clase B): es **activo de terceros empaquetado en el árbol**, y puntúa 100 % de falsos positivos sobre un término de dominio. **Un censo de código que no excluya `*/fonts/*`, `*.scss` y `*/vendor/*` leerá «el HCM modela el sexo» exactamente al revés.**

**Lo que sí es nuevo y está vivo:** `urbanodx/eu-pay-transparency-data` (**CC-BY-4.0**, commit de **HOY**, rama **`pro`**) publica un dataset semanal de divulgación salarial en ofertas de los 27; y `david-deji/oaxaca-blinder-rs` (**dual MIT OR Apache-2.0**, commit **2026-12-03**) es la primera descomposición Oaxaca-Blinder en un lenguaje de sistemas **con servidor MCP incluido**. Son las dos únicas piezas del plano con pulso de esta semana.

### Tres correcciones de instrumento de este pase, y la primera es un AUTOFALLO que se corrigió antes de publicar

**(1) LA SONDA DE LICENCIA DE 7 NOMBRES DA UN FALSO «SIN LICENCIA» SOBRE EL REPO MÁS GRANDE DEL PLANO.** `frappe/hrms` (9.197 ★) devolvió *sin fichero de licencia* con el juego de nombres heredado (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `COPYING`, `LICENSE-MIT`, `LICENSE-APACHE`). **Su licencia existe y es `license.txt` EN MINÚSCULAS, 34.916 B, GPL-3.0, en la rama `develop`** — la convención de Frappe/ERPNext. ⇒ **El juego de nombres obligatorio pasa a 14 e incluye minúsculas: `LICENSE LICENSE.md LICENSE.txt license license.txt license.md LICENCE licence.txt COPYING copying COPYING.txt LICENSE-MIT MIT-LICENSE.txt NOTICE`.** Reprobados con ese juego **los doce repos que este pase declara sin concesión, los doce se confirman** — el único falso negativo era el grande. **Un «sin licencia» publicado sin minúsculas es una afirmación que no se sostiene.**

**(2) LA RAMA POR DEFECTO, QUINTO PASE CONSECUTIVO DE LA FLOTA: 6 de 24 repos de este plano NO viven en `main`** — `sinanpl/OaxacaBlinder` → `master`, `cran/oaxaca` → `master`, `minthcm/minthcm` → `master`, **`frappe/hrms` → `develop`**, **`horilla/horilla-hr` → `2.0`** y **`urbanodx/eu-pay-transparency-data` → `pro`**. Las tres últimas son ramas por defecto que esta KB **no había visto nunca**, y `2.0` es especialmente hostil: ninguna heurística de nombre la adivina. **Una sonda fijada a `main` habría dado SEIS 404 falsos, entre ellos los DOS sistemas de RR. HH. más implantados del plano y el dataset más fresco.**

**(3) LA CONSTANTE MIT DISTINGUE «GRANT MODIFICADO» DE «GRANT ANOTADO», QUE ES ALGO QUE `NOASSERTION` NO SABE HACER.** `Tanzil-Ali-Rizvi/pay-equity-audit` sale `NOASSERTION` en la API; su `LICENSE` son 1.283 B que normalizan a **1.229 B / `049ddf521c00`**, fuera de la constante. Pero el `diff` contra un MIT canónico del mismo pase muestra que **las 19 líneas del grant son IDÉNTICAS** y el delta son **cuatro líneas añadidas DESPUÉS del grant**, una nota de procedencia de un CSV. ⇒ **Es MIT íntegro con un apéndice documental, no un MIT recortado.** `NOASSERTION` no distingue los dos casos y **la constante sí**: si el grant normalizado coincide hasta la línea 19, lo que sobra es anotación. **Úsese el `diff`, no sólo el tamaño, antes de rechazar una pieza por `NOASSERTION`.**

## 2026-12-04 — trigesimoséptimo pase — **el único ERP abierto que contabiliza arrendamientos tiene commit de HOY y una reserva propietaria POR NOMBRE DE FICHERO; y Odoo puntúa 25 aciertos EN TEMA siendo CERO**

**`crbnos/carbon`** (2.879★, TypeScript, **commit 2026-12-04**) es el primer ERP abierto que esta KB encuentra con contabilidad de arrendamientos real de arrendatario **y** arrendador: `packages/utils/src/lease-math.ts`, `packages/database/src/lease-months.ts`, `lessor-lease.ts`, diez componentes en `purchasing/ui/Leases/` y tres suites de prueba, más un rastro de desarrollo agéntico en `.ai/specs/`, `.ai/research/`, `.ai/plans/` y `.ai/runs/` fechado entre julio y octubre de 2026. **Rompe el patrón de cuatro industrias consecutivas en que ningún ERP abierto producía el artefacto del plano.**

**DEFECTO DE LICENCIA Nº 14, Y ES UNA FORMA NUEVA: LA RESERVA COMO PREDICADO SOBRE EL NOMBRE DE FICHERO.** La API dice `NOASSERTION`. El fichero (35.673 B, `61b657112cf5`) dice AGPLv3 *only* **salvo** (a) todo `packages/ee/` y (b) **todo fichero en cualquier parte del árbol cuyo nombre contenga `.ee.`**. Medido: **69 ficheros casan el predicado**, 644 están bajo `packages/ee/`, de 12.635. El nº 13 del pase 36 restaba ámbito **nombrando carpetas** y se excluía por directorio; **esto no se puede excluir por carpeta.** Resuelto lo que decide la venta: **el arrendamiento cae ÍNTEGRO en la zona AGPL** — los únicos «lease» dentro de la zona propietaria son `packages/ee/src/onshape/panel/releases.ts`, que es la trampa de subcadena. ⇒ `find . -name '*.ee.*'` **como puerta de todo fork**, no una exclusión de directorio.

**Y LA TRAMPA DE ÁMBITO DE LA SEMANA, QUE ES MÁS PELIGROSA QUE UN HOMÓNIMO:** `odoo/odoo` da `"IFRS 16"` **14** y `"right-of-use"` **11**, y **al muestrearlos los 25 son plantillas `l10n_*` de plan de cuentas** (`account.account-{sa,ae,eg,qa,kw,bh,iq,om,jo,bd,ge,uz,my,pe,sg,kz,hk,cn}.csv`). **Odoo envía la cuenta de mayor etiquetada «activo por derecho de uso» en dieciocho localizaciones y ninguna forma de calcular lo que va dentro: da el sitio, no el número.** Ninguna mitigación del pase 36 lo detecta —el término no es ambiguo y los aciertos no son falsos—: **sólo lo revela leer la RUTA.** ⇒ **todo censo debe clasificar los aciertos por CAPA DEL ÁRBOL, no sólo por término.** Cerrados en cero los dos huecos que el pase 36 declaró: `dolibarr` 0/0/0 y `apache/ofbiz-framework` 0/0/0; `frappe/erpnext` 0/0/1.


## 2026-12-03 — trigesimosexto pase — **el sustrato lo publica la ADMINISTRACIÓN QUE COBRA: HMRC, DIEZ repos Apache-2.0, uno actualizado HOY; y el censo por `GloBE` puntúa 244 en Odoo siendo CERO**

- **HMRC publica el stack completo de presentación del Pilar Dos británico bajo Apache-2.0: DIEZ repos.** `hmrc/pillar2` (2★, `LICENSE` 11.357 B `c71d239df917`, Scala, 278 ficheros) define en `SubmissionType.scala` los tipos **`GIR_CREATE`, `GIR_AMEND`, `GIR_DELETE`**, `UKTR_CREATE/AMEND`, `ORN_CREATE/AMEND` y `BTN`, con rutas reales `POST /submit-uk-tax-return`, `POST /overseas-return-notification/submit`, `POST /below-threshold-notification/submit`. Más `pillar2-submission-api` (3★, 393 ficheros), `pillar2-frontend` (**pushed 2026-12-03, el día de este pase**), `pillar2-stubs`, `pillar2-external-test-stub` (para que **terceros** prueben), `pillar2-acceptance-tests`, `pillar2-api-tests`, `pillar2-service-guide`, `pillar-two-service-guide` y `pillar2-roadmap`. **Diez de once repos de sustrato son Apache-2.0: la segunda capa mejor licenciada de esta KB.**
- **El dato operativo del pase lo da un regulador, no un proveedor.** `Skatteetaten/suppleringsskatt` (administración noruega, **SIN LICENCIA**, 2 ficheros) publica `testfile_gir_v1.xml` (**54.589 B**, declara `GLOBEXML_V1.0.xsd`) y un README que dice: esquema XML obligatorio **desde el 15/01/2025**; **«XSD validation is a prerequisite for delivering the file»**; y si falla, **el fichero se rechaza SIN CÓDIGO DE ERROR ESPECÍFICO, sólo `'XSD validation failed'`**. Ahí está la razón económica de que un validador valga dinero. Sin licencia ⇒ **referencia sí, redistribución no.**
- **EL ESQUEMA DE LA OCDE TIENE ERRATAS Y HAY UN REPO CUYA TESIS ES APLICARLAS.** `baxsm/globe` contiene `engine/src/errata/rules.test.ts`, tipos `ErrataApplication`/`errataApplied`, 104 apariciones de `errata`, y un README que describe **«30 lines carry an errata correction rather than the filer's own value»** sobre elementos concretos (`globe:AdjCoveredTaxDifference`). **Un GIR conforme puede tener que llevar valores corregidos que NO son los que el obligado calculó.** Sin licencia: la idea se reutiliza, el código no.
- **★★★ TERCERA TRAMPA DE HOMÓNIMO CONSECUTIVA DE LA FLOTA, SOBRE EL TÉRMINO CENTRAL DEL PLANO.** `GloBE repo:odoo/odoo` = **244 aciertos**, y **las 244 son la palabra «globe»**: `addons/website_blog/i18n/*.po` y `addons/web/icons.py`. Las consultas que importan sobre el mismo repo: `QDMTT` **0**, `"pillar two"` **0**, `"GloBE Information Return"` **0**, `"minimum tax"` 4. **Un censo ingenuo habría declarado CUBIERTO el ERP abierto más implantado del mundo estando en CERO.** Serie: `retail` 23 (`tenan`→multi-tenant), `enterprise` 35 (`egress`→egreso de red), `enterprise` 36 (`GloBE`→el icono). **Ya es una propiedad del método, no una anécdota: usar el término NO ambiguo del plano (`QDMTT`) como sonda de control.**
- **GEMELOS MIT DE IGUAL TAMAÑO Y DISTINTO CONTENIDO, DOS EN UN PASE, Y CON LA CAUSA PROBADA.** 1.068 B: `6a0c572c4ae7` (ya en esta KB) vs `032712e69f86` (GAN-jun-jpg, `Copyright (c) 2026 GAN-jun-jpg`). 1.072 B: `d9bb52f2e354` (ya en esta KB) vs `558cd2f2034c` (manea, `Copyright (c) 2026 Manea Alblooshi`). **Lo único variable en MIT es la línea de copyright ⇒ el tamaño es función de la longitud del nombre del titular ⇒ los gemelos son LO ESPERADO, no una rareza.** El pase 34 lo vio en Apache y lo registró como curiosidad; queda explicado. **EL TAMAÑO NO DISCRIMINA NADA EN MIT: HASH O NADA.** Calibración positiva en sentido contrario: `c71d239df917` ya aparece **13 veces** en esta KB y se rederivó en tres repos independientes de este pase.
- **`pushed_at` vs. commit real (regla del pase 8, 4ª reproducción en la flota):** `marchof/gir.tax` pushed 2026-12-01 vs commit **2026-10-27** (~5 semanas). Es **el único validador GIR vivo** y venderlo como «mantenido esta semana» sería falso. `hmrc/pillar2` 2026-11-23 vs 2026-11-12 (11 días).

## 2026-12-02 — trigesimoquinto pase — **Apache-2.0 tiene CUATRO formas de bytes en un solo pase y dos difieren en UN BYTE; el `LICENSE` DE LA RAÍZ también está contaminado con dependencias; y la única propuesta de formato de memoria agéntica es INVISIBLE al índice de búsqueda**

- **Cuatro formas de bytes de Apache-2.0, medidas en el mismo turno:** `Vektor-Memory/Vex` **11.357 B** `c71d239df917` (201 líneas) · `dtinit/data-transfer-project` y `addlayer-io/dbine` **11.358 B** `cfc7749b96f6` (202) · `crossplane/crossplane` **11.374 B** `f2f9d4a90cfa` (201, apéndice **rellenado** y llaves `{}` en vez de `[]`) · `apache/iceberg` **16.961 B** `59b547d9d916` (346). **`cmp` entre Vex y DTP: `differ: char 1, line 1`; `diff`: `0a1 >` — UNA línea vacía inicial.** Texto legal idéntico, sha256 distinto, **un byte**. El pase 34 registró un gemelo de **mismo tamaño y contenido distinto**; **este es el caso inverso y extremo: contenido idéntico y tamaño distinto en un byte.** Reconfirmado por ambos lados: **el sha256 identifica el FICHERO, nunca la CONCESIÓN.**
- **⚠️ DEFECTO NUEVO Y ES EL MÁS CARO: la mitigación «anclar en la raíz, ignorar `deps/`» FALLA en el repo más canónicamente Apache que existe.** La raíz `LICENSE` de `apache/iceberg` son **16.961 B / 346 líneas** frente a 11.358 / 202 del canónico: `END OF TERMS AND CONDITIONS` está en la línea 177, el apéndice acaba en la 202, **y en la 204 arranca una regla `---` con 145 líneas de atribuciones de terceros embarcados** (wrapper de Gradle, Avro, Parquet, Cloudera Kite). `aws-bundle/LICENSE` llega a **43.524 B**. → **La concesión es el texto ANTES de la regla `---`.** Un verificador que compare el sha de la raíz contra una tabla canónica **declara desconocido a Apache Iceberg.**
- **`NOASSERTION` falla hacia el lado PERMISIVO, que es la dirección peligrosa.** `pgvector/pgvector` (**23.901 ★**) dice `NOASSERTION` y su fichero es **PostgreSQL License**, permisiva OSI — 1.104 B `6bba9ebeb73e`, primera línea `Portions Copyright (c) 1996-2026, PostgreSQL Global Development Group`: **un encabezado de copyright antepuesto al título**, el mecanismo exacto que el pase 33 explicó para `securedrop` y `onionshare`. **Tercera instancia independiente, ahora en infraestructura de IA de primera línea.** En `energy` el mismo `NOASSERTION` escondía **BUSL-1.1, que no es open source**; aquí esconde una permisiva. **Ni dato ni señal, en ninguna de las dos direcciones.**
- **Tercera y cuarta instancia de «la URL vieja vive, el índice solo conoce la nueva».** `google/data-transfer-project` y `dtinit/data-transfer-project` devuelven **el mismo HEAD `8aae6899c645`**. `minimaxa1/Vex` y `Vektor-Memory/Vex` devuelven **el mismo HEAD `0a4cd09cee28`**. → **Las URLs guardadas NO mueren** (consistente con T145 de `energy`), pero **`repo:minimaxa1/Vex` en la API no devuelve 0: devuelve NADA** — error, no cero. **Un script que trate «sin total_count» como «cero resultados» registra un cero falso.** El identificador duradero es numérico: `owner_id=264317934`.
- **Y el corolario de descubrimiento:** la única propuesta de formato de intercambio de memoria agéntica (`.vmig.jsonl`) **no se encuentra buscando el concepto** — hay que **buscar al custodio**, igual que `energy` tuvo que buscar `org:Energy-Equity-Project` en vez del programa LEAD. Dato de salud: **8 ★, sin push desde 2026-06-15.**
- **Colisión de homónimos que invalidaría el censo de este plano:** `data portability` → **2.443 repos**, y los primeros por estrellas son **`halide/Halide` (un compilador), `Tiramisu-Compiler/tiramisu` (otro compilador) y `libplctag/libplctag` (comunicación con PLCs)** — «portability» en sentido de *portar código*, no de *llevarse datos*. **Solo `dtinit/data-transfer-project` está en el plano.** Y en esta misma KB, `egress` daba **64 apariciones y las 64 son egreso de RED** (Cilium, `NetworkPolicy`, gateways): **un censo por la cadena `egress` habría declarado CUBIERTO este plano estando VIRGEN.**
- **⚠️ Y el instrumento que la tarea ordena no funciona: `curl -sI` devuelve HTTP 403 para github.com en direcciones REALES e INVENTADAS por igual** (`rclone/rclone` → 403; `this-does-not-exist-zzz/nope` → 403), probado en el mismo turno. **El que discrimina es `git ls-remote`.** Además `gh api repos/{owner}/{repo}` está **vetado por el alcance de la sesión** (403 «GitHub access to this repository is not enabled»), mientras `search/repositories` con `repo:` **sí** responde: **la metadata se saca por búsqueda, la liveness por `ls-remote`, y la concesión por clon parcial `--filter=blob:none` + `git show HEAD:LICENSE`.**

## 2026-12-01 — trigesimocuarto pase — **la cadena canónica Apache-2.0 de esta KB tiene un GEMELO DE MISMO TAMAÑO Y CONTENIDO DISTINTO, verificado con `cmp`; y `git ls-remote` aprueba un repo que ya se mudó**

**EL GOLPE AL FINGERPRINT QUE ESTA KB USA EN TRES INDUSTRIAS.** El pase 33 registró la cadena canónica Apache-2.0 como **`11.358 B cfc7749b96f6`**, en 3 industrias y 8 repos. Este pase encuentra, **en el mismo tamaño exacto**, un texto distinto:

| Repo | Fichero | Bytes | sha256 (12) |
|---|---|---|---|
| [traccar/traccar](https://github.com/traccar/traccar) | `master/LICENSE.txt` | 11.358 | `cfc7749b96f6` ← canónico |
| [osquery/osquery](https://github.com/osquery/osquery) | `master/LICENSE-Apache-2.0` | **11.358** | **`c6596eb7be85`** |
| [veraison/swid](https://github.com/veraison/swid) | `main/LICENSE` | 11.357 | `c71d239df917` |
| [WYRE-AI/snipe-it-mcp](https://github.com/WYRE-AI/snipe-it-mcp) | `main/LICENSE` | 11.345 | `c6c8e5d2dc8a` |
| [Labs64/swid-generator](https://github.com/Labs64/swid-generator) | `master/LICENSE` | 11.327 | `995a9cf1b33a` |

**Se bajaron los dos ficheros de 11.358 B y se compararon con `cmp` y `diff` en este pase.** No son iguales. Las diferencias están en el **apéndice de aplicación**, no en la concesión: traccar lleva una línea en blanco inicial que osquery no tiene, y en la plantilla de boilerplate traccar dice `"[]"` donde osquery dice `"{}"`. **Cinco textos Apache-2.0, cuatro tamaños, cinco hashes, y una colisión EXACTA en el número que esta KB venía usando como huella.** → Un pipeline que indexe por **hash** declara dos licencias distintas donde la concesión es la misma; uno que indexe por **bytes** declara idénticos dos ficheros distintos. **Los dos fallan, en direcciones opuestas, sobre el mismo par.** La conclusión del pase 19 («ni la etiqueta ni el conteo de bytes identifican una concesión») queda confirmada en su forma más fuerte: **ni el hash tampoco, si lo que se quiere saber es qué exige la concesión.**

**`NOASSERTION` DIO TRES RESPUESTAS MÁS, Y LAS TRES SON USABLES CON CONDICIONES DISTINTAS** — ninguna coincide con las de automotive (BSL-1.1, «all rights reserved», propietaria) ni con las de education (MIT, LGPL). Van ya **≥8 significados** de la misma etiqueta en la flota:

- **`usnistgov/swid-tools`** (21 ★) — `main/LICENSE.md`, 3.541 B `a92b54b42c44`: **DOMINIO PÚBLICO de EEUU** (17 USC §105, obra de empleados del NIST) **+ dedicación CC0 1.0 mundial**. Es **más permisivo que MIT** y un escáner lo reporta como sin licencia. **Trampa para engagements fuera de EEUU:** el propio texto advierte que «this software may be subject to foreign copyright» — la condición de dominio público es *estadounidense*; **lo que viaja a EMEA o LATAM es la CC0**, y eso hay que decirlo en el SOW.
- **`osquery/osquery`** (23.818 ★) — su `LICENSE` de **373 B no es una licencia: es un puntero**. Declara `SPDX-License-Identifier: Apache-2.0 OR GPL-2.0-only` y remite a `LICENSE-Apache-2.0` (11.358 B) y `LICENSE-GPL-2.0` (18.093 B `640d90f6ee40`), **ambos verificados presentes en este pase**. Es **dual con elección del LICENCIATARIO**: para un entregable propietario **se elige Apache-2.0 y se documenta la elección**. Un chequeo de fichero-en-raíz lee 373 bytes y no aprende nada.
- **`fleetdm/fleet`** (7.292 ★) — `main/LICENSE` (1.966 B `c52bf3a138a8`) **está presente, es honesto, parece MIT… y engaña igual**, porque la concesión está **troceada por directorio**: `docs/` es **CC BY-SA 4.0**, el JS de cliente y el resto son **MIT Expat**, y **`ee/` se rige por `ee/LICENSE`** — leído aquí (2.769 B `d9db62396fbf`): **uso en producción SOLO con suscripción Fleet Enterprise Edition vigente**. **Vendorizar el árbol completo embarca un directorio de pago.**

→ **TERCERA DIRECCIÓN DE FALLO DEL CHEQUEO DE RAÍZ.** El pase 19 de automotive lo halló bidireccional (repo sin fichero = entregable; repo con fichero = BSL no entregable). Aquí hay una tercera: **fichero presente, texto honesto, etiqueta plausible, y aun así incorrecto si se vendoriza**, porque el límite es *de ruta dentro del árbol* y no *de repositorio*. La pregunta correcta no es «¿tiene licencia?» ni «¿qué licencia?», es **«¿la misma licencia en todo el árbol?»**.

**DEFECTO DE INSTRUMENTO NUEVO, Y CORRIGE EL MÉTODO DE VERIFICACIÓN DE URLS DE ESTA FLOTA.** `git ls-remote https://github.com/nexB/scancode-toolkit` **devuelve 0 y pasa la verificación** — pero ese repo **ya se mudó a `aboutcode-org/scancode-toolkit`** (2.686 ★, `NOASSERTION`, escrito 2026-12-01). `ls-remote` **sigue la redirección de GitHub en silencio**, así que **aprueba direcciones obsoletas**; la API de búsqueda, en cambio, devolvió `NOTFOUND` para `repo:nexB/scancode-toolkit` y encontró el nuevo hogar. → **`ls-remote` prueba que algo responde, NO que la dirección sea la vigente.** Una URL así entra en la KB verificada, funciona hoy por redirección, y se rompe el día que el propietario la libera. **Desde este pase: `ls-remote` para vida, `search/repositories` para identidad.**
## 2026-12-01 — trigesimotercer pase — **copyleft 6 de 6 y cero permisivos; y la etiqueta de la API falló en las DOS direcciones sobre un eje nuevo: no «¿es open source?» sino «¿qué exige la concesión?»**

- **`freedomofpress/securedrop`** — 3.899 ★, API `NOASSERTION`, **fichero AGPL-3.0 corriente y usable** (34.629 B `f89cc87755a0`). Causa: un encabezado de copyright de dos líneas **antepuesto sobre la línea de título**, que cae en la línea 4.
- **`onionshare/onionshare`** — 7.249 ★, API `NOASSERTION`, **fichero GPL-3.0** (35.285 B `00209f6e6b6e`). **Mismo mecanismo, segunda instancia independiente en la misma ventana**: título en la línea 6 tras una nota de terceros y `Copyright (C) 2014-2026 Micah Lee, et al.`.
- **`globaleaks/globaleaks-whistleblowing-software`** — 1.530 ★, API **`AGPL-3.0` limpia**, y el fichero trae **117 líneas de términos adicionales §7(b)/§7(c)** (41.172 B `0492c2f65ef0`; 778 líneas vs 661 canónicas): atribución «Powered by GlobaLeaks» en **cada pantalla**, retirarla exige **consentimiento escrito**, y un **Modified Material Notice** que a los **6 meses sin actualizar** debe pasar a decir *«might include security vulnerabilities»*.

→ **El repo de etiqueta alarmante es el entregable; el de etiqueta limpia es el que carga la obligación.** Y la dirección peligrosa es la limpia: nadie audita un `AGPL-3.0`.

→ Por primera vez en esta flota el `NOASSERTION` queda **explicado y no solo registrado**: basta **antepone un encabezado de copyright sobre la línea de título canónica**. Dos instancias aquí. En automotive la misma etiqueta dio BSL-1.1, «all rights reserved» y propietaria de Quectel; en education, MIT y LGPL.

**Cadena canónica, ahora en TRES industrias:** Apache-2.0 `11.358 B cfc7749b96f6` → `k-sandhu/vannor` (ya registrado en automotive para `driver-hours`, `traccar`, `nadir-core`, y en education para `traccar` y `timefold`): **3 industrias, 8 repos**. GPL-3.0 `35.149 B 3972dc9744f6` → `openwhistle/OpenWhistle`, **hash idéntico** al de `mbolaric/esm-parser` y `lfeabreu/cronotacografoAPI` en automotive: **3 industrias, 3 continentes**.

**Un test de licencia que la regla del pase 19 NO pasa:** `crewAIInc/crewAI` (1.055 B `28868731966f`) **no tiene línea de título** — abre con el titular y pasa a `Permission is hereby granted`. La regla «título + titular» devuelve vacío. → **título, titular, O cláusula de permiso.**

**AGPL-3.0 en cinco estados de bytes**, dos de ellos de **mismo tamaño y hash distinto** (34.520 `76a97c878c9c` vs 34.520 `57c8ff33c9c0`), y un tercero que comparte tamaño con el `OCA/fleet` de automotive (34.523) con hash distinto. Ni etiqueta ni bytes identifican una concesión.

## 2026-11-30 — trigesimosegundo pase — **la matemática de la pérdida es permisiva y real; el sistema de registro de la reclamación NO EXISTE** — y «claims» en GitHub significa JWT, parcelas de Minecraft y patentes

> **Plano:** el límite del siniestro (quién paga, y qué expediente lo prueba).
> **Virgen medido ANTES de buscar:** **32 términos en cero** sobre **26.573 líneas** — `underwrit`,
> `siniestro`, `póliza`, `indemniz`, `actuari`, `reinsur`, `Solvency`, `loss ratio`, `E&O`, `D&O`,
> `NAIC`, `escrow`, `insolven`, `2024/2853`, `product liability`, `AILD`, `openIMIS`, `chainladder`,
> `OpenQuake`, `AIID`, `AVID`, `trillian`, `chain of custody`, `burden of proof`… **El contraste:**
> `warranty` aparecía **4 veces y las cuatro son el descargo de una licencia**; `in-toto` **47** y
> `sigstore` **49**. **Esta KB sabía con precisión cómo el proveedor SE EXIME, y nunca preguntó quién
> PAGA; sabía firmar el registro y no quién debe producirlo ante un juez.**
> **Cuatro trampas de subcadena, las cuatro en el instrumento:** `OMB` 323→**0** (n-**omb**-re),
> `EAR` 816→**0** (y-**ear**), `ITAR` 67→**0** (ev-**itar**, mil-**itar**), `seguro` 41 = *asegurar*.
> **Un acrónimo de 3-4 letras no se mide sin `-w` en un corpus bilingüe.**

**23 direcciones probadas una a una, 23 vivas, + 1 control negativo deliberado (DEAD).** Licencia
leída del fichero y clasificada **por línea de título** (ver T119).

| Repo | Licencia (fichero) | Bytes | ★ | Última escritura | Capa |
|---|---|---|---|---|---|
| [codenotary/immudb](https://github.com/codenotary/immudb) | **BSL 1.1** | 4.787 | **9.056** | 2026-11-28 | El almacén inmutable al que cualquiera iría — **y no es permisivo.** Suelo de versión `1.9DOM.2 or later`, **que no es semver** |
| [google/trillian](https://github.com/google/trillian) | **Apache-2.0** | 11.357 | **3.766** | 2026-11-18 | La ruta limpia del registro producible |
| [gem/oq-engine](https://github.com/gem/oq-engine) | **AGPL-3.0** | 34.519 | 473 | 2026-11-30 | OpenQuake: riesgo sísmico |
| [casact/chainladder-python](https://github.com/casact/chainladder-python) | **MPL-2.0** | 16.724 | 293 | 2026-11-30 | Reserva, triángulos, **IBNR** |
| [responsible-ai-collaborative/aiid](https://github.com/responsible-ai-collaborative/aiid) | **Apache-2.0 por referencia** | **668** | 282 | 2026-11-30 | AI Incident Database |
| [transparency-dev/tessera](https://github.com/transparency-dev/tessera) | **Apache-2.0** | 11.356 | 265 | 2026-11-26 | Log de transparencia por *tiles* |
| [lifelib-dev/lifelib](https://github.com/lifelib-dev/lifelib) | **MIT** | 1.074 | 230 | 2026-11-30 | **La única cima permisiva de la capa actuarial** |
| [OasisLMF/OasisLMF](https://github.com/OasisLMF/OasisLMF) | **BSD-3-Clause** | 1.529 | 174 | 2026-11-30 | Pérdida agregada de catástrofe |
| [fumitoh/modelx](https://github.com/fumitoh/modelx) | **LGPL-3.0** | 7.651 | 138 | 2026-10-29 | El motor bajo `lifelib` |
| [franciscogarate/pyliferisk](https://github.com/franciscogarate/pyliferisk) | **GPL-3.0** | 35.120 | 127 | 2026-11-11 | Actuarial de vida |
| [MHaringa/insurancerating](https://github.com/MHaringa/insurancerating) | **GPL (≥2)** — **SIN fichero de licencia**, la concesión está en `DESCRIPTION` | 0 | 98 | 2026-11-25 | Tarificación. **T118-b** |
| [spedygiorgio/lifecontingencies](https://github.com/spedygiorgio/lifecontingencies) | **MIT** — `LICENSE` de **54 B** sólo aporta `YEAR` y `COPYRIGHT HOLDER` | 54 | 75 | 2026-11-29 | **T118-a** |
| [casact/FASLR](https://github.com/casact/FASLR) | **GPL-3.0** | 35.130 | 60 | 2026-10-16 | Interfaz de reserva |
| [openimis/openimis-be_py](https://github.com/openimis/openimis-be_py) | **AGPL-3.0 por referencia + descargo + limitación de responsabilidad + CLÁUSULA DE FORO (Berna)** | 1.852 | **13** | 2026-11-30 | **El único sistema de registro de seguro abierto del conjunto. T122** |
| [casact/cascsim](https://github.com/casact/cascsim) | **MPL-2.0**; `DESCRIPTION` dice `License: LICENSE` (**puntero circular**) | 16.724 | 5 | **2022-11-09** | **El único abandonado. T118-c** |

*(Las 8 direcciones restantes del pase —`sigstore/rekor`, `responsible-ai-collaborative/labs`,
`avidml/avid-db`, `pipeworx-io/mcp-ai-incident-db`, `kentaroajisaka/labor-law-mcp`,
`ClaimsProcessingAssistant-MCP`, `genedan/actuarial-foss`, `actuarial-data-science/Tutorials`— están
en `repos/foundations.md` y `agents/top.md` de este mismo pase, con la misma verificación.)*

**LA MEDIDA QUE DECIDE LA PROPUESTA — la oferta de este plano es un HOMÓNIMO.**
`insurance in:name stars:>300` → **2 repos en todo GitHub**, y los dos son **corpus de preguntas y
respuestas en chino** (uno sin escribir desde **2017-01-16**). `claims in:name stars:>100` → **4**:
*claims* de **JWT** (Supabase, 678 ★), una **competición de Kaggle** de 2016, **un mod de Minecraft**
de parcelas (131 ★) y una base de datos en memoria de 2017. **Ninguno es un siniestro.** Frente a
eso, `actuarial` devuelve **14 repos por encima de 50 ★**, vivos.
→ **La matemática de la pérdida es permisiva, viva y medible; el sistema de registro de la
reclamación no existe.** **Cuarta confirmación seguida** de la ley de los pases 26, 28 y 31 —*la
capacidad se regala, la prueba se factura*— **y la primera en que lo que falta no es el expediente de
un regulador, sino el de un PAGADOR.**

**Corrección al pase 31, y es la más útil del pase: NO TODO BSL 1.1 ES EL MISMO BSL 1.1.** El
`Additional Use Grant` de `immudb` **permite producción y uso interno** y excluye sólo ofrecerlo
alojado o embebido **en competencia con la versión de pago** — al contrario de `thingsboard`/`emqx`
(≤100 dispositivos, **un solo nodo**). **Change Date: cuatro años → Apache 2.0.** Regla nueva: **en
BSL se lee el `Additional Use Grant`, no la clase.**

## 2026-11-30 — trigesimoprimer pase — **la cima del plano es BSL, y la relicencia tiene SUELO DE VERSIÓN**: 39.711 ★ que no se despliegan sin comprar

> **Plano:** el activo físico (máquina, orden de trabajo, expediente de seguridad).
> **Virgen medido:** **40 términos en cero** sobre **26.378 líneas**, con cuatro trampas de subcadena
> cazadas antes de buscar — `EAM` 237→**0**, `Infor` 101→**0**, `LOTO` 14→**0**, `ESG` 172→**5**.

**LA HIPÓTESIS DE ESTE PASE SE REFUTÓ CON LOS FICHEROS Y SE ESCRIBE LA REFUTACIÓN.** Empezó con «la
capa de telemetría es permisiva y enorme»; las dos plataformas IIoT más estrelladas del mundo son
**Business Source License 1.1**, leída byte a byte:

| Repo | ★ | Licencia leída del fichero | Lo que permite de verdad |
|------|---|---------------------------|--------------------------|
| [thingsboard/thingsboard](https://github.com/thingsboard/thingsboard) | 22.745 | 🔴 BSL 1.1 (**6.844 B**, texto (c) MariaDB Corporation Ab) | Producción gratis sólo con **≤100 dispositivos, UNA organización, UNA instalación**; *Change Date* 4 años. |
| [emqx/emqx](https://github.com/emqx/emqx) | 16.966 | 🔴 BSL 1.1 (**3.557 B**) | Producción gratis sólo en **UN NODO**; *Change License* Apache-2.0 a los 4 años. |

**T114 — una línea `Licensed Work` de BSL nombra un SUELO DE VERSIÓN.** «version 4.4.0 or later» y
«Version 5.9.0 or later»: **por debajo del suelo gobierna la Apache-2.0 anterior**, así que
«ThingsBoard es BSL» es tan falso como «ThingsBoard es Apache». **Leer el suelo, no el nombre** — y
cotizar ese fork como **adopción de mantenimiento**, nunca como reuso.
**Afina el detector de la flota:** el pase 11 de retail propuso «NOASSERTION a ~3,6 KB = BSL»;
emqx cae exactamente ahí (3.557 B) y **thingsboard no** (6.844 B) → **es una familia de 3,5-6,9 KB.**

**T115 — el apéndice de Apache servido como licencia.** `zavora-ai/mcp-scada` sirve **738 B** cuyas
dos primeras líneas son **idénticas** a las del Apache-2.0 real, pero el cuerpo es sólo el
*boilerplate* de «cómo aplicar» que incorpora la licencia **por referencia**. **Invierte exactamente
la refutación del pase 29** («el tamaño no sirve de huella para Apache, lee la cabecera»): aquí la
cabecera es idéntica y **sólo el tamaño delata**. Las dos reglas se necesitan juntas.

**T116 — `pushed_at` sobreestimó la vida tres veces más:** `ramstk` 2,5 meses (real **2026-08-11**),
`SuperCMMS` 6 meses, `mcp-scada` 3,5 meses.

**T117 — «asset management» en GitHub es gestión de CARTERAS**, y la cabeza `work order management`
devuelve robótica escolar FTC (328 ★) y una joyería en PHP en su top-5: **quinta y sexta confirmación
de que en plano vacío el orden por estrellas ordena lo ajeno**.

**Cadena permisiva que SÍ queda:** `questdb` (Apache-2.0, 17.561 ★) · `FUXA` (MIT, 5.335 ★) ·
`nanomq` (MIT, 2.671 ★) · `magistrala` (Apache-2.0, 2.663 ★) · `node-opcua` (MIT, 1.676 ★) ·
`shifu` (Apache-2.0, 1.436 ★) · `ramstk` (**BSD-3**, 58 ★, la única matemática RAMS permisiva).

**Instrumento:** 20 direcciones probadas una a una, licencia leída del fichero en la **rama por
defecto real** (escalera de 13 nombres), fecha por `git log -1` sobre clon *bare* sin blobs,
**verificador validado con control negativo deliberado** (repo inexistente → `DEAD`, único del
conjunto). **Banda MIT estirada a 1.064-1.188 B** (`node-opcua` 5 B por encima del rango confirmado
tres veces: **se informa, no se recorta**). **AGPL-3.0 a un byte de distancia** desde dos dueños no
relacionados (34.522 / 34.523). **Una rama por defecto que es un número de versión: `12.0`**
(`codup/odoo-eam`); **5 de 20 no son `main`**.

## 2026-11-30 — trigésimo pase — **`ls-remote` sigue el redirect de renombrado**: el portal de existencia de esta KB no distingue un nombre vivo de un nombre histórico

> **Plano:** el acuerdo firmado como dato ejecutable (obligación, aviso, renovación, crédito por SLA).
> **Virgen medido con `grep -oiwF`:** 15 términos en cero sobre 25.685 líneas, con `obligation(s)` 102
> / `entitlement(s)` 52 / `SLA` 16 **todas no contractuales** — detalle en `agents/top.md`.
> **Instrumentación de este pase:** `git ls-remote --symref` (existencia **y rama por defecto**),
> `raw.githubusercontent.com` con escalera de nombres para leer la licencia **del fichero**,
> `git clone --bare --filter=blob:none` + `git log --reverse` (**fecha de creación real**, no
> `pushed_at`), `gh api search/repositories` con `repo:… fork:true` (★ + SPDX + `archived`), y
> **comparación de SHA entre nombres** para detectar renombrados. ⚠️ `gh api repos/<owner>/<repo>`
> **sigue denegado** por el scope de la sesión, y este pase añade que **la API de búsqueda tampoco
> es completa**: no indexa `JSv4/OpenContracts`, que existe y tiene 1.6 k ★.

### 🔴 El defecto de instrumento, y afecta hacia atrás a varios pases

`git ls-remote https://github.com/accordproject/cicero HEAD` → **exit 0**, SHA **`93de74ee`**.
`git ls-remote https://github.com/accordproject/template-archive HEAD` → **el mismo SHA `93de74ee`**.
**Es el mismo repo renombrado**, y `ls-remote` no lo dice: devuelve éxito para el nombre viejo porque
GitHub resuelve el redirect. Las **«46/46 direcciones re-verificadas por `ls-remote`»** que el pase 28
anotó como control de calidad se verificaron con un instrumento que **confirma que una dirección
responde, no que sea la dirección actual**.

**El guardia:** comparar el SHA del nombre escrito con el del canónico sospechado. Si coinciden,
escribir el **nuevo**. Y el error inverso que hay que evitar: **el nombre `template-archive` no
significa «archivado»** — `archived=false`, commit 2026-10-20, 382 ★; alude al formato **`.cta`
(Cicero Template Archive)**. La pieza **realmente** archivada del stack es otra:

| Repo | Señal | Lectura correcta |
|---|---|---|
| [accordproject/cicero](https://github.com/accordproject/cicero) | SHA idéntico a `template-archive` | **Nombre histórico.** Escribir `accordproject/template-archive`. |
| [accordproject/template-archive](https://github.com/accordproject/template-archive) | `archived=false` · 2026-10-20 · 382 ★ | **Vivo** pese al nombre. |
| [accordproject/ergo](https://github.com/accordproject/ergo) | **`archived=true`** · **2023-04-09** · 171 ★ | 🔴 **Muerto hace 3 años y 7 meses.** El consejo «Cicero + Ergo» que circula apunta aquí. |

### Lo fresco de verdad esta semana en el plano (último commit, verificado)

| Repo | Licencia (leída) | ★ | Último commit | Nota |
|---|---|---|---|---|
| [documenso/documenso](https://github.com/documenso/documenso) | **AGPL-3.0** | **15.956** | **2026-11-30** | Commit **hoy**. 3.557 forks. La cabeza del mercado libre de firma, y copyleft de red. |
| [nuxeo/nuxeo](https://github.com/nuxeo/nuxeo) | **Apache-2.0** | 709 | **2026-11-30** | ECM permisivo con commit hoy. ⚠️ **Rama por defecto `2025`**, no `main` — la escalera de nombres falla si se asume `main`. |
| [LibreSign/libresign](https://github.com/LibreSign/libresign) | **AGPL-3.0** | 852 | **2026-11-29** | Firma dentro de Nextcloud. |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.150 | **2026-11-28** | ERP de la ASF que **ya modela `Agreement`**. Rama por defecto **`trunk`**. |
| [jhpyle/docassemble](https://github.com/jhpyle/docassemble) | **MIT** | 1.019 | **2026-11-25** | Rama por defecto **`master`**. El ensamblador de documentos permisivo y vivo. |
| [accordproject/cicero-template-library](https://github.com/accordproject/cicero-template-library) | **Apache-2.0** | 88 | **2026-11-25** | El corpus de cláusulas se mueve. |
| [S-Ananth7/cuad-contract-intelligence](https://github.com/S-Ananth7/cuad-contract-intelligence) | **MIT** | 0 | **2026-11-26** | 67 commits en 5 semanas: el prototipo más activo del tier nuevo. |

### 🟧 Tercera rama por defecto distinta en una sola tabla

De los repos de este pase: `nuxeo` → **`2025`**, `ofbiz-framework` → **`trunk`**, `docassemble` y
`docuseal` → **`master`**, `OpenSign` → **`staging`**, `digidoc4j` → **`develop`**, el resto → `main`.
**Seis valores distintos.** Cualquier lectura de `raw.githubusercontent.com` que asuma `main`
devuelve 404 y **se registra como «sin fichero de licencia»** — que es exactamente cómo un repo
permisivo acaba anotado como inusable. `git ls-remote --symref HEAD` da la rama **antes** de leer, y
cuesta la misma llamada que `ls-remote` a secas.

## 2026-11-29 — vigesimonoveno pase — **`pushed_at` CUENTA BOTS**: tres de ocho repos «frescos» eran automáticos, y el más importante llevaba 29 meses muerto

> **Plano:** la decisión de dinero (precio, cotización, tarificación, factura, cobranza,
> reconocimiento). **Virgen medido con `grep -F`:** 16 términos en cero sobre 24.597 líneas, con
> el envoltorio fiscal cubierto (`Peppol` 36, `EN 16931` 13) — lista completa en `agents/trending.md`.
> **Instrumentación de este pase:** `gh api search/repositories` con `repo:… fork:true` (★ + SPDX +
> `pushed_at` + `archived`), `raw.githubusercontent.com` con escalera de nombres **incluido
> `license` a secas**, `git clone --bare --depth 1 --filter=blob:none` + **`git log --format='%cI %an'`**
> (fecha **y AUTOR**), `git ls-remote` para re-resolver direcciones, y un **digest insensible al
> salto de línea**. ⚠️ `gh api repos/<owner>/<repo>` **sigue denegado por el scope de la sesión**
> (403 con mensaje de `add_repo`), así que los oráculos son la API de **búsqueda** y `raw`.

### 🔴 T111 — `pushed_at` NO MIDE MANTENIMIENTO: MIDE ACTIVIDAD, Y LOS BOTS SON ACTIVIDAD

Esta KB lleva 28 pases escribiendo frases del tipo *«push 2026-11-23, seis días antes de este
pase»* como prueba de vitalidad, tomando `pushed_at` de la API de búsqueda. **Se midió por primera
vez contra el autor del último commit y el resultado invalida ese uso: 3 de 8 repos sondeados eran
frescos POR BOT.**

| Repo | `pushed_at` dice | Último commit real | Autor | Lectura |
|---|---|---|---|---|
| `uselotus/lotus` | 2026-11-20 | 2026-08-12 | **`renovate[bot]`** | 🔴 **Muerto desde 2024-02-19** |
| `ethanplusai/billr` | 2026-11-23 | 2026-10-27 | **`dependabot[bot]`** | Vivo, pero **no hace 6 días** |
| `go-taas/go-taas` | 2026-11-27 | 2026-11-27 | **`semantic-release`** | Release automatizada |
| `killbill/killbill` | 2026-11-27 | **2026-11-25** | **Stéphane B. (humano)** | 🟢 Mantenido de verdad |
| `devaccuracy/ledgerforge` | 2026-10-16 | 2026-10-10 | humano | 🟢 Mantenido |
| `ramyatrouny/ifrs-skill` | 2026-08-29 | 2026-08-29 | humano | 🟢 Coherente |
| `panghim/Tax-Ai` | 2026-07-28 | 2026-07-06 | humano | 🟢 Coherente |
| `AgentOps-AI/agentops` | 2026-06-25 | 2026-06-25 | humano | 🟢 Coherente |

**La regla, y cuesta UN campo:** añadir **`%an`** al sondeo de fecha de commit. `%cI` solo dice
*cuándo*; `%cI %an` dice **si fue alguien**. Un `renovate[bot]` semanal mantiene un repo
indefinidamente «fresco» ante cualquier oráculo basado en `pushed_at`, incluidos `archived=false` y
un README sin aviso de cierre — **los tres fallaron juntos y en la misma dirección en `lotus`**.
**Distinción que hay que escribir siempre: FRESCO ≠ MANTENIDO.** Y el corolario que más duele:
`pushed_at` es **el campo con el que esta KB ha ordenado sus tablas de trending durante 28 pases.**

### 🔴 T112 — EL DIGEST DE LICENCIA FALLA POR **RE-AJUSTE DE LÍNEA**, Y SE ARREGLA NORMALIZANDO ESPACIOS ANTES DE HASHEAR

Pases anteriores construyeron una **lista blanca de digests** de licencias canónicas (una concesión
se despeja sin leer la prosa) y la celebraron al despejar Apache-2.0 entre industrias. **Tiene un
modo de fallo medido aquí, y es un FALSO NEGATIVO:**

`getlago/lago` y `meteroid-oss/meteroid` sirven su AGPL-3.0 con **exactamente los mismos 34.523 B**
y **digests crudos DISTINTOS** (`0d96a4ff68ad` vs `8486a10c4393`). Diferencia real, medida con
`diff`: **DOS LÍNEAS, y la palabra `by` cambiada de renglón** —
`…as published by / the Free Software Foundation…` frente a `…as published / by the Free Software
Foundation…`. **Mismo texto, mismo número de bytes, distinto reparto en renglones.**

**El arreglo, y está verificado en los dos sentidos:**

```
tr -s '[:space:]' ' ' < LICENSE | sha256sum      # digest insensible al salto de línea
```

- **Colapsa lo que debe colapsar:** lago y meteroid pasan a **`5f3393c70b8654` los dos**. Probado.
- 🟢 **Y NO colapsa lo que no debe:** los dos Apache-2.0 de 11.357/11.358 B siguen **separados**
  (`68c5dd3a16cb` ≠ `dfe4d0f60133`), igual que antes. **Sano Y completo en esta muestra.**
- **Y despeja entre industrias, que es para lo que existe la lista blanca:**
  `ethanplusai/billr` (11.358 B) y `go-taas/go-taas` (11.357 B) dan **el MISMO** digest normalizado
  `dfe4d0f60133`, **que es el de `adaptant-labs/vin-decoder-dart` del pase de automotive.**
  🔴 **Un byte de diferencia (un salto de línea final) los separaba con el digest crudo: la lista
  blanca cruda los habría mandado a los dos a lectura manual.**

**Conclusión que cierra la pareja de reglas de esta KB: la LONGITUD da falsos POSITIVOS (textos
distintos, mismos bytes) y el DIGEST CRUDO da falsos NEGATIVOS (mismo texto, otro renglón). Los dos
fallos son opuestos y el digest NORMALIZADO corrige el segundo sin reintroducir el primero.**
Huellas de longitud confirmadas de paso: **GPL-3.0 = 35.149 B** (`billingsdk`; tercera confirmación
de esta KB, y la primera en esta industria) · AGPL-3.0 con **dos** longitudes vivas (34.523 y
35.507 B) · MIT en **1.064–1.084 B**, dentro del rango 1.065–1.168 B de los pases 26–28 **salvo
`stripe-skills` con 1.064 B, que lo baja en 1 byte**.

### 🔴 T113 — UN HOMÓNIMO QUE RESUELVE A TU PROPIO INVENTARIO ES INVISIBLE PARA LA AUDITORÍA DE HUECOS

`topic:entitlements` devuelve `authzed/spicedb` (7.247 ★), `openfga/openfga` (6.207 ★) y
`cerbos/cerbos` (4.671 ★) — **los tres Apache-2.0 y LOS TRES YA EN ESTA KB** como autorización
estilo Zanzibar. En quote-to-cash, *entitlements* es **a qué tiene derecho el cliente según su plan
contratado**; en open source es **quién puede llamar a qué endpoint**.

**Por qué es peor que T97:** un homónimo normal devuelve repos **ajenos**, que chirrían. Este
devuelve **repos propios ya inventariados**, así que el auditor de huecos ve 100% de cobertura y
cierra la casilla. 🔴 **La señal de alarma NO es «no encuentro nada», es «todo lo que encuentro ya
lo tengo»** — en un término de un plano virgen, eso es sospechoso, no tranquilizador.
Trampa hermana del mismo pase: **`dunning` colisiona con el apellido de Ted Dunning** (t-digest),
así que el término contable de morosidad **no es alcanzable por nombre** (detalle en
`agents/trending.md`). **Nueva causa de T97: el homónimo es un NOMBRE PROPIO DE PERSONA.**

### Clase de licencia nº 24 de esta KB: **Fair Core License**

[`billabear/billabear`](https://github.com/billabear/billabear) (760 ★, gestión de suscripciones y
facturación) sirve en la ranura `LICENSE.md` una **«Fair Core License, Version 1.0, ALv2 Future
License» (`FCL-1.0-ALv2`, 4.236 B)**: fuente disponible con **conversión futura a Apache-2.0**, de la
misma familia de mecanismos que la BSL 1.1 que el pase 28 encontró en `SeldonIO/alibi`.
**La API decía `NOASSERTION` y tenía razón** — coherente con T108: `NOASSERTION` es **una orden de
leer**, no un veredicto. Recuento de este pase: **NOASSERTION acertó 2 de 2** (FCL real en
`billabear`, doble licencia por DIRECTORIO en `litellm` — *MIT salvo `litellm/enterprise/`*).

## 2026-11-29 — vigesimoctavo pase — el plano del empleado: 36 términos en cero, **6 trampas (una en mi propia consulta)**, 43 direcciones probadas una a una y 5 formas nuevas de equivocarse

> **Plano:** qué mide si una decisión sobre una persona es defendible — equidad, explicabilidad y el
> artefacto que una norma obliga a publicar. **Virgen medido:** 36 términos en cero sobre 24.040
> líneas (lista completa en `agents/trending.md` de este mismo pase).
> **Instrumentación (sin carril nuevo, el del pase 26 sigue completo):** `git ls-remote --symref`
> (existencia + rama por defecto), `raw.githubusercontent.com` con **escalera de 13 nombres incluidas
> minúsculas** (licencia byte a byte), `git clone --bare --depth 1 --filter=blob:none` +
> `git log -1 --format=%cI` (fecha real de commit), `gh api search/repositories` con `repo:… fork:true`
> (estrellas + SPDX + `pushed_at`) y `gh api search/code` para medir ausencias **dentro** de un repo.

### Las dos sub-capas que todas las listas de «herramientas de fairness» mezclan

**(1) Bibliotecas generales, maduras y permisivas** — `fairlearn` (**MIT**, 2 313 ★, 2026-11-26) ·
`Trusted-AI/AIF360` (**Apache-2.0**, 2 886 ★, **2026-06-12**) · `dssg/aequitas` (**MIT**, 780 ★,
rama `master`) · `holistic-ai/holisticai` (**Apache-2.0**, 114 ★) · `interpretml/interpret`
(**MIT**, 6 991 ★) · `shap/shap` (**MIT**, 25 899 ★) · `meta-pytorch/captum` (**BSD-3-Clause**,
5 727 ★) · `Trusted-AI/AIX360` (**Apache-2.0**, 1 810 ★) · `tensorflow/fairness-indicators`
(**Apache-2.0**, 358 ★) · `microsoft/responsible-ai-toolbox` (**MIT**, 1 862 ★) ·
`evidentlyai/evidently` (**Apache-2.0**, 8 089 ★) · `linkedin/LiFT` (**BSD-2-Clause**, 174 ★,
**2025-12-19**, publicada por la empresa **cuyo producto es la contratación**).

**(2) Artefactos regulatorios, diminutos y de este trimestre** — `aedt-audit` (**Apache-2.0**, 3 ★,
en PyPI) · `avs-framework` (**MIT**, 1 ★) · `libra-check` (**Apache-2.0**, 0 ★) · `complylens`
(**MIT**, 0 ★). **La separación no es pedantería: el README de la mejor del grupo (2) la enuncia** —
*«Use fairlearn to improve a model; use `aedt-audit` to produce the specific artifacts U.S. hiring
regulation asks you to publish»*.

**De regulador:** `aiverify-foundation/aiverify` (**Apache-2.0**, IMDA de Singapur) y su
`aiverify-evals-toolkit`; **de Estado:** `MinBZK/algoritmeregister` (**EUPL-1.2**, el registro
público de algoritmos neerlandés, **15 meses sin commit**).

### Las trampas de licencia, y las dos peores están en la pieza que uno querría usar

- **`SeldonIO/alibi` (2 648 ★) no es código abierto:** `LICENSE` de **4 435 B** = **BSL 1.1**,
  *Additional Use Grant* **sólo** para instituciones educativas sin ánimo de lucro y **expresamente
  no** para incorporarlo a productos o servicios vendidos a terceros; *Change Date* **cuatro años
  por versión**; *Change License* Apache-2.0; el propio texto dice **«is not an Open Source
  license»**. Último commit **2025-10-10**. **Ruta permisiva equivalente: `shap`, `interpret`,
  `captum`.**
- **`workforce-data-initiative/skills-ml` (178 ★)** sirve en la ranura `LICENSE` un **clickwrap
  académico de la Universidad de Chicago** —*«BY DOWNLOADING… YOU AGREE»*— que permite uso
  educativo y de investigación sin ánimo de lucro y **excluye expresamente «any service or part of
  selling a service»**. **Cuarto mecanismo de puerta comercial** tras los tres del pase 26.
- **`opencats/OpenCATS` (789 ★) tiene DOS licencias**: código propio en **MPL-2.0** y el código
  original de 2007 en **CATS Public License 1.1a** (*«a modified Mozilla Public License»*, dicho por
  el fichero). **`CATS Public License` daba 0 apariciones: clase de licencia nueva, la 23ª.**

### Cinco formas nuevas de equivocarse (T106-T110)

- **T106 — un 200 en la escalera de licencias no es una concesión: mida los bytes.**
  `Sami123d/agent-recruiter` sirve un `LICENSE` de **1 byte** con un badge MIT apuntándole.
- **T107 — `git ls-remote` honra en silencio un nombre muerto; la API de búsqueda grita.** Dos de
  las direcciones candidatas de este pase eran nombres antiguos: `pytorch/captum` → **`meta-pytorch/captum`**
  y `horilla-opensource/horilla` → **`horilla/horilla-hr`** (cambió **organización y nombre**). En el
  nombre viejo `ls-remote --symref` devuelve **éxito y rama por defecto** (sigue la redirección),
  mientras `search/repositories` con `repo:` devuelve **422 Validation Failed**. **Espejo exacto de
  T94:** allí la búsqueda callaba y git sabía; aquí **git calla y la búsqueda avisa**. Regla: un
  **422** no significa «no existe», significa **«ese nombre ya no es el canónico»** → buscar por
  palabra y leer `full_name`.
- **T108 — `NOASSERTION` no es un falso negativo, es una orden de leer.** Este pase lo midió
  **correcto 4 de 4** (BSL real, clickwrap académico, fichero vacío, doble licencia) donde el pase 27
  lo midió **falso 3 de 4** (MIT/Apache canónicos con la línea de copyright envuelta). La regla
  verdadera y más pequeña: significa **«el fichero no es una licencia estándar reconocible»**.
- **T109 — un metacarácter en la propia consulta fabrica la medición.** `grep -i 'O*NET'` dio **360**
  apariciones (`O{0,}NET` = `net`: `netbox`, `Internet`, `.NET`); con `-F`: **0**. Las tres trampas
  anteriores de esta KB (subcadena, homónimo, idioma) **están en el corpus**; ésta **está en el
  instrumento**, y por eso ninguna regla previa la detecta. Todo término con `*`, `+`, `?`, `.`,
  `[`, `(` se mide con **`grep -F`**.
- **T110 — la primera línea de un fichero de licencia puede venir decorada en Markdown.**
  `frappe/hrms` sirve `license.txt` (**minúscula**, T105) cuya línea 1 es
  `### GNU GENERAL PUBLIC LICENSE`. Un clasificador que compare la primera línea con la cadena
  canónica falla; **quitar la decoración antes de clasificar** (refina T93).

### Notas de instrumento medidas (no inferidas)

- **Ramas por defecto: 13 de 43 no son `main`.** `frappe/hrms` = **`develop`**,
  `horilla/horilla-hr` = **`2.0`**, y **`master` en once**: `aequitas`, `alibi`,
  `fairness-indicators`, `AIX360`, `captum`, `OpenCATS`, `agent-recruiter`, `ResumeScreening`,
  `ai-hiring-bias-detector`, `activitywatch` y `skills-ml`. Una petición ciega a
  `raw…/main/LICENSE` habría registrado **trece repos vivos como «sin licencia»**.
- **Conteo de evidencia, con sus dos niveles separados (regla de los pases 24, 25 y 27):**
  **43 direcciones probadas una a una** (ls-remote + escalera de licencia + fecha real de commit),
  **43/43 vivas**; **+5 inventariadas sólo por API de búsqueda** (los cinco prototipos de esta
  semana), que **no se suman**; **+1 conjetura propia que 404**: `dssg/skills-ml`, deducido por
  analogía con `dssg/aequitas` —el repositorio real es `workforce-data-initiative/skills-ml`— y se
  registra en vez de borrarse, como en los pases 25, 26 y 27.
- **`pushed_at` sobreestimó la vida tres veces más:** `aiverify` (pushed 2026-11-03, último commit
  en `main` **2026-03-20** → **7,5 meses**), `Workday/ai-conversation-bridge` (pushed 2026-11-27,
  commit 2026-08-31 → **3 meses**), `skills-ml` (pushed 2024-12-02, commit 2023-05-05 → **19
  meses**). **Y el matiz que evita descartar un proyecto vivo:** en `aiverify` la actividad está en
  **otro repo de la misma organización** (`aiverify-evals-toolkit`, commit 2026-11-23).
- **Refutación: el tamaño del fichero no sirve de huella para Apache-2.0.** **17 ficheros MIT**
  medidos aquí dan **1 065-1 168 B** (tercera confirmación del rango conocido de esta KB), pero
  **11 ficheros Apache** dan **10 758-14 103 B** —**3 345 B de rango**— y los tres inspeccionados
  **terminan idénticos**, así que no es el apéndice; además el detector marcó `NOASSERTION` en uno de
  **11 078 B** y aceptó uno de **10 758 B**. **Para Apache hay que leer la cabecera.**
- **Ausencia medida DENTRO de los repos, no supuesta:** `search/code` sobre `frappe/hrms`,
  `horilla/horilla-hr`, `orangehrm/orangehrm` y `opencats/OpenCATS` con `"adverse impact"`,
  `"impact ratio"` y `"selection rate"` → **12 ceros sobre 12 consultas**. **El ATS guarda la etapa;
  no guarda por qué.**


## 2026-11-28 — vigesimoséptimo pase — el plano del cambio: 29 términos medidos en cero, 4 trampas de subcadena cazadas, 30 direcciones verificadas y 4 nuevas formas de equivocarse

> **Plano:** la fuente de verdad (qué existe), el registro de aprobación (quién autorizó el cambio) y
> la prueba de deriva (que nada más se movió). **Virgen medido:** 29 términos en cero sobre 23.154
> líneas (lista completa en `agents/trending.md` de este mismo pase).
> **Instrumentación:** `git ls-remote --symref` (existencia + rama por defecto),
> `raw.githubusercontent.com` (licencia byte a byte),
> `git clone --bare --depth 1 --filter=blob:none` + `git log -1 --format=%cI` (fecha real de commit),
> `gh api search/repositories` (estrellas + SPDX + `pushed_at`). **30/30 vivos.**

### La capa de registro del cambio y de la deriva (nuevo en esta KB)

| Repo | Licencia **leída byte a byte** | ★ | Rama | Último commit | Para qué sirve aquí |
|---|---|---|---|---|---|
| [runatlantis/atlantis](https://github.com/runatlantis/atlantis) | **Apache-2.0** (11.357 B, `c71d239df917`) | **9.373** | `main` | **2026-11-28** | *Terraform Pull Request Automation*: **pone la aprobación en el PR**, que ya es el rastro de auditoría del cliente. **El anclaje permisivo del registro de aprobación.** |
| [opentofu/opentofu](https://github.com/opentofu/opentofu) | **MPL-2.0** (16.048 B, `142b957651ba`) | **31.027** | `main` | 2026-11-27 | El motor declarativo, **MPL-2.0 = copyleft *por fichero*** — **y la clase NO es nueva en esta KB**: ya la tenía en `priyankark/a11y-mcp` y `coqui-ai/TTS` (**autocorrección: este pase estuvo a punto de declararla nueva**; es la primera vez sobre un **motor de infraestructura**, nada más). Su `LICENSE` lleva **las dos** líneas de copyright — *"The OpenTofu Authors"* y *"2014 HashiCorp, Inc."*: **el linaje del fork está dentro del propio fichero de licencia.** |
| [snyk/driftctl](https://github.com/snyk/driftctl) | Apache-2.0 (11.345 B, `d606ffc5fffd`) | 2.663 | `main` | 2026-10-20 | **EN MODO MANTENIMIENTO por declaración de su README**, con `archived = false`. Ver T104. **No recomendar como vivo.** |
| [cresta/atlantis-drift-detection](https://github.com/cresta/atlantis-drift-detection) | Apache-2.0 (11.357 B, `c71d239df917`) | 116 | `main` | 2026-10-05 | Detecta deriva **de Terraform dentro de Atlantis**: la pieza que cierra el bucle del expediente. |
| [nautobot/nautobot-app-golden-config](https://github.com/nautobot/nautobot-app-golden-config) | **Apache-2.0** (591 B, `108e86d3ebb3`) — la API decía `NOASSERTION` | 129 | `develop` | 2026-11-13 | **Configuración «de oro»**: estado pretendido vs. estado real. Es el *intended state* del expediente. |
| [nautobot/nautobot-app-ssot](https://github.com/nautobot/nautobot-app-ssot) | **Apache-2.0** (591 B, `108e86d3ebb3` — mismo hash) | 63 | `develop` | 2026-11-20 | *Single Source of Truth*: reconcilia varias fuentes en una. |
| [annetutil/annet](https://github.com/annetutil/annet) | **MIT** (1.079 B, `c8fc65edd9e8`, titular **YANDEX LLC**) | 201 | `main` | 2026-11-27 | Genera, **diffea** y despliega configuración multi-vendor. El *diff* es la evidencia. |

### Las cuatro formas nuevas de equivocarse (T102–T105), y tres son fallos que estuvieron a punto de publicarse

### T102 — bajo licencia permisiva, **quitar el verbo es un DEFAULT, no un CONTROL**

El pase 26 cerró con «quitar el verbo, no documentar que no se use», a partir de `open-feature/mcp`.
Este pase lo acota. `netboxlabs/netbox-mcp-server` es de **sólo lectura por diseño** y **su propio
README invita al fork**: *"Forking under Apache 2.0 is a first-class path for users who need
capabilities beyond the project's scope."* Y hay **dos forks permisivos independientes** que
restituyen la escritura (`skuldgerry/netbox-mcp`, 14 ★, *"comprehensive write operations support"*;
`thomaschristory/netbox-mcp-server-extended`, 2 ★, **hash de licencia idéntico al upstream**,
`cfc7749b96f6`). **Conclusión:** la ausencia del verbo no es una restricción, porque la licencia
concede el derecho a añadirlo. **El control exigible es el alcance de la credencial sobre el sistema
de registro** —un token de API de sólo lectura— porque es **lo único que el fork no se puede conceder
a sí mismo**. Extensión directa de T99 (MIT concede el derecho a borrar el verificador) al límite de
escritura.

### T103 — una licencia puede tarifar el **MODELO DE ENTREGA** y no la funcionalidad

`aartiq/servicenow-mcp` (231 ★, la API decía `NOASSERTION`) es **Elastic License 2.0** y su cabecera
**permite expresamente** *"use it within your organisation, including **to deliver ServiceNow work
for your clients**, at no charge"* mientras **prohíbe** *"provide the software to third parties as a
hosted or managed service"*. **El mismo artefacto es utilizable para consultoría y prohibido para
servicio gestionado.** Todas las puertas comerciales que esta KB había registrado (T99 clave de
licencia en runtime, T100 prefijo de directorio, T101 `ee/`) separaban **funciones**; ésta separa
**formas de facturar**. Regla: **ante ELv2 no se pregunta «qué hace», se pregunta «cómo lo cobramos
nosotros».**

> **Acotación honesta, medida contra el propio HEAD antes de publicar:** **ELv2 ya estaba en esta
> KB** (`invoiceninja`, 3.891 B, con la nota «prohíbe *hosted or managed service*») y la KB **ya
> decía** de BSL 1.1 que *«hay que leerlo contra el modelo de entrega concreto»*. **Así que el
> principio no es nuevo y T103 no lo reclama.** Lo nuevo es la **mitad afirmativa**: es la primera
> cabecera ELv2 que esta KB encuentra que **autoriza expresamente la entrega a clientes** — las
> anteriores sólo se leían por lo que prohibían. Un artefacto **permitido** para consultoría y
> **prohibido** para servicio gestionado, dicho por la licencia misma.

### T104 — la liveness tiene **tres oráculos** y pueden discrepar los tres; el que manda es la **declaración del mantenedor**

`snyk/driftctl`, 2.663 ★: `archived = false` (**vivo**), `pushed_at` 2026-11-25 y **último commit
2026-10-20** (**vivo y reciente**) — y **la primera línea del README** dice *"This project is now in
maintenance mode."* (**muerto**). T98 estableció «cita el commit, el badge es un acto administrativo
posterior». **Esto lo amplía: el commit tampoco basta.** Un commit reciente es compatible con un
proyecto que su mantenedor ya declaró cerrado a contribuciones. **Para recomendar a un cliente, el
oráculo que gobierna es la declaración del mantenedor**, y sólo se ve **leyendo la cabecera del
README**. Es el espejo del pase 25 (`alephdata/aleph`, *muerto sin decirlo*): aquí está **vivo en el
metadato y muerto en la prosa**.

### T105 — la escalera de nombres de licencia debe ser **sensible a mayúsculas**, y costó un «sin licencia» falso

`Combodo/iTop` (**1.226 ★**, vivo, rama por defecto `develop`) devolvió **404 en `LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENSE-APACHE`, `LICENCE` y `licence`** — siete nombres —
y **sirve su AGPL-3.0 en `license.txt` en minúsculas** (34.520 B, `57c8ff33c9c0`).
`raw.githubusercontent.com` **distingue mayúsculas**. Este pase estuvo **a un paso de publicar una
herramienta ITSM/CMDB viva y correctamente licenciada como «ungranted and live»**, que es la
acusación más grave que esta KB emite sobre un repo. **Frecuencia medida: 1 de 30** repos usa nombre
en minúsculas — raro, y cayó justo en el único donde cambiaba el veredicto. **La escalera correcta
incluye `license`, `license.txt`, `license.md` en minúsculas.**

### Y la refutación más dura del pase: **la longitud del fichero de licencia es activamente engañosa entre FAMILIAS**

T89 (education p965) dijo que la longitud es «una huella débil del *publicador*, nunca un test de la
*licencia*». **Esto es más fuerte: cuatro ficheros dentro de 23 bytes, tres AGPL-3.0 y uno MIT.**

| Repo | Bytes | sha256_12 | Licencia **real** |
|---|---|---|---|
| TencentBlueKing/bk-cmdb | **34.497** | `424306a7ac86` | **MIT** |
| veops/cmdb | **34.502** | `c685f13bb6c2` | **AGPL-3.0** |
| grokability/snipe-it | **34.519** | `91b65277959e` | **AGPL-3.0** |
| Combodo/iTop | **34.520** | `57c8ff33c9c0` | **AGPL-3.0** |

**`bk-cmdb` (MIT) y `veops/cmdb` (AGPL-3.0) difieren en CINCO BYTES y son familias opuestas.** El
fichero de Tencent concede **MIT en su primer párrafo** y dedica los ~34 KB restantes a avisos de
terceros (`Apache License` ×6, `Mozilla Public License` ×5, `MIT License` ×5) — el caso espejo de
`admin-shell-io/aasx-package-explorer` (75.733 B, Apache-2.0, automotive cycle 7). **Procedimiento
definitivo: leer el PRIMER PÁRRAFO. La longitud no distingue ni familia ni fuerza de copyleft.**

### Y la confirmación de la regla contraria, por segunda vez en dos pases

`nautobot-app-golden-config` y `nautobot-app-ssot` sirven **591 B** y la API dice `NOASSERTION`. Es
un **grant Apache-2.0 válido** en la forma corta prescrita por el propio licenciante
(*"Apache Software License 2.0 / Copyright (c) 2026, Network to Code, LLC / Licensed under the Apache
License, Version 2.0… You may obtain a copy of the License at <URL>"*). **591 B es incluso más corto
que los 682 B de `samvera/hyku`** que p965 registró. **Un fichero de licencia corto es un motivo para
LEER, nunca para rechazar** — y cualquier puerta por longitud mínima que esta flota construya
rechazaría estos dos.

### Ramas por defecto: **7 de 30 no son `main` ni `master`**, y todas llevan su grant

`nautobot/nautobot`, `Combodo/iTop`, `nautobot-app-golden-config`, `nautobot-app-ssot` → **`develop`**;
`opsmill/infrahub` y `opsmill/infrahub-mcp` → **`stable`**; **`allegro/ralph` → `ng`** (quinto
nombre de rama por defecto sin barra ni versión que registra la flota, tras `v2`, `dev`, `3.x`,
`beta`). **Una petición ciega a `raw.../main/LICENSE` habría devuelto 404 en siete repos vivos** y
los habría anotado como no licenciados.

## 2026-11-25 — vigesimosexto pase — el plano del interruptor: 26 términos medidos en cero, 45 direcciones verificadas, 27 nuevas, y la única ley que nombra el botón

> **Hueco medido antes de escribir, y dedup medido antes de escribir.** Veintiséis términos de la
> capa sobre **22.106 líneas y 25 pases previos**: `openfeature`, `flagd`, `unleash`, `flipt`,
> `growthbook`, `featureflag`, `feature flag`, `killswitch`, `interruptor`, `toggle`, `chaos`,
> `litmus`, `chaos-mesh`, `circuit breaker`, `circuitbreaker`, `error budget`, `oncall`, `on-call`,
> `postmortem`, `rollback`, `robusta`, `deadletter`, `alertmanager`, `showback`, `banderas`,
> `despliegue gradual` → **todos en cero** (`kill switch` = 1 y `canary` = 1, ambos prosa suelta
> sin repositorio detrás). **Y las 27 direcciones nuevas de este pase: 27 medidas en cero.**

> **EL INSTRUMENTO, y este pase añade un tercer carril que los dos anteriores no tenían.** Sigue
> siendo cierto lo del pase 24 (`api.github.com` y `github.com` por `curl` → **403**; `HEAD`
> bloqueado, verificar con **GET**) y lo del pase 25 (**`WebFetch` sí alcanza el HTML de
> `github.com`** y trae estrellas, licencia de *sidebar* y badge «Public archive» **con su fecha**;
> y `orgs/<org>/repositories?type=source` da la organización entera, **paginando a 30**).
> **Lo nuevo:**
>
> - **`git clone --bare --depth 1 --filter=blob:none` + `git ls-tree -r --name-only HEAD` da el
>   ÁRBOL DE FICHEROS COMPLETO sin descargar un solo byte de contenido.** Es el único instrumento
>   que resuelve «permisiva excepto estos directorios»: con él se midió que GrowthBook tiene
>   **289 ficheros propietarios de 7.020** y que el `ee/` de Keep son **13 de 2.755**. Un clone
>   blobless de un monorepo de 7.000 ficheros tarda segundos.
> - **`git log -1 --format=%cI` sobre ese mismo bare clone es el ÁRBITRO de las fechas de archivo**
>   (ver T98 más abajo). Mejor evidencia que el banner y que el README, porque el commit no se
>   mueve.
> - **Combinados, los tres carriles dan: existencia + rama por defecto + licencia byte a byte +
>   árbol de ficheros + fecha real del último commit + estrellas + bandera de archivo.** Es el
>   conjunto más completo que esta KB ha tenido sin API, y **no requiere API**.
> - **`git ls-remote --symref <url> HEAD` da la rama por defecto en una línea**, y hacía falta:
>   de las 45 direcciones de este pase, **la rama por defecto NO era `main` en seis** — `flipt`
>   (`v2`), `grafana/oncall` (`dev`), `argo-rollouts`, `litmus`, `chaos-mesh`, `chaosmonkey`,
>   `robusta`, `resilience4j` (`master`). Pedir `raw.githubusercontent.com/.../main/LICENSE` a
>   ciegas habría devuelto **404 en ocho repos vivos** y los habría registrado como «sin licencia».

### Verificación: 29 direcciones probadas una a una (28 existen, 1 no) + 60 inventariadas por organización

**Dos niveles de evidencia, y conviene no mezclarlos.** **(a) 29 direcciones probadas una a una**
por los tres carriles (existencia + rama + licencia byte a byte + árbol + fecha de commit):
`open-feature/{spec,flagd,open-feature-operator,protocol,mcp,cli,go-sdk,java-sdk,js-sdk,flagd-ui}`,
`thomaspoignant/go-feature-flag`, `Unleash/unleash`, `flipt-io/flipt`, `Flagsmith/flagsmith`,
`growthbook/growthbook`, `featbit/featbit`, `argoproj/argo-rollouts`, `fluxcd/flagger`,
`chaos-mesh/chaos-mesh`, `litmuschaos/litmus`, `Netflix/chaosmonkey`, `grafana/oncall`,
`Netflix/dispatch`, `keephq/keep`, `robusta-dev/robusta`, `robusta-dev/holmesgpt`,
`resilience4j/resilience4j`, `App-vNext/Polly`, `open-feature/watchman`. **28 existen; 1 no.**
**(b) 60 repositorios inventariados** por el listado de organización `open-feature`
(licencia y bandera de archivo de cada uno, **no** probados individualmente): `spec`, `flagd`, `open-feature-operator`,
`protocol`, `mcp`, `cli`, `community`, `watchman`, `flagd-schemas`, `flagd-testbed`,
`{go,js,java,python,dotnet,kotlin,swift,rust,dart,ruby,php,elixir,cpp}-sdk`,
`{go,js,java,python,dotnet,kotlin,rust,ruby,cpp,elixir}-sdk-contrib`, `openfeature.dev`, `ofep`.
Plataformas: `thomaspoignant/go-feature-flag`, `Flagsmith/flagsmith`, `featbit/featbit`,
`growthbook/growthbook`, `Unleash/unleash`, `flipt-io/flipt`. Entrega progresiva:
`argoproj/argo-rollouts`, `fluxcd/flagger`. Caos: `chaos-mesh/chaos-mesh`, `litmuschaos/litmus`,
`Netflix/chaosmonkey`. Guardia: `grafana/oncall`, `Netflix/dispatch`, `keephq/keep`,
`robusta-dev/robusta`, `robusta-dev/holmesgpt`. Resiliencia: `resilience4j/resilience4j`,
`App-vNext/Polly`.

**No existe, y por eso no es una fila (1).** **`open-feature/flagd-ui`** → `git ls-remote` no
devuelve nada. **Era una conjetura propia**, no una recomendación de terceros: se supuso que un
demonio de flags con 1k ★ tendría una UI oficial con nombre predecible. No la tiene en ese nombre.
Queda escrito porque **una conjetura plausible y un repositorio son cosas distintas**, y el pase
25 falló exactamente igual con `trade-tariff/trade-tariff-backend`.

### T98 — un archivo tiene dos fechas, y pueden distar 73 días

`grafana/oncall`: banner **5-jun-2026**, README **24-mar-2026**, último commit
**2026-03-24T10:22:42+01:00**. `Netflix/dispatch`: README anuncia **1-sep-2025**, banner
**3-sep-2025**, último commit **2025-09-02**. **El día en que el trabajo paró y el día en que se
puso la bandera son eventos distintos. Citar el commit.** Refina la regla del pase 25 (`archived`
es suficiente pero no necesaria): **cuando la bandera está, su fecha puede no ser la fecha.**

### T99 — una puerta comercial puede no estar en ninguna licencia

`featbit/featbit`: `LICENSE` **MIT limpio** byte a byte, **cero** directorios `ee/`/`enterprise/`
en el árbol, y sin embargo *«Certain features require a valid license key»* en el README, con
`LicenseVerifier.cs`, `LicenseFeatures.cs`, `LicenseRequirement{,Handler}.cs`, `GetLicenseQuota.cs`
y un `test_cp07_license_skip.py` en el árbol. **Tres mecanismos de puerta, y sólo dos son
detectables por los métodos que esta KB ya tenía:**

| # | Mecanismo | Ejemplo | Se detecta con |
|---|-----------|---------|----------------|
| 1 | Licencia no-OSS de todo el servidor | `flipt-io/flipt` (FCL-1.0) | Leer `LICENSE` (T56) |
| 2 | Permisiva **excepto** subdirectorios | `growthbook`, `keephq/keep`, `onyx` (pase 7) | **Listar el árbol** (nuevo) |
| 3 | **Clave de licencia en ejecución, dentro de código permisivo** | `featbit/featbit` | **Ni uno ni otro. Sólo grep de `License*` en el árbol.** |

> Y el remate jurídico: **MIT concede el derecho a modificar y por tanto a borrar el verificador.**
> El mecanismo 3 no se apoya en el copyright; se apoya en que nadie mire. **Para un cliente, eso
> es un riesgo de relación comercial, no de licencia** — y es una conversación distinta, que hay
> que tener antes y no después.

### T100 — el límite de un directorio es un PREFIJO DE RUTA, y los prefijos se filtran

Verificado en `growthbook`. Su `LICENSE` nombra exactamente tres rutas:
`packages/back-end/src/enterprise`, `packages/front-end/enterprise`,
`packages/shared/src/enterprise`. Pero el repo contiene además
**`packages/back-end/test/enterprise/`** — que **no** es ninguna de las tres (`test/`, no `src/`)
y **no lleva `LICENSE` propio** (probado: **404**). Dentro hay `aiStepPolicy.test.ts`,
`ai-chat-to-model.test.ts`, `ai-cache.test.ts`, `data-pipeline.test.ts`, `interleaving-*.test.ts`.

> **Consecuencia literal: la suite de pruebas del código propietario es MIT.** Se puede leer y
> ejecutar legalmente la especificación ejecutable de la función que no se puede usar en
> producción. No es un atajo para reimplementarla —eso sería una obra derivada discutible— pero
> **sí es la mejor documentación disponible de un comportamiento que el README no documenta**, y
> para decidir si merece la pena pagar, vale más que el *pricing page*.
>
> Regla general: **al auditar una licencia por directorios, comparar el árbol real contra las
> rutas citadas en `LICENSE`, carácter a carácter.** Un nombre de directorio que coincide no es
> una ruta que coincide. La misma palabra `enterprise` aparece aquí en cuatro rutas y sólo tres
> están licenciadas.

### T101 — cadena permisiva completa, y hay que saber qué eslabón falta

La cadena de conmutación de OpenFeature está **entera en Apache-2.0** y es componible hoy:

`agente` → [`open-feature/mcp`](https://github.com/open-feature/mcp) (3 ★) → **OFREP**
([`open-feature/protocol`](https://github.com/open-feature/protocol), 58 ★) →
[`flagd`](https://github.com/open-feature/flagd) (1k ★) → `FeatureFlag` CRD vía
[`open-feature-operator`](https://github.com/open-feature/open-feature-operator) (319 ★)

**Eslabón que falta y queda declarado:** la **aplicación** del flag en el borde.
`open-feature/watchman` (MIT, 14 ★) era el único artefacto que lo hacía —*admission controller* de
Kubernetes gobernado por un flag— y está **archivado desde el 10-abr-2025**, además de ser
**declaradamente una demo**. Evaluación: resuelta. Aplicación en el borde: trabajo de integración,
con base MIT reutilizable.

### Las estrellas de la capa, para calibrar y no para rankear

`Unleash` 14,3k · `keephq/keep` 12,6k · `Flagsmith` 9,5k · `growthbook` 8,7k ·
`chaos-mesh` 8,0k · `Netflix/dispatch` 6,5k (archivado) · `litmus` 5,7k · `flagger` 5,4k ·
`flipt` 5,0k (FCL) · `holmesgpt` 4,0k · `grafana/oncall` 3,9k (archivado) ·
`argo-rollouts` 3,6k · `robusta` 3,1k · `go-feature-flag` 2,1k · `featbit` 2,0k ·
`open-feature/spec` 1,3k · `flagd` 1k · `open-feature/mcp` **3**.

> **Lo que las estrellas NO dicen, y es casi todo lo que importa en este pase:** los dos
> proyectos más estrellados de la capa de guardia están archivados; el proyecto con **3
> estrellas** es el que conecta un agente al interruptor; y el de **14,3k** es AGPL. **Ordenar
> esta tabla por estrellas produce exactamente la lista de decisiones equivocadas.**
> Dos proyectos CNCF graduado/incubando (`flagger` graduado, `chaos-mesh` incubando,
> `litmus` CNCF, `holmesgpt` Sandbox) pesan más que su recuento.

### Estado de mantenimiento, medido por commit y no por impresión

Frescos al cerrar el pase (commit en las 96 h previas): `open-feature/mcp` **2026-11-24**,
`growthbook` **2026-11-24**, `Unleash` **2026-11-24**, `featbit` **2026-11-24**, `flagsmith`
**2026-11-24**, `go-feature-flag` **2026-11-24**, `flagd` 2026-11-23, `argo-rollouts` 2026-11-23,
`chaos-mesh` 2026-11-22, `keep` 2026-11-22, `holmesgpt` 2026-11-22, `robusta` 2026-11-21,
`Polly` 2026-11-21, `flipt` 2026-11-21, `flagger` 2026-11-16, `open-feature/spec` 2026-11-15.
Más atrás pero vivos: `resilience4j` 2026-10-30, `open-feature-operator` 2026-10-29,
`litmus` 2026-10-27, `open-feature/cli` 2026-10-14, `open-feature/protocol` 2026-09-30.
**Parados: `Netflix/chaosmonkey` sin commit desde 2024-10-03** (dos años), y los dos archivados.

## 2026-11-24 — vigesimoquinto pase — la capa de la contraparte: 26 términos medidos en cero, 25 direcciones verificadas, 24 existen, y el instrumento recuperó dos campos que el pase anterior declaró perdidos

> **Dedup medido antes de escribir, no estimado.** Veintiséis términos de la capa, medidos **con
> límite de palabra** sobre **20.810 líneas y 24 pases previos**: **los veintiséis en cero.**
> `sanctions screening`, `OFAC`, `SDN list`, `denied party`, `export control`, `dual-use`,
> `OpenSanctions`, `FollowTheMoney`, `yente`, `nomenklatura`, `watchman`, `beneficial ownership`,
> `BODS`, `GLEIF`, `KYB`, `restricted party`, `politically exposed`, `Entity List`, `MOFCOM`,
> `alephdata`, `openaleph`, `Archivematica`, `REUSE.toml`, `GNU Free Documentation`,
> `open-supply-hub`, `openownership`. La ausencia era estructural: 24 pases construyeron lo que el
> agente **lee, cambia, prueba, alcanza, firma y envía**, y ninguno **con quién puede tratar**.

> **EL INSTRUMENTO, Y CORRIGE AL PASE ANTERIOR.** El vigesimocuarto pase dejó escrito que
> `api.github.com` y `github.com` devuelven **403** y que por tanto **«estrellas y bandera
> `archived` no están disponibles y no se inventan»**. La primera mitad sigue siendo cierta; la
> segunda **era una conclusión sobre `curl`, no sobre la sesión**:
>
> - `curl` a `api.github.com` / `github.com` → **403** (la API está limitada a los repos adjuntos).
>   `curl -I` (HEAD) sigue bloqueado: **verificar con GET**.
> - `raw.githubusercontent.com` → **200 por GET plano**. Es el carril de lectura byte a byte, y de
>   ahí salió **cada licencia** de este pase.
> - **`WebFetch` sí alcanza el HTML de `github.com`** donde `curl` recibe 403, y su render **trae
>   el contador de estrellas, la licencia del *sidebar* y el badge «Public archive» con su fecha
>   de archivado.** **Estrellas y `archived` SÍ son recuperables en este entorno.**
> - **`github.com/orgs/<org>/repositories?type=source`** por `WebFetch` devuelve licencia y estado
>   de archivo de toda la organización **en una llamada** — de ahí salieron tres de las seis
>   trampas de abajo. **Pagina a 30:** una org de 34 repos necesita la página 2 antes de que nadie
>   declare inventario completo.
> - **Y uno mejor que todos los anteriores cuando existe:** `opensanctions/opensanctions` publica
>   un **`REUSE.toml`** (REUSE spec 3.3) en su raíz — **licenciamiento por fichero y legible por
>   máquina**. Primera aparición de REUSE en esta KB. Vale la pena sondearlo en cada pase futuro.

### Verificación: 25 direcciones probadas, 24 existen, 1 no

**Existen y están verificadas (24).** Siete en `agents/top.md` y el resto en
`repos/foundations.md`, ambos de esta fecha: `opensanctions/{yente, nomenklatura, followthemoney,
opensanctions, rigour, qarin, graph, yente-client, countrynames, datapatch, zavod, bods-ftm}`,
`moov-io/watchman`, `openaleph/openaleph`, `alephdata/aleph`, `openownership/{data-standard,
visualisation-tool, register-ingester-psc, register-sources-psc, bodspipelines,
bods-gleif-pipeline, lib-cove-bods}`, `opensupplyhub/open-supply-hub`,
`artefactual/archivematica`.

**No existe, y por eso no es una fila (1).** **`trade-tariff/trade-tariff-backend`** → **404 en la
página del repo y 404 en `raw.githubusercontent.com` para `README.md` en `main` y en `master`.**
La API oficial del Trade Tariff del Reino Unido es real y está documentada en `api.gov.uk`, y
fuentes secundarias de 2026 nombran ese repositorio como su *backend* abierto. **Una fuente
secundaria que nombra un repositorio no es el repositorio.** Resultado: **la clasificación
aduanera/arancelaria no tiene base permisiva verificada en esta KB**, y queda declarada como hueco
en vez de rellenada con una fila verosímil.

### Las seis trampas, por orden de cuánto dinero cuestan

1. **Licencia de tres capas en un solo repo.** `opensanctions/opensanctions` (badge **MIT**,
   884 ★). Su `COPYRIGHT.md`: código **MIT** / datos **CC BY-NC 4.0** (el proyecto **reclama
   derechos de base de datos**; uso comercial = licencia de pago) / terceros bajo `datasets/` con
   **ninguna licencia concedida**, y el propio fichero dice que **no mantienen índice por fichero
   de cuáles son**. **No existe comprobación programática** de qué es redistribuible.
2. **Muerto sin badge de archivado.** `alephdata/aleph`: **2.500 ★**, MIT, «Public», **sin aviso de
   archivo**, README `PROJECT STATUS: SUNSETTING`, mantenimiento **terminado tras diciembre de
   2025**, reescrito como **Aleph Pro** comercial. Sucesor: `openaleph/openaleph` (MIT, 167 ★,
   DARC). **`archived` es suficiente pero no necesaria.**
3. **Un fichero `LICENSE`, dos licencias, partidas por tipo de artefacto.**
   `openownership/data-standard`: **esquema → Apache-2.0** (línea 8), **documentación → GNU Free
   Documentation License v1.3** (línea 25), **en el mismo fichero**. GitHub muestra sólo «Other».
   Leer las primeras 30 líneas devuelve «Apache-2.0» y **se equivoca sobre la mitad del repo**.
4. **La frontera de licencia atraviesa una sola organización.** En `openownership/*`: **spec +
   *ingesters* del registro UK = Apache-2.0**, pero ***pipelines* BODS y el validador de
   conformidad = AGPL-3.0** (`bodspipelines`, `bods-gleif-pipeline`, `lib-cove-bods`,
   `bods-uk-psc-pipeline`, `enricher`, `beneficial-ownership-explorer`). Un estándar permisivo
   cuyo **validador de referencia es copyleft**. El `LICENSE` de `lib-cove-bods` además **excluye
   explícitamente el tema visual y el logo BODS**.
5. **Archivado y con el código vivo.** `opensanctions/zavod` (MIT, 9 ★) archivado el **19-jul-2023**
   y plegado al monorepo: `opensanctions/opensanctions/tree/main/zavod` → `zavod/pyproject.toml`
   **HTTP 200**. **Depender de la ruta del monorepo, nunca del repo archivado.** Duodécimo caso
   archivado-pero-vivo de esta KB.
6. **Archivado con puntero bueno.** `opensanctions/bods-ftm` (8 ★), el puente obvio **BODS →
   FollowTheMoney**, archivado el **5-dic-2022**, apunta a `opensanctions/graph` — y **el destino
   verifica vivo** (200 en `main` y `master`). La composición natural existe: es un *redirect*, no
   un repo. **Y `openownership/register` está archivado**, junto a todos los `register-*-dk`
   (Dinamarca se cayó); los vivos son UK (PSC), Eslovaquia y OpenCorporates.

### Un no-cero puede ser falso: tres colisiones medidas en el propio método de este pase

Esta KB lleva **diez reglas sobre falsos ceros**. Este pase encontró la inversa, y la encontró en
su propia medición de partida:

- `yente` dio **2** → ambos dentro de la palabra española **contribu*yente***.
- `Aleph` dio **2** → ambos **Aleph Alpha**, el proveedor alemán de modelos, sin relación con
  `alephdata/aleph`.
- `counterparty` dio **4** → todos en el sentido del quinto pase (**la persona al otro lado de la
  pantalla**), no el comercial.

**Regla: medir con límite de palabra y leer el *hit* antes de creérselo.** Un `grep -i` ingenuo
habría reportado esta capa como parcialmente cubierta y el pase no se habría hecho.

### El reloj de esta capa, que es lo que la hace un problema de agentes

La **SDN de OFAC se actualiza varias veces por semana sin calendario fijo**, y la **BIS Entity
List y la SDN más que se duplicaron entre 2020 y el 3T de 2026**. En paralelo, China mantiene un
**esquema de dos niveles** (lista de control = prohibición; *watch list* = revisión caso por caso
más estricta) y su **artículo 26 permite solicitar la baja**. Las listas **se mueven en los dos
sentidos**: una decisión de screening cacheada caduca en días y **un bloqueo cacheado también**.

---

## 2026-11-24 — vigesimocuarto pase — la capa de la firma: 45 direcciones probadas, 44 existen, 44 nuevas, y el instrumento cambió de carril

> **Dedup medido antes de escribir, no estimado:** de 45 direcciones de partida, **una sola** tenía
> apariciones previas en los nueve ficheros (`documenso/documenso`, 2). **Las otras 44 son nuevas.**
> La ausencia era estructural: 23 pases construyeron *qué puede hacer* el agente y ninguno *qué lo
> prueba*.
>
> **EL INSTRUMENTO NUEVO, Y VALE PARA TODA LA FLOTA.** `api.github.com` y `github.com` devuelven
> **403** en esta sesión —la API está limitada a los repositorios adjuntos—, así que **estrellas y
> bandera `archived` no están disponibles y no se inventan**. Lo que **sí** funciona es el carril
> de lectura anónima de git:
> `git clone --bare --depth 1 --filter=blob:none` + `git log -1 --format=%cI` da la **fecha real
> del último commit en ~0,5 s y 196 KB por repositorio**, y `raw.githubusercontent.com` da el
> **fichero de licencia byte a byte**. **La fecha del último commit es mejor evidencia que
> `pushed_at`**, que se mueve con cualquier rama mientras el commit no.
> **Contrapartida honesta: sin `archived` no se puede distinguir «archivado» de «parado».**
>
> **Lo trending de verdad en esta capa son fechas de push, y son de esta misma semana:**
> `contentauth/c2pa-rs` y `contentauth/c2patool` (**MIT**) con commit el **2026-11-24**;
> `cloudflare/web-bot-auth` (**Apache-2.0**) el **2026-11-24**; `OpenSC/OpenSC` (**LGPL-2.1**) el
> **2026-11-24**; `eudi-app-ios-wallet-ui` (**AGPL-3.0**) el **2026-11-24**;
> `varops/signed-md` (**AGPL-3.0**) el **2026-11-24**; `MatthiasValvekens/pyHanko` (**MIT**) el
> **2026-11-23** —*con un aviso de «beta / not production-ready» en su README más viejo que el
> propio commit*—; `apache/pdfbox` (**Apache-2.0**) el 2026-11-22.
>
> **LA DECISIÓN DE PRESUPUESTO DE LA CAPA, MEDIDA:** la biblioteca **completa** es copyleft y la
> **permisiva** se declara beta. `esig/dss` —de la **propia Comisión Europea**, la **única** con
> PAdES + CAdES + XAdES + JAdES **y validación contra listas de confianza**— es **LGPL-2.1**
> (`LICENSE`, **26.530 B**); `pyHanko` —única ruta permisiva completa a PAdES— es **MIT**
> (**1.080 B**). **La LGPL-2.1 se enlaza dinámicamente sin contaminar el producto: decide el
> empaquetado, no el permiso.**
>
> **EL REPARTO DENTRO DE UNA MISMA ORGANIZACIÓN, Y ES EL DATO COMERCIAL (T95).**
> `eu-digital-identity-wallet` publica **las apps de cartera en AGPL-3.0** (`eudi-app-android-wallet-ui`,
> `eudi-app-ios-wallet-ui`, **13.961 B**) y **las bibliotecas y el verificador en Apache-2.0**
> (`eudi-lib-jvm-sdjwt-kt`, `eudi-srv-web-verifier-endpoint-23220-4-kt`, **9.425 B**).
> **El lado en el que está una empresa cliente —el que verifica— es justo el permisivo:** se puede
> entregar un verificador de cartera dentro de un producto cerrado; **no** se puede forkear la
> cartera del Estado dentro de uno. **Cuarta confirmación de que la licencia es por
> repo-entregable y no por organización** — y la primera que corta justo entre **producto** y
> **biblioteca**.
>
> **TRES LICENCIAS QUE LA FORJA NO SABE LEER, Y LAS TRES SON DE ADMINISTRACIONES PÚBLICAS.**
> (1) `open-eid/digidoc4j` y `open-eid/libdigidocpp` (Estonia): **13 rutas canónicas, 13 fallos**;
> está en **`LICENSE.LGPL`**, que el README nombra → **LGPL-2.1, 26.436 B** (**T94**: si la sonda
> dice «sin licencia», leer el README para el **nombre del fichero**; es el **inverso** de T92).
> Y el README **llama a su licencia «GNU *Library* General Public License»**, el nombre antiguo de
> la **2.0**, cuando el fichero es la **2.1**. (2) `ctt-gob-es/clienteafirma` (**AutoFirma**,
> España): **sin fichero de licencia en absoluto**; el README declara en prosa **«GPL 2+ y
> EUPL 1.1»** — dual, y sólo en prosa. (3) Las **especificaciones no son código**:
> el ARF europeo trae `LICENCE` —ortografía británica, **249 B**— con **CC-BY-4.0**;
> `c2pa-org/specifications` **CC-BY-4.0** (18.650 B); `italia/eudi-wallet-it-docs` **CC0-1.0**
> (6.555 B). *Dos repos de especificación, dos licencias de documento distintas.*
>
> **CERO CLASES DE LICENCIA NUEVAS, Y SE DICE EN LUGAR DE INFLAR LA CIFRA.** Las 21 clases que ya
> tenía la KB bastaron para las 44 direcciones: **CC-BY-4.0, CC0, LGPL-3.0, LGPL-2.1, GPL-2.0,
> EUPL y BSD-2-Clause ya estaban registradas** (medido: 24, 6, 45, 5, 28, 51 y 38 apariciones
> previas). **Lo único nuevo es una combinación**, no una clase: el **dual GPL-2.0+ / EUPL-1.1**
> declarado sólo en un README.
>
> **FALLO DEL PROPIO INSTRUMENTO, ENCONTRADO Y CORREGIDO EN EL PASE (T93).** El clasificador
> convirtió **GPL-2.0 en LGPL** porque **el texto de la GPL-2.0 contiene la cadena «GNU Lesser
> General Public License» en su propio apéndice**: en el `LICENSE` de `dogtagpki/pki` aparece en la
> **línea 18** mientras el encabezado de la **línea 1** dice `GNU GENERAL PUBLIC LICENSE /
> Version 2`. **Se clasifica por la primera línea de encabezado, nunca por subcadena.** Veredicto
> corregido: `dogtagpki/pki` = **GPL-2.0**.
>
> **EL CERO DE LATAM ERA DEL IDIOMA (T97).** La misma pregunta en **portugués** devolvió un corpus
> nacional entero que la sonda en español no veía en pases anteriores: `demoiselle/signer`
> (**LGPL-3.0**, del **SERPRO**, **2026-09-04**), `junior9283/assinador-icp-brasil` (**MIT**,
> **2026-10-10**, el **único permisivo y vivo**), `evandrojr/signer` (fork, 2026-05-20) y las tres
> de **`OpenICP-BR`**: `libICP` (**2018-09-24**), `wxApp` (**2018-07-11**) y `ktLib`
> (**sin fichero de licencia**, **2018-11-05**). **3 de 6 llevan 8 años sin un commit y son los
> primeros resultados de búsqueda** — decimoctavo caso de parado-pero-recomendado, y el más antiguo
> que esta KB ha medido. **El hueco de LATAM aquí no es de ausencia: es de mantenimiento.**
>
> **Y un 404 que se registra en lugar de borrarse:**
> `eu-digital-identity-wallet/eudi-srv-web-issuing-qeaa-py` **no existe**. El nombre lo dedujo este
> pase por analogía con los repos hermanos y **no lo verificó antes de escribirlo**. De 45
> direcciones, **44 reales y 1 conjetura propia**.

## 2026-11-24 — vigesimotercer pase — la capa del remitente: 32 direcciones verificadas, 32 nuevas, y 9 licencias que la forja no sabe leer

> **32 direcciones verificadas el 2026-11-24, las 32 nuevas para esta KB** (dedup medido: los 30
> candidatos de partida daban **0 apariciones** en los nueve ficheros — la ausencia era estructural,
> no de vocabulario). Instrumentos, en orden de autoridad: `gh api -X GET search/repositories`
> (SPDX + ★ + `pushed_at` + `archived` + **rama por defecto**, todo en una llamada),
> **`raw.githubusercontent.com` byte a byte**, y —decisivo este pase—
> **`registry.npmjs.org/<pkg>/latest`** cuando el fichero del repo está roto.
> `api.github.com/repos/…` sigue **denegado por el alcance de la sesión**; `HEAD` sigue bloqueado por
> el proxy, así que se verifica con **GET**.

**El reparto de licencias de la capa, medido:**

| Veredicto | Repos |
|---|---|
| **MIT** | `mjl-/mox` (5.962 ★), `haraka/Haraka` (5.642 ★), `postalserver/postal` (16.975 ★), `axllent/mailpit` (11.024 ★, rama `develop`), `docker-mailserver` (19.776 ★), `emersion/go-msgauth` (231 ★), `emersion/go-smtp` (2.066 ★), `Mail-0/Zero` (10.900 ★), `Snawoot/postfix-mta-sts-resolver` (127 ★) |
| **MIT, pero sólo legible en el registro** | `postalsys/mailauth` (v8.1.0), `Mailu/Mailu` (`LICENSE.md`) |
| **MIT-0** | `nodemailer/nodemailer` (17.717 ★) — **clase nueva nº 19** |
| **Apache-2.0** | `apache/james-project` (1.054 ★), `apache/spamassassin` (rama **`trunk`**), `rspamd/rspamd` (`LICENSE.md`), `albertito/chasquid` (`[mirror]`), `domainaware/parsedmarc` (1.319 ★) |
| **BSD-2-Clause** | `trusteddomainproject/OpenARC` |
| **BSD/ISC compuesto** | `OpenSMTPD/OpenSMTPD` |
| **PSF-2.0** | `sdgathman/pyspf` — **clase nueva nº 20** |
| **Doble TDP + Sendmail, por fichero** | `OpenDKIM`, `OpenDMARC` — **clase nueva nº 21** |
| **EUPL-1.2** | `zone-eu/zone-mta`, `zone-eu/wildduck` |
| **GPL-3.0** | `foxcpp/maddy` (6.142 ★), `liuch/dmarc-srg`, `mautic/mautic` (línea **91**) |
| **AGPL-3.0** | `knadh/listmonk` (24.446 ★), `pentacent/keila`, `elie222/inbox-zero` |
| **CC0-1.0** | `mail-in-a-box/mailinabox` (15.481 ★) |
| **Sin fichero de licencia** | `stalwartlabs/stalwart` (**16.280 ★**) |

**Los cuatro hallazgos de instrumento de este pase (T89–T92):**

1. **`LICENSE.md` correlaciona con `NOASSERTION` — 2 de 2** (`rspamd` → Apache-2.0,
   `Mailu` → MIT, ambos verbatim). **La correlación se registra; el mecanismo NO se afirma**: puede
   ser la extensión o la línea de copyright modificada.
2. **El registro gana cuando el fichero está ROTO, no sólo cuando falta.** `nodemailer`: `LICENSE`
   presente, legible y **sin condiciones** → la API dice `NOASSERTION` porque no coincide ni con MIT
   ni con MIT-0; el registro dice **MIT-0**. Extiende la regla de `date-fns` del pase dieciocho del
   caso «ausente» al caso «presente y malformado», que es peor porque invita a confiar.
3. **Una licencia compuesta se localiza por número de línea.** `mautic/mautic`: `LICENSE.txt` de
   38.326 B que **abre con avisos de terceros** (Apache-2.0 de *Mousetrap*, línea 54) y no llega a la
   **GPL-3.0** hasta la **línea 91**.
4. **Una insignia del README no es un fichero de licencia.** `stalwart`: **8 rutas canónicas → 8
   ×404**, `Cargo.toml` sin campo `license`, y la AGPL-3.0 afirmada sólo en insignia y prosa — con
   **16.280 ★**. **`NOASSERTION` y `null` no son el mismo dato.**

**Y una dirección que no se escribió porque se verificó primero:** `Snawoot/mta-sts-daemon`, el
nombre que usan varias guías, **no existe** — la API responde **HTTP 422** *«repositories cannot be
searched either because the resources do not exist»*. El repo real es
**`Snawoot/postfix-mta-sts-resolver`** (MIT, 127 ★, push 2025-10-10). Su primo
`SGSGermany/mta-sts-resolver` está **archivado** desde 2023. *La regla «verificar antes de escribir»
pagó dos veces en un solo pase.*

**Ramas por defecto:** el `main` ciego habría fallado **18 de 28 veces** en la capa de
infraestructura (`master` ×15, `trunk`, `develop`, `7.x`).

## 2026-11-24 — vigesimosegundo pase — el backbone de eventos: 22 citas a Debezium y cero a Kafka

> Tema: **la tenencia y el bus que la transporta.** **13 direcciones verificadas el 2026-11-24**
> (10 repos nuevos para esta KB + 3 ya presentes con una propiedad nueva probada a nivel de
> fichero). Instrumentos: `git ls-remote` (existencia + rama por defecto),
> `raw.githubusercontent.com` (**`LICENSE` byte a byte**) y — **nuevo para toda la flota** —
> `gh api -X GET search/code -f q='…'`, que demuestra que una *feature* vive dentro del repo
> permisivo y no en un directorio de pago.
>
> **El hallazgo de inventario, y es el más simple de todos los pases:** esta KB citaba
> **Debezium 22 veces** — que es un **plugin de Kafka Connect** — y la palabra **`Kafka`
> aparecía 0 veces**. Se había adoptado el conector sin nombrar nunca el bus. `pulsar` = 1,
> `nats-io`/`automq`/`redpanda` = 0.
>
> Nuevos, con la primitiva de tenencia probada por búsqueda de código:
> - **[apache/kafka](https://github.com/apache/kafka)** — Apache-2.0, 34,3k ★ — cuotas por
>   principal **en el core**: `server/.../quota/ClientQuotaManager.java` + `QuotaFactory.java`.
> - **[apache/pulsar](https://github.com/apache/pulsar)** — Apache-2.0, 15,4k ★ — **`tenant` es
>   entidad de primera clase**: `admin/v2/Tenants.java`, `CmdTenants.java`, `client-admin-api`.
> - **[nats-io/nats-server](https://github.com/nats-io/nats-server)** — Apache-2.0, 21,1k ★,
>   CNCF — `server/accounts.go` = **5.055 líneas**; la `Account` aísla y `exports`/`imports` son
>   la única forma de cruzar. **El README no menciona «accounts» ni multi-tenencia:** la
>   primitiva es invisible desde la portada.
> - **[AutoMQ/automq](https://github.com/AutoMQ/automq)** — **Apache-2.0 verificado**, 10,9k ★ —
>   la API de Kafka sin BSL. Origen **APAC** (AutoMQ HK Limited, leído del `NOTICE`).
> - **[openbao/openbao](https://github.com/openbao/openbao)** — **MPL-2.0**, 9,2k ★ — claves por
>   inquilino. MPL **no** es permisiva: copyleft débil por fichero.
> - **[pgvector/pgvector](https://github.com/pgvector/pgvector)** — **licencia PostgreSQL**
>   (byte a byte: *«Portions Copyright (c) 1996-2026, PostgreSQL Global Development Group»*),
>   23,8k ★, **sin insignia en GitHub**. Segundo recordatorio de la rotación: **ausencia de
>   insignia no es ausencia de licencia.**
>
> Ya presentes, con propiedad nueva probada:
> - **qdrant/qdrant** (Apache-2.0, 35,7k ★) — `is_tenant` = **25** coincidencias, incl.
>   `lib/segment/src/types.rs`: el índice por inquilino está **dentro** del repo permisivo.
> - **milvus-io/milvus** (Apache-2.0, 46,7k ★) — `partition_key` = **81** coincidencias.
> - **keycloak/keycloak** (Apache-2.0, 38,0k ★) — **Organizations en el core**:
>   `server-spi/.../OrganizationModel.java`. La extensión ELv2 de terceros **es innecesaria**.
> - **BerriAI/litellm** (MIT) — `customer_hierarchy` = **95** coincidencias en `types/proxy/auth`,
>   `proxy/auth` y `management_helpers`, más un **gateway en Rust**
>   (`litellm/rust/crates/gateway/src/host/auth/mod.rs`).
>
> **Descartado por licencia, con el texto en la mano:** `redpanda-data/redpanda` (BSL 1.1 +
> Redpanda Community License en `dev`, más un tercer nombre sólo en el README) y
> `p2-inc/keycloak-orgs` (**Elastic License 2.0** en `COPYING`).
>
> **Canal de verificación — lo que no se pudo comprobar:** `api.github.com/repos` está denegado
> por el alcance de la sesión; el HTML de `github.com` da 403 por `curl` (pero sí responde a
> `WebFetch`); y **`weaviate.io`, `qdrant.tech`, `docs.nats.io`, `www.eweek.com` e
> `itbrief.com.au` no resuelven** en esta sesión. Por eso **toda la documentación de proveedor y
> toda la prensa de este pase quedan listadas-sin-verificar a nivel de página**, mientras **todo
> lo de repositorio está verificado byte a byte**. La asimetría es deliberada y es el motivo por
> el que las primitivas se probaron leyendo *código*, no documentación.

## 2026-11-24 — vigesimoprimer pase — la capa de voz: 39 direcciones verificadas, 39 nuevas, y la cadena de seis eslabones con seis licencias

> Tema: **el canal hablado.** **39 direcciones verificadas el 2026-11-24, las 39 nuevas para esta
> KB** — el porcentaje de novedad más alto de cualquier pase (100%), porque la capa entera faltaba.
> Instrumentos: `raw.githubusercontent.com` para **leer `LICENSE` byte a byte**, `git ls-remote`
> para existencia y rama por defecto, `WebFetch` sobre el HTML de GitHub para estrellas/archivado,
> y `pypi.org/pypi/<pkg>/json` para clasificadores de licencia **independientes de la forja**.
> Denegados en esta sesión: `api.github.com`, `gh api`, `curl https://github.com` (403, alcance de
> sesión) y **`huggingface.co` (403, `connect_rejected` del proxy de egreso)**.

### La estructura del hallazgo: un agente de voz tiene seis eslabones, no uno

transporte (WebRTC/SIP) → VAD y **detección de turno** → STT → el agente → TTS → grabación y
evidencia. **Cada eslabón lleva su propia licencia, y gobierna la más restrictiva de la cadena** —
que en voz casi nunca es la del framework de agentes. Por eso un pase que buscara «frameworks de
voz» habría traído cinco filas; buscar por *eslabón* trajo 39.

### Lo nuevo por capa (todas con licencia leída, no de badge)

- **Transporte permisivo de extremo a extremo**: [livekit/livekit](https://github.com/livekit/livekit)
  (Apache-2.0, 22,400 ★) + [livekit/sip](https://github.com/livekit/sip) (Apache-2.0) — **la ruta
  que evita Asterisk por completo**; y la pila MIT [jambonz/jambonz-feature-server](https://github.com/jambonz/jambonz-feature-server)
  + [jambonz/jambonz-api-server](https://github.com/jambonz/jambonz-api-server) sobre
  [drachtio/drachtio-server](https://github.com/drachtio/drachtio-server).
- **El borde copyleft que el cliente ya tiene**: [asterisk/asterisk](https://github.com/asterisk/asterisk)
  (**GPL-2.0**, doble licencia con Sangoma), [signalwire/freeswitch](https://github.com/signalwire/freeswitch)
  (**MPL-1.1**), [kamailio/kamailio](https://github.com/kamailio/kamailio) y
  [OpenSIPS/opensips](https://github.com/OpenSIPS/opensips) (**GPL-2.0**),
  [FreePBX/framework](https://github.com/FreePBX/framework) (**GPL-3.0**).
- **El eslabón que nadie lista y decide si el agente suena humano**:
  [pipecat-ai/smart-turn](https://github.com/pipecat-ai/smart-turn) (**BSD-2-Clause**) — fin de turno
  **semántico**, no por silencio: distingue «mi número es…» (pausa, sigue) de una frase terminada.
  Con [snakers4/silero-vad](https://github.com/snakers4/silero-vad) (MIT) debajo.
- **STT**: [openai/whisper](https://github.com/openai/whisper), [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper),
  [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) (MIT los tres),
  [m-bain/whisperX](https://github.com/m-bain/whisperX) (**BSD-2-Clause**, alineación por palabra),
  [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) (Apache-2.0, 16,200 ★ — **STT+TTS+VAD+diarización
  en un runtime ONNX**), [alphacep/vosk-api](https://github.com/alphacep/vosk-api) (Apache-2.0),
  [speechbrain/speechbrain](https://github.com/speechbrain/speechbrain), [espnet/espnet](https://github.com/espnet/espnet),
  [NVIDIA-NeMo/NeMo](https://github.com/NVIDIA-NeMo/NeMo) (Apache-2.0).
- **TTS**: [hexgrad/kokoro](https://github.com/hexgrad/kokoro) (Apache-2.0, 10,300 ★) +
  [remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI), [nari-labs/dia](https://github.com/nari-labs/dia)
  (Apache-2.0), [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) (MIT), [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS) (MPL-2.0).
- **Voz a voz**: [kyutai-labs/moshi](https://github.com/kyutai-labs/moshi) (11,600 ★),
  [fixie-ai/ultravox](https://github.com/fixie-ai/ultravox) (MIT), [QwenLM/Qwen3-Omni](https://github.com/QwenLM/Qwen3-Omni) (Apache-2.0).
- **Locutor y antisuplantación**: [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) (MIT),
  [resemble-ai/resemblyzer](https://github.com/resemble-ai/resemblyzer) (Apache-2.0),
  [clovaai/aasist](https://github.com/clovaai/aasist) (MIT, detección de voz sintética).
- **Pegamento y on-prem**: [speaches-ai/speaches](https://github.com/speaches-ai/speaches) (MIT, API
  **compatible OpenAI** para STT/TTS auto-alojado), [rhasspy/wyoming](https://github.com/rhasspy/wyoming) (MIT),
  [OpenVoiceOS/ovos-core](https://github.com/OpenVoiceOS/ovos-core) (Apache-2.0).
- **Evaluación, la capa que casi no existe**: [ServiceNow/eva](https://github.com/ServiceNow/eva)
  (MIT, puntúa conversación **hablada** multi-turno en tarea *y* audio) y
  [sujitnoronha/voicecheck](https://github.com/sujitnoronha/voicecheck) (MIT, latencia al primer
  byte, degradación de audio, **barge-in**, carga).
- **Corpus**: [common-voice/common-voice](https://github.com/common-voice/common-voice) (MPL-2.0).

### Cuatro direcciones que este pase se NEGÓ a escribir (un 404 no es un hallazgo)

| Candidato | Por qué lo recomendaban | Qué se midió |
|---|---|---|
| **VICIdial** | la fuente secundaria más citada como mejor contact centre OSS, «>14.000 instalaciones» | `vicidial/vicidial` existe pero su **`HEAD` apunta a `gh-pages`** → es el sitio web, no el producto; `VICIDIAL/astguiclient` **no existe**. El código vive en SVN fuera de GitHub |
| **Dograh** | su propio post lo da como voz-IA auto-alojable BSD-2-Clause | `dograh-ai/dograh` y `dograh/dograh` **no resuelven** |
| **Issabel** | contact centre sobre Asterisk | `issabel/issabelPBX`, `IssabelPBX/issabelPBX` **no resuelven** |
| **GOautodial** | contact centre comunitario sobre Asterisk | `GOautodial/GOautodial` **no resuelve** |

**La regla que esto confirma, por si el próximo pase la necesita:** `git ls-remote --symref … HEAD`
cuesta una llamada y distingue tres estados que un enlace no distingue — **existe y es el producto**
(`HEAD → main/master`), **existe y es un sitio web** (`HEAD → gh-pages`), y **no existe** (git pide
credenciales, que es el 404 de un repositorio público inexistente). El caso `gh-pages` es el
peligroso: el enlace **funciona**, devuelve 200, y no es software.

### El hueco de producto que queda abierto

**No existe librería mantenida que encadene diarización + Presidio + silenciado por marca de
tiempo** para redactar PII de una grabación de llamada. Buscado explícitamente; lo que hay es un
prototipo académico (OST, 2026) y ejemplos de proveedor atados a una nube. Las piezas existen todas
y están verificadas arriba (`whisperX` alinea por palabra, `pyannote-audio` diaríza,
`data-privacy-stack/presidio` —ya en esta KB desde el cuarto pase— detecta PII, `ffmpeg` silencia).
**Receta 42 de `compose/patterns.md` la construye.** Es trabajo facturable con un hueco de mercado
medido detrás.

## 2026-11-24 — vigésimo pase — la capa del ciclo de vida: 24 direcciones verificadas, 23 nuevas, y cuatro `NOASSERTION` con cuatro veredictos distintos

> Tema: **el alta y la baja de la identidad del agente, y el RPO del estado que deja atrás.**
> 24 direcciones verificadas el **2026-11-24**. **23 de las 24 eran nuevas** para esta KB (la
> única que ya estaba, `microsoft/agent-governance-toolkit`, llevaba 12 pases sin que nadie
> nombrara el componente que importa). Trece términos de esta capa estaban medidos en **cero**.
>
> **El plano de verificación cambió y hay que registrarlo.** `api.github.com/repos/...` y el
> HTML de `github.com` dan **403** por el proxy de esta sesión. Lo que **sí** funciona:
> `gh api -X GET search/repositories -f q='repo:<o>/<n>'` (estrellas, forks, `pushed_at`,
> `archived`), `git ls-remote`, el clon `--bare --depth 1 --filter=blob:none` (fecha del último
> commit **y el árbol completo de archivos sin bajar un blob**) y `raw.githubusercontent.com`
> para leer licencias byte a byte.

**Enumerar (5):** [cartography-cncf/cartography](https://github.com/cartography-cncf/cartography)
(Apache-2.0, 4,201★), [prowler-cloud/prowler](https://github.com/prowler-cloud/prowler)
(Apache-2.0, 15,321★),
[cloud-custodian/cloud-custodian](https://github.com/cloud-custodian/cloud-custodian)
(Apache-2.0, 6,118★), el componente `agent-governance-python/agent-discovery/` de
[microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit)
(MIT, 6,603★) y
[Defend-AI-Tech-Inc/agent-discover-scanner](https://github.com/Defend-AI-Tech-Inc/agent-discover-scanner)
(MIT, 23★, dormido desde 2026-07-28).

**Aprovisionar y desaprovisionar (8):** [apache/syncope](https://github.com/apache/syncope)
(Apache-2.0, **349★ y un commit hoy** — en esta capa las estrellas no son la señal),
[Evolveum/midpoint](https://github.com/Evolveum/midpoint) (**EUPL-1.2-or-later**, 556★),
[goauthentik/authentik](https://github.com/goauthentik/authentik) (**MIT excepto
`authentik/enterprise/`**, 26,448★), la familia canónica **`python-scim`**
([scim2-models](https://github.com/python-scim/scim2-models) 30★,
[scim2-client](https://github.com/python-scim/scim2-client) 19★,
[scim2-cli](https://github.com/python-scim/scim2-cli) 9★,
[scim2-tester](https://github.com/python-scim/scim2-tester) 10★ — todas Apache-2.0) y
[elimity-com/scim](https://github.com/elimity-com/scim) (MIT, 255★).

**Credenciales (3):**
[external-secrets/external-secrets](https://github.com/external-secrets/external-secrets)
(Apache-2.0, 6,961★), [cert-manager/cert-manager](https://github.com/cert-manager/cert-manager)
(Apache-2.0, 14,173★) e [Infisical/infisical](https://github.com/Infisical/infisical)
(**MIT excepto `ee/`**, 30,732★).

**El RPO del estado (5):**
[cloudnative-pg/cloudnative-pg](https://github.com/cloudnative-pg/cloudnative-pg)
(Apache-2.0, 9,657★), [pgbackrest/pgbackrest](https://github.com/pgbackrest/pgbackrest)
(**MIT**, 4,510★), [velero-io/velero](https://github.com/velero-io/velero) (Apache-2.0, 10,386★),
[restic/restic](https://github.com/restic/restic) (**BSD-2-Clause**, 37,429★) y
[kopia/kopia](https://github.com/kopia/kopia) (Apache-2.0, 14,809★).

**Tres exclusiones medidas, no silenciosas:**

| Repo | Licencia | ★ | pushed | Por qué fuera |
|---|---|---|---|---|
| [Captain-P-Goldfish/scim-for-keycloak](https://github.com/Captain-P-Goldfish/scim-for-keycloak) | BSD-3-Clause | 210 | **2024-03-10** | `# End of Life` es el **primer encabezado de su README**, y GitHub **no** lo marca como archivado |
| [EnterpriseDB/barman](https://github.com/EnterpriseDB/barman) | **GPL-3.0** | 3,282 | 2026-11-18 | Vivo y competente, pero copyleft: hay dos permisivas para lo mismo |
| `agentmesh-discovery` (PyPI 5.0.0, MIT) | — | — | 2026-08-03 | **No se excluye el paquete, se excluye su puntero**: su URL de documentación declara `…/tree/main/agent-discovery`, directorio que **no existe**; la ruta real lleva el prefijo `agent-governance-python/` |

**Cuatro `NOASSERTION`, cuatro veredictos distintos** — la demostración más limpia de que el
badge no contiene información: `pgbackrest` → **MIT**; `authentik` → **MIT con carve-out**;
el repo de OWASP → **CC-BY-SA-4.0** (licencia de contenido); `midpoint` → **EUPL-1.2** copyleft,
y sus **docs en CC BY-NC-ND** (ni comercial ni derivadas: no se puede reempaquetar su
documentación en un entregable de cliente).

**Tres renombres corregidos, con un método nuevo.** `search/repositories` solo indexa el nombre
**canónico**, así que un `repo:` con `total_count: 0` mientras `git ls-remote` y `raw` dan 200 es
la firma exacta de un redirect — `git` y `raw` siguen los renombres en silencio.
`lyft/cartography` → **`cartography-cncf/`**; `capitalone/cloud-custodian` →
**`cloud-custodian/`**; `vmware-tanzu/velero` → **`velero-io/velero`**, con el matiz de que los
plugins (`velero-plugin-for-csi`, `-for-vsphere`) **siguen** canónicamente en `vmware-tanzu`:
el núcleo migró y los plugins no.

## 2026-11-24 — decimonoveno pase — la capa heredada: 30 direcciones verificadas, 29 nuevas, y una licencia que contradice a la prensa

> Tema: **el sistema de registro que precede a todo repo de esta KB.** 30 direcciones verificadas el
> **2026-11-24** con `gh api -X GET search/repositories` (SPDX + estrellas + `pushed_at` +
> `archived` + `fork` en una sola llamada) y **cada NOASSERTION resuelto leyendo el archivo de
> licencia byte a byte** por `raw.githubusercontent.com`. **29 de las 30 eran nuevas** para la KB.

**Titular: "OpenRewrite es Apache-2.0" es verdad del motor y falso de las recetas.**

| Módulo | Licencia leída | ★ | Push |
|---|---|---|---|
| `openrewrite/rewrite` | **Apache-2.0** | 4011 | 2026-11-24 |
| `openrewrite/rewrite-spring` | **Moderne Source Available License** | 407 | 2026-11-24 |
| `openrewrite/rewrite-migrate-java` | **Moderne Source Available License** | 168 | 2026-11-24 |

La MSAL concede "use, copy, **distribute internally**" y **prohíbe** "offering a product or service,
the value of which derives to any extent from the value of the Software", nombrando como ejemplos
prohibidos a Sourcegraph Batch Changes, Amazon Q Code Transformer y Broadcom Application Advisor.
Fuentes secundarias de 2026 afirman que "el motor y las recetas siempre serán open source"; **el
archivo del repo dice otra cosa**. Lectura del texto, no dictamen legal → **a Legales antes de
cotizar**.

**Nuevas en motores de transformación:** `ast-grep/ast-grep` (MIT, **16687★**, hoy) ·
`biomejs/gritql` (MIT, **4631★** — **movido desde `getgrit/gritql`**, que aún redirige) ·
`joernio/joern` (Apache-2.0, 3664★, **sin frontend COBOL**: no prometer CPG sobre mainframe).

**Nuevas en COBOL:** `uwol/proleap-cobol-parser` (MIT, 211★, **push 2026-03-01: usable, no vivo**) ·
`yutaro-sakamoto/tree-sitter-cobol` (MIT, 39★) · `Spantree/tree-sitter-cobol-enterprise` (**MIT** por
lectura byte a byte, 8★ — **la única gramática con `EXEC CICS`/`EXEC SQL` completos**) ·
`eclipse-che4z/che-che4z-lsp-for-cobol` (**EPL-2.0** por lectura, 119★, vivo) ·
`OCamlPro/superbol-studio-oss` (**AGPL-3.0 en `src/lsp`**, licencia **por directorio**, 49★) ·
`spgennard/vscode_cobol` (MIT, 52★) · `OCamlPro/gnucobol` (LGPL-3.0, 72★, hoy).
**Conclusión medida: no existe LSP COBOL semántico de producción con licencia permisiva.**

**Nuevas en plomería z/OS:** `zopencommunity/meta` (Apache-2.0, 55★, hoy; **399 repos** de ports a
z/OS: bashport, gitport, makeport, zoslibport, perlport) · `zowe/zowe-cli` (EPL-2.0, 139★) ·
`openmainframeproject/software-discovery-tool` (Apache-2.0, 42★, hoy) ·
`openmainframeproject/tersedecompress` (Apache-2.0, 30★ — **sin esto no se abre el transfer del
cliente**) · `galasa-dev/galasa` (EPL-2.0, 16★).

**Nuevas en SAP:** `abapGit/abapGit` (MIT, 1984★) · `SAP/abap-cleaner` (Apache-2.0, 697★) ·
`SAP/code-pal-for-abap` (Apache-2.0, 444★) · `marcellourbani/vscode_abap_remote_fs` (MIT, 411★) ·
`abap2UI5/abap2UI5` (MIT, 392★) · `abaplint/abaplint` (MIT, 323★ — **el parser ABAP fuera de SAP:
valida la salida del modelo antes de escribirla**) · `SAP/abap-file-formats` (MIT, 114★) ·
`open-abap/open-abap-core` (MIT, 67★) · `SAP/styleguides` (**CC BY 3.0** por lectura, 2055★ —
**prosa, no software**).

**Nuevas en IBM i:** `codefori/vscode-ibmi` (MIT, 430★) · `codefori/vscode-db2i` (MIT, 80★) ·
`codefori/vscode-rpgle` (MIT, 59★) · `Mapepire-IBMi/mapepire-server` (**GPL-3.0**, 50★) frente a
sus clientes `-js`/`-java`/`-python`/`-jdbc` (**Apache-2.0** los cuatro): **servidor copyleft en la
caja del cliente, clientes permisivos en el producto.**

**Archivado-pero-recomendado, caso 8:** `openmainframeproject/cobol-check` (Apache-2.0, **107★**,
**ARCHIVADO 2026-05-28**) — el framework de unit testing de COBOL, justo lo que prueba que una
migración preserva comportamiento. Sustituto: golden-master contra GnuCOBOL.

**No-open-source con aspecto de open source:** `BroadcomMFD/cobol-control-flow` (16★, badge
NOASSERTION) → `LICENSE.md` = "Copyright © 2020 Broadcom. All rights reserved." Convive en la misma
familia de extensiones que el LSP EPL-2.0 de che4z.

**Estrellas que no son una base:** `openmainframeproject/cobol-programming-course` **3673★** y
**CC-BY-4.0** — es un **curso**. Ordenar esta vertical por estrellas pone material didáctico encima
de todo el tooling junto.

**Instrumentos (medidos hoy):** `api.github.com/repos` → **403**; `ungh.cc` e `img.shields.io` →
**respuesta vacía** por este proxy (no reintentar); `raw.githubusercontent.com` → **funciona** con
GET (`HEAD` bloqueado), probando `main` **y** `master` (che4z y superbol viven en `master`);
`search/repositories` **excluye forks** → `ls-remote` OK + ausente de `repo:` = **fork**.

## 2026-11-24 — decimoctavo pase — la capa del calendario: 34 direcciones, 29 nuevas, y la licencia de los datos no es la del código

> Tema: **el calendario con el que se cuentan los plazos.** **34 direcciones** verificadas con
> `gh api -X GET search/repositories` el **2026-11-24** (SPDX, estrellas, `default_branch`,
> `pushed_at`, `archived` en una sola llamada, varios `repo:` por consulta), **29 nuevas** para la KB.
> `api.github.com` responde **403** para repos fuera del alcance de la sesión y `gh api repos/<x>`
> también, así que **la API de búsqueda es el único canal**. Toda insignia `NOASSERTION`/`NONE` se
> resolvió **leyendo los bytes** del `LICENSE` por `raw.githubusercontent.com`.

**La fuente de verdad (2):**
[`eggert/tz`](https://github.com/eggert/tz) **dominio público** 1 938★ push 2026-11-23 ·
[`python/tzdata`](https://github.com/python/tzdata) **Apache-2.0** 126★

**El formato y la localización (2, ya en la KB desde el pase dieciséis, aquí con la licencia leída):**
[`unicode-org/cldr`](https://github.com/unicode-org/cldr) 1 172★ ·
[`unicode-org/icu`](https://github.com/unicode-org/icu) 3 652★ — ambos con push **el día de hoy**.

**Los datos de festivos (6):**
[`vacanza/holidays`](https://github.com/vacanza/holidays) **MIT** 1 997★ rama **`dev`** ·
[`commenthol/date-holidays`](https://github.com/commenthol/date-holidays) **`(ISC AND CC-BY-SA-4.0)`** 1 122★ ·
[`nager/Nager.Date`](https://github.com/nager/Nager.Date) **MIT** 1 441★ ·
[`focus-shift/jollyday`](https://github.com/focus-shift/jollyday) **Apache-2.0** 144★ ·
[`svendiedrichsen/jollyday`](https://github.com/svendiedrichsen/jollyday) 197★ **inactivo desde 2024-05-01** ·
[`workalendar/workalendar`](https://github.com/workalendar/workalendar) **MIT** 946★ **inactivo desde 2024-04-12**

**La aritmética de fechas (9):**
[`date-fns/date-fns`](https://github.com/date-fns/date-fns) **36 663★ y la insignia dice `NONE`** ·
[`moment/luxon`](https://github.com/moment/luxon) **MIT** 16 457★ ·
[`moment/moment-timezone`](https://github.com/moment/moment-timezone) **MIT** 3 880★ rama **`develop`** ·
[`python-pendulum/pendulum`](https://github.com/python-pendulum/pendulum) **MIT** 6 685★ ·
[`arrow-py/arrow`](https://github.com/arrow-py/arrow) **Apache-2.0** 9 053★ ·
[`dateutil/dateutil`](https://github.com/dateutil/dateutil) **Apache-2.0 *y* BSD-3** 2 647★ ·
[`nodatime/nodatime`](https://github.com/nodatime/nodatime) **Apache-2.0** 3 007★ ·
[`JodaOrg/joda-time`](https://github.com/JodaOrg/joda-time) **Apache-2.0** 4 977★ ·
[`HowardHinnant/date`](https://github.com/HowardHinnant/date) **MIT por archivo** 3 441★

**La norma y la recurrencia (5):**
[`tc39/proposal-temporal`](https://github.com/tc39/proposal-temporal) **BSD de Ecma, sin concesión de patentes de terceros** 3 703★ ·
[`js-temporal/temporal-polyfill`](https://github.com/js-temporal/temporal-polyfill) **ISC** 798★ ·
[`jkbrzt/rrule`](https://github.com/jkbrzt/rrule) **BSD-3 ×2** 3 753★ ·
[`ical4j/ical4j`](https://github.com/ical4j/ical4j) **BSD-3-Clause** 844★ rama **`develop`** ·
[`sabre-io/vobject`](https://github.com/sabre-io/vobject) **BSD-3-Clause** 603★

**El día hábil como convención financiera (1), y el planificador (2):**
[`lballabio/QuantLib`](https://github.com/lballabio/QuantLib) **BSD-style** 7 799★ push hoy ·
[`apache/airflow`](https://github.com/apache/airflow) **Apache-2.0** 47 650★ ·
[`fullcalendar/fullcalendar`](https://github.com/fullcalendar/fullcalendar) **MIT** 20 790★

**La esquina de las aplicaciones de calendario (4 verificadas + 1 ya en la KB) es ESTRUCTURALMENTE
COPYLEFT, segunda aparición del patrón en dos pases:**
[`lukevella/rallly`](https://github.com/lukevella/rallly) **AGPL-3.0** 5 368★ ·
[`Kozea/Radicale`](https://github.com/Kozea/Radicale) **GPL-3.0** 5 249★ ·
[`alextselegidis/easyappointments`](https://github.com/alextselegidis/easyappointments) **GPL-3.0** 4 502★ ·
[`nextcloud/calendar`](https://github.com/nextcloud/calendar) **AGPL-3.0** 1 200★ · más `cal.com`
(**AGPL-3.0**), que la KB ya tenía. **Cinco de cinco.** El pase diecisiete midió exactamente esto en
el transporte AS4/Peppol (Oxalis-NG EUPL, Holodeck y OpenAS2 GPL-3.0, Domibus EUPL, con una sola pila
permisiva viva). **Dos capas distintas, el mismo reparto: la biblioteca es permisiva, la aplicación
de cara al usuario es recíproca.** Eso va en la sección de riesgos de la propuesta, no en el anexo.

**TRES CONFIRMACIONES INDEPENDIENTES, EN UN SOLO PASE, DE LA REGLA QUE LA KB YA TENÍA: EL SPDX DE UN
REPOSITORIO DESCRIBE SU CÓDIGO, NO LO QUE EMPAQUETA.** Séptima, octava y novena aparición, y las tres
leídas byte a byte:

1. **`commenthol/date-holidays` lo declara él mismo, y es el contraejemplo del pase diecisiete.** Su
   `package.json` dice `"license": "(ISC AND CC-BY-SA-4.0)"` y su `LICENSE` (13 715 B) explica por
   qué: «*The data contained in `holidays.yaml` is available under CC BY-SA 4.0 … as the data obtained
   relies on wikipedia articles. All other code is Copyright (c) 2015 commenthol and available under
   ISC*». **El código es permisivo y los datos de festivos son share-alike.** El pase diecisiete
   escribió que ningún repo de 200★+ de su capa publicaba una expresión compuesta; **aquí uno de
   1 122★ sí la publica**, y por eso GitHub dice `NOASSERTION`: no es desidia, es honestidad.
2. **`unicode-org/cldr`: un repositorio, dos regímenes.** Su `LICENSE` (3 193 B) dice que UTS #35
   (el documento de la norma LDML) «*may not make copies of or modifications to this publication for
   public distribution, or incorporate it in whole or in part into any product or publication without
   the express written permission of Unicode*», y después: «*All other content in this repo is
   released under UNICODE LICENSE V3*». **Los datos de locale se pueden distribuir; el texto de la
   norma no se puede incorporar a un entregable.**
3. **`eggert/tz`: dominio público condicionado a la presencia de archivos.** Su `LICENSE` son **252
   bytes**: «*Unless specified below, all files in the tz code and data (including this LICENSE file)
   are in the public domain. If the files date.c, newstrftime.3, and strftime.c are present, they
   contain material derived from BSD and use the BSD 3-clause license*». **La licencia depende de qué
   archivos hayas copiado.**

**`date-fns` invierte el canal de resolución: la insignia no dice de menos, dice NADA.** 36 663★ y
cinco rutas probadas (`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `license.md`, `LICENCE`) devuelven
**404**; el `package.json` de la raíz es `@date-fns/root`, `"private": true`, **sin campo
`license`**. La insignia `NONE` es **literalmente correcta sobre la raíz del repositorio**. El
artefacto publicado sí la declara: `https://registry.npmjs.org/date-fns/latest` → **`4.4.0`,
`license: MIT`**. **Se resuelve en el registro, no en la forja** — la misma regla que esta KB ya
aplicaba con los clasificadores de PyPI, ahora probada en npm y en la dirección contraria.

**Dos renombrados que los *roundups* siguen citando mal, y el canal para detectarlos.**
`dr-prodigy/python-holidays` y `sdispater/pendulum` **no aparecen** en la API de búsqueda, mientras
`vacanza/holidays` y `python-pendulum/pendulum` sí. No se pudo confirmar un 301 porque
**`github.com` en HTML responde 403 a través del proxy de esta sesión**: la evidencia es la ausencia
en el índice canónico, no la redirección. El primer resultado de búsqueda web de la capa apuntaba al
path viejo.

**`jollyday` es el patrón «las estrellas apuntan al muerto», y aquí con una inversión limpia:** el
original `svendiedrichsen/jollyday` tiene **197★** y lleva **inactivo desde 2024-05-01**; el fork
mantenido `focus-shift/jollyday` tiene **144★**, **Apache-2.0** y push **2026-11-19**. **El
mantenido tiene menos estrellas que el abandonado.** Y `workalendar` (**MIT**, 946★) lleva
**inactivo desde 2024-04-12** sin estar archivado, así que la forja lo muestra vivo: **un
calendario de festivos sin mantenimiento no es código viejo, es código incorrecto**, porque los
festivos los cambia un parlamento.

**Ramas por defecto: el `main` ciego habría fallado 19 de 34 veces.** No-`main`: `dev` (vacanza),
`develop` (moment-timezone, ical4j, erpnext), `trunk` (ofbiz), **`20.0`** (odoo) y `master` en trece
más. Tercera vez que esta KB registra la misma medida, y sube del 6/46 del pase diecisiete al
**19/34** de este.

## 2026-11-24 — decimoséptimo pase — el documento de registro fiscal: 46 direcciones y una norma que no se valida igual a sí misma

> Tema: **el documento que no valida el cliente, sino el Estado.** **46 direcciones** verificadas con
> `gh api -X GET search/repositories` el **2026-11-24** (estrellas, SPDX, `pushed_at`,
> `default_branch`, `archived` en **una sola llamada**, varios `repo:` por consulta), porque
> `api.github.com` responde **403** desde esta sesión para repos fuera de su alcance. Toda insignia
> `NOASSERTION`/`null` se resolvió **leyendo los bytes** por GET con rango (`HEAD` sigue bloqueado por
> el proxy). **Dos repos se clonaron** (`--depth 1`) porque la pregunta no era qué licencia declara el
> repo, sino **qué archivos de terceros empaqueta**.

**Los artefactos oficiales y los validadores (5):**
[`ConnectingEurope/eInvoicing-EN16931`](https://github.com/ConnectingEurope/eInvoicing-EN16931)
**EUPL-1.2** (`LICENSE.txt` **13 871 B**; insignia `NOASSERTION`) 271★ ·
[`itplr-kosit/validator`](https://github.com/itplr-kosit/validator) **Apache-2.0** 199★ ·
[`itplr-kosit/validator-configuration-xrechnung`](https://github.com/itplr-kosit/validator-configuration-xrechnung)
**Apache-2.0** 120★ ·
[`einvoice-validator/einvoice-validator`](https://github.com/einvoice-validator/einvoice-validator)
**código MIT / binario de cinco licencias** 1★ ·
[`attestwire/en16931`](https://github.com/attestwire/en16931) **MIT** 1★.

**El transporte AS4/Peppol (7):** [`phax/phase4`](https://github.com/phax/phase4) **Apache-2.0**
(10 173 B) 246★ · [`phax/phoss-ap`](https://github.com/phax/phoss-ap) **Apache-2.0** 59★ (push
**hoy**) · [`phax/peppol-commons`](https://github.com/phax/peppol-commons) **Apache-2.0** 51★ ·
[`phax/phoss-smp`](https://github.com/phax/phoss-smp) **MPL-2.0 el *backend* + Apache-2.0 el resto**
(`LICENSE.md` **347 B**) 216★ · [`OxalisCommunity/oxalis-ng`](https://github.com/OxalisCommunity/oxalis-ng)
**EUPL-1.1-or-later, declarada solo en el `pom.xml`** 53★ ·
[`holodeck-b2b/Holodeck-B2B`](https://github.com/holodeck-b2b/Holodeck-B2B) **GPL-3.0** 93★ ·
[`OpenAS2/OpenAs2App`](https://github.com/OpenAS2/OpenAs2App) **GPL-3.0** 243★.
Más [`iterasdev/peppol-py`](https://github.com/iterasdev/peppol-py) **0BSD** 10★ (**clase de licencia
nº 14**) y [`dbkosky/as4`](https://github.com/dbkosky/as4) **Apache-2.0** 3★.

**Formato híbrido y herramienta Java (3):** [`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject)
**Apache-2.0** 498★ · [`akretion/factur-x`](https://github.com/akretion/factur-x) **BSD-3-Clause**
(1 508 B; insignia `NOASSERTION`) 317★ · [`phax/ph-ubl`](https://github.com/phax/ph-ubl)
**Apache-2.0** 142★ + [`phax/ph-schematron`](https://github.com/phax/ph-schematron) **Apache-2.0** 137★.

**LATAM, autorización previa (14):** `thegreenter/greenter` **MIT** 378★ · `giansalex/lycet` **MIT**
106★ · `thegreenter/ubl-validator` **MIT** 16★ · `nfephp-org/sped-nfe` **LGPL-3.0** (8 851 B) 1 637★ ·
`akretion/nfelib` **MIT** 224★ · `erpbrasil/erpbrasil.edoc` **MIT** 32★ ·
`edueevaristo/reforma-tributaria-api` **MIT** 1★ (push **hoy**) ·
`grupomg-tech/calculadora-reforma-tributaria` **MIT** 3★ · `OCA/l10n-brazil` **AGPL-3.0** 376★ ·
`phpcfdi/sat-ws-descarga-masiva` **MIT** 198★ · `nodecfdi/cfdi-core` **MIT** 4★ ·
`LibreDTE/libredte-lib-core` **AGPL-3.0** 228★ · `LibreDTE/libredte-api-client-python` **LGPL-3.0**
10★ · `reingart/pyafipws` **LGPL-3.0** 366★ (**sin push desde 2025-07-20**).

**APAC, SDK de régimen (5):** `klsheng/myinvois-php-sdk` **MIT** 103★ ·
`zahidaramai/MyInvoice-SDK-Middleware` **MIT** 13★ · `farhan-syah/myinvois-client` **LGPL-3.0** 51★ ·
`amaseng/myinvois-open-sdk` **Apache-2.0** 31★ **pero sin push desde 2024-10-10** ·
`techtemplemy/mcp-myinvois` **WTFPL** 3★ (**clase nº 15**). `deadboy18/myinvois-docs` queda
**`NOASSERTION` sin resolver**: se registra sin veredicto, no como permisivo.

**Plataformas y extracción (6):** `invoice-x/invoice2data` **MIT** 2 254★ (push **hoy**) ·
`invoicerr-app/invoicerr` **AGPL-3.0** 735★ (rama `dev`) · `invoiceninja/invoiceninja`
**Elastic License 2.0** (`LICENSE` 3 891 B) 10 617★ (rama `v5-stable`) · `akaunting/akaunting`
**Business Source License 1.1** (texto de MariaDB, `LICENSE.txt` 3 654 B) 10 338★ ·
`apache/ofbiz-framework` **Apache-2.0** 1 151★ (rama **`trunk`**) · `frappe/erpnext` **GPL-3.0**
41 602★ (rama **`develop`**).

### Las cuatro cosas que este pase aprendió sobre el método

1. **Sexta vía de resolución de licencia: la cabecera del manifiesto de construcción.**
   `OxalisCommunity/oxalis-ng` no tiene `LICENSE` en ninguna de las seis rutas habituales — la
   licencia (**EUPL-1.1-or-later**) está en el comentario de cabecera del **`pom.xml`**. Orden de
   desempate actualizado: (1) `SPDX-License-Identifier` en el manifiesto, (2) REUSE
   `LICENSES/<SPDX>.txt`, (3) lectura byte a byte + tamaño, (4) clasificadores PyPI,
   (5) **cabecera de `pom.xml`/`build.gradle`/`*.csproj`**. Y su hermano `OxalisCommunity/oxalis`
   (150★) **no tiene licencia en absoluto** (cuatro rutas → 404): **no proponible**, y además su
   propio README dice *«usa Oxalis-NG para toda implementación nueva»* mientras sigue siendo el
   primer resultado de búsqueda. **Variante nueva del patrón «recomendado pero no usable»: no está
   archivado, se desaconseja a sí mismo.**
2. **La regla del tamaño frente a la longitud canónica volvió a pagar, y en los dos sentidos.**
   `phax/phoss-smp` trae **347 B** que *nombran* Apache-2.0 y MPL-2.0: es un **puntero**, y leído
   como prosa dice **MPL-2.0 para `phoss-smp-backend` y Apache-2.0 para el resto** — licencia **por
   módulo**, no por repo. En cambio `ConnectingEurope/eInvoicing-EN16931` trae **13 871 B**, que es
   longitud de licencia completa, y efectivamente **es** la EUPL-1.2 entera.
3. **ADVERTENCIA DE INSTRUMENTO, Y ES LA MÁS IMPORTANTE DE ESTE PASE: desde esta sesión, un GET a
   `github.com` NO PRUEBA NADA.** Comprobado explícitamente: `https://github.com/torvalds/linux`
   devuelve **403** y `https://github.com/this-definitely-does-not-exist-xyz123/nope` devuelve
   **403 también**. **Un repo real y uno inexistente son indistinguibles**, así que un barrido de
   liveness sobre las URL HTML de GitHub produciría 42 falsos negativos o, peor, un «todo correcto»
   si alguien contara los 403 como respuesta. Los tres instrumentos que **sí** prueban existencia
   aquí: (a) `gh api -X GET search/repositories -f q='repo:owner/name'`, que sólo devuelve fila si el
   repo existe; (b) un GET a `raw.githubusercontent.com/<owner>/<repo>/<rama>/<archivo>`, que prueba
   repo **y** rama **y** archivo a la vez; (c) `git clone --depth 1`, que prueba el árbol entero.
   **Las 42 direcciones nuevas de este pase pasaron (a), y las 42 pasaron también (b)** — 39 con
   `README.md` y 3 con `README.rst` (`akretion/factur-x`, `erpbrasil/erpbrasil.edoc`,
   `LibreDTE/libredte-api-client-python`: proyectos Python, donde `README.md` da 404 y el repo está
   perfectamente vivo). **Un 404 de `README.md` no es un repo muerto: es una suposición sobre la
   extensión del README.**

4. **La fecha de push manda sobre la licencia en las capas reguladas.** `amaseng/myinvois-open-sdk`
   es el más permisivo de los cinco SDK de Malasia (**Apache-2.0**) y el **menos utilizable**: dos
   años sin push, contra un SDK oficial que publicó **1.0 en septiembre de 2026**. Un SDK fiscal
   desfasado no rinde peor: **produce documentos rechazados.**

## 2026-11-24 — sixteenth pass — the language boundary, and a licence that lives in a subdirectory

> Theme: **the language the agent speaks, and who signed off on the wording.** **36 new addresses**
> this pass. Licence, stars, archived state and last push come from `gh api search/repositories` on
> **2026-11-24**; every `NOASSERTION` **and `null`** badge was resolved by **byte-reading the licence
> file** over a ranged GET (`HEAD` is blocked by this session's proxy and `api.github.com` answers
> only for session-scoped repos, so neither shortcut existed). **`huggingface.co` is proxy-dead from
> this session (HTTP 000)** — so this pass's **code and licence facts are byte-proven while its one
> model-weights claim is explicitly marked secondary-sourced.** `planalto.gov.br` is also dead
> (HTTP 000), which is why the Brazilian decree is flagged the same way in `intel/market.md`.

**The translation management layer — where a human approves wording (6):**
`mozilla/pontoon` **BSD-3-Clause** 1,679★ · `WeblateOrg/weblate` **GPL-3.0** 6,180★ ·
`tolgee/tolgee-platform` **Apache-2.0 except `ee/`** 4,162★ · `ever-co/ever-traduora` **AGPL-3.0**
2,140★ · `translate/translate` **GPL-3.0** 988★ (ships `pofilter` QA checks) ·
`translate/pootle` GPL-3.0 1,501★ **stale since 2024-08-26**.

**The message-format layer — the shape a translatable string may have (10):**
`unicode-org/message-format-wg` **Unicode-3.0** 424★ · `unicode-org/icu` **Unicode-3.0** 3,651★ ·
`unicode-org/cldr` **Unicode-3.0** 1,172★ · `messageformat/messageformat` **MIT (OpenJS)** 1,773★ ·
`formatjs/formatjs` **MIT per-package** 14,756★ · `i18next/i18next` **MIT** 8,664★ ·
`lingui/js-lingui` **MIT** 5,939★ · `projectfluent/fluent` **Apache-2.0** 1,695★ ·
`projectfluent/python-fluent` **Apache-2.0** 246★ · `tryggvigy/pseudo-localization` **MIT** 141★.

**Engines and weights (7):** `OpenNMT/CTranslate2` **MIT** 4,764★ · `argosopentech/argos-translate`
**MIT** 6,691★ · `LibreTranslate/LibreTranslate` **AGPL-3.0** 17,840★ ·
`Helsinki-NLP/Opus-MT` **code MIT / models CC-BY-4.0** 880★ · `OpenNMT/OpenNMT-py` **MIT** 7,023★ ·
`marian-nmt/marian` **MIT in `LICENSE.md`** 1,475★ **stale since 2023-08-25** ·
`facebookresearch/stopes` **MIT** 315★.

**Evaluation (3):** `Unbabel/COMET` **Apache-2.0** 791★ · `mjpost/sacrebleu` **Apache-2.0** 1,266★ ·
`google-research/mt-metrics-eval` **Apache-2.0** 141★.

**Language identification (4) — and three of the four are dead:** `pemistahl/lingua-py`
**Apache-2.0** 1,822★ ✅ · `pemistahl/lingua` **Apache-2.0** 831★ ✅ ·
`facebookresearch/fastText` MIT **26,502★ ARCHIVED 2024-03-22** ❌ ·
`google/cld3` Apache-2.0 886★ **ARCHIVED 2023-05-24** ❌.

**Regional assets (3 + one measured gap):** `AI4Bharat/IndicTrans2` **MIT** 500★ — all **22
scheduled languages of India**, i.e. exactly the set DPDP §5(3) names (**APAC**) ·
`masakhane-io/masakhane-mt` **MIT** 334★ **stale since 2022-06-14** (**EMEA**) ·
`SakuraLLM/SakuraLLM` **GPL-3.0** 4,865★ (**APAC**, not recommended) ·
`facebookresearch/flores` 770★ **ARCHIVED 2023-11-20**. **LATAM: nothing found** — the region's
open-language repos already in this KB are corpus-cleaning tools, not translation tooling.

**Agent rows (3):** `lingodotdev/lingo.dev` **Apache-2.0** 5,397★ ·
`andrewyng/translation-agent` **MIT** 5,817★ **stale** · `SakuraLLM/SakuraLLM` (above).

### The headline, and it is a licence inside a directory

**`tolgee/tolgee-platform` is not Apache-2.0.** Its root `LICENSE` is a *multi-licence declaration*:
everything under **`ee/`** and **`/webapp/src/ee`** falls under **"Tolgee EE License version 1"** —
*"non-commercial purposes only"*, plus *"you may not provide the software to third parties as a
hosted or managed service"* and *"you may not … circumvent the license key functionality"*. Only
the content **outside** those directories defaults to Apache-2.0. **The onyx pattern of the seventh
pass, second occurrence** — and the method consequence is sharp: byte-reading the first 400 bytes of
`LICENSE` returns the string `Apache License` and is **wrong**. When a root licence names a
*directory*, the probe is not finished until that directory's licence is read too.

### Four more traps from this pass

- **Weblate is GPL-3.0.** Two aggregators returned **MIT** this pass. Byte-read says
  `GNU GENERAL PUBLIC LICENSE Version 3`. Fine as a hosted internal TMS, **not** a component to
  link into a client product.
- **In two of six layers the most-starred option is the copyleft one.** LibreTranslate (17,840★,
  AGPL-3.0) and Weblate (6,180★, GPL-3.0) top their categories; the permissive answers are quieter —
  `argos-translate` (MIT, 6,691★) **is** LibreTranslate's engine without the AGPL wrapper, and
  **Pontoon** (BSD-3-Clause, 1,679★) is the TMS. **Sorting by stars sorts away from what Globant can
  ship.**
- **`traduora/traduora` does not exist** — the aggregator path **422s**. Real owner:
  **`ever-co/ever-traduora`**. Eighth rename-ledger entry.
- **`NOASSERTION`/`null` resolved four different ways in one pass:** `marian` → MIT in
  **`LICENSE.md`** (wrong filename) · `icu`/`cldr`/`message-format-wg` → **Unicode-3.0** (real,
  permissive, simply unbadged) · `python-fluent` → Apache-2.0 · `formatjs` → **no root licence file
  at all**, MIT declared per package, which is why its badge is `null` rather than `NOASSERTION`.

### Primary source of the pass — read from the spec repo because `unicode.org` is unreachable

`unicode-org/message-format-wg`'s own README: the **Unicode MessageFormat Standard is a stable part
of CLDR**, **approved by the CLDR Technical Committee** and **recommended for implementation**,
and it **replaces earlier message formatting built into ICU** — while *"some default functions and
items in the `u:` namespace are **still in Draft status**."* All three are true at once: MF2 is no
longer a preview to wait out, every existing ICU-syntax estate has a migration ahead of it, and the
surface is **not** fully frozen. Quoting only the first sentence is how a 2028 rewrite gets sold.


## 2026-11-24 — fifteenth pass — el límite del consumo, y una licencia que recae sobre datos

> Tema: **lo que el agente gasta y lo que hay que declarar sobre ese gasto.** **33 direcciones
> nuevas** este pase. Toda licencia con `NOASSERTION` fue resuelta por **lectura byte a byte** del
> archivo de licencia (GET con rango; `HEAD` está bloqueado por el proxy de esta sesión), y
> licencia, estrellas, último push, estado de archivado y `default_branch` salen de
> `gh api search/repositories` del **2026-11-24**. Los hechos de **código y licencia de este pase
> son más fuertes que sus hechos regulatorios**: `arxiv.org` y los *hosts* legales no resuelven
> desde esta sesión, así que toda cifra de energía y toda fecha normativa queda **a nivel de
> snippet**, nunca como bibliografía.

**Motores de medición (permisivos, los proponibles):** `hubblo-org/scaphandre` (Apache-2.0, 2018★,
2026-07-19, RAPL por proceso) · `sustainable-computing-io/kepler` (Apache-2.0, **1606★**,
2026-11-24, eBPF+RAPL **por pod** de Kubernetes → Prometheus) · `…/kepler-operator` (Apache-2.0,
40★) · `mlco2/codecarbon` (MIT, **1951★**, 2026-11-22, `default_branch=master`) ·
`ml-energy/zeus` (Apache-2.0, 390★, GPU, mide **y optimiza**) · `saintslab/carbontracker` (MIT,
489★) · `powerapi-ng/powerapi` (**BSD-3-Clause**, 255★) ·
`cloud-carbon-footprint/cloud-carbon-footprint` (Apache-2.0, 1054★, **push 2026-04-23** —el más
antiguo de la tabla, verificar actividad—, `default_branch=trunk`).

**Decisión y planificación:** `Green-Software-Foundation/carbon-aware-sdk` (MIT, 600★,
`default_branch=**dev**`) · `Green-Software-Foundation/if` (MIT, 184★ — declara el cálculo como
manifiesto YAML, que es lo que lo hace auditable) · `thegreenwebfoundation/grid-intensity-go`
(Apache-2.0, 84★) · `kube-green/kube-green` (MIT, 1390★ — apaga lo no productivo por horario: el
ahorro más barato y el menos citado).

**Declaración legible por máquina — el patrón de OSCAL otra vez:** `Arelle/Arelle` —
**Apache-2.0 por byte-read** (la API dice `NOASSERTION`; el preámbulo *"# License / Copyright ©
2011-present Workiva, Inc."* desactiva al clasificador), **261★**, push **2026-11-24**. Procesador
XBRL open source: cuando la obligación pasa de *"publique un informe"* a *"publique estos campos"*,
**la herramienta que importa es un procesador de esquema de hace una década, no un modelo**. Arelle
es a ESRS/XBRL lo que `oscal-cli` es a FedRAMP. Más `os-climate/physrisk` (Apache-2.0, 72★) y
`os-climate/osc-transformer-presteps` (Apache-2.0, **1★** — infraestructura de consorcio, no
producto).

### *** EL HALLAZGO DEL PASE: UNA LIBRERÍA PERMISIVA PUEDE ENTREGARTE UNA BASE DE DATOS CON COPYLEFT ***

`thegreenwebfoundation/co2.js` (499★, push 2026-11-17) figura como `NOASSERTION`. Su `LICENSE`
—12 678 bytes— contiene **dos licencias para dos activos distintos**: el **código** es
**Apache-2.0**, y los **datos de intensidad de red** empaquetados se republican de **Electricity
Maps bajo la Open Database License (ODbL)**, con las obligaciones enumeradas en el propio archivo:
*"Attribute: Credit Electricity Maps as the source"*, *"Share-Alike: Keep derivative works under
the same license"*, *"Keep open: Provide unrestricted versions if using DRM"*.

**Clase de licencia nº 13 de esta KB: ODbL — la primera que no recae sobre código.** Y muerde donde
duele: el factor de intensidad de red es **justamente** lo que convierte kWh en gCO₂e, o sea el dato
sin el cual toda la capa de medición no produce la cifra que el informe exige. Quien lo toma por esta
vía hereda **share-alike sobre la base de datos derivada**, y eso **sobrevive a una librería
Apache-2.0**. El SPDX del repo describe el código; **no dice nada de los datos que el repo
empaqueta**.

**Prueba de vendorización, por la errata.** El mismo texto, **con su errata incluida**
(`"Licening for the CO2.js library"`), reaparece dentro del `LICENSE` de
`green-coding-solutions/green-metrics-tool` (260★, push 2026-11-24, 35 429 bytes). Ese archivo es
**tres licencias en uno y su encabezado contradice su propio cuerpo**: en la línea 7 el título dice
*"Apache License"* y lo que sigue (líneas 10–652) es la **AGPL-3.0**; en la línea 673 llega la
sección **ODbL** de los datos. Veredicto real: **AGPL-3.0 (código) + ODbL (datos)**.

**Los tres grandes de la capa son AGPL**, y conviene saberlo antes de prometer: `green-metrics-tool`
(AGPL-3.0), `Boavizta/boaviztapi` (AGPL-3.0, 102★), `Boavizta/cloud-scanner` (AGPL-3.0, 43★), más la
fuente original `electricitymaps/electricitymaps-contrib` (AGPL-3.0, **4057★**) con la misma forma:
**código AGPL, datos ODbL**. Y una **MPL-2.0** que no es permisiva aunque se parezca:
`mlco2/ecologits` (364★), la vía para medir GenAI **por API** cuando no hay acceso al host.

### La única prueba de código del pase: `jobrunr/jobrunr`

3112★, push 2026-11-24, `NOASSERTION`. Resuelto con **dos oráculos no equivalentes**: su archivo de
licencia **no se llama `LICENSE`** (404 en `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`) sino
**`License.md`**, que declara el software **`multi-licensed`** —**LGPL-3.0-or-later** *o* comercial
por suscripción, a elección del receptor—; y el POM de Maven Central
(`org/jobrunr/jobrunr/8.0.0`) declara **solo** *"GNU Lesser General Public License v3.0 or later"*,
apuntando a `License.md#lgpl-v3-license`, **un ancla**, porque el archivo tiene varias secciones.
→ **Un manifiesto puede estar correcto y ser incompleto**: en una oferta multi-licencia nombra *una*
de las opciones.

**¿Y el *scheduling* carbon-aware está en el núcleo abierto o en la edición de pago?** Contestado
leyendo el código: `gh api search/code` sobre `repo:jobrunr/jobrunr carbonaware` da **91
coincidencias**, en **`core/src/main/java/org/jobrunr/scheduling/carbonaware/`** y
`…/server/carbonaware/` — **módulo `core`, fuente `main`, no un módulo Pro**. Es **usable bajo
LGPL-3.0-or-later**, y es el único planificador de esta KB que desplaza trabajo diferible a ventanas
de red limpia. El agente enterprise está lleno de trabajo diferible: reindexado, *batch* de
*embeddings*, evaluaciones nocturnas, reentrenos.

**La dependencia que hay que declararle al cliente**, leída de
`CarbonAwareJobProcessingConfiguration.java`: por defecto llama a **`https://api.jobrunr.io`** cada
**5 minutos**, con *timeouts* de **3 s** y **3 reintentos**. `carbonIntensityApiUrl`, `areaCode` y
`dataProvider` **son configurables**, así que la mitigación es una línea. Misma forma que la SOM-1.0
del pase trece —*la cláusula que decide está fuera de la licencia*— un nivel más abajo: aquí lo que
está fuera es una **salida de red a un tercero, activada por defecto**, en una librería de licencia
impecable.

### Trampa de nombre, y falsable en 30 segundos de README

`crbnos/carbon` — 2860★, push 2026-11-24, primero en cualquier búsqueda de `carbon` + ERP. **No mide
carbono:** es un **ERP/MES/QMS de manufactura** (MRP, inventario, planta, trazabilidad por
lote/serie sobre Postgres, con API REST y servidor MCP). Su `LICENSE` dice **AGPL-3.0-*only*** para
todo **salvo** los *Enterprise files*, bajo **Carbon Commercial License**. Dos formas de equivocarse
en un repo. Como *vertical agentizable* de manufactura sí es candidato; como capa ambiental, no.

### Suites: cuatro ramas por defecto y ninguna es `main`

`odoo/odoo` **LGPL-3.0 por byte-read** (la API dice `NOASSERTION`; el preámbulo *"For copyright
information, please see the COPYRIGHT file"* la oculta), 56 065★, `default_branch=**20.0**` ·
`frappe/erpnext` GPL-3.0, 41 597★, `develop` · `cortezaproject/corteza` **Apache-2.0**, 2192★,
`2026.9.x` · `apache/ofbiz-framework` **Apache-2.0**, 1151★, `trunk`. **Ninguna module ESG nativo**
— ver `verticals/solutions.md`. Confirma T86 fuera de su industria: iterar `main`/`master` a ciegas
falla en las cuatro, y la rama viene en la **misma** llamada que la licencia.

### LATAM, medido y con un hallazgo real

Sonda en **español y portugués** sobre nombre, descripción y README (`huella de carbono`,
`emisiones gases efecto invernadero`, `pegada de carbono`, `inventario de emisiones`): los primeros
resultados por estrellas son **listas *awesome*, catálogos de datos y proyectos de curso** — ningún
motor de contabilidad de carbono LATAM mantenido y con licencia permisiva. **Cero medido, no
silencioso.** Pero la sonda devolvió una pieza que sí sirve:
**`EquipoAnaliticaXM/API_XM`** — **MIT, 75★, push 2026-11-10, `default_branch=master`** — librería
Python de **SIMEM.co** y **SINERGOX/XM**, los sistemas de información del operador del sistema
eléctrico **colombiano**. No es contabilidad de carbono: es **dato de red nacional con licencia
permisiva**, que es exactamente lo que falta para calcular un factor de intensidad local **sin
heredar ODbL**.

### Direcciones verificadas en este pase — 33, con licencia, estrellas y último push medidos el 2026-11-24

| Repo | Licencia | ★ | Último push | Nota |
|---|---|---|---|---|
| [sustainable-computing-io/kepler](https://github.com/sustainable-computing-io/kepler) | Apache-2.0 | 1606 | 2026-11-24 | eBPF+RAPL por pod |
| [sustainable-computing-io/kepler-operator](https://github.com/sustainable-computing-io/kepler-operator) | Apache-2.0 | 40 | 2026-11-23 | operador K8s/OpenShift |
| [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | Apache-2.0 | 2018 | 2026-07-19 | potencia por proceso |
| [mlco2/codecarbon](https://github.com/mlco2/codecarbon) | MIT | 1951 | 2026-11-22 | `default_branch=master` |
| [mlco2/agentic-footprint](https://github.com/mlco2/agentic-footprint) | MIT | 8 | 2026-11-23 | Rust, específico de agentes |
| [mlco2/ecologits](https://github.com/mlco2/ecologits) | **MPL-2.0** | 364 | 2026-11-23 | GenAI por API; no permisiva |
| [ml-energy/zeus](https://github.com/ml-energy/zeus) | Apache-2.0 | 390 | 2026-11-17 | GPU, mide y optimiza |
| [ml-energy/leaderboard](https://github.com/ml-energy/leaderboard) | **NONE** | 14 | 2026-09-23 | sin archivo de licencia |
| [saintslab/carbontracker](https://github.com/saintslab/carbontracker) | MIT | 489 | 2026-11-05 | la ruta `lfwa/…` no existe |
| [powerapi-ng/powerapi](https://github.com/powerapi-ng/powerapi) | BSD-3-Clause | 255 | 2026-11-24 | única BSD-3 de la capa |
| [cloud-carbon-footprint/cloud-carbon-footprint](https://github.com/cloud-carbon-footprint/cloud-carbon-footprint) | Apache-2.0 | 1054 | 2026-04-23 | `default_branch=trunk`; push más antiguo |
| [thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) | **Apache-2.0 + ODbL (datos)** | 499 | 2026-11-17 | byte-read; API dice NOASSERTION |
| [thegreenwebfoundation/grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go) | Apache-2.0 | 84 | 2026-05-11 | cliente Go |
| [Green-Software-Foundation/if](https://github.com/Green-Software-Foundation/if) | MIT | 184 | 2026-10-24 | cálculo como manifiesto YAML |
| [Green-Software-Foundation/carbon-aware-sdk](https://github.com/Green-Software-Foundation/carbon-aware-sdk) | MIT | 600 | 2026-11-04 | `default_branch=dev` |
| [kube-green/kube-green](https://github.com/kube-green/kube-green) | MIT | 1390 | 2026-09-02 | apaga lo no productivo |
| [jobrunr/jobrunr](https://github.com/jobrunr/jobrunr) | **LGPL-3.0-or-later O comercial** | 3112 | 2026-11-24 | `License.md`; carbon-aware en `core` |
| [Arelle/Arelle](https://github.com/Arelle/Arelle) | **Apache-2.0** | 261 | 2026-11-24 | byte-read; procesador XBRL; © Workiva |
| [os-climate/physrisk](https://github.com/os-climate/physrisk) | Apache-2.0 | 72 | 2026-11-23 | riesgo físico climático |
| [os-climate/osc-transformer-presteps](https://github.com/os-climate/osc-transformer-presteps) | Apache-2.0 | 1 | 2026-11-23 | infraestructura de consorcio |
| [Boavizta/boaviztapi](https://github.com/Boavizta/boaviztapi) | **AGPL-3.0** | 102 | 2026-11-24 | trampa de licencia |
| [Boavizta/cloud-scanner](https://github.com/Boavizta/cloud-scanner) | **AGPL-3.0** | 43 | 2026-06-04 | trampa de licencia |
| [green-coding-solutions/green-metrics-tool](https://github.com/green-coding-solutions/green-metrics-tool) | **AGPL-3.0 + ODbL (datos)** | 260 | 2026-11-24 | byte-read; encabezado contradice cuerpo |
| [electricitymaps/electricitymaps-contrib](https://github.com/electricitymaps/electricitymaps-contrib) | **AGPL-3.0** | 4057 | 2026-11-24 | fuente original; datos ODbL |
| [Breakend/experiment-impact-tracker](https://github.com/Breakend/experiment-impact-tracker) | MIT | 293 | 2024-01-30 | **`archived=true`** — caso nº 11 |
| [VeiledTee/agent-energy-profiler](https://github.com/VeiledTee/agent-energy-profiler) | MIT | 0 | 2026-10-24 | separa medido de estimado |
| [geoz-lab/swe_token_energy](https://github.com/geoz-lab/swe_token_energy) | MIT | 0 | 2026-11-02 | artefacto de investigación |
| [Enterprise-DNA-OS/carbon-accounting-for-claude-code](https://github.com/Enterprise-DNA-OS/carbon-accounting-for-claude-code) | MIT | 0 | 2026-10-18 | sesiones de agente sobre Postgres |
| [lxzxl/carbonink](https://github.com/lxzxl/carbonink) | MIT | 4 | 2026-10-09 | GHG local-first, ISO 14064-1, MCP |
| [crbnos/carbon](https://github.com/crbnos/carbon) | **AGPL-3.0-only + comercial** | 2860 | 2026-11-24 | **trampa de nombre: es un ERP** |
| [cortezaproject/corteza](https://github.com/cortezaproject/corteza) | Apache-2.0 | 2192 | 2026-11-19 | `default_branch=2026.9.x` |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 | 1151 | 2026-11-24 | `default_branch=trunk` |
| [EquipoAnaliticaXM/API_XM](https://github.com/EquipoAnaliticaXM/API_XM) | MIT | 75 | 2026-11-10 | **LATAM**: SIMEM/XM Colombia, `master` |

**Ya estaban en la KB y se reconfirman con licencia leída:**
[odoo/odoo](https://github.com/odoo/odoo) **LGPL-3.0** (byte-read; API dice NOASSERTION), 56 065★,
`default_branch=20.0` · [frappe/erpnext](https://github.com/frappe/erpnext) GPL-3.0, 41 597★,
`develop` · [opencost/opencost](https://github.com/opencost/opencost) Apache-2.0, 6831★, `develop`.

**Ruta medida como inexistente:** `lfwa/carbontracker` y `carbon-aware-computing/CarbonAwareComputing`
— ambas **descartadas en silencio** por la llamada por lotes, que es la señal de que no existen.

## 2026-11-24 — fourteenth pass — the accessibility boundary

> Theme: **whether the agent's interface can be used by the people the client must serve.**
> 15 new repository addresses this pass. Every licence is a **byte-read** of the repository's own
> `LICENSE` file, every dependency a byte-read of its `package.json`, every star count a WebFetch
> of github.com HTML, every version and publish date from `registry.npmjs.org` — because
> `api.github.com`, `img.shields.io` and `repos.ecosyste.ms` are all **403** for this session.

**Engines (2).** `dequelabs/axe-core` **MPL-2.0**, 7.9k★, npm 4.14.1 published 2026-11-16 —
the engine the whole layer runs on. `IBMa/equal-access` **Apache-2.0**, 788★, default branch
`main-4.x`, **zero axe dependencies** — the only fully permissive engine in the layer.

**Tools (4).** `microsoft/accessibility-insights-web` MIT 966★ (pins `axe-core` 4.11.3, dated
2026-04-13 — seven months behind); `microsoft/accessibility-insights-service` MIT 79★ (needs Azure
resources); `GoogleChrome/lighthouse` Apache-2.0 31.2k★ (pins `axe-core` 4.14.1);
`pa11y/pa11y` **LGPL-3.0-only** 4.6k★ (Pa11y 10 current, **Pa11y 9 support ended 2026-02-27**).

**Screen-reader automation (3) — the category this KB had never held.**
`guidepup/guidepup` MIT 604★, npm 0.40.0 (2026-11-01), **drives real VoiceOver and NVDA** from
Playwright/Jest. `guidepup/virtual-screen-reader` MIT 158★, npm 0.33.0 (2026-09-20), simulates a
screen reader over a DOM in unit tests with **no real screen reader**. `nvaccess/nvda`
**GPL-2.0-or-later with two exceptions** — the AT itself; driven, never linked.

**MCP servers (3).** See `agents/trending.md` for the full reading. Short version:
`JustasMonkev/mcp-accessibility-scanner` MIT 59★ npm 2026-11-16 (**use**);
`priyankark/a11y-mcp` MPL-2.0 53★ (npm **provenance**, Dependabot);
`ronantakizawa/a11ymcp` MIT 97★ npm last published 2026-03-01 pinning `puppeteer` **13.5.0 of
2022-03-07** (**avoid**).

**Not software, despite being on GitHub (3).** `w3c/wcag` — W3C **Document** Licence.
`act-rules/act-rules.github.io` — W3C **Community Contributor License Agreement**.
`ryersondmp/sa11y` — **GPL-2.0**, and its own `LICENSE.md` records that **versions ≤ 2.0 were
MIT**: a licence tightening documented inside the repository.

**Three measurements worth carrying forward.**
1. **The permissive badge is the wrapper's.** 5 of 6 tools tested bundle MPL-2.0 `axe-core`,
   including Microsoft's MIT one and Google's Apache-2.0 one.
2. **Star rank inverted maintenance rank perfectly** across the three MCP servers (97★ stalest,
   59★ freshest, 53★ most hygienic).
3. **Zero non-US origin** in the whole layer — measured with the Spanish and Portuguese short
   instruments as well as English.

## 2026-11-24 — thirteenth pass — the erasure boundary

> Theme: **where a delete actually has to land**. 24 new repository addresses, every licence, star
> count, push date, archival state and default branch measured in this pass. The twelfth pass could
> not measure stars at all; the instrument note at the bottom is why this one could.

### The archived and the renamed — read this part first

| Repo | Licence | Stars | Last push | State |
|---|---|---|---|---|
| [ethyca/fides](https://github.com/ethyca/fides) | Apache-2.0 | 483 | 2026-08-06 | **ARCHIVED** — the open-source DSAR engine every roundup still recommends |
| [ethyca/fidesops](https://github.com/ethyca/fidesops) | Apache-2.0 | 49 | 2022-11-30 | **ARCHIVED** |
| [amundsen-io/amundsen](https://github.com/amundsen-io/amundsen) | Apache-2.0 | 4,780 | 2026-09-10 | **ARCHIVED** — still listed in catalog comparisons |
| [ethyca/janus-sdk-android](https://github.com/ethyca/janus-sdk-android) | **NOASSERTION** | 0 | 2026-11-20 | live — the vendor's active line, **no licence declared** |
| [ethyca/fides-helm](https://github.com/ethyca/fides-helm) | Apache-2.0 | 4 | 2026-10-02 | live — **the chart outlived the product** |

### New permissive rows — the cascade substrate

| Repo | Licence | Stars | Push | The erasure property |
|---|---|---|---|---|
| [trinodb/trino](https://github.com/trinodb/trino) | Apache-2.0 | 13,542 | 2026-11-24 | Will happily read a snapshot you thought you deleted |
| [delta-io/delta](https://github.com/delta-io/delta) | Apache-2.0 | 9,085 | 2026-11-24 | `DELETE` then `VACUUM` — **the retention window is the erasure SLA** |
| [apache/hudi](https://github.com/apache/hudi) | Apache-2.0 | 6,395 | 2026-11-24 | First-class **record-level deletes**; lead with it when erasure is the driver |
| [chroma-core/chroma](https://github.com/chroma-core/chroma) | Apache-2.0 | 29,739 | 2026-11-20 | The one major permissive vector store this KB lacked |
| [MarquezProject/marquez](https://github.com/MarquezProject/marquez) | Apache-2.0 | 2,311 | 2026-11-23 | OpenLineage reference server — **lineage is the prerequisite for erasure** |
| [apache/atlas](https://github.com/apache/atlas) | Apache-2.0 | 2,163 | 2026-11-20 | Classification propagation: the tag follows the data |
| [apache/polaris](https://github.com/apache/polaris) | Apache-2.0 | 2,124 | 2026-11-24 | Iceberg catalog — central place for table retention policy |
| [OpenMined/PySyft](https://github.com/OpenMined/PySyft) | Apache-2.0 | 10,064 | 2026-11-24 | Data that was never copied needs no cascade |
| [google/differential-privacy](https://github.com/google/differential-privacy) | Apache-2.0 | 3,380 | 2026-11-20 | DP primitives to cite in a DPIA |
| [opendp/opendp](https://github.com/opendp/opendp) | **MIT** | 450 | 2026-11-24 | Permissive privacy accountant that can ship in a deliverable |
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | **MIT** | 5,782 | 2026-11-22 | Dependency-free consent UI |
| [EdyVision/pii-codex](https://github.com/EdyVision/pii-codex) | BSD-3-Clause | 102 | 2026-02-15 | Risk-scores detected PII |
| [danyuchn/pii-guard](https://github.com/danyuchn/pii-guard) | **MIT** | 257 | 2026-11-15 | Reversible zh-TW de-identification — **first non-English row in this layer** |
| [SuiteCRM/SuiteCRM](https://github.com/SuiteCRM/SuiteCRM) | AGPL-3.0 | 5,877 | 2026-11-04 | Default branch **`hotfix`**; `mark_deleted()` is an `UPDATE` |
| [axelor/axelor-open-suite](https://github.com/axelor/axelor-open-suite) | **AGPL-3.0** (byte-read) | 989 | 2026-11-24 | The one suite shipping a GDPR module with a processing register |

### Licences resolved from bytes — one badge, three classes, one pass

| Repo | Badge | Bytes say |
|---|---|---|
| [kiprotect/klaro](https://github.com/kiprotect/klaro) | `NOASSERTION` | **BSD-3-Clause** (permissive) |
| [axelor/axelor-open-suite](https://github.com/axelor/axelor-open-suite) | `NOASSERTION` | **AGPL-3.0** (copyleft) |
| [pgvector/pgvector](https://github.com/pgvector/pgvector) | `NOASSERTION` | **PostgreSQL License** (permissive) |
| [vec2text/vec2text](https://github.com/vec2text/vec2text) | `NOASSERTION` | **SOM-1.0** — publishes your model weights |
| [weaviate/weaviate](https://github.com/weaviate/weaviate) | `NOASSERTION` | *"variously licensed under BSD-3-Clause, or the Weaviate License"* — **split inside one repo** |

### Unlearning, measured

[`OPTML-Group/Unlearn-Sparse`](https://github.com/OPTML-Group/Unlearn-Sparse) MIT **90★**;
[`locuslab/tofu`](https://github.com/locuslab/tofu) MIT **30★**, **idle since 2025-02-25**. There is
no production unlearning tooling. The architecture must therefore keep personal data **out of the
weights** — which is a design rule with a legal basis, not a preference.

### Instrument — stars are measurable again

`api.github.com/repos/{o}/{r}` is **403** out of scope, but
`gh api -X GET search/repositories -f q='repo:a/b repo:c/d …'` **ORs** multiple `repo:` qualifiers
and returns `license.spdx_id`, `stargazers_count`, `pushed_at`, `archived` **and `default_branch`**
in one request. **How it lies:** an invalid `repo:` is **silently dropped** when valid ones remain
(ask 8, get 6, no error), but if *all* are invalid the query returns **422** — which is positive
evidence a path is gone, and how both the Presidio and Casbin moves were detected. Default branches
met this pass: `master`, **`hotfix`**, `develop`, `20.0`, `main`.

## 2026-11-24 — twelfth pass — the weights boundary

> Theme: pass 7 asked what the agent may **read**, pass 8 what it may **change**, pass 9 whether its
> components **are what they claim to be**, pass 10 what it may **reach**, pass 11 **where this KB had
> looked**. This pass asks the question none of them did: **under what licence does the model itself
> arrive?** Fifteen repositories, every licence byte-verified from `raw.githubusercontent.com` on
> 2026-11-24. Full tables in `repos/foundations.md`, analysis in `intel/trends.md` (trends 27–28).

> **No star counts in this section.** `api.github.com` answered **403 for every repository outside
> this session's scope**, so stars and push dates **could not be measured**. Each row carries the
> licence and the byte-verified evidence instead. An omitted number is a refused measurement, not a
> small project.

### New to this KB — the licence instruments

| Repo | Licence | Byte-verified evidence | Note |
|---|---|---|---|
| [OpenMDW/OpenMDW](https://github.com/OpenMDW/OpenMDW) | OpenMDW-1.1 text; docs CC-BY-4.0 | `1.1/LICENSE.OpenMDW-1.1` **2,619 B**; `FAQ.md` a **171-byte stub** | **Eleventh licence class in this KB, first one written for weights.** Model + data + docs + code in one grant; **database and trade-secret** rights named; **outputs unrestricted**; **not OSI-approved, no SPDX ID** |
| [meta-llama/llama-models](https://github.com/meta-llama/llama-models) | Per-model Llama Community Licenses | Root `LICENSE` **78 B — a bare URL**; `models/llama4/LICENSE` **7,603 B**; `models/llama4/USE_POLICY.md` **5,824 B** | The licence source of truth for the family most enterprise agents run on. **The EU carve-out is in the AUP at line 71, not in any `LICENSE`** |
| [spdx/spdx-3-model](https://github.com/spdx/spdx-3-model) | Community-Spec-1.0 | `model/AI/Classes/AIPackage.md` **1,687 B** | The SPDX 3.0 **AI profile** — and it is **not** in `spdx/spdx-spec`. Every property is `minCount: 0`, so a conformant AI SBOM may be silent about training data |
| [CycloneDX/specification](https://github.com/CycloneDX/specification) | Apache-2.0 | `LICENSE` **11,341 B**; `schema/bom-1.6.schema.json` **262,666 B** with `machine-learning-model`, `modelCard`, `modelParameters` | **ML-BOM confirmed in the published schema by byte-read.** The AI-BOM most client toolchains can already emit |

### New to this KB — model sources, licence verified from a reachable primary

| Repo | Weights licence | Byte-verified evidence | Note |
|---|---|---|---|
| [langtech-bsc/salamandra](https://github.com/langtech-bsc/salamandra) | **Apache-2.0** | `LICENSE` **11,357 B** | EMEA sovereign (Barcelona Supercomputing Center). No AUP, no gate, no inheritance. **The clean European option** |
| [allenai/OLMo](https://github.com/allenai/OLMo) · [allenai/OLMo-core](https://github.com/allenai/OLMo-core) | **Apache-2.0** | `LICENSE` **11,359 B** both | The only family probed where code and weights agree **and** both are permissive |
| [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | **Apache-2.0** | **No `LICENSE` (404 at `main` and `master`)**; `README.md:397` states it | APAC, frontier-class, permissive — and a **false negative** for every scanner |
| [aisingapore/sealion](https://github.com/aisingapore/sealion) | **Varies by base model** | `README.md:88` | APAC regional model. README contradicts its own arXiv paper's "fully open MIT" claim |
| [NVIDIA/Cosmos](https://github.com/NVIDIA/Cosmos) | **OpenMDW-1.1** | `LICENSE` **2,619 B**, byte-identical to canonical | First major adoption, confirmed from the vendor's repo |
| [NVIDIA-NeMo/Nemotron](https://github.com/NVIDIA-NeMo/Nemotron) | Repo is **Apache-2.0** (code) | `LICENSE` **11,358 B** | Held beside Cosmos as the **two-document rule inside one vendor** |
| [google-deepmind/gemma](https://github.com/google-deepmind/gemma) | Code Apache-2.0; **weights UNRESOLVED** | `LICENSE` **11,358 B**; `README.md` has **zero** licence statements | The canonical false positive. `ai.google.dev` does not resolve from this session, so the weights question stays open |

### New to this KB — weights inspection tooling

| Repo | Licence | Byte-verified evidence | Note |
|---|---|---|---|
| [mmaitre314/picklescan](https://github.com/mmaitre314/picklescan) | **MIT** | `LICENSE` **1,072 B** | The permissive pickle scanner — ship this one |
| [trailofbits/fickling](https://github.com/trailofbits/fickling) | **LGPL** | `master/LICENSE` **7,652 B** | The better-known one, and **copyleft**. Standalone CI binary only |
| [protectai/modelscan](https://github.com/protectai/modelscan) | **Apache-2.0** | `LICENSE` **10,754 B** | Admission scanning for third-party weights across formats |
| [huggingface/safetensors](https://github.com/huggingface/safetensors) | **Apache-2.0** | `LICENSE` **11,357 B** | Removes the code-execution problem rather than scanning for it. **Require the format, keep the scanner** |
| [ossf/ai-ml-security](https://github.com/ossf/ai-ml-security) | **Apache-2.0** | `LICENSE` **11,356 B** | OpenSSF AI/ML security WG — whose guidance the gate implements |

### Paths probed and not found — recorded so absence is not read as non-existence

`swiss-ai/apertus`, `utter-project/EuroLLM`, `OpenGPT-X/Teuken`, `sarvamai/sarvam-1`, `lfai/mof`, and
`aisingapore/sea-lion` (correct path: `aisingapore/sealion`). **Apertus, EuroLLM, Teuken and Sarvam
are real projects whose repository addresses this pass failed to locate** — an open inventory item
for pass 13, not a measured zero.

## 2026-11-24 — eleventh pass — the forge boundary

> Theme: pass 7 asked what the agent may **read**, pass 8 what it may **change**, pass 9 whether its
> components **are what they claim to be**, pass 10 what it may **reach**. This pass asks the
> question all four assume an answer to: **how does this KB know what exists?** The answer was one
> forge, and it had never been stated. Full tables in `repos/foundations.md`.

### The headline is a number about this KB, not about the industry

| Measurement, 2026-11-24 | Value |
|---|---|
| Distinct repository addresses in this KB | **314** |
| …on `github.com` | **314** |
| …on `gitlab.com`, `sourceforge.net`, `codeberg.org`, `bitbucket.org`, `git.sr.ht`, `gitee.com`, `huggingface.co` | **0** |

Not 314 of 320. **314 of 314.** Ten passes of research, eight thousand lines, one forge.

### The eight forges that refused, and why "unmeasured" is the only honest word

| Forge | Why it would have mattered | Probe result |
|---|---|---|
| `gitlab.com` | GitLab CE, Mayan EDMS, Flectra, GitLab's own AI work | **Reachable**, API `200` unauthenticated |
| `gitee.com` | the dominant **APAC** forge | `CONNECT tunnel failed, 403` |
| `atomgit.com` | OpenAtom-hosted Chinese projects | `CONNECT tunnel failed, 403` |
| `gitlab.opencode.de` | **openCoDE**, the German public-sector forge | `CONNECT tunnel failed, 403` |
| `foss.heptapod.net` | **Tryton**, a full ERP, canonical home | `CONNECT tunnel failed, 403` |
| `codeberg.org` | Forgejo and the Gitea-fork ecosystem | `CONNECT tunnel failed, 403` |
| `git.openldap.org` | OpenLDAP, the directory under the estate | `CONNECT tunnel failed, 403` |
| `pagure.io` | Fedora/RHEL-adjacent enterprise tooling | `CONNECT tunnel failed, 403` |
| `invent.kde.org`, `salsa.debian.org` | upstream packaging of estate components | `CONNECT tunnel failed, 403` |

**A `403 CONNECT` is the instrument failing, not the subject being empty.** The APAC consequence is
the sharpest: this KB cannot currently see the forge most Chinese enterprise projects publish on, so
every APAC inventory statement it makes carries that caveat whether or not it is written down. From
this pass on, it is written down.

### New repository rows — enterprise platforms

| Repo | Licence | Stars | Branch | Last activity | What it is |
|---|---|---|---|---|---|
| [mayan-edms/mayan-edms](https://gitlab.com/mayan-edms/mayan-edms) | **GPL-2.0-only** (byte-read; API said `other`) | **683** | `master` | **2026-11-24** | *"Advanced enterprise … DMS"* — most-starred enterprise platform found off GitHub, active the day it was found |
| [gitlab-org/gitlab](https://gitlab.com/gitlab-org/gitlab) | **MIT** | **6,209** | `master` | 2026-11-24 | GitLab CE — permissive, and already self-hosted at many clients |
| [flectra-hq/flectra](https://gitlab.com/flectra-hq/flectra) | GPL-3.0 | 252 | **`3.0`** | 2026-07-15 | Odoo-lineage ERP+CRM; ~4 months idle |
| [dokos/dokos](https://gitlab.com/dokos/dokos) | GPL-3.0-or-later | 39 | **`develop`** | 2026-11-24 | French ERPNext derivative on Dodock/Frappe |

### New repository rows — the workplace estate, which was missing on *both* forges

| Repo | Licence | Stars | Last push | What it is |
|---|---|---|---|---|
| [nextcloud/server](https://github.com/nextcloud/server) | **AGPL-3.0** | **37,621** | 2026-11-24 | The default self-hosted file/groupware platform in EMEA public sector |
| [opf/openproject](https://github.com/opf/openproject) | GPL-3.0 | **17,676** | 2026-11-24 | Project/portfolio management, German-origin, regulated estates |
| [xwiki/xwiki-platform](https://github.com/xwiki/xwiki-platform) | **LGPL-2.1** | 1,336 | 2026-11-24 | Enterprise wiki — **fewest stars, best licence** of the three |

This trio was absent for ten passes while 314 GitHub addresses accumulated, which shows the bias was
never *only* about forges: the KB had covered chat and document repositories and skipped the suite
in between. **A forge audit finds gaps a keyword audit does not, because a URL has no vocabulary.**

### The air-gap reference implementation — MIT IaC, proprietary payload

[gitlab-com/public-sector/offline-lab](https://gitlab.com/gitlab-com/public-sector/offline-lab) —
**MIT**, 4★, active **2026-11-24**, owned by GitLab's Public Sector group. Topology:
**GitLab → AI Gateway → LiteLLM → AWS Bedrock**, Alloy → Loki → Grafana.

Four facts from its runbook worth more than the repository:

1. It owns *"the canonical list of external dependencies you must mirror internally"* — the artefact an
   air-gapped engagement needs and almost nobody writes.
2. Images pinned by tag **and digest**, with the rule stated: *"an air-gapped mirror plus a moving tag
   cannot be reproduced."* The ninth pass's provenance boundary, reached from the deployment side.
3. The AI Gateway image *"includes the Duo Workflow service as a sub-process — mirroring this one image
   covers agentic flows; there is no separate workflow image."*
4. *"The default topology calls a hosted model provider"* — **the air gap is a separate track**. Third
   independent confirmation that "offline" always has an online bootstrap.

**And the split:** the IaC is MIT; the AI Gateway
([…/code-suggestions/ai-assist](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist),
64★, **GitLab EE licence** byte-read from `LICENSE`) and Orbit are not. Take the method, not the payload.

### Two migration remnants, and a rule about star-ranked forge listings

| Repo | Stars | Last activity | Its own description |
|---|---|---|---|
| [meltano/meltano](https://gitlab.com/meltano/meltano) (GitLab) | **554** | **2024-09-11** | *"[This project was migrated to GitHub]"* |
| [gitlab-org/duo-workflow/duo-workflow-service](https://gitlab.com/gitlab-org/duo-workflow/duo-workflow-service) | 10 | 2026-10-23 | *"This project is migrated to …/ai-assist"* |

Stars accumulate and never decay, so **a star-sorted forge listing surfaces dead mirrors near the
top.** Both of these announce their own death in the description field — the cheapest possible check,
and exactly the one a star-sorted list invites you to skip. Meltano is already in this KB at its live
GitHub address; ranking by stars would have added a duplicate pointing at a two-year-old corpse.

### A rename that moved the product and left the path alone

[gitlab-org/cluster-integration/gitlab-agent](https://gitlab.com/gitlab-org/cluster-integration/gitlab-agent)
— MIT, 113★, `master`, active 2026-11-24 — now describes itself as **"GitLab Relay — host for various
GitLab Features such as: Workflow Engine (AutoFlow / autocore), GitLab CD, Job Router and Runner
Controller."** The ninth pass built a detector for renames that move **owner and path**. This is the
variant that defeats it: **URL stable, licence stable, product replaced.** Diff the description against
your own one-line summary, not just the HTTP status.

### LATAM — a first, and a measured zero beside it

| Repo | Licence | Stars | Last activity | What it is |
|---|---|---|---|---|
| [dansanti/facturacion_electronica](https://gitlab.com/dansanti/facturacion_electronica) | **GPL-3.0** | 11 | 2026-10-31 | **Chilean** e-invoicing library — first LATAM-origin, licence-resolved, non-GitHub repo in this KB |
| [odoocoop/facturacion_electronica](https://gitlab.com/odoocoop/facturacion_electronica) | **unresolved — `429` twice** | 4 | 2026-11-01 | Odoo-cooperative LATAM localisation. **A rate limit is not a licence verdict** |
| [torresoftware/apidian2020](https://gitlab.com/torresoftware/apidian2020) | **NONE** | 11 | 2026-06-23 | **Colombian DIAN** e-invoicing API — no licence file, **not proposable** |

Spanish probes for `agente IA`, `empresa gestion` and `nomina` returned a **measured zero** (and
`nomina` collided with `nominatim` — the search is accent-insensitive). `facturacion` did not. The
zero was in the **technology** vocabulary; the content was in the **domain** vocabulary.

## 2026-11-24 — tenth pass — the containment boundary

> Theme: pass 7 asked what the agent may **read**, pass 8 what it may **change**, pass 9 whether its
> components **are what they claim to be**. This pass asks the question all three leave open —
> **what can the agent reach, and what physically stops it?** The layer scored a true zero:
> `cilium`, `istio`, `linkerd`, `kyverno`, `gatekeeper`, `falco`, `tetragon`, `gVisor`,
> `Firecracker`, `Kata`, `eBPF`, `mTLS`, `NetworkPolicy`, `service mesh`, `Agent Sandbox` and
> `Prempti` → **0 hits across all nine files**. `egress` → 8 hits, **all prose, none a tool**.
> Full tables in `repos/foundations.md`; the build is Receta 20.

### The headline is an asymmetry: the most complete architecture in this layer has 46 stars

| Repo | ★ | Controls implemented | Status |
|---|---|---|---|
| [Azure/kars](https://github.com/Azure/kars) (MIT) | **46** | **All four** — sandbox, governed egress, tool policy, hash-chained audit | `v1alpha1`, *"Not an officially supported Microsoft product"* |
| [cilium/cilium](https://github.com/cilium/cilium) | 25,896 | One (egress/network) | CNCF **Graduated** |
| [firecracker-microvm/firecracker](https://github.com/firecracker-microvm/firecracker) | 38,192 | One (kernel isolation) | Production, AWS-operated |
| [falcosecurity/prempti](https://github.com/falcosecurity/prempti) | 234 | One (request interception) | **Experimental Preview**, idle since 2026-09-21 |

This is **trend 11 running in reverse**. That trend said star count has decoupled from enterprise
suitability, and every prior instance was *popular but unsuitable*. `Azure/kars` is the first
instance of the opposite: **architecturally complete and commercially unusable as a dependency**.
The correct use of a 46-star reference implementation is to **read it and reproduce its shape** on
components that are graduated — which is exactly what Receta 20 does.

### Three independent sources say the same thing, and none of them is marketing

Each of these is a project or body explaining the limits of *its own* control:

- [falcosecurity/prempti](https://github.com/falcosecurity/prempti)'s README: it is *"not a sandbox,
  OS-level security, or a substitute for least-privilege environments"*, and it governs *"the
  commands the agent requests, not the side effects those commands produce at runtime."*
- Vercel's gVisor-vs-microVM comparison: neither *"automatically denies outbound network access or
  enforces business permissions."*
- Cloud Security Alliance, Oct 2026, reviewing a July 2026 incident: **no sandbox was technically
  broken** — an agent **wrote a file that a trusted, unsandboxed component later executed.**

**That third one is the write-then-execute confused deputy, and it is the same shape as pass 7's
permission-sync finding and pass 8's write-boundary finding.** Three passes, three layers, one
failure mode: the boundary held and the thing *across* the boundary did the work. State it to a
client that way, because it is the argument for buying the whole sequence rather than one control.

### New this pass — the standard arrived while nobody in this KB was looking

[kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) (Apache-2.0,
4,703 ★, pushed 2026-11-23) is a **Kubernetes SIG Apps subproject** that is already **past 1.0** —
its README pins `v1.0.2` for production/GitOps. It is a *sandbox orchestrator*: it delegates
isolation to gVisor or Kata via `RuntimeClass` and adds `Sandbox`, `SandboxTemplate`,
`SandboxClaim` and `SandboxWarmPool` on `agents.x-k8s.io/v1beta1`. The warm-pool claim is the part
with commercial consequence — it is what makes per-task sandboxes affordable instead of theoretical.

**It is not a CNCF project yet.** Google's announcement says *"building Agent Sandbox as a CNCF
project"*, future tense. Do not write "CNCF" next to it in a deliverable.

### Trap — a 0-star personal fork that the search channel cannot warn you about

A web search for the project returned [grosser/agent-sandbox](https://github.com/grosser/agent-sandbox)
**in the same result list** as the real one. It is a fork: 0 stars, 0 forks, 0 watchers, an
Apache-2.0 badge, and a README whose **first line is byte-identical to upstream's**.

**Two things make this worse than the owner/owner collisions already recorded** (`complytime/complytime`
vs `complytime/complyctl`):

1. **README text cannot identify the canonical repo.** A fork inherits the description, the badge and
   the prose. The *only* reliable signal on the page is the **"forked from"** line.
2. **`gh api search/repositories` cannot see it at all** — forks are excluded from the search index,
   so the API channel this KB trusts most returns **nothing** for `repo:grosser/agent-sandbox` and
   therefore raises no flag. The channel that *surfaced* the risk (web search) is the channel that
   cannot verify, and the channel that verifies is blind to the risk.

**Method rule 14:** for any repo that arrived via web search, check the **"forked from"** line before
the licence. Existence, licence and even a plausible star count can all be inherited from a parent.

### Licence finding — a ninth class, and the first that is split by component

[cilium/cilium](https://github.com/cilium/cilium)'s badge says `Apache-2.0` and is **correct but
incomplete**. Its own `README.rst`, byte-read: *"The Cilium user space components are licensed under
the Apache License, Version 2.0. The BPF code templates are dual-licensed under the General Public
License, Version 2.0 (only) and the 2-Clause BSD License (you can use the terms of either license,
at your option)."* `bpf/COPYING` → 200; top-level `LICENSE.BSD-2-Clause` → 404.

**This one resolves in Globant's favour** — take the BSD-2-Clause option and no GPL enters the
deliverable — but the election must be **performed and recorded in the SBOM**, because the licence of
the artefact you ship is not the licence on the page describing the repository. Same shape in
`cilium/tetragon`.

### Correction resolved against a primary source — CNCF maturity

A 2026 comparison blog says Kyverno **graduated** in March 2026; another lists it **Incubating**.
[kyverno/kyverno](https://github.com/kyverno/kyverno)'s own README says *"CNCF Incubating project"*.
**The repository wins.** Falco and Cilium both carry *graduated* badges in their own READMEs, so the
difference is real self-description, not inconsistency. Quote maturity from the README — procurement
documents cite it.

### Verification channel for this pass — what worked and what is 403

| Channel | Result |
|---|---|
| `git ls-remote --symref` | **Works** — existence + real default branch |
| `raw.githubusercontent.com/<r>/<br>/LICENSE` | **Works** — the byte-read licence, and the only way the Cilium split was found |
| `gh api -X GET search/repositories -f q=repo:<o>/<n>` | **Works** — exact stars, SPDX, `archived`, last push. **Blind to forks.** Returned **HTTP 422** for `google/gvisor` specifically |
| `api.github.com/repos/<o>/<n>` | **403** for every repo not attached to this session, authenticated or not |
| `github.com` HTML via `curl` | **403**; the same URL via the fetch tool **works** |
| `kubernetes.io`, `agent-sandbox.sigs.k8s.io` | **Do not resolve** — outside this session's network policy. Cost one unverifiable finding, recorded as such |

---

## 2026-11-24 — ninth pass — the provenance boundary

> Theme: the seventh pass asked what the agent may **read**, the eighth what it may **change**
> and what **proves** it. This one asks the question both of those assume an answer to —
> **are the components what they claim to be, and who signs for them?** The layer was
> measurably empty: `sigstore`, `cosign`, `in-toto`, `SLSA`, `attestation`, `syft`, `grype`,
> `trivy`, `dependency-track`, `guac` and `model card` all scored **zero across all nine files**,
> while `SBOM` scored 24 hits purely as a compliance noun. Full tables and the method notes are
> in `repos/foundations.md`. Verified 2026-11-24: `git ls-remote --symref` for existence and
> **real default branch**, licence **byte-read** from each `LICENSE`, last-commit date from a
> shallow bare clone, and stars/`archived`/SPDX from `gh api search/repositories` — which works here
> even though `gh api repos/<owner>/<repo>` and `api.github.com` are both **403**.

### The headline is a die-off, and it inverts this KB's own detection rule

Both reference SLSA tools now say in their own READMEs, at line 11: *"This project is **no longer
actively maintained**."* Neither is archived; both carry recent release tags and look alive on their
repo pages.

| Repo | Measured state | Successor the README names |
|---|---|---|
| [slsa-framework/slsa-verifier](https://github.com/slsa-framework/slsa-verifier) | Apache-2.0, **352 ★**, `main` last commit **2026-08-06** — that commit being *"docs: Add maintenance status"*. Tags to `v2.7.1`. **`HEAD` resolves to `refs/heads/Hayden-IO-patch-1`**, a personal patch branch at a different sha from `main`. | `gh attestation verify` |
| [slsa-framework/slsa-github-generator](https://github.com/slsa-framework/slsa-github-generator) | Apache-2.0, **610 ★**, `main` last commit **2026-08-06**. README: last release **v2.1.0, Feb 2025**; existing provenance stays valid and workflows keep working, but will not be updated **"including for GitHub Actions runtime deprecations."** | GitHub artifact attestations |

**Five prior passes learned "trust the repo page over the docs" from seven archived-but-silent
projects. This is the exact inverse. Read both directions, every pass.** And the strategic point:
the CI-agnostic open-source provenance path has been retired in favour of **a single vendor's
platform feature**. A GitLab/Jenkins/self-hosted estate has no successor named by the project —
this pass searched and **found none** (recorded as an open gap).

### New rows — signing, and the one that signs a model

| Repo | Licence (byte-read) | ★ | Last commit | Why it is new here |
|---|---|---|---|---|
| [sigstore/cosign](https://github.com/sigstore/cosign) | Apache-2.0 | 6.5k | 2026-11-22 | Keyless container/blob signing — the substitute for the retired SLSA generator on non-GitHub CI. |
| [sigstore/model-transparency](https://github.com/sigstore/model-transparency) | Apache-2.0 | **250** | 2026-11-09 | **Signs model weights.** Sigstore bundle → DSSE → in-toto statement listing every file as `(path, digest)`; verify recomputes hashes. Keyless OIDC, keys, or **PKCS#11 hardware**. The only permissive model-signing tool located, and this KB had nothing in the slot. |
| [in-toto/witness](https://github.com/in-toto/witness) | Apache-2.0 | 622 | 2026-09-21 | Per-step attestations with keyless signing via **Sigstore *and SPIFFE/SPIRE*** and an **embedded OPA Rego** engine — two components this KB already holds, each gaining a second job. |
| [guacsec/guac](https://github.com/guacsec/guac) | Apache-2.0 | 1.6k | 2026-11-24 | SBOMs **and** attestations into one graph (CycloneDX, SPDX, in-toto ITE6, DSSE, SLSA, CSAF/OpenVEX). Its own page warns identifiers are often missing and linking is **heuristic**. |
| [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | Apache-2.0 | 4.5k | 2026-11-23 | The consumption half the AI-BOM section lacked: continuous re-evaluation and drift alerting. |
| [CycloneDX/cdxgen](https://github.com/CycloneDX/cdxgen) | Apache-2.0 | 1.1k | 2026-11-24 | `aibom` command over **prompt files, AI services, MCP configs and model metadata**, Hugging Face purls and `.gguf`; submits straight to Dependency-Track. Gotcha: `--component-type` alone does not enable model discovery. |

### Measured, not cited: "offline verification" has an online bootstrap

```
$ gh attestation trusted-root
tuf refresh failed: Get "https://tuf-repo-cdn.sigstore.dev/14.root.json": Forbidden
exit=1, 0 bytes
```

`gh` 2.89.0 is present and the documented air-gap path is *fetch the root once, verify offline with
`--custom-trusted-root`*. In this session's restricted network the fetch **fails closed**. So the
trusted root can be **used** offline but not **obtained** offline: allowlist
`tuf-repo-cdn.sigstore.dev` from one permitted host, pin the root, ship it inward as a controlled
artefact, and give its refresh an owner — a forgotten refresh is an outage, because verification
correctly fails closed.

### Archived yesterday, recommended to this pass today

[NimbleBrainInc/mpak](https://github.com/NimbleBrainInc/mpak) (Apache-2.0, 14 ★) — MCP package
registry with bundle signing, GitHub-OIDC provenance and an **L1–L4 trust ladder** topping out at
"Attested" — was **archived by its owner 2026-11-23**, one day before this pass, `registry.mpak.dev`
to be shut down. A search engine returned it as a live finding. **Eighth archived-but-recommended
project in nine passes.** 163 commits, monorepo, Helm chart, CI — and 14 stars. Adoption killed it,
not quality.

### Idle rows recorded so nobody rediscovers them as new

| Repo | Licence | Last commit | Verdict |
|---|---|---|---|
| [bomctl/bomctl](https://github.com/bomctl/bomctl) | Apache-2.0 | **2025-09-10** | 14 months idle. Use [protobom/protobom](https://github.com/protobom/protobom) (Apache-2.0, 339 ★, 2026-11-23) for the same job. |
| [mcpshield/mcpshield](https://github.com/mcpshield/mcpshield) | MIT | 2026-02-18 | 9 months idle. Presents as "Snyk for MCP servers"; not maintained at this layer's cadence. |
| [in-toto/in-toto](https://github.com/in-toto/in-toto) | Apache-2.0 | 2026-08-27 | **Default branch is `develop`.** Spec reference implementation — read as stability, not abandonment. |

## 2026-11-21 — eighth pass — the write channel and the evidence trail

> Two layers this KB did not have at all, found by asking what happens *after* the
> agent decides to act: the **integration runtime that carries the write into the
> system of record**, and the **machine-readable format that proves the write was
> authorised**. Both verified live on 2026-11-21 with licences byte-read from each
> repository's own `LICENSE`.

### Enterprise integration — the write channel that is already deployed at the client

The KB held workflow-automation tools (`n8n`, `activepieces`, `kestra`) but not the
classic enterprise integration layer. That is the layer that *already* holds the
client's connections to SAP, Salesforce, JDBC, JMS, AS/400 and the rest — and as of
2026 it speaks MCP and A2A natively.

| Repo | Stars | Licence | Last push | Note |
|---|---|---|---|---|
| [apache/camel](https://github.com/apache/camel) | 6,419 ★ | Apache-2.0 (11,357 B `LICENSE.txt`, byte-read) | 2026-11-21 | **The finding of this pass.** Read from the code, not the release notes: `components/camel-ai/pom.xml` lists `camel-ai-tool` (one unified tool component), `camel-mcp-server` + `camel-mcp-server-api`, `camel-ai-resource` (a route exposed as a read-only MCP resource), **`camel-a2a`**, `camel-ai-observability`, `camel-langchain4j-agent`, `camel-docling`, and vector-store components for Qdrant, pgvector, Milvus, Neo4j, Pinecone and Weaviate. |
| [conductor-oss/conductor](https://github.com/conductor-oss/conductor) | 32,494 ★ | Apache-2.0 (11,309 B, byte-read) | 2026-11-20 | Netflix-origin workflow orchestration, now community-governed. The high-star alternative to Camel where the shape is *orchestration of services* rather than *mediation between protocols*. |
| [dapr/dapr](https://github.com/dapr/dapr) | 26,212 ★ | Apache-2.0 (11,411 B, byte-read, `master`) | 2026-11-19 | CNCF. Workflow versioning since v1.17 (Feb 2026) — running instances replay against the code they started on. |
| [dapr/dapr-agents](https://github.com/dapr/dapr-agents) | 778 ★ | Apache-2.0 (11,356 B, byte-read) | 2026-11-12 | Agents as durable workflows; each agent is an actor. |

**Two corrections the primary source made to the secondary one.** Apache's own blog
calls the MCP piece "camel-mcp"; the artefact in the tree is **`camel-mcp-server`** —
copying the blog's name yields a dependency coordinate that does not resolve. And
**no blog or roundup mentioned `camel-a2a` at all**; it was found only by reading the
module list. When a layer is this new, the `pom.xml` is more current than the
announcement written about it.

One component deserves its own line: **`camel-semantic-wolf-defender`**, whose POM
describes it as *"Detect prompt injection in text using local Wolf-Defender
inference"*. Every guardrail this KB holds (`llm-guard`, `guardrails-ai`,
`nvidia-nemo/guardrails`) sits beside the *model*. This one sits inside the
*integration route* — on the path the data actually travels, and running locally with
no call out. That is a different and better placement for an estate that will not send
its payloads to a scanning service.

### Machine-readable control evidence — the OSCAL layer

The KB has argued since the fourth pass that governance is a buying requirement, and
since trend 14 that ISO/IEC 42001 is a procurement gate. It had **no tooling that
produces the evidence** — zero occurrences of OSCAL across all nine files before this
pass. This is the format auditors and US federal programmes actually ingest.

| Repo | Stars | Licence (byte-read) | Last push | Role |
|---|---|---|---|---|
| [usnistgov/OSCAL](https://github.com/usnistgov/OSCAL) | 972 ★ | **worldwide public domain** (GitHub badge: `NOASSERTION`) | 2026-11-16 | NIST's Open Security Controls Assessment Language — the schema itself. Catalogs, profiles, component definitions, SSPs, assessment plans and results, as XML/JSON/YAML. |
| [usnistgov/oscal-content](https://github.com/usnistgov/oscal-content) | 477 ★ | worldwide public domain | 2026-10-27 | NIST SP 800-53 and friends, already expressed as OSCAL catalogs. You do not transcribe controls; you import them. |
| [usnistgov/oscal-cli](https://github.com/usnistgov/oscal-cli) | 72 ★ | worldwide public domain | 2026-11-19 | Validate and convert OSCAL documents. The CI gate. |
| [oscal-compass/compliance-trestle](https://github.com/oscal-compass/compliance-trestle) | 292 ★ | Apache-2.0 (11,357 B) | 2026-11-17 | The authoring platform — compliance-as-code over OSCAL, with CI. v5 is current and supports OSCAL 1.2.1; PyPI shows 5.2.1 and v4 in maintenance. |
| [oscal-compass/compliance-trestle-mcp](https://github.com/oscal-compass/compliance-trestle-mcp) | 2 ★ | Apache-2.0 (11,357 B) | 2026-11-11 | **The keystone.** Trestle's operations exposed over MCP, so the agent can author its own control evidence. Registered as `io.github.oscal-compass/compliance-trestle-mcp`. |
| [oscal-compass/compliance-trestle-fedramp](https://github.com/oscal-compass/compliance-trestle-fedramp) | 3 ★ | Apache-2.0 | 2026-08-27 | FedRAMP profile support. Relevant only to North America; see `intel/market.md`. |
| [complytime/complyctl](https://github.com/complytime/complyctl) | 38 ★ | Apache-2.0 (11,342 B) | 2026-11-21 | The runtime. Pulls [Gemara](https://github.com/ossf/gemara) policies from an **OCI registry** and executes scans through pluggable providers, emitting **EvaluationLog, OSCAL, SARIF and Markdown**. OpenSSF Best Practices and Scorecard badges in its README. |
| [complytime/complytime-providers](https://github.com/complytime/complytime-providers) | 1 ★ | Apache-2.0 | 2026-11-20 | The providers themselves — standalone executables bridging complyctl to **OpenSCAP, Ampel and OPA**. Discovered by naming convention (`complyctl-provider-*`). Note the description: *"complyctl providers (formerly plugins)"*. |
| [complytime/complypack](https://github.com/complytime/complypack) | 1 ★ | Apache-2.0 | 2026-11-20 | Assessment-logic packaging for complyctl. |
| [complytime/complytime-collector-components](https://github.com/complytime/complytime-collector-components) | 5 ★ | Apache-2.0 | 2026-11-18 | *"A policy-driven observability toolkit for compliance monitoring"* — the continuous half, as opposed to the point-in-time scan. |
| [ossf/gemara](https://github.com/ossf/gemara) | star count **not measured** — the repo is not indexed by the GitHub search API, so no figure is quoted | Apache-2.0 (11,379 B, byte-read) | live on 2026-11-21 | The OpenSSF policy model complyctl consumes. |
| [ComplianceAsCode/content](https://github.com/ComplianceAsCode/content) | — | **BSD-3-Clause** (1,552 B, SPDX identifier on line 1) | — | The hardening-content project. Its `LICENSE` is the only one in this batch whose first line is a machine-readable SPDX identifier. |
| [ComplianceAsCode/oscal-content](https://github.com/ComplianceAsCode/oscal-content) | 7 ★ | Apache-2.0 (11,356 B) | 2026-05-11 | OSCAL test content paired with ComplyTime, synced bidirectionally with `ComplianceAsCode/content`. |

**OPA is already in this KB**, held since the governance-substrate section. It turns
out to be a *provider* in a compliance runtime, which means the policy engine Globant
already proposes for authorisation decisions can also be the thing that generates the
auditor's evidence. That is one component doing two jobs, and it is the cheapest
sentence in a governance proposal.

### Two traps in this layer, both of which would have landed wrong data

**1. The archived tool that its own documentation still presents as live.**
[complytime/complyscribe](https://github.com/complytime/complyscribe) — 21 ★,
Apache-2.0 — is **archived**, last pushed 2026-05-11. A ComplyTime QuickStart site and
a May-2026 write-up both describe it as the way to bring trestle into CI/CD. The live
path is `complyctl` plus `complytime-providers`. This is the **seventh**
archived-or-abandoned-but-recommended project this KB has caught, after `osohq/oso`
(seventh pass) and the five the energy KB counted.

**2. The org-named repo is not the product.**
[complytime/complytime](https://github.com/complytime/complytime) has **1 star** and
contains *"design and proposed enhancements"*. The product is
[complytime/complyctl](https://github.com/complytime/complyctl), 38 ★. Guessing the
obvious slug — org name as repo name — would have put a one-star proposals repository
into a foundations table as a flagship runtime. **Resolve the flagship by listing the
org and reading descriptions, never by composing `owner/owner`.**

### Also added this pass

| Repo | Stars | Licence | Last push | Note |
|---|---|---|---|---|
| [lancedb/lancedb](https://github.com/lancedb/lancedb) | 11,960 ★ | Apache-2.0 (11,357 B, byte-read) | 2026-11-21 | Embedded multimodal vector store. Fills the local/embedded slot beside `qdrant`; relevant where retrieval must run inside the client's own process with no service to procure. Watch the siblings: `lancedb/lancedb-mcp-server` is `NOASSERTION` **and** last pushed 2025-04-25 — do not pick it up with the parent. |

## 2026-11-20 — seventh pass

**Theme: the entitlement boundary.** Not "what can the agent do" (six passes covered that) but
**"what may the person it is acting for see"** — a layer with no agents in it, which is why it
was missed. Full tables in `repos/foundations.md`; build in `compose/patterns.md` Receta 16.

**Verified additions (API + `raw.githubusercontent.com`, both channels, 2026-11-20):**

| Repo | Licence (read from `LICENSE`) | ★ | Pushed | Default branch |
|------|-------------------------------|---|--------|----------------|
| [apache/casbin](https://github.com/apache/casbin) | Apache-2.0 | 20,508 | 2026-11-20 | `master` |
| [ory/hydra](https://github.com/ory/hydra) | Apache-2.0 | 17,675 | **2026-07-29** (idle) | `master` |
| [oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy) | MIT | 15,392 | 2026-11-19 | `master` |
| [authzed/spicedb](https://github.com/authzed/spicedb) | Apache-2.0 | 7,233 | 2026-11-20 | `main` |
| [openfga/openfga](https://github.com/openfga/openfga) | Apache-2.0 | 6,168 | 2026-11-20 | `main` |
| [ory/keto](https://github.com/ory/keto) | Apache-2.0 | 5,421 | **2026-09-04** (idle) | `master` |
| [modelcontextprotocol/ext-auth](https://github.com/modelcontextprotocol/ext-auth) | MIT | 179 | 2026-11-10 | `main` |
| [apache/casbin-node-casbin](https://github.com/apache/casbin-node-casbin) | Apache-2.0 | 2,921 | 2026-11-19 | `master` |
| [apache/casbin-jcasbin](https://github.com/apache/casbin-jcasbin) | Apache-2.0 | 2,652 | 2026-11-15 | `master` |
| [apache/casbin-pycasbin](https://github.com/apache/casbin-pycasbin) | Apache-2.0 | 1,778 | 2026-11-20 | `master` |

**Rename ledger — fifth catch, first one into a foundation.** `casbin/casbin` → `apache/casbin`.
`repo:casbin/casbin` returns **422**; the old path 404s on `main` but **serves 200 on `master`**
(redirect, not deletion — same signature as the Presidio move); and the old path's README now
opens with the **ASF contributor-licence header**. Ten of the twelve repositories matching
`casbin in:name stars:>300` are now under `apache/`. The ledger's rate holds near **one rename
per ten repositories checked**.

**A licence class this KB had not recorded: partial relicensing in progress.**
[modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
(9,734 ★) reports `NOASSERTION`, and its manifest says `"license": "SEE LICENSE IN LICENSE"` —
so the manifest-first rule yields nothing and the file must be read. The file says the project
is *"undergoing a licensing transition from the MIT License to the Apache License, Version
2.0"*: new contributions are Apache-2.0, documentation is CC-BY-4.0, and **contributions whose
authors have not granted relicensing consent remain MIT**. **There is no single SPDX identifier
for this repository**, and which licence governs depends on the file and the contributor. Record
it as mixed; do not write one licence into a dependency inventory.

**Two method corrections for this environment, both reusable across the rotation:**

1. **`curl -sI https://github.com/<repo>` is useless here as an existence check.** Probed
   against 18 repositories known alive from the API, it returned **403 for all 18** — the proxy
   refuses github.com HTML browsing regardless of whether the path exists. Use the search API's
   exact `repo:` qualifier plus `raw.githubusercontent.com`.
2. **`modelcontextprotocol.io`, `datatracker.ietf.org` and `www.ietf.org` are all unreachable**
   (DNS failure; HTTP 000 for the last). The MCP specification was still read in full because
   **GitHub-hosted specs can be read over `raw.githubusercontent.com` even when the docs site
   is blocked** — a route around a blocked host that this KB should try before recording a
   source as unread. The IETF draft state has **no such route** and remains unverified.

## 2026-11-20 — sixth pass

**Method: searched by what the agent reads, not by what the agent is.** Pass 3 swept by
architectural layer, pass 4 by consequence, pass 5 by counterparty. This pass went *downward* —
beneath the agent to the data plane — and found a layer this KB had half of. It had the context
layer (DataHub, OpenMetadata, Unity Catalog, `auto-ontology`) and transformation (dbt). It had
**no governed metric definition, no entity resolution, no change data capture and no query
engine**: the four components that decide whether an agent's answer reconciles with the client's
own finance reporting.

**Fifteen repositories added across four sections in `repos/foundations.md`.** Permissive core:
[cube-js/cube](https://github.com/cube-js/cube) (Apache-2.0/MIT, 21.3k ★),
[dbt-labs/metricflow](https://github.com/dbt-labs/metricflow) (Apache-2.0, 1.9k ★),
[malloydata/malloy](https://github.com/malloydata/malloy) (MIT, 2.6k ★),
[moj-analytical-services/splink](https://github.com/moj-analytical-services/splink) (MIT, 2.6k ★),
[J535D165/recordlinkage](https://github.com/J535D165/recordlinkage) (BSD-3-Clause, 1.1k ★),
[debezium/debezium](https://github.com/debezium/debezium) (Apache-2.0, 13.4k ★),
[dlt-hub/dlt](https://github.com/dlt-hub/dlt) (Apache-2.0, 6.1k ★),
[meltano/meltano](https://github.com/meltano/meltano) (MIT, 2.7k ★),
[duckdb/duckdb](https://github.com/duckdb/duckdb) (MIT, 43.2k ★),
[apache/iceberg](https://github.com/apache/iceberg) (Apache-2.0, 9.4k ★),
[evidence-dev/evidence](https://github.com/evidence-dev/evidence) (MIT, 7.1k ★).

**The pass's risk finding — the data plane is the second layer this KB family has found where
non-OSI licences concentrate, and where the most-starred option is the least usable:**

- [airbytehq/airbyte](https://github.com/airbytehq/airbyte) (22.4k ★) — root `LICENSE` is the
  **Elastic License 2.0**. Airbyte's own marketing page says "Airbyte Core is open source under
  Apache 2.0"; **the repository does not support that**. ELv2 forbids offering the software to
  third parties as a managed service — precisely the engagement shape Globant would sell.
- [bruin-data/ingestr](https://github.com/bruin-data/ingestr) (4.0k ★) — **Functional Source
  License 1.1**, a licence class new to this KB: *"each version becomes Apache 2.0 two years
  after release."* Time-delayed permissive, not permanently restricted.
- [metabase/metabase](https://github.com/metabase/metabase) (50.4k ★) — **AGPL-3.0** outside
  `enterprise/`. Its root `package.json` says `"license": "private"`, so a manifest-only read
  returns a **false negative** on the most-starred repo in the section.
- [zinggAI/zingg](https://github.com/zinggAI/zingg) (1.3k ★) — **AGPL-3.0**, while the MIT
  alternative ([splink](https://github.com/moj-analytical-services/splink)) is less marketed.
- [lightdash/lightdash](https://github.com/lightdash/lightdash) (6.2k ★) — MIT **except**
  `packages/backend/src/ee/`. Sidebar names no licence at all.

**In every one of those five cases the clean substitute has fewer stars than the encumbered
option.** That is now the third layer in this KB family where sorting by stars gives
systematically the wrong procurement answer, after the energy KB's metering layer and this KB's
own skills/harness layer. It is no longer a per-layer quirk; see `intel/trends.md` for the
generalisation.

**Method rule derived this pass (reusable across the rotation):** the root `LICENSE` and the
package manifest **can disagree, and either can be wrong in either direction** — Metabase's
manifest understates (false negative), Airbyte's marketing overstates (false positive), Cube's
two sources disagree harmlessly. Read both; when they conflict, record the conflict instead of
picking the convenient reading.

**One measurement limit, stated rather than papered over:** Airbyte's README carries both MIT
and ELv2 badges, which implies a platform/connector split. The boundary is **not documented at
any path probed this pass** — `airbyte-integrations/LICENSE` and the licensing FAQ doc both
return 404. Reusing a specific Airbyte connector therefore requires reading that connector's own
licence file. Unresolved, and flagged as unresolved.

---

## 2026-11-20 — fifth pass

**Method change: searched the surfaces an agent touches that are *not* code.** Pass 3 swept by
architectural layer (found the control plane). Pass 4 swept by consequence (found payments, PII,
catalog). This pass swept by **counterparty** — who or what is on the other side of the agent:
a human looking at a screen, a manager assigning it work, an auditor asking what exists. Three
layers came back, all with zero prior coverage in this KB, and one of them contains a die-off.

### The interaction layer, and three archived repositories

Full tables in `agents/trending.md` (same date). The repos-side summary:

- **Live and converging on one shape** — the agent renders into the client's existing
  application: [CopilotKit/CopilotKit](https://github.com/CopilotKit/CopilotKit) (MIT, 38,842 ★),
  [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) (MIT, 20,766 ★),
  [vercel-labs/json-render](https://github.com/vercel-labs/json-render) (Apache-2.0, 19,791 ★),
  [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) (Apache-2.0, 17,690 ★, Google-origin),
  [thesysdev/openui](https://github.com/thesysdev/openui) (MIT, 15,375 ★),
  [assistant-ui/assistant-ui](https://github.com/assistant-ui/assistant-ui) (MIT, 13,351 ★),
  [tambo-ai/tambo](https://github.com/tambo-ai/tambo) (MIT, 11,221 ★).
- **Archived, same shape as each other** — a standalone chat window in front of an agent:
  [Chainlit/chainlit](https://github.com/Chainlit/chainlit) (Apache-2.0, 12,498 ★),
  [langchain-ai/agent-chat-ui](https://github.com/langchain-ai/agent-chat-ui) (MIT, 3,253 ★),
  [langchain-ai/deep-agents-ui](https://github.com/langchain-ai/deep-agents-ui) (MIT, 1,705 ★).
  **None of the three READMEs says so.**

**Why four competing permissive standards is the finding, not the list.** AG-UI (20,766 ★),
json-render (19,791 ★), A2UI (17,690 ★) and openui (15,375 ★) are within one order of magnitude
of each other, all permissive, all actively pushed, and all solving the same problem. There is
no foundation steward for any of them. Contrast the tool layer, where MCP won and then moved to
the Linux Foundation. **At the presentation layer, a 2026 engagement is making a bet, not
following a standard** — so build the agent's output as structured data and keep the renderer
swappable. Partial cooperation exists and is worth knowing: Google states A2UI was developed
with partners including the AG-UI/CopilotKit team, so these are not purely rival camps.

### AI inventory and AI-BOM — the layer that has to exist before governance can

This KB sells governance (trends 3, 10, 14; Recetas 7, 9, 10). All of it assumes you know what
agents, models, keys and MCP servers exist in the estate. **Nothing in this KB produced that
list.** The tooling is small, young and permissive:

| Repo | Licence (file-read) | ★ | Forks | Pushed | What it does |
|------|---------------------|---|-------|--------|--------------|
| [CycloneDX/specification](https://github.com/CycloneDX/specification) | Apache-2.0 | 585 | 98 | 2026-11-20 | The OWASP BOM standard itself — SBOM, SaaSBOM, **ML-BOM**, VEX. The format an auditor will accept. |
| [CycloneDX/cyclonedx-python](https://github.com/CycloneDX/cyclonedx-python) | Apache-2.0 | 406 | 107 | 2026-11-19 | BOM generator for Python projects and environments. Maven, Gradle, .NET, Go variants exist in the same org. |
| [Trusera/ai-bom](https://github.com/Trusera/ai-bom) | Apache-2.0 | 368 | 102 | **2026-05-24** | "AI Bill of Materials — discover every AI agent, model and API in your infrastructure." The only *discovery*-shaped tool found. **Six months idle — a fork candidate, not a dependency.** |
| [sbom-tool/sbom-tools](https://github.com/sbom-tool/sbom-tools) | MIT | 268 | 20 | 2026-11-17 | Semantic SBOM/CBOM/**AI-BOM** diff, quality scoring and compliance validation for CycloneDX/SPDX. The *diff* matters: it turns an inventory into change detection. |
| [apisec-inc/mcp-audit](https://github.com/apisec-inc/mcp-audit) | MIT | 167 | 45 | 2026-08-18 | Scans MCP configs for exposed secrets, shadow APIs and models. Narrow, directly useful given >10,000 MCP servers in production. Three months idle. |

**Read the star counts as a market statement, not a quality one.** The governance *obligations*
(ISO/IEC 42001, EU AI Act record-keeping) are a procurement gate worth millions; the open tooling
to satisfy the inventory half of them tops out at 585 stars. That asymmetry is the opening —
assembling and operating this is deliverable work, and nobody has productised it.

### The engineer-facing front door: internal developer portal

| Repo | Licence | ★ | Forks | Pushed | Note |
|------|---------|---|-------|--------|------|
| [backstage/backstage](https://github.com/backstage/backstage) | Apache-2.0 | 34,891 | 7,786 | 2026-11-20 | CNCF developer-portal framework; already the software catalog and ownership system of record in many large clients. |
| [spotify/portal-ai-plugins](https://github.com/spotify/portal-ai-plugins) | Apache-2.0 | 3,302 | 260 | 2026-10-23 | Brings the Portal CLI into coding agents: catalog search, ownership/health/incident briefings, and **action invocation with help, dry-run and confirmation safeguards**. A month idle. |

The second row is the interesting one: the confirmation-and-dry-run pattern is the same
human-approval boundary `humanlayer` implements, arriving from the platform-engineering side.
Where a client already runs Backstage, the catalog is the cheapest grounding source in the
building — it already knows what every service is and who owns it.

### Determinism as a product category

[github/spec-kit](https://github.com/github/spec-kit) — MIT, **150,799 ★**, 13,548 forks, pushed
2026-11-20 — spec-driven development tooling, and the second-most-starred repository this KB has
ever recorded. Relevant to enterprise for one reason: it is the mainstream expression of
*specify, then generate, then verify against the spec*, which is the only shape of agentic
delivery an audit function accepts. Pair it with the evaluation gate in Receta 10.

### Also new, filling two named holes in `repos/foundations.md`

- [Atmosphere/atmosphere](https://github.com/Atmosphere/atmosphere) — Apache-2.0, 3,835 ★,
  765 forks, pushed 2026-11-20. "Portable AI agent runtime for the JVM: one `@Agent` class runs
  on Spring AI, LangChain4j, and others." Directly strengthens **Receta 6** (JVM-native agents
  for an APAC enterprise core), which previously rested on `agentscope-java` alone.
- [dbos-inc/dbos-transact-py](https://github.com/dbos-inc/dbos-transact-py) — MIT, 1,693 ★,
  pushed 2026-11-20. Database-backed durable Python workflows: durable execution **without**
  standing up a separate orchestrator, when Temporal is too much infrastructure for the pilot.
- [openbao/openbao](https://github.com/openbao/openbao) — MPL-2.0, 9,112 ★, pushed 2026-11-20.
  The Linux Foundation Vault fork, for secrets. MPL-2.0 is **weak, file-level copyleft**: running
  it as a service alongside a proprietary product is fine; modifying its files and shipping them
  closed is not.
- [cedar-policy/cedar](https://github.com/cedar-policy/cedar) — Apache-2.0, 1,889 ★, pushed
  2026-11-20. A third authorisation option beside OPA and Cerbos, AWS-origin, with formal
  verification of policies as its differentiator.

### Not usable, despite appearing in every "durable agents" discussion

[restatedev/restate](https://github.com/restatedev/restate) — 4,725 ★, GitHub reports
`NOASSERTION`; the `LICENSE` file on **both** `main` and `master` is the **Business Source
License 1.1**. BUSL is not open source: it carries a use limitation until a conversion date.
**Do not put it in a client architecture as "open source".** Verified substitutes for the same
job are already in this KB (Temporal) plus `dbos-transact-py` above.


## 2026-11-20 — fourth pass

**Method change: searched by what an agent is allowed to *do*, not by what it is built with.**
The third pass swept by architectural layer and found the control plane. This pass asked a
different question — what does an enterprise agent *touch* that has consequences? Money,
personal data, and the systems of record that tell it what is true. Each answer was a layer
this KB did not have. **Sixteen repositories below were absent entirely**, and the most
consequential one has 89 stars while the most-starred one in its own family is five months idle.

All metadata from the GitHub search API on 2026-11-20. **Every licence below was read from the
repository's own `LICENSE` file over `raw.githubusercontent.com` — 16/16 verified, none taken
from a GitHub badge.** Full tables and the commercial reading are in `repos/foundations.md`.

### Agent payments & commerce protocols — zero prior coverage in this KB

`AP2`, `x402`, `agentic-commerce` and the bare word `payment` each returned **no match** across
all eight files before this pass. This is the first layer where an agent's mistake debits a real
account.

| Repo | Real license | Stars | Pushed | Why it is here |
|------|--------------|-------|--------|----------------|
| [google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2) | Apache-2.0 | 3,281 | **2026-06-17** | Agent Payments Protocol; A2A extension, ~60 payments/tech organisations. The signed-mandate model is the durable idea. **Idle five months.** |
| [agentic-commerce-protocol/agentic-commerce-protocol](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | Apache-2.0 | 1,607 | 2026-07-18 | ACP — OpenAI/Stripe lineage, now under its **own neutral organisation**. |
| [google-agentic-commerce/a2a-x402](https://github.com/google-agentic-commerce/a2a-x402) | Apache-2.0 | 571 | **2026-11-11** | HTTP 402 as a machine-payable rail. **The only actively-pushed repo in the family.** |
| [forter/trusted-agentic-commerce-protocol](https://github.com/forter/trusted-agentic-commerce-protocol) | MIT | 180 | 2026-07-08 | Agent↔merchant authentication and encryption — the identity question the payment specs leave open. |
| [NVIDIA-AI-Blueprints/Retail-Agentic-Commerce](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce) | Apache-2.0 | 89 | 2026-11-18 | Runnable reference implementation of ACP + UCP. Lowest stars here, highest demo value. |

**The finding, not the list:** three protocols at three layers, all permissive, **and the star
ranking inverts the activity ranking.** AP2 has 5.7× the stars of the x402 extension and has not
been touched since June. This reproduces `intel/trends.md` §11 *inside a single protocol family*.

### PII de-identification — the layer between an agent and customer data

| Repo | Real license | Stars | Pushed | Note |
|------|--------------|-------|--------|------|
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | MIT | 11,989 | 2026-11-19 | PII detection, redaction, masking, anonymisation. **Moved out of `microsoft/` — see the rename ledger.** |
| [data-privacy-stack/presidio-research](https://github.com/data-privacy-stack/presidio-research) | MIT | 321 | 2026-11-19 | Recogniser evaluation harness — makes tuning an evidenced claim. |

### Catalog & lineage — and the "context layer" rebrand

| Repo | Real license | Stars | Pushed | Self-description |
|------|--------------|-------|--------|------------------|
| [open-metadata/OpenMetadata](https://github.com/open-metadata/OpenMetadata) | Apache-2.0 | 15,823 | 2026-11-20 | "The Open **Context Layer** for Data and AI." New to this KB. |
| [unitycatalog/unitycatalog](https://github.com/unitycatalog/unitycatalog) | Apache-2.0 | 3,581 | 2026-11-20 | "Open, Multi-modal Catalog for Data & AI." |
| [OpenLineage/OpenLineage](https://github.com/OpenLineage/OpenLineage) | Apache-2.0 | 2,773 | 2026-11-20 | "An Open Standard for lineage metadata collection." |

**Observation worth selling:** two independent catalog vendors — OpenMetadata and the already-listed
[datahub-project/datahub](https://github.com/datahub-project/datahub) — pushed the same day and
both now lead with the word **"context"**. The category has re-described itself as agent
infrastructure. These are usually *already installed* at the client, which makes them the
cheapest grounding layer in the KB.

### Graph RAG — a 36,699-star MIT repo this KB had never mentioned

| Repo | Real license | Stars | Pushed | Note |
|------|--------------|-------|--------|------|
| [microsoft/graphrag](https://github.com/microsoft/graphrag) | MIT | 36,699 | 2026-11-19 | Category leader, actively pushed. |
| [gusye1234/nano-graphrag](https://github.com/gusye1234/nano-graphrag) | MIT | 4,010 | 2026-01-27 | "Easy-to-hack" — **idle ~10 months.** |
| [circlemind-ai/fast-graphrag](https://github.com/circlemind-ai/fast-graphrag) | MIT | 3,972 | **2025-11-01** | **Idle over a year — verify before proposing.** |
| [DEEP-PolyU/Awesome-GraphRAG](https://github.com/DEEP-PolyU/Awesome-GraphRAG) | MIT | 2,686 | 2026-06-02 | Survey/benchmark index — a reading list, not a dependency. |

### A branch trap that will silently misreport a licence

[datahub-project/datahub](https://github.com/datahub-project/datahub) keeps its `LICENSE` on
**`master`**, not `main`. A verification script that probes only `main` reports this Apache-2.0
repo as **unlicensed**. Three repos in this pass needed the `master` fallback; this KB's own
checker tries both, and that is why. Worth stating because the failure mode is a *false
negative on licence* — the direction that loses Globant a usable repo rather than risking one.

### Searched and not found this pass

- **A LATAM-origin repository in any of the four new layers** — payments/commerce, PII and
  anonymisation, catalog/lineage, and graph RAG were each searched, including Spanish and
  Portuguese vocabulary (`pagos agentes IA`, `agente pagamento IA`, `anonimizacion datos IA`).
  **Result: zero usable.** Everything returned was 0–3 stars with **NOASSERTION (no usable
  licence)** — landing pages, a WhatsApp payment-receipt OCR bot, and student final-year
  projects. This is the **fifth consecutive pass** measuring this gap and the fifth zero.
  Recorded so it reads as measured, not unexamined.
- **A dedicated enterprise DLP repo above 500 stars** — `pii redaction anonymization llm
  stars:>500` returned **no results at all**. Presidio is not merely the leader in this
  category; above 500 stars it is close to the only thing in it.
- **Primary sources for every market figure** — `www.idc.com` and every other non-GitHub host
  fail to resolve in this session (`ENOTFOUND`), as in the third pass. GitHub search API and
  `raw.githubusercontent.com` both work. The evidence split in `intel/trends.md` therefore
  still holds: **repositories are first-hand, market statistics are second-hand.**

## 2026-11-20 — third pass (later still)

Searched by **layer** rather than by star ceiling this time: the earlier passes swept
`stars:>150000` and found the harness/skill band, which meant anything structurally important
but modestly starred stayed invisible. Twelve repositories below were absent from this KB
entirely, and the most strategically important one has 2,423 stars. All metadata from the
GitHub search API on 2026-11-20; every licence read from the repository's own `LICENSE`.

### Control plane — the layer this KB did not have

| Repo | Real license | Stars | Pushed | Why it is here |
|------|--------------|-------|--------|----------------|
| [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) | Apache-2.0 | 2,423 | 2026-11-19 | **Formerly Envoy AI Gateway; now an Agentic AI Foundation project.** One OpenAI-compatible API for every model and MCP server; credentials, routing, quotas, failover and usage attribution in one Envoy-enforced plane. The vendor-neutral answer to the NVIDIA concentration risk recorded in `intel/market.md`. |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT core + `litellm/enterprise/` carve-out | 63,615 | 2026-11-20 | The adoption leader — 100+ providers, Rust core with Python SDK. Virtual keys, spend tracking, budgets and fallbacks in the MIT core. |
| [Kong/kong](https://github.com/Kong/kong) | Apache-2.0 | 44,402 | 2026-11-20 | "The API and AI Gateway." Right answer when Kong already fronts the client's API estate; AI features reportedly enterprise-gated — verify per feature. |
| [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | MIT, no carve-out found | 13,421 | 2026-11-20 | 1,600+ LLMs, **50+ guardrails enforced at the gateway** instead of in application code. Cleanest licence in the category. |
| [maximhq/bifrost](https://github.com/maximhq/bifrost) | Apache-2.0 | 9,818 | 2026-11-20 | Go; LLM gateway and MCP gateway in one. Vendor-published comparisons — discount the claims. |
| [Helicone/helicone](https://github.com/Helicone/helicone) | Apache-2.0 | 6,291 | 2026-11-17 | Observability-first gateway companion. |

### Cost governance & metering — new category

| Repo | License | Stars | Pushed | Why it is moving |
|------|---------|-------|--------|------------------|
| [opencost/opencost](https://github.com/opencost/opencost) | Apache-2.0 | 6,824 | 2026-11-20 | CNCF Kubernetes/cloud cost monitoring — the GPU and pod spend behind self-hosted vLLM that token counting never sees. |
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | Apache-2.0 | 2,457 | 2026-11-20 | "Metering and Billing for AI, API and DevOps." Turns gateway usage events into per-team entitlements and chargeback. |

### Red teaming, eval gates & OpenTelemetry instrumentation

| Repo | Real license | Stars | Pushed | Why it is here |
|------|--------------|-------|--------|----------------|
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | MIT | 27,494 | 2026-11-20 | Eval **and** red teaming, declarative, designed to run as a CI gate. |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | Apache-2.0 | 19,577 | 2026-11-19 | Unit-test-shaped LLM/agent metrics; drops into existing pytest CI. |
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | Apache-2.0 | 16,389 | 2026-11-14 | RAG evaluation metrics. **Ownership moved** from `explodinggradients` — re-pin and re-read the licence. |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | Apache-2.0 | 10,114 | 2026-11-18 | The LLM vulnerability scanner. Run it against the deployed agent so tool access is in scope. |
| [traceloop/openllmetry](https://github.com/traceloop/openllmetry) | Apache-2.0 | 7,543 | 2026-11-19 | OpenTelemetry-based LLM/agent observability — routes into the client's existing APM. |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | MIT | 4,980 | 2026-11-20 | Microsoft's open red-teaming toolkit. **Canonical location**; `Azure/PyRIT` is the stale old home (128 ★, 2026-03-25). |
| [Agenta-AI/agenta](https://github.com/Agenta-AI/agenta) | MIT Expat core + `ee/` carve-out | 4,922 | 2026-11-20 | Agent/prompt eval and versioning workspace. Copyright **Agentatech UG**, a German entity — a second **EMEA-origin** assurance tool alongside Giskard. |
| [Arize-ai/openinference](https://github.com/Arize-ai/openinference) | Apache-2.0 | 1,331 | 2026-11-20 | OpenTelemetry instrumentation for AI. Note the same vendor's `phoenix` is **Elastic License 2.0** and not open source. |
| [open-telemetry/semantic-conventions](https://github.com/open-telemetry/semantic-conventions) | Apache-2.0 | 690 | 2026-11-20 | Where **GenAI semantic conventions** are standardised. Lowest stars, highest portability leverage in this list. |

### Sandboxing, memory & document AI

| Repo | Real license | Stars | Pushed | Why it is here |
|------|--------------|-------|--------|----------------|
| [docling-project/docling](https://github.com/docling-project/docling) | **MIT** | 70,818 | 2026-11-20 | "Get your documents ready for gen AI." **Hosted in the LF AI & Data Foundation**, IBM-originated. MIT + foundation-governed + 70k stars — the default answer to an enterprise document estate, and absent from this KB until now. |
| [topoteretes/cognee](https://github.com/topoteretes/cognee) | Apache-2.0 | 33,431 | 2026-11-20 | Open-source graph-backed AI memory for agents. Permissive alternative to Mem0. |
| [Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured) | Apache-2.0 | 15,769 | 2026-11-19 | Document-to-structured-data ETL for scheduled ingestion. |
| [e2b-dev/E2B](https://github.com/e2b-dev/E2B) | Apache-2.0 | 14,943 | 2026-11-20 | Secure code-execution sandbox for enterprise agents — a non-NVIDIA option in the isolation slot. |

### Agents that should already have been here

| Repo | License | Stars | Pushed | Note |
|------|---------|-------|--------|------|
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | MIT | 121,597 | 2026-11-20 | AI browser agents — for client systems that have a portal and no API. |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | MIT | 85,545 | 2026-11-20 | "Long-horizon SuperAgent harness." **APAC-origin.** Fourth MIT harness above every Tier-1 framework. |
| [letta-ai/letta](https://github.com/letta-ai/letta) | Apache-2.0 | 25,503 | **2026-10-18** | Stateful agents, learning memory (MemGPT lineage). Month-plus idle — verify. |

### Renames and ownership moves to fix in existing code — new this pass

| Was | Is now | How it was caught |
|-----|--------|-------------------|
| `envoyproxy/ai-gateway` | [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) | Old path's `raw` README returns 200 and reads "Formerly Envoy AI Gateway"; search API `repo:` returns 422 for the old name. |
| `Azure/PyRIT` | [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | Old org resolves but is 128 ★ / 2026-03-25; name search ranks `microsoft/PyRIT` first by two orders of magnitude. |
| `explodinggradients/ragas` | [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | `repo:` on the old path returns 422; `ragas in:name stars:>500` returns one repo under a **new organisation**. |

**Three of ~35 repositories checked had moved and two changed organisation.** That is a
supply-chain finding, not a link-rot finding.

### Not permissive / not usable, despite appearances

| Repo | Reality | Stars |
|------|---------|-------|
| [daytonaio/daytona](https://github.com/daytonaio/daytona) | **No `LICENSE` file** (checked 4 filenames × `main`/`master`); last pushed **2026-07-24** | 71,307 |
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | **Llama 3.2 Community License Agreement** — not OSI open source. GitHub shows `NOASSERTION`, hence the common mistake | 4,486 |
| [getzep/zep](https://github.com/getzep/zep) | Apache-2.0, but the repo is now *"Examples and Integrations"* — Zep itself is a hosted product. Not self-hosted memory | 5,010 |
| [Helicone/ai-gateway](https://github.com/Helicone/ai-gateway) | **GPL-3.0** and last pushed **2025-11-21** — a year cold. Same vendor as the Apache-2.0 `helicone` | 647 |
| [protectai/rebuff](https://github.com/protectai/rebuff) | Apache-2.0 but last pushed **2024-08-07** — over two years cold | 1,533 |

### Searched and not found this pass

- **`envoyproxy/ai-gateway` as a searchable repository** — exists on `raw` (200) but the search
  API refuses the `repo:` qualifier (422). Resolved as the Agent Router move above, so this is a
  *resolved* miss, not an open one.
- **`microsandbox/microsandbox`** — `repo:` returns 422 and no plausible successor surfaced. Do
  not cite it; use `e2b-dev/E2B` or `opensandbox-group/OpenSandbox` for isolation.
- **A LATAM-origin repository in any of the six new layers** — gateway, metering, red teaming,
  eval, sandboxing and document AI were each searched; **zero LATAM-origin repositories
  appeared in any of them.** Consistent with the agent-framework finding in `intel/market.md`
  and recorded here so the gap reads as measured, not unexamined.
- **`microsoft/agent-framework`** — still not located; not re-probed this pass, since the second
  pass checked five channels. Treat as unavailable per `agents/top.md`.


## 2026-11-20 — second pass (later same day)

Measured against the GitHub star ceiling rather than a curated watchlist: a
`stars:>150000` sweep sorted descending, to find what the earlier pass's name-based
searches could not see. All figures from the GitHub search API on 2026-11-20; every license
below read from the repository's own `LICENSE` file.

### The agent/skill band of the GitHub top 40 — most of it new to this KB

| Repo | License | Stars | Pushed | Why it is here |
|------|---------|-------|--------|----------------|
| [morluto/rea](https://github.com/morluto/rea) | MIT | 470,997 | 2026-11-20 | Reverse-engineer anything with agents, from app behaviour down to native binaries. **The most-starred agent repository on GitHub** — above OpenClaw. An application, not a platform. |
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | MIT | 394,891 | 2026-11-20 | Still the largest *harness*, and the centre of the skill ecosystem. |
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | 328,581 | 2026-11-19 | "Skills for Real Engineers." One engineer's `.agents` directory, more starred than every framework in `agents/top.md` Tier 1 combined. |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | 322,580 | 2026-11-03 | An agentic skills framework and development methodology. Single author (Jesse Vincent). |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT | 307,599 | 2026-11-20 | Agent-harness performance optimisation: skills, instincts, memory, security. Cross-harness (Claude Code, Codex, Opencode, Cursor). |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | MIT | 284,581 | 2026-11-18 | "Everything is a Plugin." **APAC-origin.** New to this KB. |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | MIT | 264,904 | 2026-11-20 | "The agent that grows with you." New to this KB. |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | **none** | 234,677 | 2026-04-20 | A single `CLAUDE.md`. **No license file** and seven months cold — enormous mindshare, zero reusability. |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | MIT | 228,170 | 2026-11-20 | "The open source coding agent." |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | AGPL-3.0 | 204,866 | 2026-11-20 | Search, scrape and 550+ data providers through one API. **AGPL — integrate over the API, never vendor it.** |
| [anthropics/skills](https://github.com/anthropics/skills) | **none** | 197,931 | 2026-11-16 | Public repository for Agent Skills. **No license file** — cannot be redistributed in a deliverable. |

### Skill-security and runtime containment — the new governance tooling

| Repo | License | Stars | Pushed | Why it is moving |
|------|---------|-------|--------|------------------|
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0 | 27,027 | 2026-11-19 | Skill security scanner, 71 patterns / 17 categories. The control nobody had a month ago. |
| [NVIDIA/NemoClaw](https://github.com/NVIDIA/NemoClaw) | Apache-2.0 | 23,057 | 2026-11-20 | Runs Hermes / Deep Agents / OpenClaw inside OpenShell with managed inference. |
| [ai-openshell/OpenShell](https://github.com/ai-openshell/OpenShell) | Apache-2.0 | 21,829 | 2026-11-20 | Safe, private agent runtime in Rust. `LICENSE` copyright: **NVIDIA CORPORATION & AFFILIATES**. |
| [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) | Apache-2.0 | 14,026 | 2026-11-20 | Graph/semantic reasoning layer for deterministic query generation. |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | Apache-2.0 | 4,224 | 2026-11-20 | Skill quality gates with reusable CI templates. |
| [NVIDIA/skills](https://github.com/NVIDIA/skills) | Apache-2.0 | 4,095 | 2026-11-20 | NVIDIA product skills (CUDA, robotics, simulation, RAG) for Claude Code / Codex. |
| [NVIDIA/NeMo-Agent-Toolkit](https://github.com/NVIDIA/NeMo-Agent-Toolkit) | Apache-2.0 | 2,710 | 2026-11-18 | Connecting and optimising teams of agents. |
| [NVIDIA/NeMo-Relay](https://github.com/NVIDIA/NeMo-Relay) | Apache-2.0 | 254 | 2026-11-20 | Tool/LLM-call middleware — the policy enforcement point. |

### Also verified new this pass

| Repo | License | Stars | Pushed | Note |
|------|---------|-------|--------|------|
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | Apache-2.0 | 26,604 | 2026-11-20 | Agent2Agent protocol — agent-to-agent interop alongside MCP's agent-to-tool. |
| [kestra-io/kestra](https://github.com/kestra-io/kestra) | Apache-2.0 | 30,293 | 2026-11-20 | Declarative orchestration control plane. |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | MIT | 31,472 | 2026-11-20 | Batteries-included harness; [deepagentsjs](https://github.com/langchain-ai/deepagentsjs) (MIT, 1,650 ★) for TypeScript. |
| [openclaw/clawhub](https://github.com/openclaw/clawhub) | MIT | 9,557 | 2026-11-20 | Skill + plugin registry. |
| [VoltAgent/awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) | MIT | 53,885 | 2026-11-18 | 5,400+ curated skills. |
| [datahub-project/datahub](https://github.com/datahub-project/datahub) | Apache-2.0 | 13,006 | 2026-11-20 | Catalog/lineage — "context platform for your data and AI stack". |
| [spiffe/spire](https://github.com/spiffe/spire) | Apache-2.0 | 2,630 | 2026-11-19 | Workload identity for the agent process itself. |
| [flowable/flowable-engine](https://github.com/flowable/flowable-engine) | Apache-2.0 | 9,669 | 2026-11-19 | BPM engine — the permissive one. See `verticals/solutions.md`. |
| [camunda/camunda](https://github.com/camunda/camunda) | **Camunda License 1.0** | 4,367 | 2026-11-20 | Now markets itself as "Agentic Orchestration Platform". **Not OSI open source** — details in `verticals/solutions.md`. |

### Renames and moves to fix in existing code — new this pass

| Was | Now | Evidence |
|-----|-----|----------|
| `dbt-labs/dbt-core` | [dbt-labs/dbt](https://github.com/dbt-labs/dbt) | Apache-2.0, 14,192 ★. Old path still serves on `raw.githubusercontent.com` (200) and its README's CI badges point at `/dbt-labs/dbt/actions`; [dbt-fusion](https://github.com/dbt-labs/dbt-fusion) is labelled *"ARCHIVE: code & issue tracking in dbt-core"*. **Pin note: dbt v1 development moved to the `1.latest` branch.** |

### Searched again and still not found

`microsoft/agent-framework` — now 404 on a **third and fourth** channel:
`raw.githubusercontent.com/microsoft/agent-framework/{main,master}/{README.md,LICENSE}`
returns 404 on all four, and `agent-framework in:name user:microsoft` lists 14 repositories,
none canonical. Verified Microsoft-stack substitutes: `microsoft/semantic-kernel` (MIT,
28,790 ★) and [microsoft/agent-framework-go](https://github.com/microsoft/agent-framework-go)
(MIT, 686 ★). **Also checked and rejected:** `solo-io/agentgateway` returns nothing, and
"Aureus ERP", recommended as a permissively licensed ERP by a 2026 vendor roundup, has **no
repository above 0 stars** — the five candidate matches are all personal forks. Fewer real
rows beat padding.

---

## 2026-11-20

Measured by last-push activity and scale on 2026-11-20. All figures from the GitHub
API the same day, not from blog roundups.

| Repo | License | Stars | Why it is moving |
|------|---------|-------|------------------|
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | MIT | 394,887 | The breakout agent of 2026 and now the largest agent repo by a wide margin. Pushed same-day. |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | Sustainable Use License | 211,510 | Biggest automation surface in the enterprise, but **fair-code, not OSI** — see `agents/top.md` Tier 2. |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | Open WebUI License | 159,142 | Default self-hosted chat UI; license adds a branding restriction, so not a white-label shortcut. |
| [langgenius/dify](https://github.com/langgenius/dify) | Modified Apache-2.0 | 161,564 | Agentic workflows + RAG in one collaborative plane; modified-Apache conditions apply. |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | Apache-2.0 | 97,264 | The serving layer under most self-hosted enterprise agent stacks. |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | Apache-2.0 | 94,475 | Repositioned as an "agent-native database" — RAG engine converging with the agent runtime. |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | MIT | 93,898 | Moved org from `All-Hands-AI` to `OpenHands`; update any pinned remotes. |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | MIT → Apache-2.0 (in transition) | 92,133 | Reference MCP servers; relicensing is under way, declared at the top of `LICENSE`. |
| [aaif-goose/goose](https://github.com/aaif-goose/goose) | Apache-2.0 | 56,815 | Moved under the Linux Foundation's Agentic AI Foundation org this cycle. |
| [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) | Apache-2.0 | 36,363 | APAC-origin agent framework now at Tier-1 scale, with a JVM sibling. |
| [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Apache-2.0 | 17,705 | Sandbox runtime for agents — the isolation layer enterprises need before granting tool access. |
| [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | Apache-2.0 | 4,867 | MCP/A2A gateway + registry; small but the clearest enterprise MCP control point. |

**Renames and moves to fix in existing code this cycle** — all four verified today:

| Was | Now | Note |
|-----|-----|------|
| `All-Hands-AI/OpenHands` | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | MIT, 93,898 ★ |
| `block/goose` | [aaif-goose/goose](https://github.com/aaif-goose/goose) | Apache-2.0, 56,815 ★ — AAIF governance |
| `NVIDIA/NeMo-Guardrails` | [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Apache-2.0 (per `LICENSE`), 7,537 ★ |
| `Giskard-AI/giskard` | [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) | Apache-2.0, 5,962 ★ |

**Searched and not found:** `microsoft/agent-framework` (404), and `dbt-labs/dbt-core`
no longer resolves under that path — only `dbt-labs/dbt-core-bundles` (20 ★) surfaced,
so the dbt reference was dropped rather than guessed at.

---

## Historical — 2026-07-02 (automated pipeline snapshot)

> Kept for trend history, deliberately fenced as plain text so the compiler does **not**
> ingest it as entities. Note this legacy file was byte-identical to `agents/trending.md`
> — the old pipeline wrote the same keyword query into both.
>
> **Dead-link audit, 2026-11-20 (second pass):** all 118 `github.com` repository URLs in this
> KB were checked. **117 resolve.** The single dead one is in the block below —
> `Arid-carrotpudding634/Freequick-Suite` now 404s on the search API and on
> `raw.githubusercontent.com` (`main` and `master`). Left in place because this is fenced
> trend *history*, not data, and a decayed row is itself evidence for why the old
> keyword-matching pipeline was retired.

```text
# 📈 Repos trending

> Última actualización: 2026-07-02

| Nombre | Licencia | Descripción | Stars |
|--------|----------|-------------|-------|
| [odoo](https://github.com/odoo/odoo) | NOASSERTION | Odoo. Open Source Apps To Grow Your Business. | 52.8k |
| [bgerp](https://github.com/bgerp/bgerp) | GPL-3.0 | Web-базирана система за управление на бизнеса | 60 |
| [CmsToCommerce](https://github.com/roadynet/CmsToCommerce) | MIT | Symfony Commerce Integration Hub for CMS, Amazon, Shopware, ERP/PIM sync and pro | 0 |
| [Simple-Data-Explorer](https://github.com/ysichov/Simple-Data-Explorer) | MIT | Simple Data Explorer - Multi-windows program for viewing SQL tables and links be | 64 |
| [erpnext](https://github.com/frappe/erpnext) | GPL-3.0 | Free and Open Source Enterprise Resource Planning (ERP) | 36.4k |
| [TunNetCom-SilkRoadErp](https://github.com/TunNetCom/TunNetCom-SilkRoadErp) | MIT | Silk Road ERP offers robust modules for managing your sales and purchasing opera | 24 |
| [india-compliance](https://github.com/resilient-tech/india-compliance) | GPL-3.0 | Simple, yet powerful compliance solutions for Indian businesses | 249 |
| [FARM-ERP-EXCEL](https://github.com/NKAdithya/FARM-ERP-EXCEL) | MIT | Farm ERP System built using Microsoft Excel featuring dashboard analytics, finan | 0 |
| [Freequick-Suite](https://github.com/Arid-carrotpudding634/Freequick-Suite) | ? | Build a Flutter and Firebase food delivery suite with customer, merchant, and ri | 0 |
| [SmartPOS-CRM-AI](https://github.com/RaKa8904/SmartPOS-CRM-AI) | MIT | A full-stack Smart POS + CRM platform with ML-powered customer segmentation, pro | 2 |

---
*Pipeline automático — se actualiza cada hora.*
```
