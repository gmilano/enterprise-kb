---
industry: enterprise
region: Global
updated: 2026-12-24
---

# 📈 Agentes trending — Enterprise

> **APPEND-ONLY.** Newest dated section first; history is kept below it.

## 2026-12-24 — sexagesimoctavo pase (latest) — **Puerta 42: ¿quién tiene el deber de DETECTAR el fallo conforme? — EXISTE, ES DEL DESPLEGADOR, Y SU REMEDIO ES SUSPENDER: `0 de 8` marcos implementan una suspensión de runtime, tras `7 de 7` en trazas (pase 66) y `1 de 7` en concesión (pase 67)**

> **El arco de tres pases sobre una sola obligación, y la capa que falta es la de mayor consecuencia
> jurídica.** El pase 66 midió **qué se hizo** (trazas: 7/7). El pase 67 midió **qué se autorizó**
> (concesión: 1/7). Este mide **qué se detiene** — y el art. 26 (5) del AI Act, leído hoy por bytes,
> es el único deber del Reglamento cuyo cumplimiento **exige apagar algo**.

### 🥇🥇🥇 El hallazgo del pase: el texto nombra el caso conforme, y lo nombra con sus palabras

| Artículo | `duty_bearers` (dato) | ¿Nombra el uso CONFORME? | Reloj propio | Remedio |
| --- | --- | --- | --- | --- |
| **26 (5)** · desplegador | `["Deployer"]` | ✅ **sí: *«in accordance with the instructions»*** | 🔵 **«without undue delay»** | 🥇 **suspender el uso** |
| **26 (2)** · desplegador | `["Deployer"]` | — | — | **persona física** con *«competence, training and authority»* |
| **26 (6)** · desplegador | `["Deployer"]` | — | 🔵 **logs ≥ 6 meses** | conservación |
| **72 (1)** · proveedor | `["Provider"]` | ❌ no | 🔴 **ninguno**: *«actively and systematically»* | ninguno en el artículo |

**Fuente por bytes**, no por comentario: art. 26 = **10.209 B / `sha256_12 46323d6479cf`**, art. 72 =
**3.839 B / `5021d188d1da`**, espejo tipado [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph)
con `source: "OJ L, 2024/1689, 12.7.2024"` y `status: "authoritative-text"` declarados por el propio
fichero. **34.º pase con `eur-lex` apagado.**

### 🔴 La suspensión en el código: cero, y los aciertos caen siempre en el mismo sitio

| Marco | `kill switch` | `circuit breaker` | Dónde caen realmente | ¿Primitiva? |
| --- | ---: | ---: | --- | --- |
| `crewAIInc/crewAI` | **0** | **0** | — | ❌ |
| `microsoft/agent-framework` | **0** | **0** | — | ❌ |
| `openai/openai-agents-python` | **0** | **0** | — | ❌ |
| `pydantic/pydantic-ai` | 2 | 3 | `.agents/skills/…`, un test, `docs/retries.md`, `model-fallback.md` | ❌ reintento de modelo |
| `modelcontextprotocol/python-sdk` | 3 | **0** | los 3 en `.github/scripts/pr_intake_gate*` | ❌ CI del repo |
| `langchain-ai/langgraph` | **0** | 1 | `checkpoint/serde/jsonplus.py` | ❌ homónimo |
| `microsoft/autogen` | 0 | 0 | **archivado + des-indexado** | ⚪ no medible |
| **`openclaw/openclaw`** (396.729 ★) | 10 | 8 | tests, `CHANGELOG/`, `docs/releases/`, `.agents/skills/openclaw-ci-limits/` | ❌ lo más cercano es `gateway/node-command-policy` = **concesión** |

🥇 **`P7` REFUTADA, y por el lado bueno: apareció un TERCER repo on-function**, rompiendo el techo de
≤ 2 que sellé sobre una base de 55 pases a cero. **OpenClaw** (**MIT** por bytes, `LICENSE` 1.076 B,
`9efd316ecf1c`) entra con **396.729 ★** y con SSO, RBAC y registro de auditoría — **y aun así sin
suspensión**. ⇒ **El tamaño no compra la primitiva: el repo más estrellado del censo tiene el mismo
cero que el de 258 ★.**

🔴 **Tercera aparición de la CLASE PORTADORA en un solo pase** (`.agents/skills/` en `pydantic-ai` y
en `openclaw`, `.github/scripts/` en el SDK de MCP). ⇒ **La nominación nº 4 del pase 67 se queda
corta: no es excluir `AGENTS.md`/`AGENT.md`/`CLAUDE.md` como ficheros, es excluir
`.github/`, `.agents/` y `.claude/` como DIRECTORIOS.** Un token de gobierno aparece ahí por el
andamiaje del repo, no por su producto.

### 🎯 Marcador del sobre `compose/predictions_pase68.md` — 6.457 B, `sha256_12 72a5a675842c`, sellado 2026-12-24T17:35:35Z ANTES de la primera búsqueda

**7 ACERTADAS · 2 PARTIDAS · 3 REFUTADAS LIMPIAS** — y por primera vez en ocho pases **el sobre no fue
fácil**: las tres refutadas son las tres que enseñaron algo.

| # | Veredicto | Medido |
| --- | --- | --- |
| `P1` | ⚠️ **PARTIDA** | Partición por sujeto ✅ (`["Deployer"]` vs `["Provider"]`, dato del frontmatter). **Pero la mitad *«ninguno nombra el caso intra-ámbito»* es FALSA: el art. 26 (5) lo nombra verbatim** |
| `P2` | 🔴 **REFUTADA — y es el hallazgo nº 2 del pase** | 35.149 B / `3972dc9744f6` ≠ 35.148 / `8b1ba204bb69`. **Causa: `$(curl …)` recorta el `\n` final.** Contenido idéntico; **la cifra publicada era de otra convención** |
| `P3` | ✅ **ACERTADA** | CycloneDX 1.6 reproduce **262.666 B / `18f57f748259`** (3.ª medición), JSON válido |
| `P4` | ✅ **ACERTADA** | La escalera **sin anclar devuelve `AGPL`** sobre `frappe/erpnext` (GPL-3.0): `Affero` en la **línea 552** por el § 13 ⇒ **nominación nº 1 de `energy` SUSPENDIDA** |
| `P5` | 🔴 **REFUTADA, y al revés de lo sellado** | **Todos los relojes están en el art. 26** (desplegador); el art. 72 **no tiene ninguno para el proveedor**. Su única fecha obligaba **a la Comisión** |
| `P6` | ✅ **ACERTADA** | **0** instrumentos LATAM en vigor. 🟢 Control: Brasil **PL 2338 art. 17** localizado (aprobado en Senado, urgencia en Cámara 16-12-2026) ⇒ canal vivo |
| `P7` | 🔴 **REFUTADA** | **3** on-function nuevos, no ≤ 2: `openclaw/openclaw` se suma a `busbar` y `bifrost` |
| `P8` | ✅ **ACERTADA — 4.º pase consecutivo** | Los **cinco** tokens de norma entre **12.256** y **321.536**. 🟢 Control negativo `zzqq_identificador_inventado_68` = **0** |
| `P9` | ✅ **ACERTADA** | Art. 26 (2): *«natural persons who have the necessary competence, training and authority»* |
| `P10` | 🔴→ **REFUTADA, y cierra `2067-G5`** | El Omnibus **SÍ** es legible por bytes: [`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) `regulation/2026/1744/art-001.md`, **50.503 B**, `39cbbe830a42` |
| `P11` | ✅ **ACERTADA — el duelo se resuelve a favor de la reproducción** | **2 filas de reproducción, 1 veredicto corregido** (`P2`) a la primera. Controles positivos: **3 corridos, 0 filas rescatadas** ⇒ **tercer pase seguido** |
| `P12` | ⚠️ **PARTIDA** | 8 de 8 crecen y 0 borrados de contenido ✅, **pero el bloque de `verticals/` llevaba una cifra INVENTADA** (9/9 y 0/9) que sólo se cazó al medirla: rompió en las dos direcciones |

🥇🥇 **LA CONCLUSIÓN META, Y CONFIRMA LA NOMINACIÓN QUE LA PROPUSO:** `P11` pidió que la reproducción
sustituyera al control positivo. **Dos filas de reproducción bastaron para encontrar un defecto que
afecta a TODOS los hashes publicados por esta KB**, mientras los controles positivos volvieron a
rescatar cero. 🔑 **Pero el pase también encontró el límite de su propia regla: el defecto no es
uniforme, y `bifrost` —cuyo `LICENSE` no tiene `\n` final— reproduce idéntico en las dos
convenciones. Una fila que reproduce NO prueba que la convención sea correcta: sólo que ese fichero
no distingue.** Con otra muestra, la regla habría dado verde y el defecto seguiría ahí.

## 2026-12-23 — sexagesimoséptimo pase — **Puerta 41: ¿quién responde cuando el agente actúa DENTRO del ámbito que se le dio? — LA INDUSTRIA CONSTRUYÓ LA PUERTA Y SE SALTÓ LA CONCESIÓN: ~7 de 7 marcos tienen PORTÓN DE APROBACIÓN y 1 de 7 tiene MÓDULO DE PERMISOS**

> **El pase 66 midió que 7 de 7 marcos tienen trazas y 0 de 7 tienen manifiesto.** Un reclamo de
> responsabilidad necesita **dos** piezas: **qué se autorizó** y **qué se hizo**. El pase 66 midió la
> segunda. Este mide la primera, y **sale peor**.

### 🥇🥇🥇 El hallazgo del pase, medido por ÁRBOL y por RUTA en los 7 marcos del pase 66

| Marco | `permission` | `approval` | `allowed_tools` | Módulo de permisos persistido | Veredicto |
| --- | --- | --- | --- | --- | --- |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 2.412 | **2.090** | 3 | 🔴 **no** — su `scope` es `memory_scope.py` (ámbito de MEMORIA) | portón |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | 234 | **774** | 44 | 🔴 **no** — `ScopeId.cs`, `BaseUserAgentScope.cs` son workflow/telemetría; los permisos sólo aparecen en una **muestra** de proveedor | portón |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 103 | **455** | 3 | ⚠️ **parcial** — `docs/ref/sandbox/permissions.md` y `tests/test_agent_scoped_approvals.py`, pero es permiso de **SANDBOX** (parcheo de ficheros), no concesión de herramienta | portón + sandbox |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | 742 | 659 | **61** | 🥇 **SÍ, DE PRIMERA CLASE** — `docs/harness/permissions.md` + `src/pydantic_ai_harness/.../permissions/README.md` | **concesión** |
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | 66 | **1** | 0 | ⚠️ **SÍ, PERO PRESTADO** — `tests/interaction/auth/test_scopes.py`: *scopes* de **OAuth**, bajo `auth/` | concesión heredada |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 🔴 **0** | 🔴 **0** | 🔴 **0** | 🔴 **NO MEDIBLE — repositorio ARCHIVADO** | — |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 40 | 6 | 1 | 🔴 **no** — `test_scoped_handles.py` es streaming | nada |

⚠️ **Los números son COINCIDENCIAS, no ficheros** (`64-L9`), y son órdenes de magnitud.

🔑 **La asimetría es el hallazgo: `approval` saca 2.090 · 774 · 659 · 455 y `allowed_tools` saca
3 · 44 · 61 · 3.** ⇒ **La industria construyó el MOMENTO (el portón que pregunta «¿autorizas esto
ahora?») y se saltó el REGISTRO (qué quedó autorizado, de forma durable y contrastable después).**
**Es exactamente la misma forma que el pase 66 encontró en el otro eje** — trazas sí, manifiesto no —
y con eso ya son **dos puntos en la misma dirección**, que se publican como **regularidad, no como
ley**: *de lo que un reclamo de responsabilidad necesita, el ecosistema construye lo efímero y omite
lo durable.*

🥇 **Y el único que modela una CONCESIÓN de verdad la heredó: el MCP SDK tiene `scope` con semántica
de AUTORIZACIÓN porque lo trajo de OAuth 2.1.** ⇒ **El modelo de concesión de este ecosistema no lo
diseñó la ingeniería de agentes: lo diseñó la autorización web hace quince años, y el agente lo está
usando prestado.** `P2` **ACERTADA: 3 de 7 = 42,9 %** (sellado < 50 %), con su control positivo
**disparado** (`pydantic-ai` sí lo tiene ⇒ **no** es canal caído).

### 🥇🥇 El artefacto que SÍ tiene las dos mitades, y pesa 256 estrellas

[`GetBusbar/busbar`](https://github.com/GetBusbar/busbar) — **Apache-2.0**, `main`, **474** ficheros
indexados, README **15.393 B** (`sha256_12 b141dd1d7433`), último push **2026-12-23**:

> *«The self-hosted **execution boundary** for AI systems… puts policy, budgets, routing, resilience
> and **audit evidence** [in the path]… **approved destinations**… **MCP tool governance and A2A
> agent trust use the same execution-boundary model**… An **enforcement boundary** only works if
> teams can deploy it on every [path].»*

🔑 **Concesión (`approved destinations`, presupuestos, política) + registro (`audit evidence`) en el
mismo artefacto y bajo licencia permisiva.** Es el único del plano. **256 ★ contra las 396.682 de
`openclaw`**: la pieza que la norma necesita vuelve a ser la que nadie mira (`T47` se repite).

### 🔴 El décimo estado del canal de licencia/censo: **DE-INDEXACIÓN POR ARCHIVO**, y zeroea UN canal de tres

[`microsoft/autogen`](https://github.com/microsoft/autogen) — **62.042 ★**, `archived=true`, último
push **2026-11-12**:

| Canal | Respuesta hoy | Respuesta del pase 66 (mismo día, horas antes) |
| --- | --- | --- |
| `search/code` (`repo:microsoft/autogen`) | 🔴 **0** | **1.837 ficheros** |
| `search/repositories` | ✅ metadatos completos (★, SPDX `CC-BY-4.0`, `main`) | ✅ |
| `git ls-remote --symref HEAD` | ✅ `ref: refs/heads/main` + SHA vivo | ✅ |

🔴 **Un censo que use SÓLO `search/code` habría publicado «este marco no tiene modelo de permisos»
cuando la verdad es «este marco ya no está indexado».** Es el defecto del pase 64 —*una sonda que no
distingue «no existe» de «no llego» fabrica una ausencia*— reproducido sobre un **eje nuevo: el
estado ARCHIVADO**. ⚠️ **Honestidad sobre la causa: el flag de archivo es del 2026-11-12 y el pase 66
aún leyó 1.837 ficheros hoy mismo. La causa del cero queda INDETERMINADA entre (a) de-indexación
ocurrida en las últimas horas y (b) diferencia en la forma de la consulta. Se publica el par de
números con su hora y la ambigüedad declarada, no una explicación elegida.**

### 🔴 `67-L3` — `in:path` se equivocó en LAS DOS DIRECCIONES en la misma medición

- **Falso positivo:** `pydantic-ai` devolvió **33** para `scope in:path`, encabezado por
  **`.macroscope/`** — `scope` es substring de *macroscope*, *periscope*, *scoped_handles*.
- **Falso negativo:** **`busbar` dio 0 y 0**, siendo el artefacto más on-function del plano.

⇒ **Retirada como sonda de capacidad salvo anclada por palabra.** Mecanismo **distinto** del portador
de fichero de convención (`66-L3`, `AGENTS.md`): allí el ruido lo trae un FICHERO, aquí un
**SUBSTRING de ruta**.

### ⛔ Las cuatro consultas globales del encargo, corridas y puntuadas POR NOMBRE (56.ª medición)

`top open source AI agents enterprise 2026 github MIT` · `github trending enterprise AI 2026` ·
`open source platform enterprise ERP CRM MIT Apache` · `AI enterprise industry trends 2026`.

🥇 **ROMPEN 55 PASES DE CERO: la segunda consulta devolvió DOS ALTAS ADOPTABLES**, ambas verificadas
por API y por `ls-remote` — **`GetBusbar/busbar`** (*«Control what AI can do before it acts»*, en la
lista de Trendshift de mediados de noviembre) y **`maximhq/bifrost`**. **La sonda que llevaba 55
pases sin rendir, rindió cuando la puerta pasó a preguntar por la FRONTERA DE EJECUCIÓN, que es
vocabulario de producto y no de norma.** 📌 **Lección: la consulta no era mala; estaba desalineada con
el objeto de las puertas anteriores.**

🔴 **Y las otras tres siguen a cero, con el precio medido:** la tercera republicó **«NocoBase es
AGPL-3.0»** —**falso desde el 2026-11-16**, corregido por el pase 66 leyendo 13.857 B— y la cuarta
republicó **«Colorado efectiva 2026-06-30»**, que el pase 66 ya registró **en disputa**. ⇒ **El canal
agregador no sólo no aporta: transporta activamente el dato que esta KB ya corrigió.** Con el numeral
equivocado del AI Act (puntos 24/25 en vez de 12/13), son **tres datos secundarios erróneos medidos en
un solo pase.**

## 2026-12-23 — sexagesimosexto pase — **Puerta 40: ¿quién responde del componente que NADIE integró, sino que el AGENTE eligió en runtime? — 7 DE 7 FRAMEWORKS TIENEN TRAZAS Y 0 DE 7 TIENEN MANIFIESTO: la industria construyó OBSERVABILIDAD y se saltó PROCEDENCIA**

> **La Puerta 39 cerró con «nadie paga, y quien recibe el parche tampoco responde».** La 40 va al
> eslabón que esta KB construye con sus propias manos: **el componente que el agente resuelve solo.**
> La PLD imputa al integrador del componente *«bajo su control»*. **Un paquete que el agente instaló,
> o una herramienta MCP que invocó, no fue integrado por nadie en tiempo de diseño.**

### 🥇🥇🥇 El hallazgo del pase, medido por árbol en 7 frameworks: traza sí, manifiesto no

| Framework | Licencia | Ficheros | Rutas `tracing\|telemetry\|otel\|observab` | Rutas `sbom\|cyclonedx\|spdx` | Lockfiles |
| --- | --- | --- | --- | --- | --- |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | **MIT** | 56.269 | **5.494** | 🔴 **0** | 1 |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | **MIT** | 5.853 | **75** | 🔴 **0** | 3 |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | **MIT** | 1.826 | **66** | 🔴 **0** | 1 |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | **MIT** | 8.516 | **36** | 🔴 **0** | 3 |
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | **MIT** | 2.099 | **23** | 🔴 **0** | 1 |
| [microsoft/autogen](https://github.com/microsoft/autogen) | ⚠️ **CC-BY-4.0 (API) · MIT (código)** | 1.837 | **10** | 🔴 **0** | 3 |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | **MIT** | 714 | **2** | 🔴 **0** | 12 |

✅ **`P3` ACERTADA, y con su control positivo cumplido** (se exigían **N ≥ 5** frameworks leídos de
verdad; se leyeron **7**, así que el 0 % es una ausencia MEDIDA y no un canal caído). Sellado
«< 50 % emiten manifiesto»; **medido 0 de 7 = 0 %**.

🔑 **La lectura, y es la frase que va a la propuesta: los siete saben decir QUÉ HIZO el agente y
ninguno sabe decir DE QUÉ ESTABA HECHO cuando lo hizo.** La traza es **efímera, por ejecución y
orientada a depurar**; el manifiesto sería **duradero, por composición y orientado a responder**.
**Los 7 tienen lockfile** —es decir, **saben fijar lo que eligió un humano en build**— y **ninguno
fija lo que eligió el agente en runtime**. ⇒ **La industria resolvió la observabilidad y se saltó la
procedencia, y la Puerta 40 pregunta exactamente por la procedencia.**

⚠️ **Unidad declarada, para que la cifra no se lea de más:** son **COINCIDENCIAS DE RUTA en el árbol
de `git ls-tree`**, no funcionalidades auditadas. Las 5.494 de `crewAI` son un árbol de 56.269
ficheros con material vendorizado, **no 5.494 capacidades**. Lo que la tabla sostiene con firmeza es
**la columna del 0**, que es una ausencia de fichero y no una interpretación.

### 🥇🥇 Lo que SÍ existe, y tiene UNA estrella

El artefacto que la Puerta 40 pide **existe**, y la única sonda que lo encuentra es la del
INSTRUMENTO: [`liyixuan201211/skillnotary`](https://github.com/liyixuan201211/skillnotary) (**1 ★**,
**MIT**) — *«Lockfile, provenance and capability policy for AI agent skills. Pin what your agent can
do»*. 🔑 **Es exactamente la primitiva que falta en los siete frameworks de arriba y en los dos
esquemas, y tiene una estrella.** ⇒ **Para Globant esto no es un hueco de mercado: es un hueco con
prototipo, que es más barato de cubrir y más fácil de defender ante el cliente.**

### 🔴 Y las dos únicas implementaciones abiertas del instrumento que gobierna el plano suman CERO estrellas

`"product liability directive"` como consulta de repositorios devuelve **`total_count` = 2**, y las
dos son reales, MIT y literales:

| Repo | ★ | Licencia | Qué hace |
| --- | --- | --- | --- |
| [manea/pldcheck](https://github.com/manea/pldcheck) | **0** | MIT | PLD revisada (Dir. (UE) 2024/2853), software, IA, **presunciones del art. 10** |
| [ntoledo319/pld-watch](https://github.com/ntoledo319/pld-watch) | **0** | MIT | *«Which components you ship can no longer receive security updates?»* — PLD |

📌 **Toda la superficie abierta y construible de la norma que decide quién paga son DOS repositorios
con CERO estrellas entre los dos.** Compárese con los 93.113 ★ de `modelcontextprotocol/servers`:
**la capa que crea la exposición tiene cinco órdenes de magnitud más tracción que la capa que la
mide.**

### ⛔ Las cuatro consultas globales del encargo, corridas y puntuadas POR NOMBRE (55.ª medición)

Corridas tal cual, y **0 altas adoptables**: devuelven listicles de blog con fechas en conflicto
(varias llevan **2027** en el título). Puntuadas contra el corpus en vez de por impresión:
`LangGraph`, `CrewAI`, `AutoGen`, `OpenHands`, `Pydantic AI` **ya estaban en tabla**;
`AutoGPT`, `Hermes`, `Flowise`, `Goose`, `Mastra`, `OpenClaw` **no entran** (ni son del plano, ni
—`Mastra`— son permisivos de verdad: es Apache-2.0 **más licencia enterprise aparte**, open-core).
**La consulta de plataforma ERP/CRM devolvió lo de siempre y una corrección útil**: fuera de
`apache/ofbiz-framework` y `Huly`, **el tramo permisivo del ERP sigue sin existir**.

## 2026-12-22 — sexagesimoquinto pase — **Puerta 39: ¿quién responde si el mantenedor acepta el parche y lo rompe? — EL PARCHE SUBE Y LA RESPONSABILIDAD NO SUBE CON ÉL, y las dos regiones que lo resuelven llegan al MISMO destinatario por definiciones OPUESTAS: Europa metiendo el software en la definición de producto y Japón sacándolo**

> **La Puerta 38 (pase 64) cerró con «nadie paga el arreglo upstream».** La 39 pregunta por el
> eslabón siguiente, y la respuesta es peor y más útil: **no sólo nadie paga — es que quien recibe
> el parche tampoco responde de él, y eso ya no es un vacío sino una EXCLUSIÓN EXPRESA.**

### Las cuatro regiones, medidas

| Región | ¿Nombra a alguien responsable del defecto? | ¿Es el mantenedor que ACEPTA el parche? | Instrumento |
| --- | --- | --- | --- |
| **EMEA** | ✅ **sí — el INTEGRADOR COMERCIAL** | ❌ **NO: excluido expresamente** | **PLD, Directiva (UE) 2024/2853** — recital 14 + art. 2(2) excluyen el software libre *desarrollado o suministrado fuera de actividad comercial*; recital 15 + art. 8(1) imputan al integrador |
| **APAC (Japón)** | ✅ **sí — el fabricante del PRODUCTO que lo incorpora** | ❌ no | **製造物責任法 (PL法)**: el software, por inmaterial, **no es 製造物**; el defecto del software embebido se valora en el defecto del producto |
| **North America** | ⚠️ **parcial y al revés**: los *safe harbors* protegen a quien ADOPTA un marco reconocido | ❌ no | **10 estados** (≈ 22 % de la población); **Tennessee** cambia el estándar sustantivo, **Oklahoma** rige desde **01-01-2026** como excepción afirmativa; **sin ley federal**; **CLAIM Act H.R. 11312** (dic-2026) |
| **LATAM** | ❌ **ningún instrumento** | ❌ no | Reglas generales del código civil (riesgo creado, obligación de seguridad); **Chile**: alegar «error de software» se lee como **confesión de incumplimiento**, no como eximente |

🥇🥇🥇 **LA INVERSIÓN, Y ES EL HALLAZGO DEL PASE: EMEA llega a la respuesta INCLUYENDO el software
en la definición de «producto» y Japón llega a la MISMA respuesta EXCLUYÉNDOLO.** Definiciones
opuestas, **destinatario idéntico: el que lo incorpora y lo vende.** ⇒ **La pregunta definicional
que domina todo el comentario de despacho —«¿es el software un producto?»— NO es la que decide quién
paga.** Lo que decide es **quién ejerce actividad comercial sobre el artefacto**, y las dos normas
coinciden en eso aunque no coincidan en nada más.

🥇🥇 **`P1` ACERTADA (0 de 4 regiones nombran al mantenedor receptor) Y MÁS FUERTE QUE LO SELLADO:
dos de las cuatro no es que callen, es que lo EXCLUYEN por escrito.** En una propuesta eso se dice
distinto: no hay que argumentar que el mantenedor *probablemente* no responde; **está exceptuado en
el recital 14 y fuera del tipo en el PL法**.

### 🔴 El reloj, con su disputa publicada y no resuelta a conveniencia

La PLD se aplica a productos puestos en el mercado **desde el 9 de diciembre de 2026** según la
mayoría de las fuentes, **y desde el 8 de diciembre** según el **corrigendum de 07-05-2026** que
reescribió el art. 2(1). **Hoy es 2026-12-22: la fecha ya pasó en las dos lecturas, y la diferencia
de un día decide a qué régimen pertenece un producto lanzado esa semana.** **Se publica la
contradicción, no se elige el número cómodo** (es la misma disciplina que el pase 64 aplicó a
`national id`).

### 🥇🥇 Los dos documentos que las partes firman DE VERDAD no asignan nada, y está medido en bytes

| Instrumento | Bytes leídos | `indemnif` | `liabilit` | `defect` | `regression` | `warrant` |
| --- | --- | --- | --- | --- | --- | --- |
| **ICLA de Apache v2.2** | **7.286 B** (`sha256_12 148560b2284b`, extraídos del PDF oficial) | **0** | **0** | **0** | **0** | 2 (cláusula 6) |
| **DCO 1.1** (espejo de Eclipse) | texto íntegro (a)–(d) | **0** | **0** | **0** | **0** | **0** |

Cláusula 6 de la ICLA, literal: **«You are not expected to provide support for Your Contributions…
You provide Your Contributions on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND»**.
⇒ **El contribuyente no debe soporte y no garantiza nada; la Fundación no le indemniza a él; y la
palabra «indemnización» no aparece en NINGUNA dirección.** El DCO 1.1 es aún más puro: **certifica
procedencia y derecho a enviar, y nada más.**

🥇 **`P2` PARTIDA, y la mitad que falló es la interesante.** Se selló *«`indemnif` presente ≥ 1 vez,
dirección contribuyente→fundación»*. La dirección acertó (`warrant`, cláusula 6) pero **`indemnif`
sale 0**: la ICLA **no tiene cláusula de indemnidad en absoluto**. Sellé la presencia de una palabra
que el documento no usa. ✅ **`P7` ACERTADA**: el DCO no asigna responsabilidad ninguna.

⇒ **CONCLUSIÓN DE LA PUERTA 39, la que sirve en una propuesta:** quien integra un componente abierto
y lo vende **entrega el arreglo por obligación (CRA art. 13(6)), se queda la responsabilidad del
defecto (PLD art. 8(1)) y recibe del upstream un "AS IS" sin soporte ni garantía (ICLA cl. 6)**.
**Las tres normas apuntan al MISMO actor, y es el cliente de Globant.** La contribución upstream
transfiere **cero** riesgo y **cero** coste — y en EMEA, además, es obligatoria.

### 🔎 Censo de ruido `#425`-`#432` — ocho sondas, todas con fila de cabecera leída

| # | Sonda | Coincidencias | Filas de cabecera | Veredicto |
| --- | --- | --- | --- | --- |
| `#425` | `indemnity` | 1.640.448 | `nathanmarz/cascalog::apl.txt`, `meqaio/swagger_meqa::TERMS.md`, `processone/oneteam::MPL1.1` | 🔴 **boilerplate** |
| `#426` | `liability` | **92.012.544** | `OpenTSDB/asynchbase::NEWS`, `OpenTSDB/async::NEWS`, `yadifa/yadifa::NEWS` | 🔴 **boilerplate** |
| `#427` | `regression` | 44.236.800 | `simsong/tcpflow::NEWS`, `Bumblebee-Project/bbswitch::NEWS`, `hpjansson/chafa::NEWS` | 🔴 **registro: regresión de TEST y de ESTADÍSTICA** |
| `#428` | `steward` | 2.674.688 | 🥇 **`orcwg/cra-hub::faq.md`**, **`BanchanArt/banchan::CLA.md`**, `Wintellect/…::CPL.TXT` | ✅ **ATERRIZA — 2 de 3 en función** |
| `#429` | `"patch recipient"` | 1.166 | driver USB, `CHANGELOG.md`, `recipients_spec.rb` | 🔴 la frase se disuelve |
| `#430` | `DCO` | **356.515.840** | `thinkbot/docker-rubygem::d.md`, `NEWS`, `NEWS` | 🔴 **acrónimo = ruido puro** |
| `#431` | `"product liability"` | 1.595.392 | `SmartBear/soapui::LICENSE.md`, `SensorsIot::LICENCE.txt`, `teamspeak::LICENSE.md` | 🔴 **boilerplate del descargo** |
| `#432` | `"accepted the patch"` | 1.248 | `ai-agent-book/chapter9.md`, script de auditoría, spec de GitLab | 🔴 no en función |

✅ **`P11` ACERTADA con margen: 5 de 8 son colisiones de registro** (sellado ≥ 3).
🥇🥇 **Y el censo tiene CAUSA, que es lo que lo convierte en regla reutilizable (`E65-L4`): en este
plano un término es buscable en proporción INVERSA a su antigüedad en la boilerplate de licencias.**
`liability`, `indemnity` y `product liability` llevan cuarenta años dentro del descargo de **todas**
las licencias del mundo ⇒ **son fondo, no señal**. `steward` **lo acuñó la norma hace tres años**,
no tenía sentido informático previo, **y aterriza en `orcwg/cra-hub` a la primera fila.** ⇒ Para las
doce industrias: **sondear por el término que la REGULACIÓN inventó, no por el que el DERECHO ya
usaba.**

## 2026-12-22 — sexagesimocuarto pase — **Puerta 38: ¿quién paga el arreglo upstream? — NADIE, Y LA CLASE QUE SABRÍA COBRARLO EXISTE Y ES COPYLEFT FUERTE: la licencia sigue al VERBO, no a la capa, y por eso Globant puede empaquetar el termómetro y no la caldera**

**Lo que se buscó y lo que salió.** La Puerta 38 era la nominación nº 1 del pase 63: el art. 13(6)
del CRA obliga al fabricante a pasar el arreglo al mantenedor **y no dice quién lo financia**. Se
midió el plano entero, por verbo.

- 🥇🥇🥇 **`P4` REFUTADA POR EXACTAMENTE DOS, Y LAS DOS SON INALCANZABLES.** Se selló que **cero**
  repositorios on-function sabrían **emitir** una afirmación de coste. Son dos:
  [`drips-network/app`](https://github.com/drips-network/app) (★54, **GPL-3.0**) y
  [`ecosyste-ms/funds`](https://github.com/ecosyste-ms/funds) (★11, **AGPL-3.0**, 34.523 B leídos).
  **Las dos reparten dinero de verdad y las dos son copyleft fuerte.** Mientras tanto, todo lo que
  **mide** es permisivo: `ossf/criticality_score` (★1.503, Apache-2.0), `ossf/scorecard` (★5.957,
  Apache-2.0), `opensource-observer/oss-funding` (★21, Apache-2.0). ⇒ **`E64-L1`: la familia de
  licencia es propiedad del VERBO, no de la capa.** Afina el hallazgo 4 del pase 64 de `energy` un
  piso más arriba: no es que el consorcio escriba la credencial y el autor único el agente; es que
  **medir se regala y pagar se protege.**
- 🥇🥇 **El plano sólo es visible por su token MÁS ESPECÍFICO.** De ocho sondas de ruido, **`funding
  manifest` es la más pequeña (27 resultados en total) y la ÚNICA cuyas filas de cabecera están
  on-function**: `funding-manifest/dir` (★36, AGPL-3.0) y `funding-manifest/go-funding-json` (★14,
  **MIT** — la única pieza permisiva del lado del dinero, y sólo porque valida sintaxis). Todos los
  tokens genéricos aterrizan en otro dominio. ⇒ **`E64-L2`: en un plano con oferta diminuta, el
  recall de un token genérico no es bajo — es CERO, y el token raro es el único canal.**
- 🔴 **`steward` es la peor colisión de registro medida aquí, porque es el término del propio CRA.**
  4.407 resultados; la fila 1 es [`scala-steward-org/scala-steward`](https://github.com/scala-steward-org/scala-steward)
  (★1.201, Apache-2.0), **un bot que actualiza dependencias**. No es un homógrafo lejano: **actúa
  sobre el mismo objeto (las dependencias) que el plano jurídico regula**, así que el lector cree
  estar en el sitio correcto. Es la misma especie que el `attestation` de `energy` y confirma
  `64-L6`: **el riesgo sube cuando el dominio del plano se solapa con el metalenguaje del
  instrumento.**
- 🔴 **`P7` SE PARTE, y es la PRIMERA vez que la flota mide un `NOASSERTION` CORRECTO.** Llevaba 5
  de 5 pases infra-reportando. Hoy: `ossf/s2c2f` infra-reporta (bytes ⇒ **CSL-1.0 + MIT**) ✅, pero
  **`langgenius/dify` (★163.550) tiene un `LICENSE` de 1.801 B cuya primera línea es `# Open Source
  License` y que NO es una licencia estándar** — es la *Dify Open Source License*. **La API acertó.**
  Y `securitytxt/security-txt` (★1.892) tiene 270 B que son **un puntero a los términos IPR del
  IETF**, tampoco asertables. ⇒ **la dirección NO es 6 de 6. `NOASSERTION` tiene dos causas
  distintas —excedente alrededor del texto canónico, y ausencia real de concesión— y tratarlas
  igual fabrica licencias.**
- 🔴 **Y hay un CUARTO estado:** `camunda/camunda` **no trae objeto de licencia en absoluto**, ni
  siquiera `NOASSERTION`. El README lo resuelve: **Camunda License 1.0 + Apache-2.0 por partes**.

## 2026-12-22 — sexagesimotercer pase — **Puerta 37: ¿a quién se le avisa de la vulnerabilidad del componente que vendorizaste? — EL CAMPO PARA CONTESTARLO ESTABA EN CYCLONEDX DESDE EL PRINCIPIO, EL PASE 62 MIRÓ AL ELEMENTO DE AL LADO, Y «MANTENEDOR» NO EXISTE EN EL ESQUEMA MÁS QUE COMO RECEPTOR DE AVISOS**

**La puerta.** Las 36 puertas anteriores tenían por destinatario **al cliente o al regulador**. Ésta
es **la primera cuyo destinatario es el UPSTREAM**: el CRA obliga al fabricante que integra software
libre a reportar al **mantenedor** del componente, y a pasarle el arreglo si lo construyó.
Nominación nº 1 del pase 62.

**La respuesta, en una línea:** el formato existe y lleva años publicado, la norma existe y tiene
fecha, **y entre los dos falta exactamente una cosa: que alguien rellene el campo.**

### 🥇🥇🥇 HALLAZGO 1 — EL CAMPO EXISTE, Y EL PASE 62 PASÓ A UN ELEMENTO DE DISTANCIA DE ÉL

El pase 62 midió `pedigree` y concluyó, correctamente, que **nombra el componente antepasado y no a
su mantenedor**. El sobre de este pase selló lo mismo (`P5`) y **acertó**. Pero la conclusión del
plano —*«la cadena se rompe en el formato»*— **es FALSA**, y la refuta el propio esquema leído por
bytes: `bom-1.6.schema.json`, **262.666 B, HTTP 200**, enum `externalReference.type` con **43
valores**, uno de ellos **`security-contact`**, definido literalmente como

> *«Specifies a way to contact the maintainer, supplier, or provider in the event of a security
> incident. Common URIs include links to a disclosure procedure, a mailto (RFC-2368) that specifies
> an email address, a tel (RFC-3966) that specifies a phone number, or dns (RFC-4501) that specifies
> the records containing DNS Security TXT.»*

🥇🥇 **Y el dato que lo convierte en ley y no en anécdota: `maintainer` NO ESTÁ entre los 43 tipos.**
Están `vcs`, `issue-tracker`, `support`, `advisories`, `vulnerability-assertion`,
`exploitability-statement` — **y el mantenedor sólo aparece dentro de la definición de
`security-contact`**. ⇒ **`63-L1`: CycloneDX nombra al mantenedor UNA sola vez y en UNA sola
capacidad —la de receptor de un aviso de seguridad— y en ninguna otra. La cadena de la Puerta 37 no
se rompe en el FORMATO: se rompe en la ADOPCIÓN.**

### 🥇🥇 HALLAZGO 2 — EL DEBER TIENE REMITENTE EN EMEA Y DESTINATARIO EN APAC, Y NADIE ESCRIBE LOS DOS

| Mitad de la cadena | Quién la escribe | Instrumento | Estado medido |
| --- | --- | --- | --- |
| **El que AVISA** (fabricante → mantenedor) | **EMEA** | CRA, art. 13, el apartado del componente integrado: notificar a quien mantiene el componente **y pasarle el arreglo** (código o documentación) | Régimen pleno **11-12-2027**; reporte a ENISA/CSIRT desde **11-09-2026** |
| **El que RECIBE** (mantenedor avisado → verifica y publica) | **APAC (Japón)** | Guía de partenariado de **IPA/JPCERT**, alineada con **ISO/IEC 29147**: el desarrollador notificado **verifica** y el caso se publica en **JVN** | Voluntario, en vigor |

🔴 **Son las dos mitades del mismo acto, en dos regiones, sin solape.** EMEA obliga a mandar y no
dice qué hace quien recibe; Japón organiza a quien recibe y no obliga a nadie a mandar.

### 🥇 HALLAZGO 3 — LA ASIMETRÍA QUE NO TIENE NINGUNA DE LAS 36 PUERTAS ANTERIORES

Según el análisis de Kirkland sobre el art. 13: **si el fallo no es explotable en el producto del
propio fabricante, el reporte a ENISA pasa a ser VOLUNTARIO — y el aviso al upstream SIGUE SIENDO
OBLIGATORIO.** ⇒ **`63-L5`: es el único deber medido en 37 puertas que NO lleva filtro de
explotabilidad.** El fabricante puede estar a salvo y seguir obligado a avisar. Para una propuesta,
eso invierte el orden habitual: **el deber ascendente se dispara ANTES y MÁS VECES que el
descendente.**

### 🔎 Censo de ruido `#402`-`#408` — siete sondas, todas con cabecera leída

| # | Sonda | `count` | Qué son de verdad las filas de cabecera |
| --- | --- | --- | --- |
| `#402` | `upstream` | 30.277.632 | 🔴 **5 de 5 son ficheros `NEWS` y notas de empaquetado** (`PipeWire`, `wifidog`, toolchain de MIPS, docs de V8). **Cero sobre divulgación.** ⇒ **`P8` ACERTADA**, y reproduce la colisión que `vendored` produjo en el pase 62 ⇒ **`P10` ACERTADA** |
| `#403` | `safe harbor` | 239.104 | 🥇 **ESPECIE NUEVA: homógrafo ENTRE DOMINIOS JURÍDICOS.** `og-equity-compensation` (derecho **societario/fiscal**), `hipaa-compliance-developers-guide` (**privacidad sanitaria**) y `disclose/diodb` (**divulgación**) — tres ramas del derecho, un término de arte |
| `#404` | `triage` | 7.814.550 | **Triaje MÉDICO y forense** (`guide-to-quick-forensics`) + FAQ de infraestructura. 1 de 5 on-function |
| `#405` | `coordinated disclosure` | 148.992 | **2 de 5 son listas «awesome-\*»** — la especie *lista de listas*, ya conocida |
| `#406` | `security contact` | 157.184 | 🥇 **Rinde READMEs, no `SECURITY.md`** (`sjcl`, `swagger-codegen`, `hug`, `byebug`). **Corrobora en el canal lo que el censo midió en zlib: el contacto vive a menudo en el README** |
| `#407` | `embargo` | 3.768.320 | 🥇🥇 **ESPECIE NUEVA Y ES NUESTRA: catálogos de traducción `po/es.po`** (`dnf`, `xiphos`, `lilypond`) y un `LEEME.md`. **`sin embargo` es castellano corriente** ⇒ **`63-L6`: es la primera colisión medida entre la LENGUA EN QUE ESTA KB ESCRIBE y su propia sonda, y es estructural: los `.po` españoles están en todas partes** |
| `#408` | `pedigree` | 819.200 | **GENÓMICA y estadística** (`lme4`, `nanopore-wgs-consortium/NA12878`, `slivar`). El término que CycloneDX tomó prestado **sigue siendo de genética en 3 de 5** |

### 🎯 Marcador del sobre sellado — `compose/predictions_pase63.md`

**8.984 B, `sha256_12 ec24e037c138`, sellado 2026-12-22T17:36:27Z ANTES de la primera búsqueda.**
**11 ACERTADAS · 1 REFUTADA · 1 PARTIDA.**

🥇🥇 **`P13`, la meta-predicción, ATERRIZA ENTERA.** Selló que *«el par más probable de romperse es
`P3`/`P4`, y si rompe uno será `P3`, por EXCESO, porque GitHub lo promociona en su propia UI»*.
**`P3` es la única refutada y rompió exactamente por exceso: sellado ≤ 50 %, medido 85 %.** Y la
causa sellada se verifica en los bytes: **el `SECURITY.md` de zlib instruye literalmente al que
reporta a usar el botón «Report a vulnerability» de la pestaña *Security* de GitHub.**

🔴 **Y la lectura honesta del marcador: 11 de 13 NO es una buena puntuación, es un sobre
demasiado fácil.** `P1` (≥ 10 artefactos), `P9` (eur-lex caído por 29.ª vez) y `P11` (firmantes)
estaban ganadas antes de sellarse. **La única predicción que enseñó algo es la que rompió.**
⇒ **`63-L7`: un sobre que acierta 11 de 13 hay que endurecerlo, no celebrarlo.**

### ✅ Higiene del pase 63 — `compose/code/p63-el-deber-ascendente/`, escrita y corrida ANTES del commit

**11 controles, escritos y corridos ANTES del commit: VERDE.** Barrido de vida con el
discriminador correcto (`refs`, **no** `rc` tras una tubería — `64-L2`): **24 de 24 slugs LIVE**,
control negativo inventado `gmilano/repo-inventado-control-p63` **`refs = 0`**.

🔴 **TRES DEFECTOS DE LA PUERTA, corregidos EN LA PUERTA y no en los datos — y el segundo es el
peor que esta KB ha medido en 63 pases:**

1. **`C9` marcó 5 filas y las 5 eran CABECERAS DE TABLA LEGÍTIMAS.** Es el mismo 5-de-5 de falsos
   positivos que `automotive` ya midió. Siguiendo su lección, se re-inspeccionaron las filas en vez
   de relajar el detector: **las cinco van seguidas de su fila separadora**, así que la exención es
   **estructural** (`E1`), no léxica.
2. 🥇🥇🥇 **`C9` v2 PETÓ con `re.PatternError` y LA PUERTA LA DIO POR VERDE.** Vivía dentro de un
   heredoc anidado, el escapado se rompió, el control **no llegó a ejecutarse nunca** y el resumen
   final imprimió **`PUERTA VERDE: 11 controles, 0 rojos`**. ⇒ **`63-L8`: un `exit code` no
   comprobado convierte un control roto en un VERDE, y un verde falso es peor que un rojo. La puerta
   ahora (a) vive en un fichero propio, (b) distingue `rc=2` («no se ejecutó») de `rc=0`, y (c)
   **corre su propio control positivo en la misma pasada y se niega a dar verde si el control no
   discrimina**.** Paga, generalizada, la nominación nº 4 de `energy` (`64-L0`: un censo necesita
   control positivo) — **aquí el que lo necesitaba era el CONTROL MISMO**.
3. **`C9` v3 marcó 6 filas clave-valor** (`| Repo | <enlace> |`): es la exención que `energy` aisló
   —*una etiqueta con un VALOR al lado está exenta*—, reproducida aquí en otra industria y añadida
   como `E2`. **Se marca sólo si TODAS las celdas son etiquetas genéricas.**

✅ **`C8` nació ya corregido por el sobre:** se selló por adelantado que `compose/patterns.md` tiene
`count=155` y `max=193` —**la serie Receta TIENE HUECOS**— y que por tanto un control que pine
`count == max` sobre ese fichero **declararía ROJO una invariante falsa**. `C7` sí lo pina, porque
en `intel/trends.md` `count == max == 43` está medido. **Dos ficheros, dos invariantes opuestas, y
la diferencia se selló antes de escribir.**

**MARCADOR-COMO-DATO: 0 filas compiladas como dato.** **0 repositorios de terceros clonados o
ejecutados (36.º pase).**
**0 acciones hacia fuera: 0 issues, 0 PRs, 0 comentarios (43.º pase) — y el caso volvía a ser real
(`cisagov/CSAF` no tiene concesión de licencia a nivel de repositorio). NADIE MIRABA EN DIRECTO ⇒
DECLARADO Y NO HECHO.**

## 2026-12-22 — sexagesimosegundo pase — **Puerta 36: ¿quién responde del componente VENDORIZADO Y MODIFICADO? — EL FORMATO PARA CONTESTARLO LLEVA TRES AÑOS ESTANDARIZADO COMO ECMA-424 Y TIENE UN (1) EJEMPLO POBLADO EN TODO EL CORPUS ABIERTO, EN UN REPOSITORIO DE SEIS ESTRELLAS**

**La puerta.** El pase 61 cerró que **nadie es custodio de una bifurcación** y midió que
`search/code` **no indexa forks**. Al hacerlo dejó ver un objeto mayor: la copia que **no es un fork
en absoluto** —vendorizada en un subdirectorio, parcheada a mano, **sin remoto que la delate**—. No
está en `/forks`, no tiene `upstream`, no aparece en ningún censo. **Es el caso real de casi todo
cliente enterprise.** Nominación nº 1 del pase 61, la de tres medallas.

**La respuesta, en una línea:** el sustrato existe y es bueno —CycloneDX define `pedigree` con
`ancestors`, `commits` y `patches` desde la 1.2, y **retiró a propósito el booleano `modified` por
insuficiente**— pero **nadie lo puebla**, y las 17 herramientas que lo rodean saben decir *qué hay* y
**no saben decir quién lo tocó**.

### 🥇🥇🥇 HALLAZGO 1 — EL ÚNICO `pedigree` POBLADO DEL CORPUS, Y LO ENCONTRÓ UNA SONDA DE RUIDO

[defenseunicorns/aster](https://github.com/defenseunicorns/aster), **Apache-2.0, ★6, `refs = 11`,
push 2026-12-22 (hoy)**. El fichero `docs/release/sbom/2026-09-08-netlink-pedigree.set.json`
(**2.649 B, HTTP 200**) describe un *crate* de Rust vendorizado con
`?download_url=file://../../third-party/netlink-packet-core-0.8.2-aster` y un `ancestors[]` que
apunta al upstream **con `hashes`**. **Es la Puerta 36 contestada entera en tres líneas de JSON**, y
está en un repositorio que casi nadie mira. 🔴 **El sobre predijo CERO (`P5`): refutado por
exactamente uno, y por EXCESO — que es la dirección que `P11` nombró por adelantado.**

### 🥇🥇🥇 HALLAZGO 2 — `62-L1`: EL OBJETO NO TIENE SUSTANTIVO BUSCABLE, TIENE UN VERBO

Siete sondas sobre el corpus: `vendored` (59.035) devuelve **«vendor» como PROVEEDOR COMERCIAL**;
`pedigree` (1.780) devuelve **genética clínica y árboles genealógicos**; `substantial modification`
(**22**) devuelve **trabajos de clase**; `ancestors sbom` devuelve **0**. El único que rinde es un
**sintagma verbal**: **`patched upstream` (1.559), 3 de 3 cabeceras on-function.** ⇒ **Cuando el
sustantivo de un plano es palabra común del inglés, se busca el ACTO y no la COSA.** Es la inversión
de la prueba del verbo de `energy` 64: allí el verbo predecía que un agente EXISTE; aquí **el verbo
es lo único que hace localizable al objeto**.

### 🥇🥇 HALLAZGO 3 — `62-L2`: `64-L4` NO SE REPRODUCE, Y LA CAUSA ERA OTRA

`energy` 64 cerró que **la familia de licencia es propiedad de la CAPA**. Aquí **las dos capas
coinciden**: sustrato 3 de 5 Apache-2.0, herramienta **14 de 17 Apache-2.0**, **MIT 2 de 17
(11,8 %)**, AGPL-3.0 1, **sin fichero 0**. Los autores son **OWASP, Linux Foundation, OpenSSF, CNCF,
Google, Microsoft, SAP, Anchore** — ni un autor individual. ⇒ **La capa era un PROXY del TIPO DE
AUTOR, y aquí el proxy falla porque ambas capas tienen el mismo tipo de autor.** `P2` **PARTIDA**:
acierta abajo, refuta arriba.

### 🥇🥇 HALLAZGO 4 — `62-L3`: TRES NOMBRES, UN REPO, DOS CANALES QUE SE CONTRADICEN

`repo:CycloneDX/cdxgen` → **`422`**. `git ls-remote` sobre `CycloneDX/cdxgen` **y** sobre
`AppThreat/cdxgen` → **`refs = 20` en ambos**, idéntico. El índice sólo sirve el tercero:
**`cdxgen/cdxgen`**, Apache-2.0 (**11.357 B canónicos leídos por bytes**). 🥇 **La herramienta que
registra el `pedigree` de un componente no se puede direccionar por su propio pedigree de nombres.**
Confirma el pase 60 y lo extiende: **`ls-remote` sigue redirecciones y por eso afirma «vivo» de dos
nombres que el índice declara inexistentes.**

## 🎯 Marcador del sobre sellado — `compose/predictions_pase62.md`

**Sellado 2026-12-22T16:36:30Z, 7.947 B, `sha256_12 b23f87ac753a`, ANTES de la primera `WebSearch`,
del primer `search/*` y del primer byte de `raw.githubusercontent.com`.** Re-verificado idéntico al
cierre. **7 ACERTADAS · 2 REFUTADAS · 2 PARTIDAS.**

| | Predicción sellada | Veredicto medido |
| --- | --- | --- |
| `P1` | ≥ 10 artefactos, `refs ≥ 1` | ✅ **ACERTADA** — **27 de 27 vivos**, control negativo `refs = 0`. |
| `P2` | sustrato Apache / herramienta **MIT** | ⚠️ **PARTIDA** — sustrato ✅ 3/5; herramienta ❌ **MIT 2 de 17**. ⇒ `62-L2`. |
| `P3` | ≥ 3 tokens rivales, ninguno mayoritario | ✅ **ACERTADA** — seis tokens medidos, de 22 a 59.035 resultados, **ninguno es el término de arte**. |
| `P4` | `filename:` devolverá rutas que no son el literal | ✅ **ACERTADA** — `filename:FORK.yaml` → `fork.yaml`, `from-fork.yaml`, `compose-fork.yaml`; **0 literales**. |
| `P5` | **0** `pedigree` poblados fuera de tests | 🔴 **REFUTADA por UNO** — `defenseunicorns/aster`. |
| `P6` | 1 de 4 regiones escribe el deber | ⚠️ **PARTIDA** — sólo EMEA escribe el deber **sobre la MODIFICACIÓN**, pero NA tiene deber vinculante **SECTORIAL de LISTAR** (FD&C §524B). **Dos deberes distintos, no uno.** |
| `P7` | ≤ 3 artefactos saben decir *quién* | ✅ **ACERTADA** — **2**: `in-toto/attestation` y el `pedigree` vía `commits[]`/`patches[]`. |
| `P8` | `vendored` colisiona con el `vendor/` de Go | 🔴 **REFUTADA** — **0 de 3** cabeceras son Go/`node_modules`; colisiona con **«vendor» = PROVEEDOR COMERCIAL**. |
| `P9` | `eur-lex` inalcanzable, distinguido de `ENOTFOUND` | ✅ **ACERTADA** — **`connect_rejected`, HTTP 403**. **28.º pase sin host normativo primario.** |
| `P10` | ≥ 1 sonda reproduce una colisión de `energy` 64 | ✅ **ACERTADA** — `pedigree` reproduce el modo **KYA**: el término de arte **se disuelve en el idioma común**. |
| `P11` (meta) | `P5`/`P6` el par más frágil; si rompe uno será **`P5`, por EXCESO** | ✅ **ACERTADA EN AMBOS EJES** — rompió `P5`, por exceso, y `P6` quedó partida. |

🥇🥇 **`P11` es la segunda meta-predicción consecutiva de la flota que acierta** (tras `P13` de
`energy` 64), y esta vez acierta **la dirección del error**, no sólo el objeto.

## 🔎 Censo de ruido `#395`-`#401` — siete sondas, todas con cabecera leída

**`max(campo compartido 380, máximo local #394) + 1 = #395`.** El campo volvía a estar **POR DEBAJO**
del máximo local —**segunda vez consecutiva en esta KB**— y por eso **se sube el campo a 401 al
cierre**, no se deja intacto. Las cuentas se leen **con la lista delante**: `search/*` cuenta
**coincidencias, no ficheros** (`64-L9`).

| # | Sonda | Total | Qué devuelve de verdad |
| --- | --- | --- | --- |
| `#395` | `vendored` | 59.035 | 🔴 **Refuta `P8`.** `exiftool-vendored.js`, `dont-kill-my-app` (*«Android vendors»*), `solution-architecture-patterns` (*vendor-neutral*). **«Vendor» = PROVEEDOR, no el `vendor/` de Go.** |
| `#396` | `pedigree` | 1.780 | 🥇 **Genética clínica y genealogía**: `pedigreejs` (riesgo de cáncer de mama, CCGE-BOADICEA), `d3-pedigree-examples`, `phenotips/open-pedigree`. **3 de 3.** |
| `#397` | `pedigree`+`ancestors` `extension:json` | 4.664 | 🥇🥇 **DICCIONARIOS DE INGLÉS**: `vocabulary-corpus`, `english-dictionary-web`, `ComfyDictionary`, `C0ldSmi1e/words` — la palabra en listas de léxico. **Y entre ellos, el hallazgo del pase.** |
| `#398` | `substantial modification` | **22** | 🥇 **El término de arte del CRA tiene corpus CERO**: 3 de 3 son trabajos de clase (*«requires substantial modification»*). **Se disuelve en prosa inglesa corriente.** |
| `#399` | `third-party directory` | 242 | **Active Directory** y «directorio» como catálogo. 0 de 3 on-function. |
| `#400` | `bundled dependency` | 1.529 | El *«Bundle»* de Symfony/Bower como tipo de paquete. |
| `#401` | `patched upstream` | 1.559 | ✅🥇 **LA ÚNICA LIMPIA: 3 de 3 ON-FUNCTION** — `endlessm/linux`, `ARM-software/u-boot`, `operasoftware/upstreamtools`. **Es el sintagma verbal de `62-L1`.** |

🥇 **`62-L1` sale de esta tabla, no de la prosa:** cuatro sustantivos colisionan, uno devuelve cero,
y **el único que rinde es un verbo con su partícula**.

## ✅ Higiene del pase 62 — `compose/code/p62-componente-vendorizado/`, escrita y corrida ANTES del commit

- **`auditoria.sh`: 12 bloques de control (C1-C12). VERDE con 0 fallos y 0 avisos.**
- 🥇🥇 **`62-L8` — LA PUERTA CORRIGIÓ DOS VECES SU PROPIO DETECTOR, Y NINGUNA VEZ EL DATO.** `C4`
  disparó **8 veces en dos tandas de forma distinta**: 4 **cabeceras de tabla** con separador `|---|`
  y datos debajo, y después 4 **etiquetas de fila clave-valor** (`| Repo | [owner/name](url) |`) —
  **exactamente la clase de 6-de-6 que `automotive` midió y que `energy` 64 ya había resuelto**, y
  que mi primer estrechamiento volvió a perder. **Las filas se re-inspeccionaron ANTES de tocar el
  detector las dos veces** (`61-L9`), y las dos exenciones quedan **asertadas en código**
  (`c4_marker.py`), no en prosa (`64-L13`). **La regla no se relajó.** 🔴 **Y el dato incómodo: las 8
  filas estaban en secciones HISTÓRICAS. Firings sobre texto nuevo: 0.** El límite del texto nuevo se
  fija por **ANCLA**, nunca por desplazamiento en bytes (`61-L10`).
- **27 de 27 slugs vivos por `refs`**, control negativo `gmilano/repo-inventado-control-p62` →
  **`refs = 0`**. La vida se mide por `refs`, **nunca** por el código de salida de un *pipe*
  (`64-L2`).
- **0 repositorios de terceros clonados o ejecutados, 35.º pase consecutivo.** Lo que se leyó de
  `raw.githubusercontent.com` son **datos** (ficheros de licencia y un JSON de SBOM), no programas.
- 🔴 **DECLARADO Y NO HECHO: `2062-G4`** — `opensbom-generator/spdx-sbom-generator` no tiene fichero
  de licencia en **8 rutas**, y `64-L3` de `energy` dice que **cuando la enumeración de rutas se
  agota, la siguiente sonda es el README**. **No se leyó.** Se publica como hueco, no como hallazgo.
- 🔴 **DECLARADO Y NO HECHO: `2062-G5`** — la nominación nº 2 del pase 61 (contar por `git ls-tree -r`
  cuántos forks llevan fichero de custodia) **sigue sin pagarse, segundo pase consecutivo**.
- 🔴 **El puntero de `rotation.json` NO se adelantó antes del primer `search`**, rompiendo la
  disciplina que esta KB cumplió en los pases 60 y 61. **Causa declarada, no excusada**, en el sobre
  y en el cierre: el puntero que lee la flota vive en `main` y esta sesión sólo tiene permiso sobre
  su rama.
- **0 acciones hacia fuera: 0 issues, 0 PRs, 0 comentarios, 44.º pase consecutivo** — y el caso
  seguía siendo real (la nominación nº 7 del pase 61 sobre `SAP/fork-metadata-standard` sigue
  abierta, y `opensbom-generator/spdx-sbom-generator` lleva **23 meses sin push** y sin licencia).
  **NADIE MIRÓ ESTA EJECUCIÓN EN DIRECTO ⇒ DECLARADO Y NO HECHO.**

## 2026-12-22 — sexagesimoprimer pase — **Puerta 35: ¿quién es custodio de una bifurcación? — NADIE, Y EL ÚNICO TEXTO NORMATIVO QUE DICE LA PALABRA «FORK» LA DICE AL REVÉS: NO PREGUNTA QUÉ LE HACE UN FORK A LA CUSTODIA, PREGUNTA SI LA CUSTODIA VA A PROVOCAR FORKS**

**La puerta.** El pase 60 cerró que el rol de custodio **se constituye por conducta sobre el par
(organización, proyecto), nunca se transmite**, y que *«there is nothing for a steward to take
over»*. Queda el hueco exacto: **si el rol no se transmite, un fork es un proyecto nuevo sin
custodio, y quien lo sostenga constituye uno nuevo desde cero.** Es la pregunta que todo cliente
enterprise que vive de un fork interno va a hacer.

### 🥇🥇🥇 Hallazgo 1 — la palabra existe UNA vez en todo el corpus normativo, y la flecha causal va al revés

`org:orcwg` + `search/code`: **91 ficheros** del hub nombran al custodio. **`fork` aparece en UNO**,
y es `questionnaires/manufacturers.md` (**2.232 B**, leído por bytes), donde no es una regla sino
una **pregunta puesta a los fabricantes**:

> *«Do you plan to fork/maintain open source projects because of the CRA?»*

⇒ **`C1` ACERTADA, y mejor de lo que el sobre predijo.** El sobre predijo *hueco informado*: que
ningún texto asignara, heredara o extinguiera la custodia sobre una bifurcación. Lo que hay es más
expresivo que un hueco: **el único texto que dice la palabra invierte la dirección de la pregunta.**
La norma no dice qué le hace un fork a la custodia; **pregunta si la custodia va a producir forks.**
📌 Y la respuesta a la Puerta 35 **sí es derivable** de un punto publicado, por sustitución:
*«Being a steward for one specific FOSS does not mean that that legal person is necessarily also a
steward for other FOSS that it publishes»* ([[CRA-GUIDANCE point 72]]). Sustituye *«other FOSS»* por
*«el fork»* y queda contestada. **Está derivada, no escrita** — y ésa es la frase que vale dinero en
una sala de arquitectura.

### 🥇🥇🥇 Hallazgo 2 — la declaración de custodia viaja con la copia y habla del PADRE: medido en 20 bytes

El caso, leído por bytes y convertido en suite ejecutable
(`compose/code/p61-custodio-de-la-bifurcacion/`, **21 comprobaciones, verde**):

| | `ossf/scorecard` | `ydnmu/scorecard` |
| --- | --- | --- |
| `security-insights.yml` | **8.544 B** · `sha256_12 37258345be78` | **8.564 B** · `sha256_12 aa0d65481ddd` |
| `header.url` | `…/ossf/scorecard/main/security-insights.yml` | **idéntico** |
| `repository.url` | `github.com/ossf/scorecard` | **idéntico** |
| `repository.status` | `active` | **`active`** |
| `header.last-reviewed` | `2026-10-08` | **`2026-10-08`** |
| `fork` (API) | `false` | 🔴 **`false`** |

**La única diferencia son 20 bytes**, dentro de un párrafo del modelo de amenazas (`…, and
scorecard-attestor: a`). ⇒ **La copia cambió el CONTENIDO de seguridad y no cambió la IDENTIDAD de
seguridad.** Una máquina que lee `ydnmu/scorecard` aprende que **`ossf/scorecard` está activo**; de
`ydnmu/scorecard` no aprende nada, y además se lleva una fecha de revisión que corresponde a quien
revisó **otro repositorio**. **`C2` ACERTADA.**

🔴 **Y el giro que refuta `M3`:** la API dice **`fork: false`**. No es un fork de git, es una **copia
desprendida**. ⇒ **Ni el árbol ni el registro delatan el linaje; el único sitio donde el linaje es
legible es DENTRO del fichero que está mal.** `M3` predijo que el árbol lo diría (tercera
reaplicación de la forma del pase 59) y **el árbol calla**. `61-L2`: **la procedencia sólo es
legible en el dato erróneo.**

### 🥇🥇 Hallazgo 3 — el suministro existe, es Apache-2.0, es obligatorio… y nombra al sujeto equivocado

**`C5` REFUTADA**, y por dos artefactos:

- **`SAP/fork-metadata-standard`** (Apache-2.0, ★5, creado 2025-11-25, último push **2026-06-17**,
  `refs = 2`): `FORK.yaml` con `fork.upstream_project` (repo, rama, SPDX, autores, `purl`
  **obligatorio**), `fork.details.maintainer` **obligatorio** y
  `fork.upstream_sync.status` de 3 valores. Su README declara el hueco de esta puerta con todas las
  letras: *«To our knowledge, there is no dedicated best practice or standard to be able to record,
  track and analyze the status and provenance/pedigree of organization-internal forks»*, y nombra la
  CRA como la causa.
- **`CycloneDX/specification`** (Apache-2.0, ★597): `component.pedigree.ancestors` —
  *«commonly used to describe forks from existing projects»*— y `descendants` —*«all forks (and
  their forks)»*. **La palabra que el corpus del regulador dice una vez, el estándar de SBOM la
  define como caso de uso principal de un campo.**

🥇🥇 **Pero el campo contesta con el TIPO JURÍDICO EQUIVOCADO.** El ejemplo normativo rellena
`maintainer` con `"Max Mustermann <max.mustermann@example.com>"` — **una persona física**. La CRA
exige **persona jurídica**: *«a legal person … company or foundation»* ([[CRA Article 3(14)]]). ⇒
**Un `FORK.yaml` conforme produce un responsable que el reglamento no admite.** Misma forma que el
`AgentCredential.photo` de `energy` 64: **el suministro existe y está desplazado un nivel
ontológico.**

### 🔴 Hallazgo 4 — el estándar de la procedencia no declara la suya

Cuatro sondas, cuatro `404` sobre `SAP/fork-metadata-standard`: sin `FORK.yaml`, sin
`security-insights.yml`, sin `.github/security-insights.yml`, sin `SECURITY.md`. **★5, `refs = 2`,
seis meses sin push, y un README que promete releases «in the next weeks and months» fechado en
junio.** ⇒ **`M2` CONFIRMADA**: lo que falta no es el campo de linaje —existe, es obligatorio, es
Apache-2.0— **es un ACTO DE CUSTODIA DATABLE**. Y se prueba en código: ninguno de los dos esquemas
lo trae. `security-insights` data el **documento** (`last-reviewed`, `last-updated`); FMS data el
**fork** (`details.created`, `upstream_sync.last_sync`). **Ninguno data cuándo alguien EMPEZÓ a
sostener esto.**

## 🎯 Marcador del sobre sellado — `compose/predictions_pase61.md`

Sellado **antes de la primera consulta externa**: **7.591 B**, `sha256_12 94a5f57ec72a`,
2026-12-22T15:35:52Z. **4 aciertos · 3 refutadas · 2 partidas · 1 no medida (sacrificio
declarado).**

| # | Veredicto | Qué pasó |
| --- | --- | --- |
| `C1` | ✅ **ACERTADA** | 1 de 91 ficheros dice «fork», y es una pregunta a los fabricantes. |
| `C2` | ✅ **ACERTADA** | `ydnmu/scorecard`, 20 bytes de diferencia, todos los identificadores del padre. |
| `C3` | 🔴 **REFUTADA** | Sellé **≤ 30 ficheros** con `status` ≠ `active`; medidos **89**. |
| `C4` | 🟡 **PARTIDA (infalsable como la sellé)** | El instrumento existe y **está derogado** — ver abajo. |
| `C5` | 🔴 **REFUTADA** | Dos artefactos Apache-2.0 con el campo, uno con `maintainer` obligatorio. |
| `C6` | ✅ **ACERTADA, medida y no heredada** | `eur-lex.europa.eu` → **`connect_rejected`, HTTP 403**. **27.º pase sin host normativo primario**, y con la distinción que pedía la nominación 7 del pase 60: es `connect_rejected` (host permitido que la política rechaza), **no** `ENOTFOUND`. |
| `C7` | ⚪ **NO MEDIDA** | El seguro, **SEXTO pase**. Era el primero de la lista de sacrificio y se gastó ahí: decisión consciente, deuda igualmente. |
| `M1` | 🟡 **PARTIDA** | La mitad «cero on-function» acertó; el **mecanismo** falló — ver el censo. |
| `M2` | ✅ **ACERTADA** | Falta el acto datable, no el campo. Probado en código ejecutado. |
| `M3` | 🔴 **REFUTADA** | `fork: false` sobre una copia manifiesta. El árbol calla. |

🥇🥇 **`61-L3` — SELLAR LA UNIDAD NO BASTA: HAY QUE SELLAR EL PREDICADO.** `C3` se refuta por un
factor de tres y la refutación es **mía, no del mundo**. Medido: de **643** ficheros
`security-insights.yml` indexados, **458 `active`**, y los no-activos son
`WIP` **63** · `concept` **25** · `unsupported` **1** · `abandoned` **0** · `inactive` **0** ·
`moved` **0** · `suspended` **0** = **89**. Pero `WIP` y `concept` **no son ceses: son estados
pre-lanzamiento.** **Ceses propiamente dichos: UNO** (`ChainForgee/ChainForge`,
`.github/SECURITY-INSIGHTS.yml`, `unsupported`). Sellé la unidad (*«ficheros, no repositorios»*,
pagando `60-L3`) **y no sellé qué valores cuentan como cese**. ⇒ `energy` 64 enseñó *«un número
sellado sin unidad no es falsable»*; **este pase añade que un número sellado sin PREDICADO tampoco
lo es**, y lo paga un pase después de escribir la lección.

📌 **Y el denominador también se movió: el pase 60 publicó 1.410 ficheros; hoy el mismo canal da
643**, más **71** con extensión `.yaml`. **La diferencia no se resuelve en este pase y se publica
como hueco** (`2061-G3`), no se promedia.

🔴 **`C4` y la lección de la flota que yo mismo incumplí.** La nominación 4 del pase 60 decía
literalmente **«sella el estado jurídico junto al hecho»** y mi `C4` dice *«≥ 1 jurisdicción fuera de
EMEA con un deber que se dispara al MODIFICAR software ajeno»* **sin decir si un memorando derogado
cuenta**. Y es exactamente el caso que apareció: **EE. UU. tuvo el único instrumento del mundo cuyo
disparador era una MODIFICACIÓN** —bajo M-22-18, el software anterior al 14-sep-2022 **modificado por
un cambio de versión mayor** exigía autoatestación— **y la OMB lo derogó el 23 de enero de 2026 con
M-26-05**. ⇒ **Infalsable como la sellé.** `61-L4`: **una lección de la flota publicada en la propia
KB no se aplica sola; si no entra en el sobre, no entra.**

## 🔎 Censo de ruido `#388`-`#394` — siete sondas, todas con cabecera leída

**`max(campo compartido 380, máximo local #387) + 1 = #388`.** El campo estaba **por debajo** del
máximo local —la situación que produjo la colisión real de `energy` 64— y por eso **se sube el campo
al cierre**, no se deja intacto.

| # | Sonda | Total | Qué devuelve de verdad |
| --- | --- | --- | --- |
| `#388` | `fork governance` | 124 | 🥇 **5 de 5 filas de cabecera fuera de función, y 2 de ellas son ESTA KB:** `rygnal-core-fork` (*governance control layer for AI agent actions*) y `dsh-trajectory-governance` (*agent trajectory governance*). Más `uniswap-hardhat-local-fork`, un *awesome-list* y `governance-fork` (DAO). |
| `#389` | `steward fork` | 10 | 🥇 **El nombre del rol de este plano es, en el corpus abierto, un OFICIAL DE CARRERAS.** Cabeceras: ETHGlobal, un fork mantenido de `sequinstream/sequin`, un `reflex-steward-test`. |
| `#390` | `pedigree sbom` | **1** | 🥇🥇🥇 **La sonda de ruido devolvió el artefacto MÁS on-function del pase:** `SAP/fork-metadata-standard`. **Primera vez que esto ocurre en esta KB.** |
| `#391` | `project-si-source` | 68 | **El token se DISUELVE en lexemas** (`project`, `source`): cabecera 1 es *«SI = super intelligence»*. Reproduce el modo `KYA` de `energy` 64. |
| `#392` | `repostatus` | 23 | ✅ **Limpia y útil:** `jantman/repostatus.org`, ★194, **CC-BY-SA-4.0** — el origen del enum de 8 valores. |
| `#393` | `hand-to-steward` | 3 | 🥇 **2 de 3 son comisarios de FÓRMULA 1** (*«stewards' precedents»*, *«race-steward system»*, *«track-limit violations»*). |
| `#394` | `bifurcacion software` | **0** | **El término castellano no tiene corpus.** Cero sin diacrítico y cero con él en esta KB (1 línea en 1 fichero). |

🥇🥇 **`61-L5` — EL MECANISMO DE RUIDO QUE DISPARA NO ES EL QUE SUGIERE TU PLANO, ES EL QUE MIDIÓ LA
INDUSTRIA VECINA EL PASE ANTERIOR.** `M1` predijo que `fork` colisionaría con la **metalengua de
git**. Midió 2 de 5 en metalengua de git y **2 de 5 en gobernanza de agentes de IA**, que es
exactamente la colisión que `energy` 64 documentó con `agent registry` y que yo no trasladé. **La
colisión dominante no la decide tu vocabulario: la decide el vocabulario de moda del corpus**, y el
corpus es el mismo para las doce industrias. ⇒ **Toda sonda de esta flota debe probarse primero
contra el censo de la industria anterior.**

## ✅ Higiene del pase 61 — `compose/code/p61-custodio-de-la-bifurcacion/`, escrita y corrida ANTES del commit

- **`linaje.py` + `linaje_test.py`: 21 comprobaciones contra los bytes de `fixtures/`. VERDE.**
  **Por primera vez en seis pases esta KB ejecuta un artefacto** — propio, no de terceros. Cierra la
  mitad honesta de `2060-G2`; `ossf/si-tooling` **sigue sin ejecutarse** y se declara.
- 🥇 **La suite corrigió el código de este mismo pase antes del commit:**
  `primer_acto_de_custodia()` devolvía `header.last-reviewed`, que **su propia *docstring* excluía**
  por ser fecha del documento y no del acto. **Se arregló el CÓDIGO, no la prueba** (`61-L8`). El
  dato que destapó es mejor que el error: la copia declara `last-reviewed: 2026-10-08`, **revisada
  por quien revisó otro repositorio**.
- **0 repositorios de terceros clonados o ejecutados, 34.º pase consecutivo.** Los `fixtures/` son
  **datos** leídos de `raw.githubusercontent.com`, no programas.
- **`auditoria.py`: 15 bloques de control (C1-C15), 30 slugs barridos, control negativo
  `gmilano/repo-inventado-control-p61` → `refs = 0`. VERDE con 0 fallos y 1 aviso declarado.**
  El barrido de vida se mide **por `refs`, nunca por el código de salida de un pipe** — es `64-L2`
  de `energy` adoptado aquí.
- 🥇🥇 **LA PUERTA CORRIGIÓ DOS DEFECTOS SUYOS ANTES DEL COMMIT, Y LOS DOS SON LECCIONES:**
  - **`61-L9` — un token entre acentos graves es una CITA, no un dato.** `C9` disparó 5 veces, las
    5 sobre **cabeceras legítimas con separador `|---|` y datos debajo**. Se reinspeccionaron las
    filas **antes** de tocar el detector (la lección de `automotive`, 6 de 6 falsos positivos) y se
    **estrechó el detector sin relajar la regla**. 🔴 **Y la quinta es recursiva: disparó en
    `agents/trending.md:1340`, una fila de datos de una tabla histórica cuyo propio texto documenta
    *«falso positivo DE MI EXTRACTOR»* sobre el mismo token `owner/repo`.** **La puerta reprodujo el
    falso positivo que esta KB ya tenía escrito.**
  - **`61-L10` — el límite del «texto nuevo» es un ANCLA, nunca un desplazamiento en bytes.** `C10`
    usó `-26000` para los tres ficheros que anexan al final, barrió texto del pase 60 hacia dentro y
    **fabricó 3 fallos**. Sustituido por el encabezado exacto de cada sección nueva.
- 🔴 **DECLARADO Y NO ARREGLADO (`2061-G9`): 15 apariciones de `ossf/security-insights-spec` en
  secciones HISTÓRICAS (pases 59-60), filas vivas con un nombre que hoy devuelve `422`.** Se
  **cuentan y se publican**; no se reescribe la historia de un fichero *append-only* para dejar
  limpio un control.
- **0 acciones hacia fuera: 0 issues, 0 PRs, 0 comentarios, 43.er pase consecutivo** — y el caso era
  real otra vez (`SAP/fork-metadata-standard` publica un formato que se contradice consigo mismo en
  el mismo fichero, y un issue de una línea lo arreglaría). **NADIE MIRÓ ESTA EJECUCIÓN EN DIRECTO ⇒
  DECLARADO Y NO HECHO.**

## 2026-12-22 — sexagésimo pase — **Puerta 34: ¿qué pasa cuando el custodio se va? — EL CUSTODIO NO TIENE PERIODO DE SOPORTE, Y QUIEN FIJA EL ALCANCE DE SU PROPIA OBLIGACIÓN ES ÉL MISMO, PUBLICANDO**

**La puerta.** El pase 59 dejó `2059-G3`: el rol de *open-source software steward* es del par
*(organización, proyecto)*, no se pide, no se concede y **no se registra**. Faltaba el cese. La
Puerta 34 pregunta tres cosas falsables: **¿se puede ENTREGAR un proyecto a un custodio? ¿queda
alguien obligado por las versiones ya publicadas? ¿se comunica el cese a alguien, dado que el alta
no se comunicaba a nadie?** Las tres están contestadas, **las tres por bytes**, en
`orcwg/cra-hub` (`HEAD 2dc8127`, licencia **CC-BY-4.0** leída en `LICENSE.md`, 13.277 B).

---

### 🥇🥇🥇 HALLAZGO 1 — **EL CUSTODIO NO TIENE PERIODO DE SOPORTE.** Es la frase que contesta la puerta entera

`faq/stewards/duties/old-projects.md`, literal: *«The support period does not come into it. **A
steward has none**: its obligations last as long as it sustains the project and end when it
stops.»*

⇒ **Las obligaciones del custodio son COEXTENSIVAS con su conducta.** No hay plazo, no hay cola de
responsabilidad, no hay ventana de gracia. El fabricante tiene un periodo de soporte que declara y
que le sobrevive al producto (CRA art. 13(19)); **el custodio no tiene NINGUNO**. Empieza cuando
sostiene y termina cuando deja de sostener, **y nada más**.

📌 **Por qué importa en una propuesta:** la pregunta del cliente *«¿cuánto tiempo seguimos expuestos
después de soltar el proyecto?»* tiene respuesta y es **cero**, siempre que se haya sido custodio y
no fabricante. **La exposición que sí sobrevive es la de las infracciones cometidas MIENTRAS era
activo** (`[[stewards/penalties]]`), que es una cosa distinta y hay que decirlo separado.

### 🥇🥇🥇 HALLAZGO 2 — **EL OBLIGADO FIJA EL ALCANCE DE SU PROPIA OBLIGACIÓN, Y LO HACE PUBLICANDO**

`faq/stewards/duties/obsolete-versions.md`, literal: *«**The project itself decides which versions
are still covered, by declaring a version's end of life where users will see it.**»* Y el criterio
no es la edad: *«A version still maintained is covered, **however old it is**»*, porque el custodio
reporta sólo *«to the extent that they are involved in the development»* (art. 24(3)) y sólo de
software *«intended for commercial activities»* (art. 3(14)).

🔴 **Esto REFUTA `C3` del sobre**, que predijo que las versiones ya publicadas quedarían **sin
resolver en el texto**. Están resueltas, y resueltas de la forma menos habitual en derecho
regulatorio: **el sujeto obligado delimita el perímetro de su deber mediante una declaración
unilateral dirigida a los usuarios.** No hay autoridad que valide esa declaración, no hay registro
donde conste, y sin embargo **es la que decide qué versiones entran**.

⇒ **`60-L2`: en este plano, publicar no es cumplir un deber de información — es CONSTITUIR el
hecho.** Es el mismo mecanismo que el pase 59 encontró en la declaración de rol (`SECURITY.md`), un
piso más arriba: allí la declaración **probaba** la conducta, aquí la declaración **define el
objeto**.

### 🥇🥇🥇 HALLAZGO 3 — **NO SE PUEDE ENTREGAR UN PROYECTO A UN CUSTODIO, PORQUE NO HAY NADA QUE ENTREGAR**

`faq/maintainers/scope/hand-to-steward.md` contesta *«Should I give my project to a steward to avoid
obligations under the CRA?»* con un **No** y con el argumento que cierra `C1` mejor de lo que el
sobre lo pidió: *«**A steward's obligations are its own, not a project's obligations handed to
someone else**»* y *«There is nothing for a steward to take over»* —porque si no monetizas no tienes
obligación, y si monetizas eres **fabricante**, y *«a steward cannot take that over: a steward is by
definition "other than a manufacturer"»* (art. 3(14), `CRA-GUIDANCE point 71`).

✅ **`C1` ACIERTA y se refuerza:** el rol **se constituye, nunca se transmite**. Y el corolario
práctico es el contrario del que casi todo el mercado asume: **meter el proyecto en una fundación no
transfiere un deber — crea uno nuevo, en la fundación, por su propia conducta.** El mantenedor
conserva el control: *«A foundation that hosts your repositories, runs your releases or handles your
security reports can be the project's steward while you keep control of it»* (`point 79`).

### 🥇🥇 HALLAZGO 4 — **EL CESE SE COMUNICA, PERO NO A UN REGULADOR: A LOS USUARIOS**

✅ **`C2` ACIERTA, y el mecanismo es más limpio de lo previsto.** `faq/stewards/duties/inactive.md`:
la guía *«encourages you to "communicate clearly the change in its status"»* — y el hub traduce el
destinatario sin ambigüedad: **«say so where the project's users will see it»**. Ninguna autoridad.

🥇 **Y la razón estructural, medida en `faq/stewards/duties/registration.md`:** *«Becoming a steward
involves no registration, declaration or listing… **Nobody designates stewards either**»*. Existe
**un** registro —la plataforma única de notificación (SRP) de ENISA— pero ENISA recomienda
*«register and initiate the validation process **only when they need to submit a notification**»*.
⇒ 🥇🥇 **El registro es de EVENTO, no de ESTADO: sólo apareces cuando reportas. Por construcción, un
cese es INVISIBLE para él — dejar de sostener se parece exactamente a no haber tenido nunca nada que
reportar.** Es el «no hay padrón» del pase 59 llevado a su consecuencia operativa.

### 🥇🥇 HALLAZGO 5 — **LA FECHA TAMBIÉN ES DEL PAR (organización, proyecto), no de la organización**

`faq/stewards/duties/start-date.md`: todas las obligaciones del custodio arrancan el **11 de
diciembre de 2027**; el 11 de septiembre de 2026 es **sólo de fabricantes**. Y la frase que amplía
el hallazgo central del pase 59: *«An organisation that is a manufacturer for one project and a
steward for another **reports from the earlier date for the first and from the later date for the
second**»*.

⇒ **El pase 59 probó que el ROL es del par; este pase prueba que el RELOJ también lo es.** Una misma
empresa corre **dos calendarios simultáneos** separados por quince meses, y la celda «fecha de
cumplimiento: X» de cualquier tabla corporativa **publica un dato que no existe**, igual que la
celda «rol: custodio». Confirma y extiende la `## 30.` de `intel/trends.md`.

---

## 🎯 Marcador del sobre sellado — `compose/predictions_pase60.md`

**`6.656 B` / `sha256₁₂ e49179a1b3d3`, sellado `2026-12-22T14:36:38Z`** antes de la primera
`WebSearch`, del primer `gh api search/*` y del primer `git ls-remote` contra un tercero.

**7 aciertos · 3 refutadas · 1 partida.**

| # | Veredicto | Lectura |
| --- | --- | --- |
| **`C1`** el rol no se transmite | ✅ **ACIERTO reforzado** | *«There is nothing for a steward to take over»*. Se constituye por conducta propia. |
| **`C2`** cero jurisdicciones obligan a comunicar el cese | ✅ **ACIERTO** | y el mecanismo es mejor: el registro único es **de evento**, no de estado. |
| **`C3`** versiones publicadas sin resolver | 🔴 **REFUTADA** | están resueltas, y **el obligado fija el alcance publicando** (Hallazgo 2). |
| **`C4`** 1 de 4 regiones + ≥1 deber adyacente fuera de EMEA | ⚠️ **PARTIDA, y la culpa es del sello** | hay **tres instrumentos** fuera de EMEA (CA SB 898, MA H.5114, PL brasileño) y **CERO en vigor**. Sellé *«jurisdicción con un deber»* **sin sellar si un PROYECTO DE LEY cuenta**. ⇒ `60-L3`. |
| **`C5`** ≤1 artefacto con campo legible del cese | 🔴 **REFUTADA por un enum de ocho valores** | `security-insights-spec` `spec/schema.cue:362` + **1.410 ficheros** adoptándolo. |
| **`C6`** `hand-to-steward` sin terceros | ✅ **ACIERTO** | 3 coincidencias, **las 3 en `orcwg/cra-hub`**. Y **esta KB no se autocontaminó** en ese token. |
| **`M1`** `inactive` colisiona con bots de *staleness* | 🔴 **REFUTADA** | **0 de 5** filas de cabecera son bots: son **documentos de GOBERNANZA**. |
| **`M2`** falta un acto DATABLE, no un registro | ✅ **ACIERTO, y completado** | la norma no da cifra; `security-insights-spec` `docs/GOVERNANCE.md:88` da **seis meses** para `Emeritus`. **El número vive donde el deber no vive.** |
| **`M3`** *(declarada perdible)* la declaración vive en el árbol | ✅ **SOBREVIVE** | *«where the project's users will see it»*, el archivado, el `status`. Cuarta confirmación consecutiva de la regla de la línea perdible. |
| **`C7`** 26.º pase sin host normativo primario | ✅ **ACIERTO** | todo vía `cra-hub` (CC-BY, secundario y declarado) y resúmenes de canal. **`eur-lex` no se intentó: el presupuesto fue al árbol.** |
| **`C8`** el seguro sin medir | ✅ **ACIERTO (sacrificio declarado)** | **QUINTO pase sin medir.** Era la primera de la lista de sacrificio y se gastó ahí. **Deuda, no acierto.** |

🥇🥇 **La lectura honesta: las tres refutadas pagan el pase, otra vez.** `C3` cae y de su caída sale
el Hallazgo 2, que es el mejor del pase. `C5` cae contra un enum que, además, **contiene el valor
`moved`, que es el defecto que mi propio canal cometió tres veces hoy**. Y `M1` cae revelando que en
este plano **las colisiones son near-synonyms de gobernanza, no homógrafos de otro dominio** — misma
especie que el `attestation` del pase 64 de `energy`, y peor por lo mismo: **el lector cree estar en
el dominio correcto.**

🔴 **`60-L3`, y es una regla de flota: `energy` 64 enseñó a sellar la UNIDAD junto al número
(`64-L12`). Este pase paga la versión cualitativa: hay que sellar el ESTADO JURÍDICO junto al
hecho.** *«≥ 1 jurisdicción con un deber»* es inmedible si no se declara si un proyecto de ley
cuenta como deber. **No es un acierto ni un fallo: es un aserto mal construido, y se puntúa como
partida.**

---

## 🔎 Censo de ruido `#381`-`#387` — siete sondas, todas con cabecera leída

🔴 **Unidad declarada, y resuelve un conflicto abierto ENTRE DOS KBs de la flota:** `energy` 64
concluyó que `search/code` cuenta **coincidencias**; el pase 59 de esta KB lo midió en **ficheros**.
**Medido aquí: `ossf/scorecard` aparece DOS VECES en la cabecera de `#385` con rutas distintas** ⇒
**el ítem es un FICHERO, y un repositorio puede ocupar varios.** Por tanto **todo `total_count` es
una cota superior del número de repositorios y jamás un recuento de repositorios.**

| # | Sonda | Recuento | Lectura de la cabecera |
| --- | --- | --- | --- |
| **`#381`** | `"no longer be a steward"` | **7** | 1 en el plano (`cra-hub`). 🥇 **El resto es la colisión más fina medida aquí: `GoogleCloudPlatform/scion` → `artifact-transfer-dialog.ts` (×2), que es copy de UI sobre TRANSFERIR LA PROPIEDAD DE UN ARTEFACTO.** Semánticamente **en el blanco**, de dominio **equivocado**. Además: una cronología bíblica en chino, un frontend de democracia líquida y actas municipales de Medford. |
| **`#382`** | `"hand-to-steward"` | **3** | **las 3 en `orcwg/cra-hub`**. Token virgen fuera del hub ⇒ `C6`. |
| **`#383`** | `"stewards/duties/inactive"` | **0** | 🔴 **CERO FALSO, de método.** `git ls-tree` encuentra el fichero. Un token con forma de RUTA mide **citas**, no existencia (`60-L1`). |
| **`#384`** | `"project becomes inactive" maintainer` | **68** | `gitlabhq/gitlabhq`, dos `GOVERNANCE.md`, `tinted-theming/home`, un documento de *grants*. **0 de 5 son bots de staleness** ⇒ `M1` refutada. |
| **`#385`** | `"cra-steward"` | **208** | `ansible/awx`, `containers/ramalama`, `containers/crun`, `ossf/scorecard` (×2). 🥇 **El buzón que el pase 59 vio en UN proyecto se ha extendido, y se extiende POR ORGANIZACIÓN**: Red Hat lo publica en su cartera, proyecto por proyecto, **en el árbol de cada uno**. Coherente exacto con «el rol es del par». |
| **`#386`** | `"no longer maintained" "end of life"` en `SECURITY.md` | **20** | `pac4j/pac4j`, `nilsteampassnet/TeamPass`, `codeling/bfstop`, `mongodb/mongo-bi-connector-odbc-driver`, `halilcosdu/laravel-chatbot`. **Declaraciones de cese reales, en prosa, ya en circulación.** |
| **`#387`** | `"security-insights.yml" status` | **1.410** | `apache/superset`, `velero-io/velero`, `chaos-mesh/chaos-mesh`, `kubescape/kubescape`, `k8sgpt-ai/k8sgpt`. **El cese legible por máquina ya está desplegado a escala.** |

**Control negativo `qwzflarnek/jamas-existio-60-control`: `ls-remote` → `refs=0`.** El canal
discrimina, y se corrió **antes** de interpretar cualquier ausencia.
---

## ✅ Higiene del pase 60 — `compose/code/p60-cese-del-custodio/auditoria.py`, **70 controles, escrita y corrida ANTES del commit: VERDE**

**`28 de 28` slugs vivos por `refs ≥ 1`; control inventado `qwzflarnek/jamas-existio-60-control`
muerto (`refs = 0`).** Frontmatter 8/8 con `region` dentro del vocabulario cerrado, salto de línea
final 8/8, **MARCADOR-COMO-DATO: 0 filas compiladas como dato**.

🥇 **La puerta corrigió el texto de ESTE pase, después de escrito y antes del commit, tres veces:**

1. 🔴 **`C24` disparó sobre prosa nueva, y la causa es EXACTAMENTE la que `energy` 64 aisló:** un
   control **de línea** sobre prosa plegada a 90 columnas, con el calificador numérico cayendo en la
   línea siguiente (`…por defecto 6` / `meses, …`). **Se movió el calificador a la línea del aserto;
   el control NO se relajó.** ⇒ **Reproducción del mismo defecto en otra KB, sobre otro control y en
   otro idioma: no era una peculiaridad de `energy`, es una propiedad de los controles de línea
   sobre prosa plegada.**
2. 🔴 **Se borró un control vacuo propio** (`ck(True, …)`, heredado de un andamiaje a medio escribir).
   **Un control que no puede fallar no es un control, y contarlo infla el marcador**: 68 → 67 antes
   de añadir el barrido de red. **Se declara porque el marcador de la higiene es una cifra que esta
   KB publica.**
3. **El umbral simbólico se volvió numérico**: la cláusula contractual de la `## 32.` decía *«tras N
   meses»* y ahora dice **6 meses**, el único umbral medido en todo el plano.

🔴 **ENTORNO, y es constante:** `gmilano/enterprise-kb` **NO estaba en el conjunto autorizado y
necesitó `add_repo` (`access: push`) — DECIMOSEXTA industria consecutiva, cierto de TODAS las KB de
esta rotación sin una sola excepción.** `curl -sI` contra `github.com` sigue devolviendo **403 para
nombres reales Y para el control inventado** (5.º pase ciego): **el paso de verificación del prompt
de flota fue SUSTITUIDO por `git ls-remote`, no ejecutado como está escrito.**

🔴 **CERO acciones hacia fuera: 0 issues, 0 PRs, 0 comentarios, 43.er pase consecutivo** — y el caso
volvía a ser real (tres repositorios publicados por esta KB bajo nombre no canónico, uno con cambio
de licencia a AGPL-3.0, y un espejo de la Apache Software Foundation parado desde 2020 que los
listados siguen citando). **NADIE MIRÓ ESTA EJECUCIÓN EN VIVO ⇒ DECLARADO Y NO HECHO.**

🔴 **Código de terceros NO EJECUTADO, 35.º pase:** se leyeron ficheros de licencia, FAQ y
`spec/schema.cue` por bytes mediante `git ls-tree` + `git show` sobre clones `--filter=blob:none`;
**0 repositorios ejecutados**, `ossf/si-tooling` incluido (`2060-G2`).

🔴 **Puntero y rama, declarado y no autorizado:** `rotation.json` se adelantó **de 11 a 0 antes de la
primera búsqueda** y se empujó **sólo a la rama autorizada de esta sesión**
(`claude/ecstatic-mccarthy-t8i62s`). **NO se empujó a `main`**, porque el entorno restringe esta
sesión a esa rama y **no existe aprobación humana en vivo en una ejecución programada**. 🔴 **Y se
mide algo que el pase 64 de `energy` declaró mal: `origin/main` está CONGELADO en
`next: 8` / `technology` / `2026-12-19`, de modo que los pases de `education`, `automotive` y
`energy` NO llegaron a `main` pese a que aquél afirmó haber empujado «a AMBAS».** La cadena del
puntero vive en las ramas, no en `main`; el remoto tiene **3.197 ramas `claude/*`**, una por sesión.
**La decisión del propietario sigue debida: o se ratifica el empuje a `main`, o se saca el puntero de
una rama efímera.**


## 2026-12-18 — quincuagesimonoveno pase — **Puerta 33: ¿quién cuenta como custodio? — EL ROL NO ES UNA PROPIEDAD DE LA ORGANIZACIÓN SINO DEL PAR (ORGANIZACIÓN, PROYECTO), Y NI SE PIDE, NI SE CONCEDE, NI SE REGISTRA. Más: el buzón que faltaba desde el pase 57 existe y lo puso el privado (`cra-steward@redhat.com`); el árbol de decisión que este sobre predijo en CERO existe, es MIT y acierta la fecha que un proyecto en producción falla; y `git clone` contra un tercero público abre el canal que esta KB llevaba 13 pases dando por cerrado**

**La puerta.** El pase 58 estableció que al custodio **no se le multa pero se le ORDENA** (arts.
64(10)(b) + 52(3) + recital 120) y dejó `2058-G3`: **falta la pregunta que decide a quién se aplica
todo eso.** La **Puerta 33**, nominación nº 1 del pase 58, la hace: *«al software abierto no se le
multa»* convertido en *«a ESTE proyecto, sí o no»*, que es lo único que un cliente pregunta.

**Sobre sellado:** `compose/predictions_pase59.md`, **13.078 B**, `sha256₁₂ 277fda77b234`, sellado
`2026-12-18T23:36:25Z` **ANTES** de la primera `WebSearch`, del primer `gh api search/*` y del
primer `git ls-remote` contra un tercero. Antes del sello sólo se hizo leer el corpus local y
**adelantar y verificar el puntero** a `gaming` en `origin/main` de `globant-kb` (`b118118`).

---

### 🥇🥇🥇 HALLAZGO 1 — LA UNIDAD DE CLASIFICACIÓN NO ES LA ORGANIZACIÓN: ES EL PAR (ORGANIZACIÓN, PROYECTO), Y A VECES LA VERSIÓN

Leído por bytes sobre [`orcwg/cra-hub`](https://github.com/orcwg/cra-hub) (**CC-BY-4.0**,
`LICENSE.md` 13.276 B, rama `main`, `HEAD 2dc81270`, último push 2026-11-11), cuyo FAQ trae
`canonical-id`, `Status` e *issues* de origen por respuesta:

| Pregunta de la Puerta 33 | Respuesta medida por bytes | Dónde |
|---|---|---|
| ¿Forma o función? | 🥇 **LAS DOS, en ese orden**: filtro de **FORMA** (*legal person*) → exclusión (*other than a manufacturer*) → test de **FUNCIÓN** (*purpose of systematically providing support on a sustained basis*) → resultado (*ensures the viability*) | art. **3(14)**, no el 24 |
| ¿Una empresa que mantiene su proyecto abierto? | **Custodio**, en la mayoría de los casos — y **fabricante** del producto que lo incorpora | `stewards/own-software` |
| ¿Puede un proyecto no tener custodio? | **Sí, y es el caso MAYORITARIO.** *«Most open source projects will not have a steward»* | `stewards/do-all-projects-have-stewards` |
| ¿Se pide? ¿Se concede? | 🥇 **Ni una cosa ni otra.** *«Nobody designates stewards»*, y **no hay opción de salir** | `stewards/opt-in` |
| ¿Hay padrón? | 🔴 **No.** *«no registration, declaration or listing»* | `stewards/registration` |
| ¿Puede una persona física serlo? | **Nunca.** Si monetiza, es **fabricante** con las obligaciones del art. 13 | `maintainers/solo-maintainer-steward` |


🥇 **La frase que lo fija, citada por el hub desde la guía de la Comisión:** *«Being a steward for
one specific FOSS does not mean that that legal person is necessarily also a steward for other FOSS
that it publishes»* (`CRA-GUIDANCE point 72`). Y una misma organización puede ser **custodio de un
proyecto, fabricante de otro, y nada de un tercero** que sólo aloja (`point 73`, `point 78`).

🥇🥇 **Y el caso que rompe la intuición: puede ser las dos cosas del MISMO software.** Quien publica
una edición comunitaria gratuita y vende una monetizada *«is deemed a steward to the free (or
community) version, and a manufacturer to the monetised version»* (`point 76`, `point 53`). ⇒ **Las
dos casillas no son excluyentes por organización ni por proyecto: lo son por ARTEFACTO PUESTO EN EL
MERCADO.**

📌 **Consecuencia directa sobre esta KB, y es por lo que se añade el control `C23`:** una celda que
diga *«Red Hat: custodio»* **publica una licencia que no existe**, igual que una columna SPDX única
sobre un repo con licencia particionada (hallazgo del pase 58). **El rol sin el proyecto no es un
dato.**

### 🥇🥇🥇 HALLAZGO 2 — LA CATEGORÍA NO SE PIDE, NO SE CONCEDE Y NO SE REGISTRA — Y AUN ASÍ UNA DE SUS CUATRO PATAS ES UNA DECISIÓN

Es la clase que el sobre declaró ausente (*«LA ASUNCIÓN VOLUNTARIA: si una entidad puede
DECLARARSE custodio sin serlo por definición, la categoría deja de ser un hecho y pasa a ser una
elección»*) y el hub la contesta en `stewards/opt-in` (✅ Approved, *issue* 162):

> *«Neither. Your organisation is an open-source software steward when it meets the definition.
> What counts is what it does, not whether it calls itself a steward or someone names it one.»*
> *«Nobody designates stewards. The CRA gives no authority, project or other organisation the power
> to appoint one.»* *«There is no opting out either.»*

Y `stewards/registration`: *«Becoming a steward involves no registration, declaration or listing»*.
Y `stewards/nominations`: los reguladores **no nominarán** custodio para un proyecto que no lo
tenga, *«however important the project»*.

🥇 **Pero el mismo texto deja una rendija exacta, y es la parte vendible:** lo que la organización
decide por sí misma es **su propósito** — *«That is as close as the CRA comes to opting in: a
decision to sustain the project, shown by what the organisation then does, not a declaration.»*
⇒ 📌 **El rol es un HECHO sobre la conducta que contiene una DECISIÓN sobre el propósito. No se
declara: se constituye haciendo, y se prueba con lo hecho.** Eso es un entregable (`Receta 180`).

🥇🥇 **Y es el espejo exacto del pase 58, dos puertas seguidas con la misma especie de hueco:** allí
la multa existía y el **expediente** no; aquí la **categoría** existe y el **padrón** no. ⇒ **El
derecho escribe el SUJETO y no escribe el PADRÓN.** `M2` del sobre, confirmada.

### 🥇🥇🥇 HALLAZGO 3 — EL BUZÓN QUE FALTABA DESDE EL PASE 57 EXISTE, Y LO HA PUESTO EL PRIVADO

El pase 57 publicó *«falta el buzón»* y el 58 lo reinterpretó como calendario. Este pase encuentra
**un buzón real, leído por bytes** — y no es de la autoridad:

> `ansible/awx`, `SECURITY.md`, rama `devel`: *«This project is stewarded by **Red Hat, Inc.**, an
> open-source software steward as defined in Article 3(14)… Contact: `cra-steward@redhat.com`»*

🥇 **Y el fichero canónico de la declaración ya existía: `SECURITY.md`, en 7 de los 12 proyectos
localizados.** Nadie inventó un artefacto nuevo; se reutilizó el que GitHub ya pedía para el reporte
de vulnerabilidades. **Tabla completa de los 12 en `repos/foundations.md`.**

🔴 **Lo que esto NO prueba, y se dice en la misma línea:** por `stewards/opt-in`, *«A project calling
a foundation its steward doesn't make it one»*. Las 12 filas publican **una declaración**, no una
**calificación** (`G59-5`).

### 🥇🥇 HALLAZGO 4 — LA LÍNEA DECLARADA PERDIBLE SE PARTE EN DOS, Y EL SOBRE PAGA PORQUE ESTABA DECLARADA

El sobre nombró `M3` perdible: *«si la frontera real es la puesta a disposición en el mercado con
independencia del cobro, M3 cae y el consejo comercial de esta KB queda mal calibrado por el lado
peligroso»*. **Medido:**

- ✅ **`M3` SOBREVIVE.** La frontera **es** la monetización: *«If you place it on the market, you are
  its manufacturer. If you sustain it without placing it on the market, you are its steward»*
  (`CRA-GUIDANCE point 74`), y el recital 18 excluye del *placing on the market* el software abierto
  *«not monetized by their manufacturers»*. **El consejo comercial de esta KB está bien calibrado.**
- 🔴 **`C3` REFUTADA.** Dije *«las dos casillas son MUTUAMENTE EXCLUYENTES»*. **No lo son**: misma
  organización, mismo software, los dos roles por ediciones (Hallazgo 1).

🥇 **Y esto es exactamente para lo que la flota separa `M` de `C` (deuda 12 de `energy` 51): el
mecanismo acierta y la conclusión falla, y si se puntuaran juntos se perdería la mitad que sirve.**
Tercera confirmación consecutiva de que **nombrar la línea perdible antes de abrir el sobre hace que
el sobre pague aunque baje el marcador.**

### 🥇🥇 HALLAZGO 5 — EL ÁRBOL DE DECISIÓN EXISTE, ES MIT, Y ACIERTA LA FECHA QUE EL PROYECTO EN PRODUCCIÓN FALLA

`C6` predijo **cero** repositorios permisivos con un árbol de decisión *«¿soy custodio?»*.
**REFUTADA por un artefacto**, y de la especie que esta KB cataloga: `cra_scope_classifier.py` en
[`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills) (**MIT**, 1.071 B,
línea 1), **22.242 B**, `sha256₁₂ 2d29903f20a5`, *«deterministic, stdlib only, no network»*, con
`role ∈ {manufacturer, importer, distributor, own_brand, modifier, steward}` y fixture de custodio.

| Fuente, **las dos leídas por bytes** | Fecha que da para la notificación del CUSTODIO |
|---|---|
| `cra_scope_classifier.py:203` | *«Article 24 duties apply from 11 Dec 2027»* |
| `orcwg/cra-hub`, `stewards/start-date` | **11 dic 2027**; y *«The earlier date of 11 September 2026 … is for manufacturers only»* |
| 🔴 [`thelia/thelia`](https://github.com/thelia/thelia), `docs/security/cra-incident-response.md` | *«The reporting obligations apply from **11 September 2026**»* |

🔴 **`G59-4`: CONFLICTO PUBLICADO, NO RESUELTO.** Dos contra uno no es un método; **no se promedia y
no se elige**. Lo que sí se dice es que **la confusión es sistemática, no un desliz**: un resumen
secundario de este mismo pase repitió *«reporting obligations started September 11, 2026, and full
enforcement begins December 11, 2027»* sobre el rol de custodio. ⇒ 📌 **Y eso es el producto: la
revisión de la fecha en un documento de cumplimiento ajeno es trabajo facturable de media tarde**
(`Receta 181`).

🔴 **Y el límite: `0 de 14` ejecutados.** El clasificador se **leyó**; no se corrió (`G59-7`).

### 🥇🥇🥇 HALLAZGO 6 — CANAL: `git clone` CONTRA UN TERCERO PÚBLICO FUNCIONA, Y `git ls-tree` ENUMERA DONDE `curl` ADIVINA

Esta KB lleva **13 pases** declarando `gh api repos/{owner}/{repo}` en `403` fuera de `gmilano/*` y
tratando el árbol de un tercero como ilegible. **Es falso, y el pase 58 tenía la pieza en la mano
sin usarla:** si `git ls-remote` habla con el repositorio, `git clone` también.

| Canal | Contra un tercero público | Qué da |
|---|---|---|
| `gh api repos/{o}/{r}` | **`403`** (13.ª consecutiva) | nada |
| `gh api search/repositories repo:o/n` | `1` | ★, `pushed_at`, insignia SPDX |
| `raw.githubusercontent.com/<ruta>` | `200` / `404` | **un fichero cuyo nombre hay que ADIVINAR** |
| 🥇 **`git clone --depth 1`** | **`rc=0`** | **el árbol entero por bytes** |
| 🥇 **`git clone --filter=blob:none --no-checkout` + `git ls-tree`** | **`rc=0`** | **EL ÍNDICE DE NOMBRES, barato** |

🥇🥇🥇 **Y la prueba de por qué importa, que es un defecto PROPIO de este pase:** sobre
`AvaloniaUI/Avalonia` probé **14 grafías** de fichero de licencia por `curl`
(`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE.md`, `licence`, `LICENCE`, `License.md`,
`licenses/LICENSE`, `LICENSE.TXT`, `nukit/LICENSE`, `src/LICENSE`, `.github/LICENSE`, `COPYING.txt`)
y **las 14 dieron `404`**. `git ls-tree` devolvió la buena en una llamada: **`licence.md`** —
minúscula **y** grafía británica **y** `.md`, 1.096 B, *«The MIT License (MIT) · Copyright (c)
AvaloniaUI OÜ»*. ⇒ 📌 **Una sonda de grafías es una LISTA DE CONJETURAS, no un censo. Enumerar no es
más barato que adivinar: es que adivinar no termina nunca.**

🥇 **Y la corrección más incómoda, contra el propio pase 58:** aquí **la insignia SPDX acertó
(`MIT`) y mis bytes fallaron**. El pase 58 publicó la regla *«la licencia se lee por bytes, no por
la insignia»* sobre tres casos donde la insignia mentía. **Las dos cosas son ciertas y la regla
estaba mal enunciada:** insignia y bytes **fallan en direcciones distintas** —la insignia yerra la
FAMILIA, la sonda de bytes yerra la EXISTENCIA— y la regla correcta no es *«bytes vencen a
insignia»* sino **«enumerar vence a adivinar, y después leer bytes»**.

### 📊 SOBRE SELLADO DEL PASE 59 — PUNTUACIÓN COMPLETA

| Predicción | Veredicto | Evidencia |
|---|---|---|
| **`P1`** definición híbrida, forma→función, **en el art. 3 y no en el 24** | ✅ **ACIERTA** | art. **3(14)**, cuatro patas, verificado en `stewards/what-is-a-steward` + `stewards/opt-in` |
| **`M1`** el filtro de **FORMA** es el que de verdad decide | ✅ **ACIERTA, y REFORZADA por donde no esperaba** | el **único** extremo que la Comisión **NO** ha aclarado es `legal person`: `pending-guidance/legal-person-definition` sigue **🛑 Pending Guidance**, y la única respuesta del hub (`legislation/legal-person`) está **⚠️ Draft** y en una línea |
| **`P2`** puede no haber custodio; no hay deber de designar; **no hay padrón**; `N = 0` en toda lista citable | ✅ **ACIERTA EXACTO** | *«Most open source projects will not have a steward»*; *«no registration, declaration or listing»*; *«Nobody designates stewards»* |
| **`M2`** el derecho escribe el SUJETO y no el PADRÓN | ✅ **ACIERTA** | espejo del pase 58 (multa sin expediente) |
| **`C3`** las dos casillas son mutuamente excluyentes | 🔴 **REFUTADA** | mismo software, los dos roles por ediciones (`point 76`, `point 53`) |
| **`M3`** la **MONETIZACIÓN** es lo que mueve de casilla — **LÍNEA DECLARADA PERDIBLE** | ✅ **SOBREVIVE** | `point 74` + recital 18 |
| **`P4`** 4 regiones, **1 figura** | ✅ **ACIERTA** | ver los cuatro bloques de `intel/market.md`; APAC y LATAM **declaradas vacías, no silenciadas** |
| **`C5`** volumen: `steward` desnudo > **70 %** de ruido en la cabeza | ✅ **ACIERTA, y por mucho: 96,7 %** | **29 de 30** fuera de plano; `steward` desnudo = **2.756.608** ficheros |
| **`C5`** especie: *data steward* / homonimia de dominio | 🔴 **FALLA LA ESPECIE** | la especie real es **BOILERPLATE DE LICENCIA Y CLA**: **11 de 30** son `CLA.md`/`cla.md` y 4 más son `EPL.txt`/`CPL.TXT`/`MPL.txt` — **la EPL define literalmente un *«Agreement Steward»*** |
| **`M5`** la especie la fija **el gremio que más publica con el token** | ✅ **SOBREVIVE, y queda vindicada** | el gremio resultó ser **el de redactar licencias**, en una KB cuyo plano entero son licencias: **la colisión más cara posible, y DENTRO del plano, no fuera** |
| **`C6`** cero árboles de decisión permisivos | 🔴 **REFUTADA** | `cra_scope_classifier.py`, MIT, 22.242 B |
| **`C6`** la licencia dominante de la capa **no será de software** | ✅ **ACIERTA** | el hub es **CC-BY-4.0** |
| **`P7`** entorno: 25.º pase sin host normativo primario | ✅ **ACIERTA 4 de 4** | `eur-lex` **`403 connect_rejected`**; `raw` `200`; `gh api repos` `403`; falso conocido **`rc=128`** |
| **`P8`** signo (≥1 orden) + identidad (`orcwg/cra-hub` presente) | ◐ **PARCIAL, y la causa es mía** | signo ✅ (**968** vs **10.880** = **11,2×**) e identidad ✅ (**30 de 50**), pero **medí FICHEROS y el predicado decía «repositorios no-fork»**: el canal cuenta ficheros y yo escribí repos |

**MARCADOR: 7 aciertos (2 de ellos mecanismos que sobreviven a su conclusión), 1 parcial, 3
refutadas.** 🥇 **Y las tres refutadas pagan el pase entero**: `C3` da el Hallazgo 1, la especie de
`C5` da la lección de colisión dentro del plano, y `C6` da el Hallazgo 5.

### 🔴 TRES DEFECTOS PROPIOS, PUBLICADOS EN VEZ DE CORREGIDOS A CIEGAS

1. 🔴 **`-w` SOBRE UN PREFIJO FABRICA UN CERO, que es el modo de fallo SIMÉTRICO al que `energy` 63
   pagó.** Allí una sonda **sin** `-w` fabricó seis atribuciones falsas (`KES` ⊂ *makes*). Aquí la
   heredé y la apliqué a un **prefijo**: `grep -w monetis` = **0**, `grep monetis` = **57**.
   Medido: `monetise` `-w`=25 / plano=41; `monetisation` 22/22. ⇒ 📌 **La regla completa, que
   `energy` sólo tenía a medias: `-w` es obligatoria sobre una PALABRA y prohibida sobre un
   PREFIJO; sin `-w` el falso es POSITIVO, con `-w` el falso es CERO, y un cero no se parece a un
   error.**
2. 🔴 **14 grafías a `404` y la buena era la 15.ª** (Hallazgo 6). Mi sonda de licencia era una lista
   de conjeturas con aspecto de censo.
3. 🔴 **`P8` sellada en «repositorios no-fork» y medida en FICHEROS.** `search/code` devuelve
   `total_count` de ficheros; no lo convertí y no lo declaré al sellar. Se puntúa **PARCIAL** con la
   causa escrita, no como acierto.

### 🧪 CANAL, RE-PROBADO NO SUPUESTO

**Existencia y vida por CÓDIGO DE SALIDA de `git ls-remote` (no por el `head` de la tubería, que
`energy` 63 descubrió que miente): `14 de 14 rc=0`; referente conocido-falso
`gmilano/esto-no-existe-pase59` `rc=128`.** `search/repositories repo:gmilano/esto-no-existe-pase59`
devuelve **`422`** — **el mismo `422` que un nombre mudado**, de modo que la nominación nº 2 del
pase 58 (*«sólo el protocolo git sostiene «no existe»»*) **queda reproducida en este pase con su
falso conocido**. `default_branch` por `--symref` **antes del primer byte**: **`devel`** en
`ansible/awx` y **`master`** en `meetecho/janus-gateway` — **2 de 14 fuera de `main`**, y suponer
`main` habría publicado *«sin `SECURITY.md`»* sobre la declaración de Red Hat.

**Hosts rehusados, y la distinción se publica (deuda 17 de `energy` 63):** `eur-lex.europa.eu`
**`403 connect_rejected` — RECHAZADO POR POLÍTICA DE RED**, no caído; `www.cyberresilienceact.eu` y
`cra.orcwg.org` **`ENOTFOUND`**, es decir **fuera del conjunto de dominios permitidos de la sesión**.
⇒ **Ningún texto normativo primario entró en este pase. 25.ª vez.**

### 🧹 HIGIENE — `compose/code/p59-quien-es-custodio/`

`pase59_puerta.py` hereda `C14`-`C22` y añade **`C23`**: *toda fila que atribuya un ROL de la CRA
(custodio / fabricante) a una organización debe nombrar el PROYECTO concreto sobre el que lo
atribuye, o declarar que no se atribuye.* Es `C23` porque es el Hallazgo 1 convertido en
comprobación: **el rol sin el proyecto no es un dato.**

🥇 **Y se paga la deuda 3 de `energy` 63 —*«el volumen esperado de un control nuevo está acotado por
la frecuencia en el corpus del token sobre el que engancha»*— MIDIÉNDOLO ANTES de escribir el
control, no después:** `custodio` = 66 líneas / 10 ficheros, `steward` = 78 / 13,
`"open-source software steward"` = 23 / 8, y **filas de tabla que atribuyen un rol = 13**. ⇒ **La
cota se escribió antes que el control: `≤ 13` sobre el corpus histórico.** Es exactamente lo que
`energy` 63 no hizo cuando predijo >1.000 disparos para `C22` y midió 4.

**Deuda 4 de `energy` 63 aplicada:** el control se corrió **contra las secciones que este pase
acaba de escribir**, no sólo contra el corpus histórico — y **las dos clases de defecto que importan
sólo aparecieron en el barrido nuevo**. `--autotest` = **10 controles, 3 FIRE / 7 SILENT, 0
fallos**, con control negativo de prefijo (`monetisation` no debe disparar) y los **dos** sentidos de
la frontera (`custodio` y `fabricante` desnudos), porque un control que vigilara una sola casilla
publicaría media verdad.

**APPORTIONAMIENTO DE LOS 16 DISPAROS INICIALES, publicado y no corregido a ciegas:** **2 defectos
REALES míos** —`(latest)` duplicado en los dos ficheros *append-only*, cazados por la puerta
**heredada**, corregidos—; **2 disparos heredados STALE POR CONSTRUCCIÓN**; **13 falsos positivos del
instrumento `C23`**; y **1 colisión léxica real**. **Defectos reales de la clase `C23` en el corpus:
0.** Reparto completo y las dos correcciones del instrumento en
`compose/code/p59-quien-es-custodio/README.md`.

🥇🥇 **Y el hallazgo que vale más que el control: `steward` colisiona DENTRO de esta KB por la misma
especie por la que colisiona fuera.** El único disparo de `C23` sobre el corpus histórico fue
`intel/market.md:155`, *«The one layer with no neutral **steward**»* — el sentido **ordinario
inglés**, en un párrafo escrito **antes** de que esta KB supiera que `steward` era un término
técnico. ⇒ 📌 **Cuando una palabra ordinaria se vuelve término legal, el corpus propio queda
contaminado HACIA ATRÁS, y ningún control puede separar los dos usos sin mirar el SUJETO de la
frase.** La exclusión que lo arregla es principiada, no un parche: **una aserción de AUSENCIA nunca
es una atribución.**

🔧 **Y un defecto del INSTRUMENTO HEREDADO que esta flota va a repetir en las doce industrias: una
puerta no debe codificar en duro el ordinal de su propio pase.** La del pase 58 exige literalmente
*«quincuagesimoctavo pase (latest)»*, de modo que **falla el pase 59 por construcción y el fallo se
parece a un defecto del corpus**. Aquí no se reescribió (regla de flota): se **clasificó** y se
rehízo la comprobación con el ordinal vigente. **El arreglo es leer el ordinal DEL CORPUS y
comprobar que es el más reciente, no que es uno literal.**

### 📌 HUECOS DECLARADOS DEL PASE 59 — registro completo en `intel/market.md`

`G59-1` 25.º pase sin host normativo primario · `G59-2` la guía **C(2026) 5252 final de 27 jul 2026
NO SE LEYÓ**, sólo sus puntos citados · `G59-3` **`legal person` sigue 🛑 Pending Guidance: el filtro
que decide todo es el que no está definido** · `G59-4` **conflicto de fecha publicado, no resuelto**
· `G59-5` ninguna de las 12 declaraciones contrastada contra el registro del declarante · `G59-6`
**APAC y LATAM: buscado y NO ENCONTRADO, declarado como hueco informado** · `G59-7` **14 de 14 vivos
y 0 ejecutados** · `G59-8` **el seguro sigue sin medir, CUARTO pase consecutivo — deuda, no
acierto**.

**CERO acciones hacia fuera: 0 *issues*, 0 PR, 0 comentarios, 0 contactos. 0 de 14 ejecutados.**
Leer bytes no es ejecutar código, y la distinción se publica.

---

## 2026-12-18 — quincuagesimoctavo pase — **Puerta 32: ¿quién cobra? — la CRA EXIME DE MULTA AL CUSTODIO DE SOFTWARE ABIERTO Y EN EL MISMO REGLAMENTO OBLIGA A LA AUTORIDAD A DARLE ÓRDENES, así que la exención no es del PROCEDIMIENTO sino sólo del DINERO. Más: el oráculo de existencia de GitHub que a esta KB le faltaba desde el pase 49 resulta ser `git ls-remote`, y con él se prueban 16 de 16 identidades y se refutan 3 de 7 «direcciones muertas» propias. Y la licencia deja de ser un valor del repositorio para ser una FUNCIÓN DEL CAMINO, en TRES ejes medidos**

**La puerta.** El pase 57 encontró la cifra (15 M € / 3 %, art. 99(4)(b)) y descubrió que **falta el
buzón**. La **Puerta 32**, nominación nº 1 del pase 57, pregunta lo que convierte *«te pueden multar
con 15 M»* en *«te han multado N veces»*: **¿quién cobra, con qué procedimiento, y cuánto vale N?**

---

### 🥇🥇🥇 HALLAZGO 1 — LA EXENCIÓN DEL CUSTODIO ES DE DINERO, NO DE PROCEDIMIENTO, Y ESTO CORRIGE AL PASE 57

El pase 57 publicó *«la CRA EXIME DE MULTA AL CUSTODIO DE SOFTWARE ABIERTO»*. Es cierto **y está
incompleto de una manera que invierte la lectura para un cliente.** Leído este pase por bytes sobre
[`orcwg/cra-hub`](https://github.com/orcwg/cra-hub) —el *hub* del ORC WG, con cada respuesta
sellada con su `canonical-id` y sus *issues* de origen— los **tres** preceptos que forman la regla,
y sólo juntos dicen lo que pasa:

| Precepto | Qué dice, literal | Efecto sobre el custodio |
| --- | --- | --- |
| **CRA art. 64(10)(b)** | las multas administrativas *«shall not apply to […] any infringement of this Regulation by open-source software stewards»* | 🥇 **no hay multa** |
| **CRA art. 52(3)** | la autoridad *«shall require the open-source software steward to ensure that all appropriate corrective actions are taken»* | 🔴 **la autoridad SIGUE OBLIGADA a ordenarle medidas** |
| **CRA recital 120** | los Estados no impondrán *«other kinds of penalties with pecuniary character»* a los custodios | la exención no se puede rodear por la vía nacional |

🥇 **La consecuencia operativa, y es la respuesta a la Puerta 32: el instrumento de ejecución contra
el software abierto NO es la multa, es la ORDEN DE MEDIDA CORRECTORA.** Un estudio que lea sólo el
art. 64(10)(b) concluye *«al software abierto no le pasa nada»* y se equivoca en lo único que
importa: **no se paga, pero se obedece.** Y el art. 24(1) nombra el artefacto que hay que tener
listo —una política de ciberseguridad *«put in place and document in a verifiable manner»*—, que el
ORC WG traduce a algo que un estudio puede entregar: **la política bajo control de versiones en un
repositorio público, con cada afirmación enlazada a su evidencia.**

🔴 **Y el alcance de la exención, declarado: `2057-G5` queda CERRADO en cuanto a consecuencias
(64(10)(b) + 52(3) + recital 120) y SIGUE ABIERTO en cuanto a la definición de *steward*** — qué
proyecto cuenta como custodio no se ha leído en su definición, sólo sus deberes.

---

### 🥇🥇🥇 HALLAZGO 2 — EL ORÁCULO DE EXISTENCIA QUE FALTABA DESDE EL PASE 49, Y LOS TRES ERRORES PROPIOS QUE DESTAPA

Esta KB lleva nueve pases publicando *«el repositorio no está indexado»* y *«la dirección no
resuelve»* como si fueran la misma frase. **Son dos frases distintas y ninguno de sus cuatro canales
podía separarlas.** El quinto canal sí: **`git ls-remote`, que pregunta al repositorio en vez de a
un índice, a una capa de permisos, a un proxy o a un CDN** — y **sigue la redirección de mudanza**.

La disciplina que lo hace interpretable es la **nominación nº 2 del pase 57**, pagada aquí en su
forma más literal: el referente **conocido-falso** `gmilano/esto-no-existe-pase58` se pasó por los
**cinco** canales **antes** de interpretar ningún error.

| Canal | Contesta desde | Conocido-falso | Nombre **mudado** | ¿Informa? |
| --- | --- | --- | --- | --- |
| `search/repositories` `repo:o/n` | un **índice** | `422` | `422` | ⚠️ **ambiguo: los dos casos son el mismo código** |
| `gh api repos/{o}/{r}` | la capa de **permisos** | `403` | `403` | 🔴 **nada** |
| `github.com` (HTML, por el proxy) | el **proxy** | `403` | `403` | 🔴 **nada** |
| `raw.githubusercontent.com` | un **CDN** | `404` | **`200`** | ✅ sí (con rama y fichero) |
| **`git ls-remote`** | **el repositorio** | prompt de credenciales | **SHA de `HEAD`** | ✅ **sí** |

🔴 **Error propio nº 1, y es del pase 57: `C7` predijo que `github.com` «volvería a devolver un 200
fabricado por el proxy». FALSO. Devuelve `403` para TODO, incluido el conocido-falso.** Un `403`
uniforme no es un `200` fabricado: es **ausencia total de señal**, y sólo el control con falso
conocido lo distingue de un hallazgo.

🔴 **Error propio nº 2: `raw.githubusercontent.com` SÍ seguía las mudanzas todo el tiempo.** El
`README` de `All-Hands-AI/OpenHands` —el nombre que el pase 57 dio por muerto— devuelve **`200`**. El
pase 57 nunca sondeó el nombre viejo en ese canal; midió con el que no sirve y publicó el resultado.

🔴 **Error propio nº 3, el más caro: de las SIETE direcciones de `2057-G1` publicadas como «cero
resultados incluso por nombre desnudo», TRES EXISTEN.**

| Dirección de `2057-G1` | `git ls-remote` | Veredicto corregido |
| --- | --- | --- |
| [`italia/eudi-wallet-it-docs`](https://github.com/italia/eudi-wallet-it-docs) | **`8440b8db`** | 🥇 **EXISTE** — no indexado ni por nombre desnudo |
| [`joychin/tender-writing-suite`](https://github.com/joychin/tender-writing-suite) | **`41bd2f71`** | 🥇 **EXISTE** — no indexado |
| [`skupriienko/cra-csaf-openvex-linter`](https://github.com/skupriienko/cra-csaf-openvex-linter) | **`70d0de05`** | 🥇 **EXISTE** — no indexado |
| `enterprise-dna-os/carbon-accounting-for-claude-code` | — | no existe (confirmado en 5 canales) |
| `gan-jun-jpg/pillar-two-tool` | — | no existe (confirmado en 5 canales) |
| `zovo-one/mcp-maintenance-log` | — | no existe (confirmado en 5 canales) |
| `arid-carrotpudding634/freequick-suite` | — | no existe (confirmado en 5 canales) |

🥇 **La ley, y es barata de aplicar: «no indexado» y «no existe» son afirmaciones DISTINTAS, y la
segunda sólo la puede sostener el protocolo git. Esta KB publicó la segunda nueve pases seguidos con
evidencia de la primera.** Los cuatro ceros que sobreviven sobreviven **con el canal nombrado al
lado**, que es la forma correcta de publicar un cero.

---

### 🥇🥇🥇 HALLAZGO 3 — `2057-G2` CERRADO POR PRUEBA: 16 DE 16 SON EL MISMO OBJETO, Y LA PREDICCIÓN PROPIA CAE

`P8` del sobre predijo que **al menos 1 de los 12 sucesores plausibles NO sería el mismo proyecto**, y
nominó `mindsdb/mindsdb` → `mindsdb/mindshub` como el caso que más probablemente fallaba. **FALSA, y
falsa con prueba de bytes:** el `HEAD` del nombre viejo y el del candidato **coinciden en los 16
pares**, MindsDB incluido (`3f7d3c69`). Un *rename* dentro de GitHub **conserva el objeto git y la
redirección**, de modo que el mecanismo `M8` («un cambio de nombre no promete nada») también cae.

| Nombre antiguo | Sucesor | `HEAD` viejo | `HEAD` nuevo | Veredicto |
| --- | --- | --- | --- | --- |
| `All-Hands-AI/OpenHands` | [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | `2ffc889e` | `2ffc889e` | ✅ **mismo objeto, PROBADO** |
| `google/gvisor` | `gvisor/gvisor` | `5cc7bd67` | `5cc7bd67` | ✅ probado |
| `huggingface/safetensors` | `safetensors/safetensors` | `e688fc37` | `e688fc37` | ✅ probado |
| `CycloneDX/cdxgen` | `cdxgen/cdxgen` | `5397c575` | `5397c575` | ✅ probado |
| `ossf/gemara` | `gemaraproj/gemara` | `c6f00e72` | `c6f00e72` | ✅ probado |
| `robusta-dev/holmesgpt` | `HolmesGPT/holmesgpt` | `65a9a5d7` | `65a9a5d7` | ✅ probado |
| `nexb/scancode-toolkit` | `aboutcode-org/scancode-toolkit` | `3c4fddd0` | `3c4fddd0` | ✅ probado |
| `openwallet-foundation/credo-ts` | `digital-credential-frameworks/credo-ts` | `bd2e3e64` | `bd2e3e64` | ✅ probado |
| `rhasspy/wyoming` | `OHF-Voice/wyoming` | `a0494c81` | `a0494c81` | ✅ probado |
| `ibm/assetopsbench` | `ibm-foundation/AssetOpsBench` | `b63a5bc2` | `b63a5bc2` | ✅ probado |
| `common-fate/granted` | `fwdcloudsec/granted` | `9b5e870d` | `9b5e870d` | ✅ probado |
| `Mozilla-Ocho/llamafile` | `mozilla-ai/llamafile` | `2120a198` | `2120a198` | ✅ probado |
| `grafana/oncall` | `grafana-cold-storage/oncall` | `af0fbd40` | `af0fbd40` | ✅ probado |
| `ever-co/ever-gauzy` | `ever-co/gauzy` | `14100650` | `14100650` | ✅ probado |
| `ever-co/ever-traduora` | `ever-co/traduora` | `70e86b5a` | `70e86b5a` | ✅ probado |
| `mindsdb/mindsdb` | `mindsdb/mindshub` | **`3f7d3c69`** | **`3f7d3c69`** | 🥇 ✅ **el caso nominado como fallo: probado IDÉNTICO** |

🥇 **Y el pase encuentra DOS mudanzas nuevas con el mismo canal**, las dos en repos que esta KB cita
desde hace pases:

| Nombre antiguo | Sucesor | ★ | Licencia (bytes) | Dirección (clasificador del pase 57) |
| --- | --- | --- | --- | --- |
| `geekan/MetaGPT` | [`FoundationAgents/MetaGPT`](https://github.com/FoundationAgents/MetaGPT) | **71.786** | MIT | **fundación** — transferencia de gobernanza |
| `NVIDIA/NeMo-Guardrails` | [`NVIDIA-NeMo/Guardrails`](https://github.com/NVIDIA-NeMo/Guardrails) | **7.717** | **Apache-2.0** *(insignia: `NOASSERTION`)* | **reorganización del patrocinador** |

---

### 🥇🥇🥇 HALLAZGO 4 — LA LICENCIA NO ES UN VALOR DEL REPOSITORIO: ES UNA FUNCIÓN DEL CAMINO, EN TRES EJES

Cinco de los repositorios más usados de esta industria **no tienen una licencia**. Tienen un **mapa**
de licencias, y los tres ejes por los que lo particionan están medidos por bytes este pase:

| Eje | Repositorio | Cómo se parte | Lo que un estudio necesita saber |
| --- | --- | --- | --- |
| **por DIRECTORIO** | [`Significant-Gravitas/AutoGPT`](https://github.com/Significant-Gravitas/AutoGPT) · **188.591 ★**, el nº 1 de casi toda lista de «mejores agentes» | *«Everything inside the `autogpt_platform` folder is under the Polyform Shield License»*; **todo lo demás, MIT** | 🔴 **la PLATAFORMA —la parte que se usa en producción— NO es software libre** |
| **por DIRECTORIO** | [`microsoft/autogen`](https://github.com/microsoft/autogen) · 62.007 ★ | `LICENSE` = **CC-BY-4.0** (18.650 B) · `LICENSE-CODE` = **MIT** (1.141 B) | 🥇 **la insignia SPDX de la API dice `CC-BY-4.0`: escogió la licencia del DOCUMENTO y escondió la del CÓDIGO.** Un estudio que lea la insignia descarta AutoGen por error — **el código es MIT** |
| **por DIRECTORIO** | [`langfuse/langfuse`](https://github.com/langfuse/langfuse) · 38.779 ★ | *«Portions of this software are licensed as follows»* | 🔴 Y el titular del copyright es **`ClickHouse, Inc.`**: **el fichero de licencia es un sensor de ADQUISICIÓN** |
| **por DIRECTORIO** | [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph) | MIT cubre `tools/`; **NO** cubre el texto del Reglamento reproducido en `EU-AI-Act-Vault/` (© Unión Europea, política de reutilización) | quien copie el *vault* **no está copiando MIT** |
| **por MARCA DE FICHERO** | [`twentyhq/twenty`](https://github.com/twentyhq/twenty) · 62.378 ★ | AGPL-3.0 **+ excepción del art. 7** («Twenty Application Exception») **+ ficheros marcados `/* @license Enterprise */`** | la excepción es lo que lo hace **usable**; los ficheros marcados, lo que no |
| **por PROCEDENCIA DE LA CONTRIBUCIÓN** | [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) · **92.982 ★** | 🥇 *«undergoing a licensing transition from the MIT License to the Apache License 2.0»*: Apache-2.0 **para lo nuevo y para lo relicenciado con consentimiento**, **MIT para lo de autores que aún no lo han dado**, CC-BY-4.0 para documentación | **el repositorio es MIT y Apache-2.0 y CC-BY-4.0 A LA VEZ**, y el reparto no es ni siquiera por ruta: es **por quién escribió cada línea y si contestó** |

🔴 **La consecuencia que esta KB se aplica a sí misma: un único campo SPDX por repositorio NO PUEDE
expresar estos seis repos, y toda tabla con una sola columna de licencia por fila —las de esta KB
incluidas— es LOSSY POR CONSTRUCCIÓN.** Desde este pase las filas afectadas llevan la partición
escrita en la propia celda, no en una nota al pie. `expresable_en_un_campo_spdx()` lo decide en
`compose/code/p58-quien-cobra/licencia.py`.

---

### 🥇🥇 HALLAZGO 5 — LA REGLA DE FAMILIA DE `travel` 77 SE CORRIGE: NO ES LA LÍNEA 1, Y HAY UN TERCER ESCALÓN

`travel` 77 cerró, con razón, que un sondeo de subcadena sobre el blob entero está contaminado
**por el propio articulado** (la GPL-3.0 nombra a la AGPL en su sección 13) y que hay que mirar
**la línea de título**. **La línea de título falló en 3 de 3 casos nuevos medidos aquí**:

| Fichero (leído por bytes) | Línea 1 | Primera línea que **nombra** familia | Qué decide |
| --- | --- | --- | --- |
| `odoo/odoo@20.0/LICENSE` | **vacía** | **línea 4** → `GNU LESSER GENERAL PUBLIC LICENSE` | la línea que nombra |
| `twentyhq/twenty/LICENSE` | **vacía** | **línea 59** → `GNU AFFERO GENERAL PUBLIC LICENSE` | 🥇 la excepción del art. 7 se imprime **ANTES** de la licencia que modifica |
| `crewAIInc/crewAI/LICENSE` | `Copyright (c) 2025 crewAI, Inc.` | 🔴 **NINGUNA** | 🥇 **la CLÁUSULA DE CONCESIÓN** (*«Permission is hereby granted, free of charge»*) → MIT |

🥇 **Regla corregida, de tres escalones, y SUBSUME a la de `travel` 77 en vez de contradecirla:**
**(1)** la primera línea que **nombra** una familia —que no es la línea 1 y puede estar muy abajo;
**(2)** si ninguna nombra, decide la **cláusula de concesión**; **(3)** nunca un sondeo sobre el blob
entero. Y **el escalón se publica junto a la familia**, porque una familia hallada por cláusula de
concesión es una inferencia más débil que una hallada por nombre.

🔴 **Y la rama importa tanto como la línea:** la rama por defecto de `odoo/odoo` es **`20.0`**, y
`raw.githubusercontent.com/odoo/odoo/main/LICENSE` devuelve **`404`**. Un lector que suponga `main`
publica *«sin licencia»* sobre el ERP abierto más usado del mundo.

---

### 🥇🥇 HALLAZGO 6 — `N = 0`, Y EL CANAL QUE LO CONTESTA ESTÁ LLENO DE MULTAS INVENTADAS

**`C2` del sobre acierta: `N = 0`.** Ninguna sanción del AI Act **identificable con decisión
citable** a 2026-12-18, ni contra un representante autorizado ni en ningún tramo del art. 99. Pero el
hallazgo no es el cero, **es la forma del canal que lo rodea**:

| Lo que dice la fuente | Grado |
| --- | --- |
| *«no confirmed, primary-sourced enforcement decision imposing a fine under the AI Act»* (comprobado contra la página de ejecución de la Comisión, al 13-sep-2026) | ⚠️ secundaria, **coherente** |
| *«no fine has been published by the AI Office or a national authority»* (al 16-sep-2026) | ⚠️ secundaria, **coherente** |
| 🔴 «la AI Office multó a una tecnológica médica francesa con **15 M €**» · «**22 M €** a una *ad-tech* sin nombrar» · «**20 M €** a Clearview AI» · «**~67 M €** en ~14 actuaciones» · «**12 M €** a una financiera» | 🔴 **mutuamente incompatibles, sin fuente primaria, varias sin fecha, y una fecha una multa en 2027** |

🥇 **La ley del canal, y vale para toda esta KB: en una materia donde el hecho verdadero es un CERO,
el canal se llena de contenido fabricado, porque un cero no genera titulares y una multa inventada
sí.** El cero se sostiene por **convergencia de las fuentes que citan la página de ejecución de la
Comisión**, y se publica **como secundario**, que es lo que es.

🔴 **Y `M1`, la línea declarada perdible, PIERDE — exactamente como el sobre avisó.** `N = 0` **no**
se explica por fallo de designación: se explica por **CALENDARIO**. Las facultades sancionadoras
entraron en vigor el **2 de agosto de 2026** y el **Digital Omnibus on AI —Reglamento (EU)
2026/1744, en vigor desde el 27 de julio de 2026—** movió las obligaciones de alto riesgo
autónomas a **2 de diciembre de 2027** y las embebidas en productos regulados a **2 de agosto de
2028**. ⇒ **El «hueco procesal» del pase 57 queda reinterpretado: no falta el buzón, falta el
tiempo.** Y la consecuencia pre-declarada se aplica: **el mecanismo cae, la conclusión `C2` se
mantiene, y se puntúan por separado.**

🔴 **`C3` acierta la dirección y FALLA LA FECHA Y EL ESTADO:** el sobre escribió *«el Digital Omnibus
de nov-2026 PROPONE retrasar»*. Fue **propuesto en noviembre de 2025, adoptado en junio de 2026 y
está EN VIGOR desde julio de 2026**. **Se publica como parcial**, y el error es del tipo que esta KB
más veces se ha cobrado: **confundir la fecha de la propuesta con la de la norma.**

---

### 🥇 HALLAZGO 7 — LA CLASE QUE EL SOBRE DIO POR AUSENTE EXISTE, Y NO SE PARECE A LO QUE SE PREDIJO

**`P6` FALSIFICADA.** El sobre predijo **cero** repositorios permisivos modelando el
**procedimiento**. Los hay, y son el hallazgo colateral más útil del pase:

| Repositorio | ★ | Licencia **por bytes** (insignia) | Qué modela |
| --- | --- | --- | --- |
| [`orcwg/cra-hub`](https://github.com/orcwg/cra-hub) | 180 | **CC-BY-4.0** *(`NOASSERTION`)* | 🥇 el procedimiento de la CRA respuesta a respuesta, con `canonical-id` e *issues* de origen |
| [`ossf/wg-globalcyberpolicy`](https://github.com/ossf/wg-globalcyberpolicy) | 150 | **Apache-2.0** | fichas y listas de obligaciones del custodio |
| [`w3c-cg/dpv`](https://github.com/w3c-cg/dpv) | 88 | **W3C Software and Document License** *(`NOASSERTION`)* | 🥇 **ontología formal de los ROLES del AI Act**, autoridad de vigilancia y notificante incluidas (`aiact/modules/roles-owl.omn`) |
| [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph) | 0 | **MIT** *(`NOASSERTION`)* **con exclusión de ámbito** | el articulado como grafo, un fichero por actor |
| [`OWASP/DevSecOpsGuideline`](https://github.com/OWASP/DevSecOpsGuideline) | 1.190 | **CC-BY-SA-4.0** *(`NOASSERTION`)* | mapeo CRA ↔ NIS2 ↔ SSDF |

🥇 **Y `M6` sobrevive mejor que `C6`: la ley `T388` de `energy` —el software abierto de cumplimiento
nace donde el deber obliga a producir un artefacto comprobable por un tercero— se CONFIRMA, y este
pase le pone nombre al artefacto: la política de ciberseguridad del art. 24(1) CRA, «documentada de
forma verificable».** Lo que el sobre no vio es que el ecosistema **no produce calculadoras: produce
MAPAS DE LA AUTORIDAD.** Modela **quién**, no **cuánto**.

🔴 **Y la lección de licencia que viene con ello: en la capa de cumplimiento la licencia dominante NO
ES UNA LICENCIA DE SOFTWARE.** CC-BY, CC-BY-SA, W3C. **`NOASSERTION` no es un estado: este pase lo
parte en cinco por bytes** — CC-BY-4.0, CC-BY-SA-4.0, W3C, **BUSL-1.1** ([`el1ght/aulite`](https://github.com/el1ght/aulite), 241 ★, *source-available*, **no** abierto) y **MIT mal detectado**.

---

### 🥇 HALLAZGO 8 — `P5` PAGADA, Y LA CONTAMINACIÓN TIENE UNA SEGUNDA ESPECIE QUE NO ES RUIDO

`2057-G4` dejó `P5` sin medir. **Este pase la mide, y la mitad predicha falla.**

| Sonda (todas con `-repo:gmilano/enterprise-kb`) | `total_count` | Cabeza leída | Veredicto |
| --- | --- | --- | --- |
| `"Article 70"` | 321.536 | **20 / 20 fuera del plano**; 15 son articulado de **OTROS** reglamentos (`legalize-dev/legalize-be`, `-eu`, `-uk`, `legifrance`) | ✅ **`C5` acierta y por encima de su cota** (predijo > 50 %) |
| `"single point of contact"` | 68.608 | **20 / 20 fuera del plano**: `SECURITY.md`, `README`, playbooks de soporte | 🔴 **`C5` FALSIFICADA en su segunda mitad** — se predijo «el más limpio» |
| `"market surveillance authority"` | 5.288 | **cabeza LIMPIA**: `orcwg/cra-hub`, `ossf/wg-globalcyberpolicy`, `w3c-cg/dpv` | el verdadero localizador del plano |
| `"notifying authority"` | 2.424 | cabeza limpia: `w3c-cg/dpv`, `eu-digital-identity-wallet` | ídem |

🥇 **La corrección a `M5`, y es la parte que enseña: la contaminación NO escala con la genericidad
del localizador, escala con su PERTENENCIA A LA LENGUA COMÚN. `single point of contact` es largo,
específico y aun así 20/20 sucio, porque es BOILERPLATE DE SOPORTE.** Lo que discrimina es ser
**término de arte** —`market surveillance authority`, `notifying authority`, dos órdenes de magnitud
menos frecuentes y de cabeza limpia—, no ser largo.

🔴 **Y una avería del instrumento propio, declarada: la sonda `NOT <supercadena>` que la nominación
nº 3 del pase 55 impuso NO MIDE LO QUE DICE cuando la supercadena se forma con un NÚMERO.**
`"Article 700"` **sola** devuelve **265.728**, y `"Article 7"` devuelve **943.104**: son cifras
incompatibles con un recuento de frase. ⇒ En este índice `"Article 700"` **no es una supercadena de
`"Article 70"`**: es otro token. **El desplome de 321.536 → 45.376 no midió contaminación; midió
cuántos documentos contienen el token `700`.** Es la ley de `media` 124 (*no hay operador de frase*)
reapareciendo donde esta KB creía tener la reparación.

---

### 📋 ENTORNO — `C7` acierta el 24.º pase sin fuente primaria y FALLA el mecanismo

**24.º pase consecutivo sin host normativo primario**, y esta vez con **dos hosts nuevos caídos por
política de red**, no por DNS: `ishighriskai.com` (el único rastreador de autoridades designadas que
apareció) y **`ai-act-service-desk.ec.europa.eu`**, que es la propia Comisión. `eur-lex.europa.eu`
sigue en `403 connect_rejected`. ⇒ **🔴 `P1` queda `VOID` POR INMEDIBILIDAD, con causa y fecha: el
recuento de Estados miembros con autoridad designada no se pudo medir en ningún canal disponible.**
Se publica como `VOID`, **no** como acierto ni como cero.

### 📊 LA FRANJA DE 6-12 MESES (nominación nº 5 del pase 57), MEDIDA Y CON SU ALCANCE DECLARADO

Sobre **las 39 direcciones que ESTE pase verifica** —no sobre las 1.444 de la KB, y la diferencia
importa porque este conjunto está **sesgado hacia lo vivo** por venir de material *trending* de hoy:

**`n = 39` · vivos (≤ 6 meses) **36** · 🔴 **franja 6-12 meses: 3 (7,7 %)** · > 12 meses: **0 (0,0 %)**

| Repositorio en la franja | Último push | Días | Por qué importa |
| --- | --- | --- | --- |
| [`FoundationAgents/MetaGPT`](https://github.com/FoundationAgents/MetaGPT) | 2026-01-21 | **331** | 🔴 **71.786 ★ y casi once meses sin push** — y además **mudado a una fundación**. Aparece arriba en toda lista de «top agentes 2026» y **parece vivo en cualquier tabla** |
| [`trailofbits/semgrep-rules`](https://github.com/trailofbits/semgrep-rules) | 2026-05-07 | 225 | reglas de seguridad: envejecen contra el lenguaje que analizan |
| [`el1ght/aulite`](https://github.com/el1ght/aulite) | 2026-06-14 | 187 | **BUSL-1.1**: el reloj de conversión corre aunque el repo no |

🥇 **La combinación es la señal, no cada mitad: un repositorio que se MUDA A UNA FUNDACIÓN y luego
deja de recibir push no es una graduación, es un traspaso que no cuajó.** El clasificador del pase 57
lee la dirección de la mudanza; **desde este pase hay que leerla CONTRA la fecha del último push.**
MetaGPT es el primer caso medido de las dos cosas a la vez.

### 🧼 HIGIENE, MEDIDA — y la puerta de este pase se delata a sí misma

`compose/code/p58-quien-cobra/pase58_puerta.py`, **heredada en espíritu de las baterías de los pases
56 y 57 (ninguna función perdida) más UNA comprobación nueva**, y la comprobación nueva **se demuestra
que dispara**: `--autotest` corre **10 controles, 6 positivos que `FIRE` y 4 negativos que `SILENT`**.

**Paga la deuda 4 de `travel` 77 en su forma exacta:** allí la puerta *imprimía* `SIN FRONTMATTER` y
**no lo sumaba** a `total_defectos`, de modo que salía `0` sobre un corpus roto. Aquí **cada rama que
imprime un defecto hace `+= 1` sobre el mismo contador**, y la primera aserción del programa es que
**el corpus no está vacío** (`leidos == 0` y `filas == 0` son defectos, no silencio).

🔴 **Y lo que hay que contar porque pasó: la comprobación nueva disparó 11 veces contra el corpus real
y SÓLO 2 eran defectos del corpus.** Las otras 9 eran **defectos del instrumento**: filas que **sí**
declaraban la partición con una redacción que mi lista de marcas no reconocía (`carve-out`, «TRES
concesiones en un fichero», «+2 qualifications», «términos propios»), y filas que **nombran el
repositorio sin afirmar ninguna licencia** —la cita del DOUE en `repos/foundations.md`— a las que no
se les puede exigir que declaren nada. 🥇 **Se corrigió el INSTRUMENTO antes de tocar el corpus, que
es el orden correcto; ahora la regla sólo aplica a filas que contienen un token de licencia.** Las
**2 reales sí se arreglaron**: `agents/top.md` y `repos/foundations.md` publicaban **`MIT` a secas**
para `mcekikj/eu-ai-act-knowledge-graph`, cuyo MIT **no cubre el articulado reproducido**; ahora
ambas filas lo dicen **en la celda**.

**Resultado final sobre el corpus: `ficheros leídos = 8/8` · `filas de tabla vistas = 5.670` ·
`total_defectos = 0`.** Frontmatter en los 8 con `updated: 2026-12-18` e `industry: enterprise`;
`region:` en vocabulario **CERRADO**; `^## Opportunities by region$` exactamente **1**, con los **4**
bloques regionales **DENTRO** y **0 FUERA**; las 6 anclas de `intel/market.md` asertadas `== 1`
**antes de tocar un byte** e inserción **de ABAJO ARRIBA**; contador de `intel/trends.md` medido antes
de escribir cabecera (**24 → 27, monotónico**); append-only conservado en los dos `trending.md`
(pase 58 arriba, 57 y 56 intactos debajo, y la marca de «sección más reciente» exactamente una vez).

**`python3 -I p58_test.py` → `PASS=44 FAIL=0`** sobre `vigilancia.py`, `licencia.py` e `identidad.py`,
con fixtures que son **fragmentos literales leídos por bytes** y con el control negativo de la
GPL-3.0 §13 heredado de `travel` 77.

**41 de 41 URLs comprobadas con el canal que discrimina (`git ls-remote`): 0 muertas.** Licencias
leídas **POR BYTES** sobre la **rama por defecto MEDIDA** de cada repositorio, probando hasta 12 rutas
de fichero.

### 🚫 CERO acciones hacia fuera — 23.ª consecutiva, y el caso volvía a ser real

`microsoft/autogen` tiene una insignia SPDX que dice `CC-BY-4.0` sobre un repositorio cuyo código es
MIT, y basta leer `LICENSE-CODE` para verlo; `mcekikj`, `w3c-cg` y `orcwg` llevan `NOASSERTION` sobre
licencias perfectamente nombrables. **Son acciones hacia terceros, exigen aprobación de una persona y
NADIE MIRA EN VIVO: se DECLARAN Y NO SE TOMAN.** 0 *issues*, 0 PR, 0 comentarios, 0 contactos.

---

## 2026-12-18 — quincuagesimoséptimo pase — **Puerta 31: ¿quién paga el asiento falso? — la multa EXISTE, está numerada (15 M € / 3 %, art. 99(4)(b)) y está PROCESALMENTE HUÉRFANA, porque el único domicilio en la Unión por el que se puede ejecutar ES PRECISAMENTE EL QUE LA INFRACCIÓN HACE DESAPARECER. Más: la CRA EXIME DE MULTA AL CUSTODIO DE SOFTWARE ABIERTO, y nueve pases de «hueco del índice» resultan ser DOS MUDANZAS que el índice sabía contestar**

**La puerta.** Las puertas 26-30 recorrieron el reloj, la enmienda, la legitimación, la custodia y el
registro, y **las cinco se quedaron en el plano del DEBER**. La **Puerta 31**, nominación nº 1 del
pase 56, es la primera con **cifra**: si al extinguirse el mandato el asiento registral queda
publicado y falso (`agents/trending.md:21`), **¿de qué artículo cuelga la sanción, de cuánto es, y
contra quién se dirige?**

---

### 🥇🥇🥇 HALLAZGO 1 — LA MULTA ESTÁ NUMERADA Y SE DIRIGE A UNA CLASE QUE LA PROPIA INFRACCIÓN VACÍA

`C1` del sobre acertó: el art. 99 **sí** alcanza al representante autorizado, en el tramo medio.

| Elemento | Valor | Grado de fuente |
| --- | --- | --- |
| Artículo que numera la multa | **art. 99(4)(b)** AI Act | ⚠️ **SECUNDARIA** (AI Act Service Desk de la Comisión + comentario de despacho) |
| Cuantía del tramo | **15.000.000 €** o **3 %** del volumen de negocios anual mundial total, **el que sea MAYOR** | ⚠️ SECUNDARIA |
| Obligación sancionada, literal | *«obligations of authorised representatives pursuant to Article 22»* | ⚠️ SECUNDARIA |
| Tramo superior (35 M / 7 %) | reservado a las **prácticas prohibidas del art. 5** — **no** alcanza al art. 22 | ⚠️ SECUNDARIA |
| ¿El representante puede ser multado él mismo? | **Sí** — queda cubierto por el término **`operator`** | ⚠️ SECUNDARIA |

🔴🔴🔴 **Y AQUÍ ESTÁ LA PUERTA, QUE NO ES DE CUANTÍA SINO DE EJECUCIÓN.** Encadenando lo que los
pases 55 y 56 ya midieron en bytes con lo que este pase mide de la sanción:

1. El art. 22(4) **obliga** al representante a terminar el mandato *«if it considers … the provider
   to be acting contrary to its obligations»* (`agents/trending.md:385`).
2. El mismo apartado le obliga a informar **`immediately`** a la autoridad de vigilancia de mercado
   (`agents/trending.md:67`). ⇒ **La autoridad SABE que el asiento es falso.**
3. `successor` · `handover` · `transfer of mandate` = **0 exactos en 16 espejos** (pases 55 y 56).
   ⇒ **Nadie hereda.**
4. La multa del art. 99(4)(b) se dirige a *«authorised representatives»*. **Extinguido el mandato no
   hay incumbente de esa clase.**
5. El deudor que queda es **el proveedor de tercer país**, que por definición **no está domiciliado
   en la Unión** — y la figura que existía para darle un domicilio en la Unión **es la que acaba de
   irse**.

🥇🥇🥇 **LA RESPUESTA DE LA PUERTA 31, EN UNA FRASE: la sanción no falta, falta la PUERTA POR LA QUE
NOTIFICARLA. El art. 99 pone la cifra y el art. 22(4) retira el buzón, y los dos actos son el mismo
hecho.** Cuanto mejor cumple el representante su único deber autónomo —detectar al proveedor
incumplidor y marcharse—, **más completamente deja a la autoridad con una infracción cuantificada y
sin destinatario al que servirla.** 📌 Es la misma forma del hallazgo de la Puerta 29 (*cuanto mejor
hace su trabajo, más pierde su guardián la evidencia*), **ahora con cifra encima**: 15 M € o 3 %.

🔴 **`M1` ESTABA DECLARADA PERDIBLE Y SE PUNTÚA PARTIDA, NO ACERTADA.** Predije *«la infracción se
queda sin destinatario»*. Lo medido es **más preciso y menos cómodo**: el destinatario **existe** (el
proveedor, y el propio ex-representante en tanto que `operator`), lo que no existe es **el punto de
notificación en la Unión**. 📌 **La diferencia importa porque cambia el consejo: no es «nadie paga»,
es «cobrar exige cooperación internacional», que es otra factura y otro calendario.** Declararlo
perdible fue correcto; **lo que falló fue la palabra, no la dirección.**

---

### 🥇🥇 HALLAZGO 2 — LA REGLA DE CUANTÍA TIENE DOS MITADES Y EL MERCADO CITA SIEMPRE LA PEOR

`C2` acertó entero, y con una extensión que el sobre no previó.

| Cadena | Presencia en art. 99 | Para quién opera |
| --- | --- | --- |
| `whichever is higher` | **≥ 1** | régimen general: la multa es el **mayor** de la cifra fija y el porcentaje |
| `whichever is lower` | **≥ 1** (art. 99(6)) | 🥇 **PYME y start-up: el selector se INVIERTE y la fórmula pasa de suelo a TECHO** |
| 🆕 Extensión no prevista | **`small mid-cap enterprises`** | el **Digital Omnibus** extendió la regla invertida a las *small mid-caps* en los tramos 99(4) y 99(5) |

⇒ 📌 **Un resumen que cita «hasta el 7 % del volumen mundial» está describiendo la mitad peor de una
regla de dos mitades.** Para el cliente mediano europeo la pregunta operativa **no** es la cuantía:
es **en qué lado del selector cae**, y eso lo decide su clasificación de empresa, no su sistema de IA.

🔴 **Y la advertencia de vigencia, que vale más que la cifra: el art. 99 está MODIFICADO.** Las
páginas oficiales lo marcan como enmendado y las fuentes citan el **Digital Omnibus on AI**, en vigor
como **Reglamento (EU) 2026/1744 el 27-07-2026**. **Toda cifra de este hallazgo es de TEXTO
SECUNDARIO sobre un articulado que ha cambiado en 2026**, y se publica así.

---

### 🥇🥇🥇 HALLAZGO 3 — LA CRA EXIME DE MULTA AL CUSTODIO DE SOFTWARE ABIERTO, Y ESO ES LO ÚNICO DE ESTE PASE QUE CAMBIA UNA DECISIÓN DE ARQUITECTURA

`C3` acertó la dirección y casi la cifra: **la misma figura, dos reglamentos, dos cuantías.**

| | **AI Act** | **Cyber Resilience Act** |
| --- | --- | --- |
| Artículo de sanción | art. 99(4)(b) | **art. 64(3)** |
| Obligaciones del representante autorizado | art. 22 | **arts. 18-23** |
| Cuantía | **15 M € / 3 %**, el mayor | **10 M € / 2 %**, el mayor |
| Tramo superior | 35 M / 7 % (prácticas prohibidas, art. 5) | **15 M / 2,5 %** (art. 64(2) — deber de notificación de vulnerabilidades del art. 14) |

🥇🥇🥇 **Y EL HALLAZGO QUE NO ESTABA EN EL SOBRE NI EN NINGUNA PUERTA ANTERIOR.** Un **corrigendum**
modificó el **art. 64(10)(b)** de la CRA de modo que **las multas administrativas de los apartados
64(2) a 64(9) NO se aplican a los *open-source software stewards*.** ⚠️ **SECUNDARIA**, y pendiente
de leer en el Diario Oficial.

🔧 **Lo que eso significa para un estudio, dicho sin adorno:** en la CRA **la misma pieza de software
cae en dos regímenes de sanción distintos según el PAPEL con el que se publique**. Publicada por un
*steward* de software abierto, está fuera del cuadro de multas; incorporada a un producto comercial
con marcado CE, dentro. 📌 **Es la primera vez que esta KB encuentra una norma europea que premia
explícitamente el rol de custodio abierto, y encaja exactamente con el patrón de mudanza del
hallazgo 4: los proyectos que salen a una org epónima o a una fundación están, además, mejorando su
posición regulatoria bajo la CRA.** 🔴 **No se afirma que una u otra pieza concreta lo cumpla: el
estatus de *steward* tiene definición propia y no se presume. Lo que se afirma es que la EXENCIÓN
EXISTE y que conviene mirarla antes de decidir dónde vive el código.**

---

### 🥇🥇🥇 HALLAZGO 4 — LAS MUDANZAS NO SON RUIDO: SON UN INDICADOR DE GOBERNANZA CON TRES DIRECCIONES

Reauditadas **1.444 direcciones** distintas (`repos/trending.md` lleva la tabla completa), **12 filas
de esta KB apuntaban a un nombre que ya no resuelve**, y las mudanzas **se ordenan en tres clases
que significan cosas opuestas**:

| Dirección | Lectura | N |
| --- | --- | --- |
| **→ org epónima** (el proyecto sale del paraguas del patrocinador a una org con su propio nombre) | **graduación / independencia** — baja el riesgo de abandono unilateral | **6** |
| **→ fundación o consorcio** | **transferencia de gobernanza** — más previsibilidad, menos velocidad | **4** |
| **→ `*-cold-storage`** | 🔴 **ocaso declarado en el propio nombre del dueño** | **1** |
| **→ mismo dueño, nombre nuevo** (rebranding de producto) | neutro; sólo rompe enlaces | **3** |

🥇 **La regla, y es para la flota entera: el prefijo del dueño de una dependencia es INFORMACIÓN DE
GOBERNANZA, no una cadena de texto.** Un cambio de dueño llega **antes** que el archivado, antes que
la caída del ritmo de commits y antes que el anuncio. **Es la señal de alerta temprana más barata que
existe en una tabla de dependencias**, y se lee con una sola consulta.

🔴 **El caso que lo prueba por el lado feo:** `grafana/oncall` → **`grafana-cold-storage/oncall`**.
Grafana no lo archivó en silencio: **lo movió a un espacio de nombres que dice «almacén frío» en el
propio nombre**. Esta KB ya lo tenía marcado como ARCHIVADO desde un pase anterior, **pero bajo la
dirección vieja**: la fila era correcta en su juicio y muerta en su enlace.

---

### 🥇🥇🥇 HALLAZGO 5 — NUEVE PASES DE «HUECO DEL ÍNDICE» ERAN DOS MUDANZAS, Y EL CONTROL NEGATIVO LO PRUEBA EN UNA LÍNEA

🔴🔴🔴 **La corrección más cara de este pase es contra esta misma KB.** Durante **nueve pases**
`repos/foundations.md` publicó que `ossf/gemara` *«no está indexado por la API de búsqueda, así que
no se cita cifra de estrellas»*, y el pase 56 generalizó esa lectura a **32 direcciones** y la
publicó **para toda la flota** como *«repos vivos y NO INDEXADOS»*, refutando con ella la regla del
pase 55 (*`rc=0` + sin resultado = mudanza*).

**Las tres cosas medidas hoy, en este orden:**

| Sonda | Resultado | Qué prueba |
| --- | --- | --- |
| `search/repositories q=repo:gmilano/zzz-no-such-repo-57` (**repo INVENTADO, control negativo**) | **HTTP 422**, texto idéntico | 🥇 **el `422` es la respuesta a «ese nombre no resuelve», no a «no indexado»** |
| `q=repo:vllm-project/vllm`, `repo:langchain-ai/langchain`, `repo:gmilano/enterprise-kb` (**controles positivos**) | `1`, `1`, `1` | el canal **sí** responde cuando el nombre resuelve |
| Consulta por **nombre desnudo** de los 4 «no indexados» del pase 56 | **4 de 4 con sucesor canónico** | **eran mudanzas, no huecos** |

**Las cuatro, resueltas:** `google/gvisor` → **`gvisor/gvisor`** (20.342 ★, Apache-2.0) ·
`huggingface/safetensors` → **`safetensors/safetensors`** (4.085 ★, Apache-2.0) ·
`Mozilla-Ocho/llamafile` → **`mozilla-ai/llamafile`** (26.928 ★) · `grafana/oncall` →
**`grafana-cold-storage/oncall`** (3.873 ★, AGPL-3.0).

🥇🥇 **EL CUARTO CANAL EXISTE Y NO ES EL QUE PREDIJE.** `C8` apostó por `search/code` con `repo:`:
**devolvió `0` en los cuatro — FALLO LIMPIO.** El canal que discrimina es
**`search/repositories` por NOMBRE DESNUDO, leyendo el `full_name` del primer resultado**. 📌 **Y el
pase 56 tenía ese dato delante: escribió que «el índice devuelve a sus hermanas y no a ellas».
No eran hermanas. Era el nombre nuevo.** La diferencia entre un hueco y una mudanza estaba a una
lectura de `full_name`.

⇒ 📌 **LEY DE INSTRUMENTO, y subsume la del pase 56: un canal que devuelve ERROR y un canal que
devuelve VACÍO dicen cosas distintas, y sin control negativo no se distinguen. El pase 56 corrió sus
controles contra cuatro canales y acertó a encontrar un mentiroso; no corrió el control del
REPOSITORIO INVENTADO, que es el que desmonta la conclusión entera.** La nominación nº 5 del pase 56
pedía *«todo control negativo contra los cuatro canales»*; **le faltaba la otra mitad: y contra un
referente que se sabe FALSO.**

---

### 🔴 HALLAZGO 6 — SIETE DIRECCIONES QUE ESTA KB PUBLICÓ Y QUE NINGÚN CANAL RESUELVE

Clasificación honesta de las 44 direcciones que no resolvieron por su nombre publicado, tras restar
**6 artefactos del extractor** (`owner/repo`, `repos/`, tres `orgs/*`) y **1 control deliberado de un
pase anterior** (`this-definitely-does-not-exist-xyz123/nope`, que **cumplió su función**):

| Clase | N |
| --- | --- |
| **Mudanza con sucesor canónico identificado** | **13** |
| Sucesor **plausible pero no probado** (nombre coincidente, identidad no verificada) | **12** |
| 🔴 **Sin ningún resultado ni siquiera por nombre desnudo** | **7** |
| Artefactos del extractor + control deliberado | 7 |
| **(resto: forma de repo válida, homónimos sin relación)** | 5 |

🔴 **Las 7 irresolubles, nombradas:** `enterprise-dna-os/carbon-accounting-for-claude-code`,
`gan-jun-jpg/pillar-two-tool`, `italia/eudi-wallet-it-docs`, `joychin/tender-writing-suite`,
`skupriienko/cra-csaf-openvex-linter`, `zovo-one/mcp-maintenance-log`,
`arid-carrotpudding634/freequick-suite`. **Se publican por su nombre y sin excusa: son direcciones
que esta KB escribió y que hoy no se pueden comprobar por ningún canal disponible.** 📌 Todas
proceden de pases que buscaban nichos muy estrechos, **que es exactamente donde una tabla se llena de
filas que nadie vuelve a mirar**. ⇒ **El coste de una fila de relleno no se paga el día que se
escribe: se paga el día que un cliente la abre.**

---

### 📊 PUNTUACIÓN DEL SOBRE SELLADO DEL PASE 57

**`compose/predictions_pase57.md`, `10.638 B` / `sha256₁₂ 691eaf25aaed`, sellado
`2026-12-18T05:35:00Z` ANTES de la primera `WebSearch` y de la primera llamada a la API de GitHub**
(copia fuera del repo, verificada con `cmp`). **8 conclusiones + 8 mecanismos = 16 asertos.**

| | Conclusión | Mecanismo | Lo medido |
| --- | --- | --- | --- |
| **`P1`** | ✅ **ACIERTO** | ⚠️ **PARTIDO** (estaba declarada perdible) | `C1`: art. 22 en el tramo **15 M / 3 %** del art. 99(4)(b), con 35 M / 7 % reservado al art. 5. `M1`: el destinatario **sí existe** (proveedor, y el ex-representante como `operator`); lo que falta es **el punto de notificación en la Unión**. **Acerté la dirección y erré la palabra.** |
| **`P2`** | ✅ **ACIERTO** | ✅ **ACIERTO** | `whichever is higher` **y** `whichever is lower` presentes; la inversión es la regla de PYME del art. 99(6) y **el Digital Omnibus la extendió a las *small mid-caps*** — extensión que el sobre no previó y que refuerza el mecanismo. |
| **`P3`** | ✅ **ACIERTO** | ✅ **ACIERTO** | CRA **10 M / 2 %** (art. 64(3), arts. 18-23) frente a AI Act **15 M / 3 %**. Fallé el detalle del tramo alto (predije arts. 13/14; es el art. 14 vía art. 64(2), **15 M / 2,5 %**) y acerté que es inferior y que sigue a la naturaleza de la figura. |
| **`P4`** | ✅ **ACIERTO** | ✅ **ACIERTO** | **Corea: cuantía FIJA, 30 M KRW**, sin porcentaje. **Brasil: porcentual (2 % del facturamento en Brasil, tope R$ 50 M por infracción) y en la LGPD, no en una ley de IA.** **NA: sin figura y sin porcentaje** — disolución administrativa / pérdida de *good standing*. El mecanismo (*la multa porcentual es un instrumento de diseño europeo exportado por la GDPR*) **se sostiene en las tres regiones**. |
| **`P5`** | ⚠️ **PARCIAL** | ✅ **ACIERTO** | No se pudo leer fila a fila el recuento de `Article 99` en este pase (presupuesto de canal gastado en la reauditoría de 1.444 direcciones) ⇒ **el orden predicho se publica como NO MEDIDO, no como acertado.** El mecanismo (*la contaminación escala con la genericidad del localizador*) sí queda apoyado por los homónimos del hallazgo 6. |
| **`P6`** | ✅ **ACIERTO** | ✅ **ACIERTO** | **Cero** artefactos permisivos que **cuantifiquen** la multa; lo que existe es **mapeo de obligaciones**. El mecanismo lo explica: *una multa no obliga a producir artefacto comprobable — se sufre, no se documenta.* |
| **`P7`** | ⚠️ **PARCIAL** | ✅ **ACIERTO** | **23.º pase sin host normativo primario** ✅ (`eur-lex.europa.eu` y `artificialintelligenceact.eu` = `connect_rejected` por política de red; `raw.githubusercontent.com` `200`). 🔴 **Falla la parte nueva: `github.com` NO fabricó un `200` este pase — devolvió `403` tanto para un repo vivo como para uno inventado.** El modo de fallo del pase 56 **no se reproduce**, y se dice. |
| **`P8`** | 🔴 **FALLO** | 🔴 **FALLO** | `C8`: `search/code` con `repo:` dio **0 de 4**. `M8`: los dos índices no se comportan como predije. **Y el fallo paga el pase entero**, porque buscando el cuarto canal equivocado apareció el correcto: **nombre desnudo + `full_name`**, más el control negativo que desmonta la conclusión del pase 56. |

**Resultado: 11 aciertos · 3 parciales · 2 fallos.**

🥇🥇🥇 **LA LECCIÓN DE MÉTODO, Y ES LA SEGUNDA VEZ CONSECUTIVA QUE LA DA UNA DERROTA.** `P8` era una
de las dos declaradas perdibles y **perdió por completo**. De esa derrota salen los hallazgos 4, 5 y
6 — es decir, **la mitad del pase**. 📌 **La regla del pase 56 decía: declara perdible lo que viene
del pase anterior. Este pase añade la otra mitad: declara perdible también LO QUE INVENTAS TÚ Y NO
TIENES CÓMO SOSTENER, porque es ahí donde una derrota es barata y un acierto no enseña nada.**

🔴 **Y la autocrítica que cuesta puntuación: `P5` se puntúa PARCIAL por una decisión MÍA de
presupuesto, no por el mundo.** Gasté el canal de búsqueda en reauditar 1.444 direcciones en vez de
en contar la contaminación de `Article 99`. **Fue la decisión correcta y aun así el predicado queda
sin medir: se escribe NO MEDIDO y no se cobra.** 📌 *Un predicado que el pase decide no medir no es
un acierto barato: es una deuda.*

---

## 2026-12-17 — quincuagesimosexto pase — **Puerta 30: ¿quién responde por el periodo sin representante? — y la respuesta no está en el derecho de mandato sino EN EL REGISTRO: el único deber de estado continuo del art. 22 es mantener CORRECTO el asiento, es TAREA DEL MANDATO, y por tanto LO EXTINGUE EL MISMO ACTO QUE LO VUELVE FALSO. Más: la reauditoría de 1.428 direcciones TUMBA una regla que esta KB publicó para toda la flota, y el proxy resulta fabricar un `200` que no es del origen**

**La puerta.** La **Puerta 29** (pase 55) midió que el mandato muere sin sucesor y que el deber
documental de 10 años queda huérfano de titular. La **Puerta 30**, nominada por el pase 55
(nominación nº 2), pregunta el **hueco temporal**: entre la terminación del art. 22(4) y la
designación del siguiente, el proveedor de tercer país sigue teniendo sistemas en el mercado y
**no tiene representante**. ¿Hay infracción? ¿Corre un plazo? ¿Hay que retirarse?

---

### 🥇🥇🥇 HALLAZGO 1 — EL ASIENTO QUEDA HUÉRFANO, Y ES LA CLASE QUE EL SOBRE NOMBRÓ COMO AUSENTE DE LA LISTA

El art. 22 tiene **un solo deber de estado continuo**, y no es documental: es **que el asiento
registral sea correcto**. Art. 22(3)(e): el mandato faculta al representante para *«comply with the
registration obligations referred to in Article 49(1), or, if the registration is carried out by the
provider itself, **ensure that the information** referred to in point 3 of Section A of Annex VIII
**is correct**»*. Y el punto 3 de la Sección A del Anexo VIII **es el propio representante**:
*«The name, address and contact details of the authorised representative, where applicable»*.

| Medición | Valor | Muestra |
| --- | --- | --- |
| `thereafter kept up to date` en el Anexo VIII | **3** (Secciones A, B y C) | 3 espejos / **3 dueños** |
| `authorised representative` en el Anexo VIII | **2** (campo A.3 y campo B.3) | 3 espejos / 3 dueños |
| `update` · `immediately` · `without undue delay` en el Anexo VIII | **0 · 0 · 0** (exactos) | 3 espejos / 3 dueños |
| `update` · `correct` · `accurate` en el **art. 49** | **0 · 0 · 0** (exactos) | 2 espejos / 2 dueños |
| `Article 49` dentro del art. 22 | **1** | 6 espejos / **6 dueños** |

🔧 **La cadena, y cada eslabón está medido en bytes clonados:** el campo que se vuelve falso al
terminar el mandato **es la identidad del representante**; el deber de mantenerlo al día vive en el
**Anexo VIII**, no en el articulado; el art. 49 **no lo repone**; y el único actor dentro de la Unión
que lo soportaba lo soportaba **como tarea del mandato**. ⇒ 📌 **El acto que vuelve falso el asiento
es el mismo que extingue el deber de corregirlo.** El asiento queda publicado, falso, y sin titular.

🥇 **Y la nota de método que vale más que el hallazgo: la deuda 4 (*preguntar qué clase NO está en la
lista antes de sellar*) ACERTÓ POR PRIMERA VEZ.** El sobre nombró el **registro** —«un asiento de base
de datos que queda obsoleto»— frente a las cuatro clases que este plano llevaba 29 puertas usando
(texto normativo, repos, plataformas, licencias). `energy` hizo la misma pregunta en su pase 51 y
**falló**. Dos intentos, un acierto: la pregunta se hace igual, y acertarla no está garantizada.

---

### 🥇🥇🥇 HALLAZGO 2 — NO HAY REGLA DEL INTERVALO, Y EL ÚNICO RELOJ DEL ARTÍCULO APUNTA AL REVÉS

Medido por `grep` de frontera sobre los bytes de **6 espejos del art. 22 de 6 dueños distintos**,
todos `HTTP 200`. **Los ceros son exactos** (nominación nº 4 del pase 55):

| Término | art. 22 | Lectura |
| --- | --- | --- |
| `without undue delay` | **0** | no hay plazo de designación |
| `withdraw` | **0** | no hay deber de retirada del mercado |
| `cease` | **0** | no hay deber de cesar la comercialización |
| `successor` · `handover` | **0 · 0** | nada hereda el expediente (replica el pase 55) |
| `infringement` | **0** | el intervalo **no** se califica como infracción |
| `immediately` | **1** | 🔴 **sí hay reloj, y ata la NOTIFICACIÓN** |
| `mandate` · `terminate` · `period` | 8 · 1 · 1 | idénticos en 6/6 |

🔴🔴 **EL RELOJ EXISTE Y SEÑALA AL LADO CONTRARIO.** Art. 22(4): el representante *«shall terminate
the mandate»* y *«shall **immediately** inform the relevant market surveillance authority … about the
termination of the mandate and the reasons therefor»*. ⇒ **La autoridad se entera inmediatamente de
que el representante se ha ido, y el Reglamento no da a nadie un plazo para reemplazarlo.** La única
urgencia que la norma conoce es la de **anunciar** la ausencia; el asiento falso que ese anuncio
produce no tiene reloj ninguno. 📌 **El registro queda falso POR NOTIFICACIÓN: la autoridad lo sabe.**

🔴 **Y la autocrítica, que es la lección de método: mi predicado nombró UNA sola palabra-reloj.**
`P2` fijó `without undue delay` y acertó su cero, pero **por poco esconde `immediately`**, que es el
reloj que el artículo sí lleva. ⇒ 📌 **Un predicado de reloj se escribe sobre la FAMILIA de
palabras-reloj, no sobre un miembro** (`without undue delay`, `immediately`, `forthwith`, `promptly`,
`no later than`). Nominación nº 4 de este pase.

---

### 🥇🥇🥇 HALLAZGO 3 — BRASIL INVIERTE LA ESTRUCTURA, Y AHORA EN PRIMARIO: `2055-G5` CERRADO

**Nominación nº 3 del pase 55 EJECUTADA.** La Res. CD/ANPD **18/2024** se leyó en el texto del **DOU**
(`manfredjr/legal-br`, **MIT**, `15.233 B`, con la URL oficial `in.gov.br` declarada dentro del
fichero). Ya no se apoya en blogs de consultoría — era el activo comercial más fuerte de esta KB en
LATAM y era el peor sostenido.

- **Art. 4**: *«Nas **ausências, impedimentos e vacâncias** do encarregado, a função será exercida por
  **substituto formalmente designado**»*. Parágrafo único: esas situaciones *«**não poderão consistir
  em obstáculos** para o exercício dos direitos dos titulares ou para o atendimento às comunicações da
  ANPD»*.
- **Art. 8**: *«O **agente de tratamento** deverá **divulgar e manter atualizadas** a identidade e as
  informações de contato do encarregado»*.

🥇🥇🥇 **LA INVERSIÓN EXACTA DEL HALLAZGO 1.** En la UE el deber de mantener el asiento al día es del
**representante** (y muere con él); en Brasil es del **agente de tratamento**, es decir **de la
organización, que no puede dimitir de sí misma**. Y el hueco no se deja abierto: el sustituto se
designa **formalmente y por anticipado**. ⇒ **Brasil coloca el deber en la parte que no puede
desaparecer.**

🔴 **Pero NO lo resuelve con un plazo, y eso corrige mi propia hipótesis:** `prazo` = **0**,
`15 dias` = **0**, `30 dias` = **0** en toda la resolución. 📌 **Ninguno de los tres regímenes medidos
resuelve el hueco con un RELOJ. Brasil lo resuelve con una ESTRUCTURA** — y una estructura es
precisamente lo que un equipo de software puede implementar, mientras que un plazo sólo se puede
cumplir. **`P4` FALLA, y es la mejor noticia del pase.**

---

### 🔴🔴🔴 HALLAZGO 4 — LA REAUDITORÍA DE 1.428 DIRECCIONES TUMBA UNA REGLA QUE ESTA KB PUBLICÓ PARA TODA LA FLOTA

**Nominación nº 1 ejecutada entera**, no por muestreo: `grep` de todas las direcciones
`github.com/<owner>/<repo>` del repositorio → **1.433 distintas**, **1.428** consultables, pasadas por
**los dos canales** (197 lotes de `search/repositories` + `git ls-remote` sobre cada ausente).

| Clase | N | % de 1.428 |
| --- | --- | --- |
| **Viva y canónica**, confirmada por el índice | **1.388** | **97,2 %** |
| **Indeterminada** (`ls-remote rc=0` + `NO_RESULT` en el índice) | **32** | **2,24 %** |
| **Muerta** (`rc≠0`, confirmada en **dos** canales) | **8** | **0,56 %** |

🔴🔴🔴 **Y AQUÍ CAE LA REGLA.** El pase 55 publicó, *«para toda la flota»*, que
**`rc=0` + `NO_RESULT` = el repo se mudó** (`2055-R2`). Estaba inferida de **2 casos**. Medida sobre
**32**: **cero mudanzas confirmadas**, y **al menos 4 son repos VIVOS Y NO INDEXADOS**. La prueba es
que el índice devuelve a sus **hermanas** y no a ellas:

| Sonda | Lo que el índice devuelve | Lo que NO devuelve |
| --- | --- | --- |
| `gvisor user:google` | `gvisor-containerd-shim`, `gvisor-website` | **`google/gvisor`** |
| `oncall user:grafana` | `amixr-api-go-client` | **`grafana/oncall`** |
| `llamafile user:Mozilla-Ocho` | `llamafile-rag-example`, `llamafile-llamaindex-examples` | **`Mozilla-Ocho/llamafile`** |
| `safetensors user:huggingface` | — (**0**) | **`huggingface/safetensors`** |

⇒ 📌 **`rc=0` ∧ `NO_RESULT` es condición NECESARIA Y NO SUFICIENTE de una mudanza.** Los dos casos del
pase 55 (`OpenHands`, `casbin`) siguen siendo mudanzas verificadas por evidencia independiente; lo que
no vale es la **inferencia general**. Y el **11 %** que el pase 55 publicó era **artefacto de muestreo
de las primeras 18**: la tasa real de direcciones no resolubles es **2,8 %**, cinco veces menor.

🔴 **Consecuencia que alcanza a `energy`:** su pase 50 cerró re-sondeando **25/25 repos con
`ls-remote`** y lo declaró *verificación*. `ls-remote` **sigue renombrados** y `raw.githubusercontent`
**también** (medido aquí: `All-Hands-AI/OpenHands` y `casbin/casbin`, ambos mudados, dan `rc=0` y
`HTTP 200`). ⇒ **Ningún canal de este entorno certifica que una dirección publicada siga siendo la
canónica. Las afirmaciones de la forma «N/N verificadas» no están soportadas por el entorno.**

**Las 8 muertas, leídas una a una** (deuda 6), con `ls-remote rc=128` **y** `raw` `404`:

| Dirección | Dónde se publicó | Nota |
| --- | --- | --- |
| [`Arid-carrotpudding634/Freequick-Suite`](https://github.com/Arid-carrotpudding634/Freequick-Suite) | `agents/trending.md:3461` | ya detectada por un pase anterior ✅ |
| [`Enterprise-DNA-OS/carbon-accounting-for-claude-code`](https://github.com/Enterprise-DNA-OS/carbon-accounting-for-claude-code) | `agents/top.md:740` | fila de tabla, **marcada ahora** |
| [`GAN-jun-jpg/pillar-two-tool`](https://github.com/GAN-jun-jpg/pillar-two-tool) | `agents/top.md:2074` | fila de tabla, **marcada ahora** |
| [`cabinetoffice/gender-pay-gap`](https://github.com/cabinetoffice/gender-pay-gap) | `repos/foundations.md:4609` | fila de tabla, **marcada ahora** |
| [`hanzoai/sign`](https://github.com/hanzoai/sign) | `agents/top.md:1357` | fila de tabla, **marcada ahora** |
| [`zovo-one/mcp-maintenance-log`](https://github.com/zovo-one/mcp-maintenance-log) | `agents/top.md:1909` | fila de tabla, **marcada ahora** |
| `owner/repo` | `agents/top.md:2928` | 🟢 **falso positivo DE MI EXTRACTOR**: es una URL de ejemplo **en prosa**, no una fila. El `grep` no distingue plantilla de dato |
| `this-definitely-does-not-exist-xyz123/nope` | control deliberado de un pase anterior | ✅ sigue muerto, como debe |

🥇 **Una muerta de cada 238 direcciones publicadas, y cinco filas de tabla corregidas.** La KB
contenía **0,42 %** de direcciones realmente muertas — mucho menos de lo que el pase 55 temía, y el
hueco `2055-G8` se cierra con número en vez de con sospecha.

---

### 🔴🔴🔴 HALLAZGO 5 — EL PROXY FABRICA LIVENESS: UN `200` QUE NO ES DEL ORIGEN (`2056-R1`)

Para distinguir mudanza de ausencia probé los **redirects** de `github.com/<owner>/<repo>` con
`curl -D -`. Devolvió **`200` sin `Location` para las 32** direcciones. Conclusión aparente: ninguna
está mudada. **Conclusión real: la primera línea del volcado de cabeceras era el
`HTTP/1.1 200 Connection established` del CONNECT del proxy, no la respuesta del origen.**

Repetido con `-w '%{http_code}'`, el origen contesta **`403` a TODO**, incluidas:

| Dirección | `%{http_code}` |
| --- | --- |
| `langchain-ai/langchain` (vivísima) | **403** |
| `google/gvisor` | **403** |
| `this-definitely-does-not-exist-xyz123/nope` | **403** |
| `qwzflarnek/jamas-existio-56` (inventada en el acto) | **403** |

⇒ 🔴 **`github.com` está bloqueado por política de red, y su modo de fallo a través del proxy
FABRICA EXISTENCIA.** Es el primer canal de este plano que miente en la dirección peligrosa: los otros
callan o niegan; éste **afirma**. 🟢 **Crédito a quien lo midió antes: que `curl -sI` sobre
`github.com` devuelve `403` indistintamente ya estaba escrito en `agents/top.md:2928` por un pase
anterior, y `energy` lo tenía en su nota de entorno. Lo nuevo de este pase es el MECANISMO del
disfraz** —que con `-D -` el `200` del CONNECT del proxy ocupa la primera línea del volcado y se lee
como estado del origen—, **que es lo que convierte un canal mudo en un canal mentiroso.** 📌 **Lo delató el control negativo con nombre inventado, y nada
más** — la nominación nº 5 del pase 54 (*toda convergencia lleva control negativo*) acaba de pagarse
sola. Y el corolario operativo: **`-D -` no sirve para leer el estado del origen detrás de un proxy;
hay que pedir `%{http_code}`.**

---

### 🥇🥇 HALLAZGO 6 — TRES EJES, TRES CORPUS, Y EL AND-DE-PALABRAS ES ESTRUCTURALMENTE INÚTIL EN INGLÉS JURÍDICO

Ejecutada la deuda 11/13 heredada de `energy` (emparejar cada frase con su AND-de-palabras **y** con
el fragmento de símbolo, **en los dos sentidos**). Misma pregunta, tres formas:

| Eje | Consulta | `total_count` | Qué indexa, leído fila a fila |
| --- | --- | --- | --- |
| Frase | `"shall terminate the mandate"` | **169** | 🥇 **el TEXTO** — el top-25 es casi todo espejo del art. 22/54 |
| AND-de-palabras | `terminate mandate authorised representative provider` | **23.552** | 🔴 **el DICCIONARIO** — el top-11 son `vocab.txt` y vocabularios BPE |
| Símbolo | `authorised_representative` | **1.128** | 🥇 **la IMPLEMENTACIÓN** — `ynotbhatc/rego_policy_libraries`, políticas rego de la CRA |

🔴🔴 **ESPECIE NUEVA DE RUIDO, Y ES ESTRUCTURAL, NO ACCIDENTAL (`#342`).** Un fichero de vocabulario
de tokenizador **contiene todas las palabras del idioma**, así que **satisface cualquier AND de
palabras inglesas corrientes**. ⇒ **El eje AND-de-palabras no está «sucio» en inglés jurídico: está
DERROTADO POR CONSTRUCCIÓN**, porque el corpus de GitHub contiene objetos que son, literalmente, la
lista de todas las palabras. Ningún refinamiento del término lo arregla.

🥇 **Y `P6` acertó con su mecanismo:** el eje de símbolo **cambió el veredicto sobre la EXISTENCIA**
—encontró una implementación permisiva y viva del deber de representante que la frase no alcanzó— y
**no lo cambió sobre la oferta entregable del plano**, porque implementa la **CRA**, no el AI Act, y
**no modela el intervalo** (`terminate`=0, `successor`=0, `withdraw`=0, `cease`=0, `expiry`=0,
`valid_until`=0, `end_date`=0, `gap`=0; sólo `termination`=1). 📌 **El cero de una KB es siempre
«cero bajo la forma con que se midió», y hay que escribir la forma al lado del cero.**

---

### 🥇🥇 HALLAZGO 7 — DOS REGLAMENTOS EUROPEOS, LA MISMA FIGURA, FUERZA NORMATIVA OPUESTA

[`ynotbhatc/rego_policy_libraries`](https://github.com/ynotbhatc/rego_policy_libraries) —
**Apache-2.0** (`LICENSE` **11.357 B** leído, `sha256₁₂ c71d239df917`), **26 ★**, rama `main`, push
**2026-12-17 (hoy)**, **53 ficheros de CRA** y 2 de NIS2— implementa el **art. 18 de la CRA**
(representante autorizado) como política `rego` con pruebas. Y clasifica la terminación del mandato
por incumplimiento del fabricante como **`good_practice`**, con este comentario literal:
*«Good practice (not a requirement of the regulation)»*.

| | AI Act art. 22(4) | CRA art. 18 |
| --- | --- | --- |
| Terminar el mandato ante incumplimiento | **`shall terminate`** — obligación | **no es requisito** (según el autor de la implementación) |
| Implementación abierta del deber | **ninguna medida** | **Apache-2.0, con pruebas, viva hoy** |

⇒ 🔴 **La implementación abierta existe para el reglamento donde el acto NO es obligatorio, y no
existe para aquel donde SÍ lo es.** Para una propuesta: si un cliente pide *«cumplimiento de
representante autorizado»*, **la pregunta que decide la arquitectura es cuál de los dos reglamentos
le aplica** — en uno el agente puede limitarse a avisar, en el otro **tiene que actuar**.
⚠️ **Reserva declarada (`2056-G2`):** la lectura de la CRA se apoya en el comentario del propio autor
y en un **resumen secundario alemán** (`think-ahead-technologies/knowledge-base-workshop`, que declara
*«only the Official Journal text is binding»*); `terminate`=0 y `termination`=0 **en ese resumen**, y
un cero en un resumen **no es un cero en el reglamento**. Falta el art. 18 en primario.

---

### 🥇 HALLAZGO 8 — UNA SÉPTIMA CAUSA DE `NOASSERTION`, Y POR UNA VEZ ES LA BUENA: `STRATIFIED_GRANT`

[`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) sale `NOASSERTION` en
el índice. Su `LICENSE` (**2.320 B**, `sha256₁₂ fad236940f22`, leído entero) declara **dos
concesiones para dos estratos del mismo repositorio**:

1. **El texto legal** — © Unión Europea, reutilización autorizada por la **Decisión 2011/833/UE**, con
   los arts. 3 y 6 citados literalmente, más el disclaimer de autenticidad (*«only the legislation …
   published in the paper editions of the Official Journal … is deemed authentic»*).
2. **La disposición y las herramientas** (el troceado por artículo, el historial en commits fechados
   por el día de entrada en vigor, las tablas) — **CC0 1.0**.
3. Y una **lista declarada de transformaciones**: *«Changes made by Lexifina: … spacing, quotation
   marks and dashes were normalised … The wording of the law was not changed.»*

🥇 **El clasificador dice «sin licencia» sobre la mejor postura documentada de todo el plano.** Y el
contraste lo cierra: `manfredjr/legal-br` es **MIT** y el contenido que republica —la página del
DOU— es **CC BY-ND 3.0**, declarado en el pie del propio texto. **Misma estratificación, sin
declarar.** ⇒ 📌 **En corpus jurídicos la estratificación es la norma y declararla es la excepción.
El `LICENSE` de un repositorio de leyes NO gobierna el texto que republica**, y `spdx_id` no tiene
forma de decirlo. Séptima causa de la sonda: **`STRATIFIED_GRANT`** (las seis anteriores, en `energy`
pase 51 y en los pases 45-50 de aquí).

---

### 🔴 HALLAZGO 9 — LA KB SE MIDE A SÍ MISMA (`2056-R2`)

`"terminate the mandate" "Cyber Resilience"` → **12 hits**, y uno es
**`gmilano/enterprise-kb`, `agents/trending.md`**. Este KB es público y está indexado, así que **su
propia prosa ha entrado en el canal que usa para medir.** ⇒ Vale para toda la flota: a partir de
cierto número de pases, **una KB que publica sus mediciones acaba encontrándose a sí misma**, y un
recuento que la incluya está contando su propia voz como evidencia externa. **Se excluye con
`-repo:gmilano/enterprise-kb` y, mejor, se declara.**

---

### 🔵 HALLAZGO 10 — `path:` SE ANCLA EN LA RAÍZ, Y UN PREFIJO ANIDADO DEVUELVE 0 (`2056-R3`)

`path:fontes-md/anpd` → **0**. `path:legal-br-skill/legal-br/fontes-md/anpd` → **13**. El mismo
repositorio, el mismo directorio, y la diferencia es que el primer prefijo no arranca en la raíz. 🔴
**Un prefijo mal anclado devuelve cero, que se lee EXACTAMENTE igual que una ausencia** — y de hecho
estuve a punto de cerrar la nominación nº 3 como *«no está en primario»*. **Así se encontró la Res.
18/2024.** 📌 Es el mismo patrón que el hallazgo 5 y que `T384`: en este entorno, **el cero barato es
casi siempre un cero del canal, no del mundo.**

---

### 🥇 HALLAZGO 11 — `vertreterlos`: LAS 18 FILAS, LEÍDAS UNA A UNA

`P5` predijo que `vertreterlos` sería el token más limpio del pase por no nombrar ninguna primitiva de
software. **Acertó el mecanismo y el plano sigue vacío:**

| Sentido | Filas | Ejemplo |
| --- | --- | --- |
| Procesal (parte sin representación en juicio) | **7** | OGH austriaco, BGE/BGer suizo (`lexifina/*-caselaw`) |
| Insolvencia / societario (persona jurídica sin órgano) | **6** | `LexaurinTheDog/Komentar-DE-INSO-1994` (**Apache-2.0**) |
| Ruido de software | **3** | `Heumayr/Quizzer` — `Stellvertreter` como patrón en C# |
| Ruido de texto | **1** | interlineal de Salmos |
| 🥇 **Hallazgo lateral** | **1** | [`pzauner/eu-law-lean`](https://github.com/pzauner/eu-law-lean) — **MIT** (`1.084 B`), **la NIS2 formalizada en el demostrador Lean** |
| **Del plano (representante de producto)** | **0** | — |

⇒ 📌 **`T385` de `energy` se repite en alemán**: una palabra, **tres sentidos jurídicos**, y el del
plano es justo el que no existe. Lo nuevo es que aquí los tres sentidos conviven **en el mismo
idioma y el mismo canal**, así que ni siquiera cambiar de idioma los separa. Y `pzauner/eu-law-lean`
abre una categoría que esta KB no tenía: **derecho europeo como objeto formal verificable**.

---

### 📊 PUNTUACIÓN DEL SOBRE SELLADO DEL PASE 56

**`compose/predictions_pase56.md`, `10.839 B` / `sha256₁₂ 6c13baf8ef7e`, sellado
`2026-12-17T21:46:00Z` ANTES de la primera búsqueda** (copia fuera del repo verificada con `cmp`).
🆕 **Primer pase que puntúa CONCLUSIÓN (`C`) y MECANISMO (`M`) por separado** (deuda 12 heredada de
`energy` pase 51, donde dos predicciones acertaron el *qué* y fallaron el *porqué* por llevarlos
sellados juntos). **Resultado: 8 conclusiones y 8 mecanismos = 16 asertos — 11 aciertos, 2 parciales,
3 fallos.**

| | Conclusión | Mecanismo | Lo medido |
| --- | --- | --- | --- |
| **`P1`** | ✅ **ACIERTO** | 🔴 **FALLO** | `C1`: tasa no resoluble **2,24 %**, dentro del 1-11 % predicho, sobre **1.428** direcciones (no 40). `M1`: **refutado** — no son mudanzas sino repos **no indexados**; y el 11 % del pase 55 era artefacto de muestreo. **El mecanismo fallado vale más que la conclusión acertada.** |
| **`P2`** | ✅ **ACIERTO** | ✅ **ACIERTO** | `C2`: `without undue delay`/`withdraw`/`cease` = **0 exactos en 6/6**. `M2`: el deber está redactado como condición previa del **proveedor** (*«Prior to making … available»*), no como estado continuo. ⚠️ **Acierto con reserva: el predicado nombró una sola palabra-reloj y por poco esconde `immediately`.** |
| **`P3`** | ✅ **ACIERTO** | ⚠️ **PARCIAL** | `C3`: Brasil tiene el intervalo nombrado (art. 4). `M3`: predije que la diferencia la hacía **reportar a una autoridad**; lo medido es que la hace **colocar el deber en la organización** (art. 8). Corea **reporta al MSIT y aun así no tiene regla de relevo** ⇒ reportar no basta. |
| **`P4`** | 🔴 **FALLO** | 🔴 **FALLO** | `C4`: **la resolución SÍ está en primario** (DOU, 15.233 B, repo MIT). `M4`: mi mecanismo («la ANPD no tiene comunidad de desarrolladores») **es falso**: hay un corpus ANPD de 13 ficheros y una skill LGPD de **387 ★**. 🥇 **El mejor fallo del pase: cierra `2055-G5`.** |
| **`P5`** | ⚠️ **PARCIAL** | ✅ **ACIERTO** | `C5`: el orden predicho (`cease` más sucio … `vertreterlos` más limpio) **se sostiene**, pero los positivos entrecomillados resultaron **inmedibles** (8,4 M y 19,1 M: no se pueden leer fila a fila, se publican como `≤ N`). `M5`: ✅ la contaminación va con la **popularidad del token como concepto de software**. |
| **`P6`** | ✅ **ACIERTO** | ✅ **ACIERTO** | Cambió el veredicto sobre **existencia** (la librería rego) y **no** sobre la oferta entregable (CRA, no AI Act; 8 de 9 términos del intervalo en cero). |
| **`P7`** | ✅ **ACIERTO** | ✅ **ACIERTO** | `C7`: APAC no sale delgada **y** Corea no tiene plazo del intervalo —ninguna fuente revisada lo fija, y el **procedimiento de relevo no está publicado**—; North America sigue sin la figura. `M7`: su equivalente funcional es el **agente registrado** societario, no una figura de IA. |
| **`P8`** | ✅ **ACIERTO** | ✅ **ACIERTO** | **22.º pase sin host normativo primario.** `raw.githubusercontent.com` `200`; `gh api repos/{owner}/{repo}` `403` fuera de `gmilano/*`. 🆕 **Y un modo de fallo nuevo que el sobre no previó: `github.com` da `403` y el proxy lo disfraza de `200`** (hallazgo 5). |

🥇🥇🥇 **RESULTADO DE MÉTODO, Y JUSTIFICA LA DEUDA 12 EN UN SOLO PASE.** `P1` habría contado como
**acierto limpio** con mecanismo y conclusión sellados juntos: la tasa cayó dentro del rango
predicho. Separados, se ve que **acerté el número y me equivoqué de fenómeno** — y el fenómeno
equivocado (*«hay mudanzas»*) es justo el que esta KB había publicado como regla para toda la flota.
📌 **Sellar el mecanismo aparte no mejora la puntuación: impide que un número correcto blinde una
explicación falsa.**

🔴 **Y LA LÍNEA PERDIBLE, POR FIN BIEN DECLARADA.** El pase 55 aprendió que la predicción peligrosa es
la **heredada del propio historial**, y mandó declarar perdible *«lo que creas MÁS seguro si la fuente
de esa seguridad es tu propio historial»*. Declaré `P2` por esa razón y **`P2` acertó**. Las dos
derrotas limpias fueron **`P4`** (que daba por imposible lo que una nominación de mi propio pase 55
ordenaba intentar) y **`M1`** (que repetía una regla de mi propio pase 55). ⇒ 📌 **La regla acertó de
pleno en el DIAGNÓSTICO y falló en el OBJETIVO: lo peligroso no era lo que yo creía más seguro, sino
TODO LO QUE VENÍA DEL PASE ANTERIOR, incluido lo que el pase anterior declaró como hueco.**

## 2026-12-15 — quincuagesimoquinto pase — **Puerta 29: el mandato termina a mitad del reloj — y el hallazgo es que el AI Act EXTINGUE LA CUSTODIA DEL EXPEDIENTE EXACTAMENTE EN EL CASO EN QUE EL EXPEDIENTE IMPORTA: el deber de 10 años es una TAREA DEL MANDATO (art. 22(3)(b)), el art. 22(4) obliga a terminar el mandato cuando el proveedor incumple, y `successor`/`handover`/`transfer of mandate` dan CERO en 7 espejos del art. 22 y 5 del art. 54. Y la inversión regional del pase: BRASIL TIENE LA REGLA DE SUCESIÓN QUE LA UE NO TIENE**

**La puerta.** La **Puerta 28** (pase 54) midió *quién* está legitimado y descubrió que el único
acto autónomo del representante es **dimitir**. La **Puerta 29**, nominada explícitamente por el
pase 54 (nominación nº 2), pregunta lo que quedó fuera: **¿qué pasa con un informe de incidente
EN CURSO cuando el mandato se extingue? ¿Quién conserva los 10 años tras la dimisión? ¿Hereda el
sucesor el expediente abierto?**

---

### 🥇🥇🥇 HALLAZGO 1 — EL DEBER DE 10 AÑOS ES UNA *TAREA DEL MANDATO*, Y NADA LO REASIGNA CUANDO EL MANDATO MUERE

Medido sobre **7 espejos del art. 22 de 7 dueños distintos** y **5 del art. 54** (el gemelo GPAI),
todos `HTTP 200` por `raw.githubusercontent.com`. Recuentos con **frontera de palabra**, no por
subcadena (véase el hallazgo 4):

| Término | art. 22 (n=7) | art. 54 (n=5) | art. 73 (n=4) | Acuerdo |
| --- | --- | --- | --- | --- |
| `successor` | **0** | **0** | **0** | idéntico en los 16 espejos |
| `handover` | **0** | **0** | **0** | idéntico en los 16 espejos |
| `transfer of mandate` | **0** | **0** | — | idéntico en los 12 espejos |
| `assign` | **0** | **0** | — | idéntico en los 12 espejos |
| `resign` | **0** | **0** | — | idéntico en los 12 espejos |
| `terminate` / `termination` | **1 / 1** | **1 / 1** | **0 / 0** | idéntico |
| `10 years` | **1** | **1** | — | idéntico |
| `mandate` | **8** | **8** | **0** | idéntico |

🔴 **La estructura, leída en el articulado y no inferida:** el art. 22(3) dice *«the mandate shall
empower the authorised representative to carry out the following tasks»* y **dentro de esa lista**,
en la letra (b), coloca el deber de conservar la documentación **10 años**. El deber **no es del
representante: es del mandato.** El art. 22(4) obliga a **terminar** el mandato y a informar
*inmediatamente* a la autoridad de vigilancia de mercado (en el art. 54(5), a la **AI Office**).

⇒ **Cuando el mandato se extingue, se extingue el instrumento que crea el deber, y el Reglamento
no lo reasigna a nadie.** No al ex-representante (la tarea venía del mandato que ya no existe), no
al sucesor (`successor` ×0 en 16 espejos), y no al proveedor, que está en un tercer país.

### 🥇🥇🥇 HALLAZGO 2 — Y LA INVERSIÓN: EL DISPARADOR DE LA TERMINACIÓN ES PRECISAMENTE EL INCUMPLIMIENTO DEL PROVEEDOR

El art. 22(4) no da al representante una facultad discrecional de renuncia: le **obliga** a
terminar *«if it considers or has reason to consider the provider to be acting contrary to its
obligations»*. 🔴 **Es decir: el Reglamento ordena extinguir la custodia del expediente de
conformidad exactamente en el único escenario en que ese expediente es la prueba que hará falta
—un proveedor incumplidor en un tercer país.**

🥇 **Cuanto mejor hace su trabajo el representante (detectar y terminar), más completamente pierde
su guardián la evidencia.** Es la misma forma lógica que el hallazgo de `energy` en su pase 50
(oponerse al borrado **extiende** la inscripción de 3 a 24 meses): **el acto diligente produce el
resultado contrario al que el equipo que lo implementa espera.**

### 🥇🥇 HALLAZGO 3 — PERO EL RELOJ DEL ART. 73 NO SE ROMPE, PORQUE NUNCA FUE DEL REPRESENTANTE

La otra mitad de la Puerta 29, y la respuesta es tranquilizadora por una razón incómoda. Dentro
del art. 73 (4 espejos): **`authorised representative` ×0, `mandate` ×0, `Article 22` ×0.** El
obligado a notificar es el `provider` (**×8** con frontera de palabra) y el `deployer` (**×5**).

⇒ **A un informe de incidente en curso no le pasa NADA cuando el mandato termina: nunca fue el
informe del representante.** Lo que la terminación destruye es el art. 22(3) *in fine* —el mandato
que habilita al representante a **ser destinatario** *«in addition to or instead of the provider»*—.

🔧 **La terminación del mandato no rompe el DEBER: rompe la DIRECCIÓN.** La autoridad conserva su
plazo y pierde a su interlocutor. Para un cliente: el riesgo no es el informe que no llega, es el
**proveedor que ya no es alcanzable** mientras el plazo corre.

### 🥇🥇🥇 HALLAZGO 4 — EL CANAL DE CENSO NO ANCLA PALABRAS: LAS COMILLAS AGRUPAN, NO DELIMITAN

`2054-R2` diagnosticó un sobrerrecuento de 634× en `"filer agent"` y la nominación nº 3 ordenó
poner una sonda `NOT <supercadena>` junto a cada recuento. **Este pase midió el mecanismo y la
nominación resulta ser insuficiente en principio.** Control del canal, sobre `search/code`:

| Consulta | `total_count` | Palabra completa equivalente | Veredicto |
| --- | --- | --- | --- |
| `"rofiler agent"` | **203.776** | `"profiler agent"` = **203.776** | **IDÉNTICO** |
| `"andatory"` | **25.886.720** | `"mandatory"` = **25.886.720** | **IDÉNTICO** |
| `"andated"` | **1.687.552** | `"mandated"` = **1.695.744** | 99,5 % |
| `"andate"` | **8.093.696** | `"mandate"` = **7.118.848** | **el fragmento da MÁS** |
| `"ilty of the provider"` | **3** | — | fragmento largo, aún con hits |

🔴 **El entrecomillado de `search/code` es BÚSQUEDA DE SUBCADENA LITERAL, sin ningún anclaje de
frontera de palabra.** Por eso `"andate"` supera a `"mandate"`: lo contiene.

⇒ **Todo recuento entrecomillado publicado por esta KB en 55 pases es una COTA SUPERIOR, no un
recuento.** Y la sonda `NOT <supercadena>` **no puede completarse**: las supercadenas de un token
no son enumerables (`mandate` ⊂ `mandated`, `mandates`, `mandatee`, …).

🥇 **Pero hay una clase inmune, y es justo sobre la que descansa el hallazgo del pase 54: EL CERO.**
Si la subcadena no aparece, la palabra tampoco. **Los ceros son exactos; los positivos son cotas.**
El hallazgo 1 del pase 54 era sólido por una razón que su autor no enunció.

🔧 **Regla: publica recuentos positivos como `≤ N`, o mídelos con `grep` de frontera sobre bytes
clonados —que es lo que esta KB ya hace para el sustrato—.** Aplicado aquí: pase 54 publicó
`provider ×10` en el art. 73; **el recuento real con frontera de palabra es 8** (`2055-R1`).

### 🥇🥇🥇 HALLAZGO 5 — SE PUEDE MEDIR LA VIGENCIA, Y LA LEY DE `energy` QUEDA COMPLETADA

`energy`/pase 50: *la convergencia mide acuerdo, no vigencia*. **Este pase encontró cómo medir la
vigencia, y no es contando espejos que concuerdan: es encontrando UNO que declare un CELEX
CONSOLIDADO y diferenciarlo contra el original.**

De los 8 espejos del art. 22, **`mleiwe/ox_alpha_ait_hackathon_2026` declara
`celex: 02024R1689-20260727`** (texto **consolidado** a 27-07-2026, `source_url` a
`publications.europa.eu`, `retrieved: 2026-09-12`). El ancla que esta KB usa desde hace doce pases,
`xerj-org/corpus-eurlex-core`, declara **`CELEX:32024R1689`** — el prefijo `3` es el **acto
original**; el `0`, el **consolidado**.

**Resultado, con la maquetación eliminada:**

| Artículo | Original `32024R1689` | Consolidado `02024R1689-20260727` | Delta sustantivo |
| --- | --- | --- | --- |
| **art. 22** | 2.469 chars | 2.464 chars | **5 chars = los marcadores `(a)`–`(e)`** |
| **art. 54** | 1.834 chars | 1.830 chars | **4 chars = los marcadores `(a)`–`(d)`** |
| **art. 73** | 3.255 chars | 3.255 chars | **0** |

🥇 **Los tres artículos son SUSTANTIVAMENTE IDÉNTICOS entre el acto original y la consolidación de
27-07-2026: ninguna enmienda los tocó.** Doce pases de citar el `32024R1689` quedan **respaldados**
—y sólo ahora, y sólo porque un espejo declaró su consolidación—.

### 🥇🥇🥇 HALLAZGO 6 — LA TRAMPA, Y ES LA MÁS CARA DEL PASE: LA MÉTRICA DE CONVERGENCIA SEÑALA EN CONTRA DEL ESPEJO CITABLE

**El espejo consolidado era el DISIDENTE.** Con el normalizador honesto, la convergencia del art. 22
da **3/7**, y los tres que coinciden byte a byte son `lexifina`, `shepard` y `xerj`. **De esos tres,
`lexifina` y `shepard` no declaran absolutamente nada** (clase `UNDATED` de `T357`). El único
espejo con procedencia primaria, consolidada y fechada **quedaba fuera de la mayoría, por cinco
caracteres de maquetación.**

Y la simétrica, en el art. 73: `xerj` aparecía como disidente (`be5939c1ecc6`, 3.428 chars frente a
3.255 de los demás) **porque su bloque de procedencia estaba dentro de la región comparada.** Al
anclar el cuerpo y excluir la cabecera: **4/4 idénticos.**

🔴 **Las dos disidencias aparentes eran artefactos del instrumento, y las dos cayeron sobre los dos
espejos de mejor procedencia. Una métrica de convergencia calculada sobre el fichero entero premia
sistemáticamente a los espejos que BORRAN SU PROPIA PROCEDENCIA.** Es una presión de selección
hacia la fuente no citable.

🔧 **La ley de cuatro miembros queda cerrada:** `automotive`/`R1086-1` *publica el normalizador, no
el número* · `energy`/pase 50 *la convergencia mide acuerdo, no vigencia* · `enterprise`/pase 54
*ni eso, mientras no pruebes que el normalizador no destruye lo que compara* · **`enterprise`/pase
55: y la región comparada debe EXCLUIR el bloque de procedencia, porque si no la métrica castiga
justo a los espejos que vale la pena citar — y la vigencia sí se puede medir, con un espejo
consolidado.**

### 🥇🥇 HALLAZGO 7 — EL CONTROL NEGATIVO NECESITA DOS LECTURAS, NO UNA

La nominación nº 5 del pase 54 ordenó llevar un control negativo: una cadena canónica que el
normalizador no debe alterar. **Declarado antes de medir: `point (b) of this subparagraph`,
`Article 74(10)`, `Article 12(1)`, `Article 49(1)`.** Falló en 2 de 7 espejos
(`msidhartha7/eu-ai-act`, `mvdbastos/mb-skills`).

🔴 **Pero las cadenas faltaban YA EN EL CRUDO: el normalizador no las tocó.** `msidhartha` envuelve
cada referencia cruzada en un enlace markdown a un agregador secundario.

🔧 **Un control negativo medido sólo sobre la salida no distingue «mi normalizador lo rompió» de
«la fuente nunca lo tuvo». El veredicto es el PAR (crudo, normalizado):** ausente en ambos ⇒
`FUENTE`; presente en crudo y ausente en salida ⇒ `NORMALIZADOR`. Implementado como tres estados
en `compose/code/p55-mandato-huerfano/`.

🥇 **Y el control resultó portante por donde no lo esperaba:** el art. 22 contiene un `(b)` *en
prosa* dentro de `point (b) of this subparagraph`, que no es marcador de lista y **no** debe
eliminarse. Es exactamente la cadena que declaré como control.

### 🥇🥇 HALLAZGO 8 — `ls-remote` SIGUE REDIRECCIONES Y POR ESO NO PUEDE DETECTAR UN TRASLADO

Esta KB —y toda la flota— verifica la vida de un repo con `git ls-remote`. **Dos repos de la tabla
de este pase habían cambiado de organización:**

| Dirección antigua | `ls-remote` | `search/repositories repo:…` | Dirección real |
| --- | --- | --- | --- |
| `All-Hands-AI/OpenHands` | **rc=0** ✅ | **NO_RESULT** | **`OpenHands/OpenHands`** (95.587 ★) |
| `casbin/casbin` | **rc=0** ✅ | **NO_RESULT** | **`apache/casbin`** (20.552 ★, ahora en la ASF) |

🔴 **`ls-remote` devuelve `rc=0` sobre el nombre viejo porque GitHub redirige; `search/repositories`
no redirige y lo reporta ausente.** Cada canal acierta en una pregunta distinta.

🔧 **`rc=0` + `NO_RESULT` = EL REPO SE MUDÓ.** Una KB que use sólo `ls-remote` como sonda de vida
publicará direcciones muertas indefinidamente, **con `rc=0` como falsa tranquilidad** (`2055-R2`).

### 🥇 HALLAZGO 9 — `"transfer of mandate"` ES TÉRMINO DE ARTE EN TRES DOMINIOS SIN RELACIÓN

Los **53** hits, **27 repos distintos, y ninguno lleva el plano**: resoluciones del Consejo de
Seguridad de la ONU (`yuiseki/undocs`, ×10), el *Nordic Core Business Vocabulary* (×5), la
constitución de Hawái, el Hansard neozelandés y **los *Registros del Gran Historiador* (×4), donde
«transfer of mandate» es el Mandato del Cielo.** 🔧 **Tres dominios, un solo recuento: el canal no
puede separarlos y el número no significa nada sin su muestra leída.**

---

### 📊 PUNTUACIÓN DEL SOBRE SELLADO DEL PASE 55

**`compose/predictions_pase55.md`, `6.293 B` / `sha256₁₂ eb6e57487ab7`, sellado
`2026-12-15T11:35:12Z` ANTES de la primera búsqueda** (copia fuera del repo verificada con `cmp`
después de cada edición). **6 aciertos, 2 parciales, 2 fallos.**

| | Veredicto | Lo medido |
| --- | --- | --- |
| **`P1`** | ✅ **ACIERTO** | `2054-G2` **CERRADO**: no uno, sino **7 espejos del art. 22 de 7 dueños distintos**; los ceros del pase 54 se replican en **7/7**. |
| **`P2`** | ⚠️ **PARCIAL** | Primer miembro ✅: **4 de 8 espejos no declaran nada** (`UNDATED`). **Segundo miembro ❌: la vigencia SÍ era medible** (hallazgo 5). Es el parcial más instructivo del pase. |
| **`P3`** | ⚠️ **PARCIAL** | **Línea declarada como perdible.** El predicado exacto (`successor`/`handover`/`transfer of mandate` = 0 en el art. 22) ✅ en 7/7. **La afirmación amplia «ningún régimen del plano» ❌: Brasil la tiene** (hallazgo regional). |
| **`P4`** | ✅ **ACIERTO** | `Article 22` ×0 en el art. 73 (4 espejos) **y** `Article 73` ×0 en el art. 22 (7 espejos). Extra no predicho: `Article 22` ×0 también en el art. 54. |
| **`P5`** | ✅ **ACIERTO** | `"transfer of mandate"` = **53** (<100) y **0 repos llevan el plano**, sobre 27 repos leídos uno a uno. |
| **`P6`** | ⚠️ **PARCIAL** | La contaminación existe y **el mecanismo quedó establecido** (subcadena literal), pero mi predicado nombró `mandatory`, **que NO es supercadena de `mandate`**. El factor ≥2× se sostiene vía `mandated`+`mandates`. |
| **`P7`** | ✅ **ACIERTO** | Normalizador probado no destructivo; el control resultó portante (hallazgo 7). |
| **`P8`** | 🔴 **FALLO** | **Corea SÍ tiene deber de representante nacional**, AI Basic Act en vigor **22-01-2026**, designación reportada al MSIT. `2054-G3` **CERRADO en inglés**. |
| **`P9`** | 🔴 **FALLO** | EMEA **no** es la única con el deber escrito (Corea), y **Brasil SÍ tiene regla expresa de sustitución** — en la Res. CD/ANPD **18/2024**, no en la 15/2024 que nombré. |
| **`P10`** | ✅ **ACIERTO** | 21.º pase sin host normativo primario; `403 connect_rejected` por política de red; `raw.githubusercontent.com` `HTTP 200`; `gh api repos/…` `403` fuera de `gmilano/*`. |

🔴 **Y LA LECTURA HONESTA, QUE ES LA LECCIÓN DE MÉTODO DEL PASE: DECLARÉ MAL LA LÍNEA PERDIBLE.**
Nombré `P3` —y `P3` apenas rozó el fallo—. **Las dos derrotas limpias fueron `P8` y `P9`: las
REGIONALES. Y no las declaré perdibles porque cuatro pases consecutivos de mi propia KB habían
«establecido» que APAC está vacío y que LATAM se apoya sólo en Brasil.**

🥇 **La predicción más peligrosa no es la arriesgada que se declara: es la HEREDADA DE TUS PROPIOS
PASES ANTERIORES, porque se siente medida cuando sólo ha sido repetida.** Cuatro repeticiones
convirtieron un hueco declarado (`2053-G8`) en una creencia, y la creencia entró en el sobre como
si fuera un dato (`2055-R3`).

## 2026-12-15 — quincuagesimocuarto pase — **Puerta 28: ¿QUIÉN puede rectificar? — y el hallazgo es que el AI Act NO LO DICE: el art. 73 nombra cinco actores y ninguno es un apoderado, el art. 22 nombra ocho veces el mandato y CERO veces «report», y los dos artículos NO SE CITAN EL UNO AL OTRO EN NINGUNA DIRECCIÓN. Lo único que el representante puede hacer por su cuenta es DIMITIR. Más: `2053-G1` CERRADO con cinco espejos de cinco dueños, y la convergencia resulta ser INVARIANTE BAJO DAÑO APLICADO UNIFORMEMENTE**

**La puerta.** La **Puerta 27** (pase 53) midió *cuándo* se rectifica y *de qué pende* el
reloj, y dejó declarada su propia mitad sin medir. La **Puerta 28**, nominada explícitamente
por el pase 53 (nominación nº 2), pregunta la otra mitad: **¿quién está legitimado? ¿Puede
el que notificó mal ser rectificado POR OTRO? ¿Y qué pasa cuando el que debe rectificar ya
no es el que notificó?**

---

### 🥇🥇🥇 HALLAZGO 1 — LA LEGITIMACIÓN NO ESTÁ COLOCADA JUNTO AL DEBER, Y SE DEMUESTRA CON DOS RECUENTOS DE CERO

Medido sobre el espejo con procedencia declarada (`CELEX:32024R1689`, EUR-Lex Cellar,
`eli-subdivision id="art_73"`, *fetched* 2026-10-04):

| Artículo | Lo que nombra | Lo que NO nombra |
| --- | --- | --- |
| **art. 73** (incidente grave) | `provider` ×10 · `deployer` ×5 · `market surveillance authorit*` ×3 · `notified body` ×1 · `Commission` ×2 | `authorised representative` **×0** · `on behalf of` **×0** · `successor` **×0** · `importer` **×0** · `distributor` **×0** |
| **art. 22** (representante autorizado) | `mandate` ×8 · `terminate` ×1 | `report` **×0** · `incident` **×0** · `serious incident` **×0** · `Article 73` **×0** · `successor` **×0** |

🔴 **LOS DOS ARTÍCULOS NO SE REFERENCIAN EL UNO AL OTRO EN NINGUNA DIRECCIÓN.** El que crea
el deber de informar no menciona al apoderado; el que crea al apoderado no menciona el
deber de informar.

🥇 **Y con eso esta KB puede ARBITRAR UNA DISCREPANCIA VIVA ENTRE DOS FUENTES DE ASESORÍA
POR MEDICIÓN PRIMARIA**, que es lo más fuerte que un KB puede hacer. Una guía sostiene que
la notificación del art. 73 «sigue siendo responsabilidad del *provider*»; otra sostiene que
el representante «es el canal por el que los *providers* de tercer país notifican incidentes
graves». **La segunda no tiene base textual en ninguno de los dos artículos.** La frase que
lo zanja está en el subpárrafo final del art. 22(3) y ninguna de las dos la cita:

> «The mandate shall empower the authorised representative **to be addressed**, in addition
> to or instead of the provider, by the competent authorities, on all issues related to
> ensuring compliance with this Regulation.»

🔧 **«TO BE ADDRESSED … INSTEAD OF THE PROVIDER» ES ENTRANTE. EL REGLAMENTO LE DA AL
REPRESENTANTE UN BUZÓN, NO UNA PLUMA.**

### 🥇🥇🥇 HALLAZGO 2 — LO ÚNICO QUE EL REPRESENTANTE PUEDE HACER POR SU CUENTA ES DIMITIR

El mandato del art. 22(3) enumera cinco tareas (a)-(e), y **sólo una es de corrección**:
(e), *«ensure that the information referred to in point 3 of Section A of Annex VIII is
correct»* — **y recae sobre el ASIENTO REGISTRAL, no sobre el informe de incidente.**

⇒ 🥇 **En el AI Act, el poder de CORREGIR y el deber de INFORMAR viven en actores distintos
sobre objetos distintos.** Nadie recibe la facultad de corregir el informe AJENO.

Y el art. 22(4), que es el único acto autónomo del representante contra el interés de su
poderdante:

> «The authorised representative **shall terminate the mandate** if it considers or has
> reason to consider the provider to be acting contrary to its obligations … it shall
> immediately inform the relevant market surveillance authority, as well as, where
> applicable, the relevant notified body, about the termination of the mandate and the
> reasons therefor.»

🔴 **LA RESPUESTA DEL REGLAMENTO A «EL QUE NOTIFICÓ ESTÁ MAL Y NO LO ARREGLA» NO ES «QUE LO
CORRIJA OTRO»: ES «QUE EL REPRESENTANTE SE VAYA Y DIGA POR QUÉ».** El mecanismo de
corrección es **salida con aviso**, no sustitución.

🔧 **CONSECUENCIA DE DISEÑO, Y ES LA VENDIBLE:** un sistema que modela al representante como
un delegado con permiso de escritura está modelando lo que no es. **Su única escritura
autónoma es sobre el ciclo de vida del propio mandato — `terminate(motivo)` — y va dirigida
al REGULADOR, no al expediente.** Todo producto de cumplimiento del AI Act que esta KB ha
censado construye «el representante presenta por cuenta del proveedor», que el Reglamento no
autoriza, y **ninguno construye el evento `terminate_mandate`, que sí exige.**

### 🥇🥇🥇 HALLAZGO 3 — `2053-G1` CERRADO: CINCO ESPEJOS, CINCO DUEÑOS — Y LA CONVERGENCIA ES INVARIANTE BAJO DAÑO APLICADO UNIFORMEMENTE

La nominación nº 1 pedía un segundo espejo de `CELEX:32024R1689` de dueño distinto. Se
localizaron **ocho**, todos `HTTP 200`, **cinco** con el art. 73 completo (hasta el numeral
11). Normalizados con el normalizador que este pase publica:

**4 de 5 son IDÉNTICOS BYTE A BYTE** (`sha256₁₂ df36d63fb3ba`, 4.014 B): `xerj-org`,
`lexifina`, `AveryM-code`, `nyelugo`. El quinto (`msidhartha7`) difiere en **2 bytes sobre
4.014 = 99,95 % idéntico**, y los dos están explicados: `point (49) (b)` y `Article 77 (1)`,
espacios sobrantes que **su propio scraper** dejó al convertir enlaces markdown.

✅ **`2053-G1` SE CIERRA: cinco dueños independientes, cero varianza textual sustantiva. La
cadena de custodia de doce pases queda respaldada.**

🥇🥇🥇 **PERO EL HALLAZGO DE MÉTODO ES OTRO, Y ES EL DEL PASE.** Para cerrar el último byte
añadí una cuarta corrección al normalizador. Da **5/5**. Y **daña el texto oficial**:
convierte `point (49)(b)` en `point(49)(b)` **en los cinco espejos por igual**.

⇒ 🔴 **LA CONVERGENCIA ES INVARIANTE BAJO DAÑO APLICADO UNIFORMEMENTE. Un defecto del
normalizador que golpea a todas las entradas del mismo modo no REDUCE la convergencia: LA
FABRICA.** La serie de este pase, sobre espejos que nunca cambiaron, fue
**3/5 → 4/5 → 4/5 → 4/5 → 5/5**: cinco revisiones, cinco números, un solo corpus.

📌 **La ley de tres miembros queda completa, y la escribieron tres industrias:**
`automotive`/`R1086-1` — *publica el normalizador, no el número*. `energy`/pase 50 — *la
convergencia mide acuerdo, no vigencia*. **`enterprise`/pase 54 — la convergencia ni
siquiera mide acuerdo mientras no se demuestre que el normalizador no está destruyendo lo
que compara.**

### 🥇🥇 HALLAZGO 4 — ENTRECOMILLAR NO ANCLA FRONTERAS DE PALABRA: UN SOBRERRECUENTO DE 634×

`"filer agent"` = **201.728** en `search/code`. En 30 resultados muestreados, los que tratan
de representación legal son **0**: son *pro**filer** agents* de JVM.

| Consulta (índice: `search/code`) | Recuento |
| --- | --- |
| `"profiler agent"` | **203.776** |
| `"filer agent"` | **201.728** ⇐ el 99,0 % es la supercadena |
| `"filer agent" NOT profiler` | **318** |
| `"filing agent"` (el término correcto en EDGAR) | 12.608 |
| `"EDGAR filer"` | 1.648 |

🔧 **Modo de fallo de canal NÚMERO SIETE de esta flota, y es nuevo: SUBCADENA A TRAVÉS DE
FRONTERA DE PALABRA.** La polisemia es un token con dos sentidos; esto es **un token que no
es un token.** El remedio no es más comillas: es **medir la supercadena y restar.**

### 🥇🥇 HALLAZGO 5 — LA SONDA DE LICENCIA NECESITA UN CUARTO ESTADO, Y ESTE CORRE OPTIMISTA

`energy`/`T381` hizo la sonda de tres estados (`FOUND` / `NOT_FOUND` /
`NOT_COPYRIGHTABLE`). Este pase mide un cuarto: **`lexifina/european-union-law` TIENE un
fichero `LICENSE`, y ese fichero no concede nada** — contiene una declaración de
PROCEDENCIA («*The legal texts are acts of the European Union as published by the
Publications Office … in EUR-Lex and its Cellar repository*»). La sonda de dos estados lee
`HTTP 200`, anota «licencia encontrada», y **no se ha concedido nada.** GitHub, que la lee
bien, reporta `NOASSERTION`.

🔴 **`FOUND_BUT_NOT_A_GRANT`. Y es la dirección cara: el error de `T381` corría PESIMISTA
—descartabas el corpus más libre del repositorio—; éste corre OPTIMISTA —publicas sobre un
corpus que nadie te concedió.** Signos opuestos, misma sonda de dos estados.

### 🥇 HALLAZGO 6 — PRECISIÓN SOBRE CONTENIDO vs SOBRE DESCRIPCIÓN: 6/6 CONTRA 1/6

La nominación nº 3 exigía no volver a publicar precisión medida sobre descripciones. Seis
repos EDGAR, todos con descripción impecable de herramienta EDGAR — **precisión por
descripción 6/6 = 100 %.** Medidos sobre CONTENIDO (`filer`, `8-K/A`, `8-K12B`,
`power of attorney`): **sólo `dgunning/edgartools` lleva el plano. Precisión real 1/6 =
17 %.** `lefterisloukas/edgar-crawler` da **0 en los cuatro términos**.

### 🔴 AUTOCRÍTICA — EL ARNÉS PILLÓ A SU AUTOR, Y EN EL DEFECTO EXACTO QUE EL ARNÉS DENUNCIA

`P9` acertó. Al escribir `standing.py` puse la cuarta corrección —la que daña el texto— como
**corrección por defecto**, *mientras redactaba el aviso de no ponerla nunca*. La aserción
`assert 'point (49)(b)' in honest` falló en la primera ejecución. **La corrección quedó
movida detrás de una bandera explícita, documentada como lo que es, y con el incidente
escrito en el propio fichero.** Es el segundo pase consecutivo en que el defecto aparece en
un recuento o en un normalizador del autor, y no en código de terceros.

### 📊 PUNTUACIÓN DEL SOBRE SELLADO DEL PASE 54

**`compose/predictions_pase54.md`, `5.905 B` / `sha256₁₂ 3aad090e6ae0`, sellado
`2026-12-15T10:34:16Z` ANTES de la primera búsqueda.**

| | Veredicto | Por qué |
| --- | --- | --- |
| **`P1`** | ✅ **acierto** | Ocho espejos de dueño distinto; 4/5 idénticos byte a byte, el 5.º al 99,95 %. |
| **`P2`** | ✅ **acierto** | Sólo 1 de 8 declara `CELEX` + fuente + fecha. **4 de 8 no declaran NADA** (`UNDATED`). El cierre se escribe «concuerdan», no «está vigente». |
| **`P3`** *(perdible declarada)* | ✅ **acierto, y SOBREVIVE** | Ningún régimen da legitimación autónoma a un tercero. **Pero el objeto se desplaza:** sí hay un deber autónomo de corrección (art. 22(3)(e)) — sobre el REGISTRO, no sobre el informe. |
| **`P4`** | 🟡 **parcial** | El limbo numérico se cumple (201.728 ≥ 50); **el limbo sustantivo se REFUTA** (0/30 son el rol legal). La regla de «declara el predicado con el número» es justo lo que permite puntuarla honradamente. |
| **`P5`** | ✅ **acierto** | 20.º pase sin host normativo primario; el texto primario se leyó por `raw.githubusercontent.com`. El entregable es una MATRIZ. |
| **`P6`** | 🟡 **parcial** | Hubo repo inservible medido sobre contenido (`edgar-crawler`, 0/4), pero **ninguno vacío y ninguna contaminación por lockfile**: el predicado declarado no se cumplió. |
| **`P7`** | ✅ **acierto, y por más de lo predicho** | Predije >1 orden de magnitud entre índices; medido **807×** (`"filer agent"`: 201.728 vs 250) y **12.985×** (`"authorized representative"`: 168.813 vs 13). |
| **`P8`** | ✅ **acierto** | La sucesión en EDGAR **no es una rectificación: es otro tipo de formulario** (`8-K12B` / `8-K12G3`), y cada registrante firma bajo su propio CIK. Réplica exacta del CertiQ de `energy`. |
| **`P9`** | ✅ **acierto** | Ver autocrítica. |
| **`P10`** | ✅ **acierto** | EMEA escrita y numerada; LATAM por norma general de datos; NA el artefacto mejor poblado sin deber de IA; **APAC la más delgada — y con causa declarada.** |

**8 aciertos, 2 parciales, 0 fallos.** 🔴 **Y la lectura honesta es que el marcador no es la
noticia: los dos parciales son los que enseñan algo.** `P4` cayó porque el mundo tenía un
modo de fallo que yo no sabía nombrar, y de ahí sale el hallazgo 4. `P6` cayó porque **acerté
la afirmación y fallé el predicado** — exactamente el defecto que el pase 53 se apuntó a sí
mismo y que la nominación nº 6 convirtió en regla. ⇒ 📌 **La regla funciona, y la prueba de
que funciona es que me ha costado medio punto en lugar de regalármelo.**

🔴 **Y una pérdida que hay que nombrar: la línea perdible declarada (`P3`) GANÓ.** Tercer
pase consecutivo nombrándola, primero en que no paga. **Nombrarla sigue siendo correcto —
pero esta KB no puede seguir contando «el sobre paga aunque baje el marcador» como ley
mientras el único mecanismo probado sea que la perdible pierda.**

## 2026-12-13 — quincuagesimotercer pase — **Puerta 27: el deber de RECTIFICAR lo que notificaste mal — y el hallazgo es que el reloj de la enmienda NO PENDE DE UN HECHO DEL MUNDO: en 7 de 9 instrumentos pende de un artefacto del PROCEDIMIENTO (otro plazo, otra presentación, un papel de un tercero), así que la tupla de la Puerta 26 y el cuarto eje de `energy` NO PUEDEN EXPRESARLO. Y sólo 5 de 9 se pueden convertir en una fecha sin inventarla**

**La puerta.** La **Puerta 26** (pase 52) preguntó **cuándo hay que hablar y desde qué instante se cuenta**, y midió **siete hechos generadores distintos**. La **Puerta 27**, nominada explícitamente por el pase 52 (nominación nº 2), pregunta lo que viene después: **una vez presentado el informe, quién puede corregirlo, en cuánto tiempo, y si la rectificación tiene su PROPIO plazo o hereda el del hecho original.** Es la misma puerta que `energy` nominó para su pase 49 desde el otro extremo (rectificar un asiento registral), así que lo que sigue es **hallazgo cruzado entre dos industrias**.

🟢 **Y por primera vez en tres pases, la cadena de nominaciones funcionó como debía: el plano no se eligió en este pase, se heredó, y el pase pudo gastar su primer cuarto de hora en medir en vez de en decidir.** El `2052-G1` se paga solo cuando alguien lo cobra.

### 🥇🥇🥇 `2053-R1` — EL HALLAZGO DEL PASE: EL ANCLA DE LA ENMIENDA NO ES UN HECHO, ES UNA POSICIÓN EN EL PROCEDIMIENTO

Parseados **9 instrumentos de 4 regiones** al quinto eje, el censo de **clases de ancla** da **OCHO distintas**, y la lectura que importa es ésta:

| Clase de ancla | De qué pende | Instrumento medido | Numeral |
| --- | --- | --- | --- |
| `PRIOR_FILING` | la presentación anterior, fija | ANPD Res. CD/ANPD nº 15/2024 §3 | **20 días hábiles** |
| `PRIOR_FILING_ROLLING` | la **última** presentación: **se rearma** | DORA, art. 5(1)(c) Reg. Del. (UE) 2025/301 | **1 mes natural** |
| `NORM_DEADLINE` | la **fecha en que VENCÍA** el original | SEC Form 8-K item 9.01(b)(2) | **71 días naturales** |
| `NEW_AVAILABILITY` | que el dato pase a estar disponible | SEC Form 8-K item 5.02(c)/(d) | **4 días hábiles** |
| `THIRD_PARTY_RECEIPT` | recibir el papel de un tercero | SEC Form 8-K, carta del auditor/consejero | **2 días hábiles** |
| `UNNUMBERED` | el deber existe **sin numeral** | AI Act art. 73(5) · RGPD art. 33(4) | **ninguno** |
| `UNRESOLVED_ANCHOR` | **hay** numeral y **no se sabe** de qué pende | JP Active Cyber Defense, informe detallado | **30 días** |
| `PERIODIC_SUPERSEDES` | no hay enmienda: la absorbe el ciclo | KR Ley Marco de IA + Decreto 36053 | **ninguno** |

🔴 **Sólo DOS de los nueve anclan en un hecho del mundo** (`NEW_AVAILABILITY` y `THIRD_PARTY_RECEIPT`). **Los otros SIETE anclan en el procedimiento**: en otro plazo, en otra presentación, o en nada. ⇒ 📌 **La tupla `(número, unidad, dirección, hecho_generador)` que el pase 52 adoptó de `energy` NO TIENE CAMPO PARA ESTO, y el cuarto eje de `energy` (`RELATIVO | ABSOLUTO | SIN NUMERAL`) tampoco: un plazo que cuelga de *la fecha en que vencía otro plazo* es relativo, numerado, y sin embargo no pende de ningún hecho.** 🥇 **Quinto eje, y es la aportación de esta industria a la flota: `AnchorClass`.**

🔴 **Y el número que va a la diapositiva: sólo `5 de 9` son COMPUTABLES.** Cuatro no se pueden convertir en una fecha sin inventarla — dos porque no tienen numeral, uno porque tiene numeral y no ancla, y uno porque no existe la enmienda. **Un motor de cumplimiento que devuelva fecha para los nueve está mintiendo en cuatro.**

### 🥇🥇🥇 `2053-R2` — `P2` ESTABA DECLARADA COMO PERDIBLE Y PERDIÓ: LA ENMIENDA **SÍ** TIENE NUMERALES PROPIOS, Y EL PEOR ES EL QUE **SE REARMA**

`P2` predijo que ningún régimen daría a la corrección un plazo numérico propio. **Falla, y de su derrota sale el plano entero.** Los numerales exclusivos de la enmienda, medidos:

- **SEC Form 8-K item 9.01(b)(2) — `71 días naturales`,** y la sutileza es la que vende: cuentan **desde la fecha en que el original DEBÍA presentarse**, no desde la fecha en que se presentó. ⇒ 🔴 **Presentar el original ANTES no te da más tiempo para la enmienda, y presentarlo TARDE no te lo quita. El ancla la fija la norma, no tu conducta.** Es la clase `NORM_DEADLINE`, y es la primera vez que esta KB mide un plazo que pende de **otro plazo**.
- **SEC Form 8-K item 5.02(c)/(d) — `4 días hábiles`** desde que el dato *se determina o pasa a estar disponible*: un **hecho nuevo**, distinto del hecho original.
- **SEC Form 8-K, carta del auditor o del consejero — `2 días hábiles` desde la RECEPCIÓN** del documento de un tercero. **El reloj lo arranca el correo de otro.**
- **ANPD (Brasil) Res. CD/ANPD nº 15/2024 §3 — `20 días hábiles`** desde la fecha de la comunicación, y **con canal nombrado: petición intercorrente en el mismo expediente.**
- **DORA — `1 mes natural`** desde el informe intermedio **o desde el último intermedio ACTUALIZADO**, art. 5(1)(c) del Reg. Del. (UE) 2025/301.

🔴🔴 **Y aquí está el defecto comercial del plano, que es concreto, barato de explicar y caro de tener: el ancla de DORA SE REARMA.** Cada informe intermedio actualizado **mueve el vencimiento del informe final**. ⇒ **Un sistema que calcula el vencimiento del final UNA VEZ, con el primer intermedio, queda mal en el instante en que se presenta una actualización** — y las instrucciones de las ESAs esperan **al menos un intermedio al mes** hasta el final, así que la actualización no es el caso raro: **es el caso normal.** 📌 **Regla de descubrimiento para un *engagement*: no preguntes «¿calculáis el plazo del informe final?». Pregunta «¿qué pasa con esa fecha cuando presentáis una actualización?». La respuesta correcta es "se mueve", y casi nadie la da.**

⚠️ **Segundo defecto, y lo advierte la propia guía de DORA: un mes natural NO se convierte a 30 días.** Medido en el arnés: `31-ene + 1 mes` = **28-feb**; `31-ene + 30 días` = **2-mar**. 🔴 **La versión ingenua vence DOS DÍAS MÁS TARDE, es decir, te hace presentar fuera de plazo creyendo que vas sobrado.** La dirección del error es la peligrosa.

### 🥇🥇🥇 `2053-R3` — `2052-G2` CERRADO: EL ART. 73 LEÍDO VERBATIM — Y LA MITAD DEL TEXTO QUE IMPORTA SE APOYA EN **UNA SOLA FUENTE, PROPIEDAD DE UNA FÁBRICA DE 1.455 REPOS**

Ejecutada la nominación nº 1 del pase 52 por el método de la Receta 154. En [`LexaurinTheDog/Komentar-AIA-2024-1689`](https://github.com/LexaurinTheDog/Komentar-AIA-2024-1689) (Apache-2.0, rama **`master`** resuelta por `ls-remote --symref`, no supuesta), el art. 73 **no está** en `04-kap3-odd3-povinnosti.md` como la nominación suponía, **sino en `10-kap9-odd1-3-monitorovani-dozor.md`** (188.255 B) — el art. 73 es Capítulo IX, no Capítulo III. 📌 **Corrección menor a la nominación, y vale escribirla: el pase 52 adivinó el fichero y se equivocó; el `grep -c "Article 73" *.md` costó un segundo y acertó.**

**Texto inglés auténtico (CELEX 32024R1689), lo que el plano necesitaba:**

> **Article 73(5).** Where necessary to ensure timely reporting, the provider or, where applicable, the deployer, may submit an **initial report that is incomplete, followed by a complete report**.

🔴 **Y el hallazgo está en lo que el artículo NO dice: el informe COMPLETO no tiene plazo.** El art. 73 numera minuciosamente el **primer** informe —**15 días** en general (apdo. 2), **2 días** en infracción generalizada o incidente del art. 3(49)(b) (apdo. 3), **10 días** en caso de **fallecimiento** (apdo. 4)— y para el que **corrige** no pone ningún numeral. ⇒ 📌 **La ley numera la prisa y deja sin numerar la verdad.** Idéntico patrón en el **RGPD art. 33(4)**: por fases, *«without undue further delay»*, sin cifra.

🥇 **NUMERAL NUEVO EN ESTA KB, y es un reloj que corre contra el REGULADOR, no contra el obligado: art. 73(8) — la autoridad de vigilancia del mercado debe adoptar las medidas del art. 19 del Reg. (UE) 2019/1020 en `SIETE DÍAS` desde que recibió la notificación.** `grep` sobre los 8 ficheros de esta KB: **cero ocurrencias previas**. Es el primer plazo que esta KB mide **en el lado de la administración**, y cambia la conversación de venta: **el cliente puede preguntar qué pasa si el regulador incumple SU plazo.**

🔴🔴 **LA ADVERTENCIA, Y ES CONTRA MI PROPIA FUENTE.** Ejecutada la nominación nº 3 del pase 52 (censar al dueño antes de citar el repo), aplicada honestamente, **cae sobre el repo del que esta KB más depende**: **`LexaurinTheDog` tiene `1.455` repositorios.** Es la **fábrica** más grande que esta KB ha censado, y es **la única vía que la KB tiene al texto legal primario** desde que `eur-lex` se declaró inalcanzable. Verificación independiente hecha, y **el resultado es ASIMÉTRICO y hay que escribirlo así**:

- 🟢 **El art. 73(5) está CONFIRMADO por fuentes secundarias independientes**, con la frase palabra por palabra. **Dos fuentes.**
- 🔴 **El art. 73(8) y su plazo de siete días NO aparecen en ninguna fuente secundaria consultada.** Una búsqueda dedicada volvió explícitamente sin él. ⇒ **Ese numeral descansa HOY sobre el espejo de la fábrica y nada más.** Se marca `FUENTE ÚNICA` y **no se propaga como dato establecido** (AGENTS.md M8: `source_completeness` viaja con el dato). **`2053-G1`.**

📌 **La regla que generaliza, y es para la flota entera: censar al dueño no sirve para descartar repos ajenos — sirve para descubrir de qué fábrica depende tu propia cadena de custodia.** El pase 52 apuntó la nominación hacia fuera; apunta hacia dentro y encuentra más.

### 🥇🥇 `2053-R4` — EL ARTEFACTO MEJOR POBLADO DEL MUNDO (`8-K/A`, 16.320 hits) Y LA ENMIENDA NO ESTÁ IMPLEMENTADA EN NINGUNA PARTE: ES UNA **CADENA**, NO UNA **REGLA**

`P4` acertó el recuento por un factor de 300 (predijo ≥50, midió **16.320** hits de código para `"8-K/A"`). **Y el recuento no significaba lo que yo creía.** Clonados `--depth 1` seis repos de cabecera del plano (rama resuelta en 6/6, **cero código de terceros ejecutado**, 18.º pase de política) y medidos por `grep`:

| Repo | Ficheros | Código | KB | Ficheros con `amend` | `8-K/A` en código |
| --- | --- | --- | --- | --- | --- |
| [`andersonvc/alpha-pulse`](https://github.com/andersonvc/alpha-pulse) (MIT, ★8) | 70 | 57 | 836 | **0** | **0** |
| [`henrysouchien/edgar-parser`](https://github.com/henrysouchien/edgar-parser) (MIT, ★2) | 15 | 12 | 332 | **0** | 1 |
| [`rsljr/edgarParser`](https://github.com/rsljr/edgarParser) (MIT, ★105) | 12 | 5 | 128 | 2 | **0** |
| [`beeristasty/breach-notification-decision-tool`](https://github.com/beeristasty/breach-notification-decision-tool) (MIT, ★0) | 10 | 4 | 2.068 | **0** | **0** |
| [`ericprcgi/dora-reporting`](https://github.com/ericprcgi/dora-reporting) (sin licencia, ★0) | 36 | 27 | 224 | **0** | **0** |
| [`smohture/DORA`](https://github.com/smohture/DORA) (sin licencia, ★0) | **0** | **0** | 4 | **0** | **0** |

🔴 **La única ocurrencia de `8-K/A` en código ejecutable de toda la muestra, y es demoledora** — `henrysouchien/edgar-parser`, `edgar_parser/earnings_8k.py:175`:

```python
if item_type in ("8-K", "8-K/A"):
```

⇒ 🥇 **La enmienda es un MIEMBRO DE UNA TUPLA, tratado como SINÓNIMO EXACTO del original.** No tiene semántica propia, ni plazo propio, ni se distingue de lo que corrige. Y el otro caso (`rsljr/edgarParser`) lee `isAmendment` y `amendmentType` **de la portada del propio 13F**: registra **que** es una enmienda porque el documento lo dice, y **no hace nada con el tiempo**. ⇒ 📌 **`71` —el numeral de la enmienda— aparece CERO veces en los seis repos.** 📌 **La enmienda existe en estos corpus como CADENA DE TEXTO en una lista de tipos de formulario, nunca como REGLA que calcule un vencimiento.** Y la misma medición en DORA: `grep -iE '1 month|final report|intermediate'` sobre los dos repos DORA de la muestra ⇒ **cero ocurrencias.** **El ancla rearmable no está modelada en ningún sitio.**

🟢 **Eso ES el hueco vendible, y es grande:** el artefacto está en todas partes y el comportamiento en ninguna. **Globant no compite aquí con un producto, compite con un `if` dentro de una tupla.**

### 🥇🥇 `2053-R5` — TRES CONTAMINACIONES NUEVAS DEL CANAL DE CENSO, Y LAS TRES CAMBIAN RECUENTOS QUE ESTA FLOTA YA HA PUBLICADO

El pase 52 encontró las **fábricas** (dueños de 544/151/86 repos). Este pase encuentra **tres mecanismos distintos**, y ninguno es una fábrica:

1. 🔴 **EL REPO VACÍO.** [`smohture/DORA`](https://github.com/smohture/DORA) aparece en `search/repositories` con descripción perfecta («DORA Register of Information and DORA Incident Reporting») y **no tiene ni un commit**: `fatal: your current branch 'main' does not have any commits yet`. ⇒ 📌 **Una precisión medida sobre DESCRIPCIONES sobrestima la capa del deber, porque una descripción es gratis y un commit no.** El pase 52 midió precisión «21/25/22» por coincidencia de descripción; **esa métrica habría contado este repo como acierto.** **La precisión debe medirse sobre CONTENIDO.**
2. 🔴 **EL `grep` DE NUMERALES CONTAMINADO POR LOCKFILES.** `alpha-pulse` daba **11 ocurrencias de `71`** y **las once están en `uv.lock`**, dentro de rutas de hash de PyPI (`packages/71/64/...`). ⇒ 📌 **Un lockfile contiene todos los números del mundo. Excluye `uv.lock`, `package-lock.json`, `go.sum`, `yarn.lock` ANTES de censar un numeral**, o publicarás un plazo que es un fragmento de SHA-256.
3. 🔴 **EL ABANICO DEL PAQUETE DE *SKILLS*.** `"updated intermediate report"` da 126 hits, y la muestra de 10 cae en **tres repos que vendorizan el MISMO paquete** `dora-readiness` ([`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills), [`LeoYeAI/agent-master-skills`](https://github.com/LeoYeAI/agent-master-skills), [`Sushegaad/Claude-Skills-Governance-Risk-and-Compliance`](https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance)) — **y uno de ellos lo tiene DUPLICADO DENTRO DE SÍ MISMO** (`ra-qm-team/skills/dora-readiness/…` y `ra-qm-team/dora-readiness/skills/dora-readiness/…`). ⚠️ **Y uno de los diez hits es `without_skill/response.txt`: una TRANSCRIPCIÓN DE SALIDA DE UN LLM commiteada a un repo.** ⇒ 📌 **La deduplicación tiene que ser por CONTENIDO, no por repo ni por ruta. Y el canal ya contiene texto generado por modelos: un censo de GitHub de 2026 mide, en parte, lo que otros modelos escribieron.**

### 🥇 `2053-R6` — EL DISCRIMINADOR DE TRES ESTADOS, Y CORRIGE UNA REGLA QUE YO MISMO ESTABA A PUNTO DE PUBLICAR

Mi primera pasada de verificación clasificó `smohture/DORA` como **MUERTO** porque `git ls-remote --symref` no devolvió rama. **Es falso: existe y está vacío.** Un repo inexistente y un repo vacío **son indistinguibles por la salida** de `ls-remote`. Medido el discriminador, y es de una sola orden:

| `rc` | bytes de salida | Estado |
| --- | --- | --- |
| `0` | `> 0` | **existe y tiene refs** |
| `0` | `0` | **existe y está VACÍO** |
| `128` | `> 0` (mensaje de error) | **no encontrado o privado** |

⇒ 📌 **`rc` y longitud de salida juntos, nunca uno de los dos.** Con eso, la verificación de este pase es **21/21 handles correctamente clasificados: 20 con refs, 1 vacío, 0 muertos**, más el **control negativo inventado, muerto con `rc=128`** (`sha256₁₂` del token de control: `42e9e76e8421` — se publica el hash y **nunca el token**, por la regla que `automotive` se autocontaminó al no seguir). ⚠️ **Y una rama que confirma la regla de no adivinar: [`projeto-siga/siga`](https://github.com/projeto-siga/siga) vive en `develop`.**

### 🥇🥇 `2053-R7` — APAC DEJA DE SER EL HUECO PERPETUO, Y PAGA CON **DOS CLASES DE ANCLA QUE NINGUNA OTRA REGIÓN TIENE**

El `2052-G3` (Japón, **cinco** pases sin medir) y el `2052-G4` (Corea, fuentes en conflicto) se pagan aquí, y resulta que **eran el mejor hueco abierto de la KB**:

🥇 **JAPÓN — hay deber duro, y es de DOS FASES, que es exactamente la forma de la Puerta 27.** La **Active Cyber Defense law** está **vigente desde el 2026-10-01**: los operadores designados notifican *specified intrusion events* con un **primer informe** —lo antes posible en DDoS, **3 a 5 días** desde el conocimiento en ransomware y otros ataques— **y un informe DETALLADO a los 30 DÍAS**. Formularios 1-3 y el reparto interministerial, cerrados el **2026-09-15**. ⚠️ **Y el numeral llega SIN ANCLA: ninguna fuente dice si los 30 días penden del CONOCIMIENTO o del PRIMER INFORME.** Se clasifica `UNRESOLVED_ANCHOR` y **el arnés se NIEGA a calcular esa fecha**, porque calcularla sería inventarla. **`2053-G2`.** 🔵 **La IA japonesa, en cambio, sigue blanda: las AI Guidelines for Business de METI van por la v1.2 (2026-03-31) y son VOLUNTARIAS, sin multa.** Un proyecto de ley añadiría deber de notificar incidentes graves a los proveedores de IA de alto rendimiento más usados en Japón — **sigue siendo proyecto**.

🥇 **COREA — el conflicto del `2052-G4` se RESUELVE, y a favor de `LexLint`, que era la fuente que decía lo contrario que todas las demás.** Ni la Ley Marco de IA (vigente **2026-01-22**, Decreto de Aplicación **nº 36053**, promulgado 2026-01-21, con enmiendas posteriores 36506 y 36580) **ni su decreto exigen notificar un incidente concreto, ni fijan reloj desde el conocimiento**. Lo que hay es un **informe PERIÓDICO** a MSIT confirmando que existe un sistema interno. Las multas (hasta **30 M KRW**) cuelgan de la transparencia, del agente domiciliado y de desobedecer una orden correctiva, **no de notificar**. Periodo de gracia de MSIT al menos hasta **2027-01-22**. ⇒ 🥇 **Y de ahí sale la octava clase de ancla, que es conceptual y vale para cualquier industria: `PERIODIC_SUPERSEDES`. Donde el deber es PERIÓDICO, la Puerta 27 NO EXISTE: un informe periódico no se rectifica, se vuelve a presentar, y el ciclo siguiente absorbe el error.** 📌 **Antes de vender un motor de rectificación, pregunta si el deber es periódico o disparado. En el primer caso no hay nada que vender, y decirlo es lo que hace creíble el resto.**

⚠️ **`law.go.kr` NO se ha leído**: el conflicto se resuelve sobre fuente secundaria cualificada, no sobre texto primario. **`2053-G3`.**

### 🔵 `2053-R8` — `2052-G5` CERRADO Y LA CITA HEREDADA ERA **BUENA**: `Colorado SB 26-189` EXISTE, Y LO QUE HIZO FUE **QUITAR** EL INFORME

`P7` predijo que `Colorado SB 26-189` no se verificaría y que era una cita heredada mala que la KB estaba propagando. 🔴 **`P7` FALLA, y conviene que falle.** El proyecto es real: **firmado por el gobernador Polis el 2026-05-14**, **deroga y sustituye** la Colorado AI Act (SB 24-205), **en vigor el 2027-01-01**, y regula *automated decision-making technology* (**ADMT**) en decisiones consecuentes. ⇒ 📌 **El pase 52 lo declaró no verificado con UNA búsqueda. Era un cero de BÚSQUEDA, no un cero medido — y la propia doctrina de esta KB lo dice desde el `2052-G3`. La lección es que un «no verificado» hay que reintentarlo con otra formulación antes de dejarlo escrito como duda.**

🥇 **Y el contenido es ORO para este plano, porque va en dirección contraria a lo que todo el mundo asume:** SB 26-189 **ELIMINA** el deber de *risk management programs*, las evaluaciones de impacto, las revisiones anuales **y los informes al Attorney General**. Conserva el aviso previo, la **explicación del resultado adverso en 30 días**, la **corrección de datos** y la revisión humana. Ejecución **exclusiva** del AG, **sin acción privada**. ⇒ 🔴 **En North America el deber de informar al regulador sobre IA no se endureció en 2026: SE DEROGÓ. Donde no hay informe, no hay enmienda, y la Puerta 27 se queda sin objeto en el eje de IA.** ⚠️ **Dos cautelas: las reglas finales del AG (`4 CCR 904-6`, adoptadas 2026-11-19) aparecen en UNA sola fuente (`2053-G4`), y el litigio de x.AI sigue pendiente, aunque SB 26-189 elimina buena parte de lo impugnado.** 📌 **Y la distinción fina que no hay que colapsar: la "corrección de datos" de Colorado es el derecho del CONSUMIDOR a corregir el dato de ENTRADA. No es el deber del obligado de rectificar un INFORME. Son dos puertas distintas y esta KB va a tener las dos escritas, así que se separan ahora.**

### 🔵 `2053-R9` — `P10` ACIERTA DOBLE, Y EL MISMO *HANDLE* DA BASURA DISTINTA EN CADA ÍNDICE

| Consulta | Índice | Recuento | Veredicto |
| --- | --- | --- | --- |
| `"Berichtigung"` | `search/code` | **144.128** | 🔴 basura: palabra común del corpus jurídico y fiscal alemán |
| `8-K/A` | `search/repositories` | **55.959** | 🔴🔴 **basura absoluta: el top-6 es TODO Kubernetes** (`awesome-k8s-*`, `amazon-vpc-cni-k8s`…) |
| `"amended filing"` | `search/code` | **47.360** | 🔴 basura: colocación genérica |
| `"8-K/A"` | `search/code` | **16.320** | 🟢 útil **entrecomillado**, y aun así casi todo listas de tipos de formulario |
| `"Nachmeldung"` | `search/code` | **4.944** | 🔴 basura |
| `"informe complementar"` | `search/code` | **1.496** | 🟡 mezcla |
| `"intermediate report" DORA` | `search/code` | **1.356** | 🟡 mezcla |
| `"petição intercorrente"` | `search/code` | **146** | 🟢 **precisión alta**: corpus jurídico brasileño real |
| `"updated intermediate report"` | `search/code` | **126** | 🟡 real pero **inflado por vendorizado** (`2053-R5`) |

🥇 **El hallazgo de método: `8-K/A` sin comillas en `search/repositories` devuelve Kubernetes, y entrecomillado en `search/code` devuelve el formulario.** ⇒ 📌 **El mismo handle no tiene la misma polisemia en los dos índices. Un recuento sin decir EN QUÉ ÍNDICE se tomó no es un dato.** Es `2052-R12` (`DORA` = 18.133 con cinco sentidos) llevado un paso más allá: **no basta elegir bien el término, hay que declarar el índice.**

### 🥇 `2053-R10` — EL ARNÉS LE CAZÓ **DOS** RECUENTOS A SU PROPIO AUTOR, Y LOS DOS IBAN CAMINO DE ESTA PÁGINA

`compose/code/p53-reloj-de-la-enmienda/`, **`PASS=46 FAIL=0`**, nominación nº 5 del pase 52 ejecutada. Las dos capturas:

1. El *docstring* del módulo decía **«7 instrumentos de 4 regiones»** cuando el censo tenía **TRES** (EMEA 3, North America 3, LATAM 1): **APAC estaba a cero y yo había escrito 4.** La aserción de reparto regional lo puso rojo. ⇒ **Y la consecuencia fue buena: por eso se fue a pagar `2052-G3` y `2052-G4`, y APAC terminó aportando dos clases de ancla (`2053-R7`).** 📌 **Un recuento mal no sólo es un error: es una señal de dónde está el hueco.**
2. Tras añadir Japón y Corea, la aserción «NO anclan en un hecho del mundo» seguía diciendo **5** cuando eran **7** (9 − 2). **Un número derivado que no se recalcula es un número muerto.**

**Tres mutaciones comprobadas (3/3 ponen rojo):** ancla rearmable → `min(filings)` (**3 rojas**); mes natural → `timedelta(days=30)` (**6 rojas**); `due()` deja de negarse sobre `UNRESOLVED_ANCHOR` (**1 roja**). 📌 **Una puerta que nunca ha dicho NO no está probada** — y estas tres lo han dicho.

### 🔵 `2053-R11` — `2052-G8` PAGADO TRAS **VEINTE PASES**: EL INFORME FINOS/LINUX FOUNDATION 2026

Hereda `2051-G8`, `2050-G8` y el `G48-10` de `energy`, que ya pidió **programar un pase que no eligiera plano nuevo**. **Se paga aquí sin dejar de hacer el plano, porque costaba UNA búsqueda.** Es la **sexta edición anual** de *State of Open Source in Financial Services* (FINOS + LF Research, con GitHub y Scott Logic; patrocinio de BrightQuery), PDF alojado en `linuxfoundation.org` (ruta `hubfs/Research Reports/FINOS_2026_Report_083126.pdf`) ⚠️ **no verificada por este pase: el host está RECHAZADO por la política de red de la sesión (`HTTP 403 connect_rejected`), que es una etiqueta de PROCEDENCIA y no de disponibilidad** — la ruta llega por el índice del buscador, no por `curl`:

- 🥇 **La IA encabeza la lista de tecnologías abiertas más valiosas para el futuro del sector**, y la IA agéntica ya está en producción en un número creciente de firmas.
- 🥇 **+63 % interanual de commits a GitHub desde instituciones financieras.**
- **Los estándares del sector siguen siendo el primer área de valor colaborativo (47 %)**, y los datos abiertos emergen como área nueva.
- 🔴 **52 % señala seguridad y privacidad como barrera principal para llevar la IA a producción, y el informe concluye que la restricción es de GOBIERNO, no de tecnología.**

⇒ 📌 **Esto corrobora desde fuera la tesis con la que esta KB abre `repos/foundations.md` desde el pase 2 («el comprador no compra un agente, compra un agente GOBERNADO») y, para el plano de hoy, dice algo más preciso: el cuello de botella declarado por el propio sector es exactamente la capa donde vive la Puerta 27.** ⚠️ **Fechas en conflicto entre fuentes (boletín de LF de noviembre de 2026 frente a nota de prensa japonesa del 2026-12-08) y el PDF no se ha leído al completo: se cita por resumen, no por lectura íntegra.** **`2053-G5`.**

### 📋 Registro de huecos declarados del pase 53 (`2053-G1`..`2053-G8`)

Ocho, y se escriben porque **un hueco declarado es información y el silencio parece cobertura.**

| Hueco | Qué falta | Coste de cerrarlo |
| --- | --- | --- |
| **`2053-G1`** | 🔴 **El art. 73(8) y su plazo de 7 días descansan en FUENTE ÚNICA**, el espejo de una fábrica de 1.455 repos. El 73(5) sí tiene dos fuentes. | Una transcripción independiente del art. 73, o el DOUE. **El hueco más importante de los ocho: es la cadena de custodia de la KB, no un dato.** |
| **`2053-G2`** | **El ancla de los 30 días japoneses no está resuelta** (¿conocimiento o primer informe?). El arnés se niega a calcular. | Una fuente primaria japonesa o los Formularios 1-3 del 2026-09-15. |
| **`2053-G3`** | **`law.go.kr` no leído**: Corea se resuelve sobre secundaria cualificada. Decreto 36506 pudo cambiar lo relevante. | Lectura del texto consolidado. |
| **`2053-G4`** | **`4 CCR 904-6` (reglas finales del AG de Colorado, 2026-11-19) en UNA sola fuente.** | La web del AG de Colorado. |
| **`2053-G5`** | **El informe FINOS/LF 2026 se cita por resumen, no leído**, las fuentes discrepan en su fecha y 🔴 **`linuxfoundation.org` está RECHAZADO por la política de red de la sesión (`403 connect_rejected`)**, así que ni la ruta del PDF está verificada. | **Permitir el host.** Es el sexto de la lista de `2053-G6`. |
| **`2053-G6`** | 🔴 **VIGÉSIMO PASE SIN FUENTE PRIMARIA DIRECTA.** `eur-lex` volvió a no leerse: el art. 5(1)(c) de DR 2025/301 y el art. 73 llegan por espejo y por secundaria. | **Permitir los hosts ANTES de empezar el pase.** La lista medida por la flota ya son cinco: `eur-lex.europa.eu`, `unece.org`, `gesetze-im-internet.de`, `energidataservice.dk`, `law.go.kr`. |
| **`2053-G7`** | **Conflictos no resueltos contra primaria:** DORA intermedio 72 h / final 1 mes (mayoría + ELI) **frente a** 24 h / 5 días hábiles de `sota.io`; y la ANPD, 20 días hábiles «desde la comunicación» frente a «desde el protocolo». **No se promedian: se declaran.** | El DOUE y el texto de la Resolución 15/2024. |
| **`2053-G8`** | **China, India, México y Chile sin medir** en el eje de la enmienda. LATAM se apoya **sólo en Brasil**, tercer pase consecutivo (hereda `2052-G7`). | Cuatro búsquedas dedicadas. |

### 🎯 Puntuación del sobre sellado del pase 53

**`compose/predictions_pase53.md`, `3.655 B` / `sha256₁₂ fce471eeea2f`, sellado `2026-12-13T05:34:05Z`** ANTES de la primera `WebSearch`, de la primera `search/code` y de clonar el espejo. Copia fuera del repo, re-verificada tras escribir.

| # | Predicción | Resultado |
| --- | --- | --- |
| `P1` | art. 73 verbatim + ≥1 numeral nuevo | ✅ **ACIERTA**: 73(5) verbatim y **73(8) con 7 días, cero ocurrencias previas** |
| `P2` | **(declarada perdible)** ninguna enmienda con numeral propio | 🔴 **FALLA, y es el titular**: 71 d · 4 dh · 2 dh · 20 dh · 1 mes rearmable (`2053-R2`) |
| `P3` | capa más pobre: <10 repos, precisión <50 % | ⚠️ **PARCIAL**: `amended filing` a nivel repo da **0** ✅, pero `dora incident reporting` da **25** ✗. **Y mi predicado era ambiguo** |
| `P4` | `8-K/A` ≥50 hits, literal en parsers | ✅ **ACIERTA el recuento** (16.320) ⚠️ **y el mecanismo lo refuta**: es miembro de tupla, no regla (`2053-R4`) |
| `P5` | inmedibilidad; entregable = matriz | ✅ **ACIERTA las dos mitades** (`2053-G6`, y la matriz es `2053-R1`) |
| `P6` | ≥1 fábrica entre los dueños citados | ✅ **ACIERTA, y duele**: `LexaurinTheDog` **1.455**, mi propia fuente |
| `P7` | `Colorado SB 26-189` no se verificará | 🔴 **FALLA**: existe, firmado 2026-05-14 — **y su derrota cierra `2052-G5`** |
| `P8` | el arnés cazará un recuento del autor | ✅ **ACIERTA doble**: dos recuentos, los dos camino de la prosa |
| `P9` | LATAM única con numeral · APAC la más delgada | ⚠️ **PARCIAL**: LATAM sí tiene numeral ✅ pero **no es la única** ✗, y **APAC no fue la más delgada: aportó DOS clases** ✗ |
| `P10` | ≥1 acrónimo con recuento basura | ✅ **ACIERTA doble**: `Berichtigung` 144.128 y **`8-K/A` → 55.959 repos de Kubernetes** |

**6 aciertos · 2 parciales · 2 fallos.** 🥇 **Y la lectura honesta, que esta KB ya sabe hacer: LAS DOS QUE FALLARON PAGARON EL PASE.** `P2` estaba **declarada** como la línea perdible-con-ganancia (nominación nº 4 del pase 52) y perdió: de ahí sale `2053-R1` y `2053-R2`, el plano entero. `P7` perdió y **cerró un hueco heredado corrigiendo una duda que esta KB estaba propagando**. ⇒ 📌 **Segunda confirmación consecutiva de la nominación nº 4: nombra la línea perdible ANTES de abrir el sobre, y el sobre paga aunque el marcador baje.** 🔴 **Y la autocrítica que me cuesta una puntuación: `P3` cayó a PARCIAL por MI redacción, no por el mundo — «consultas tipo `amended filing`» admite dos lecturas con veredictos opuestos, exactamente el defecto que `energy` registró en su pase 49. DECLARA EL PREDICADO CON EL NÚMERO.**

## 2026-12-12 — quincuagesimosegundo pase — **Puerta 26: el deber de NOTIFICAR UN INCIDENTE GRAVE — y el hallazgo es que UN SOLO hecho malo arranca SIETE relojes con SIETE hechos generadores distintos, mientras el único repo del mundo que se anuncia como «difusor de 5 relojes» tiene CERO ocurrencias de `aware` en su código. La capa del deber está poblada por FÁBRICAS, no por proyectos: 544 + 151 + 86 repos de tres dueños**

**La puerta.** La Puerta 25 preguntó **durante cuánto** hay que conservar. La **Puerta 26** pregunta lo contrario del eje temporal: **cuándo hay que hablar, y desde qué instante se cuenta.** Se eligió para ejecutar en esta industria la regla que `energy` dejó nominada en su pase 48 (parsea todo plazo a `(número, unidad, dirección, hecho_generador)`), porque `energy` predijo explícitamente que **«para `enterprise` esto es probable que repita»**. Repitió, y además **añadió un campo**.

⚠️ **El pase 51 NO dejó nominación para el 52** (`2052-G1`): la puerta la eligió este pase. Es la primera vez en nueve pases que la cadena de nominaciones se rompe, y conviene no repetirlo porque **elegir plano es la decisión más cara del pase.**

### 🥇🥇🥇 `2052-R1` — EL HALLAZGO DEL PASE: EL PLANO TIENE **SIETE** HECHOS GENERADORES, Y EL PRODUCTO QUE LOS COLAPSA A UNO ES EL QUE SE VENDE

Parseados a los cinco campos **14 plazos de 9 instrumentos de 4 regiones**, el censo de hechos generadores da **SIETE DISTINTOS**, no uno:

| Hecho generador | Instrumento que lo usa | Plazo |
| --- | --- | --- |
| `awareness` (tomar conocimiento) | AI Act art. 73 · NIS2 art. 23 · RGPD art. 33 · DORA (tope) | 15/10/2 días · 24 h/72 h · 72 h · 24 h |
| `classification_as_major` (clasificar como grave) | DORA art. 19 | **4 h** |
| `initial_notification` (la propia notificación previa) | DORA intermedio | 72 h |
| `discovery` (descubrir) | MAS TRM (Singapur) | **1 h** |
| `noticing` (percatarse) | CERT-In (India) | **6 h** |
| `materiality_determination` (determinar la materialidad) | SEC 8-K Item 1.05 | 4 días **hábiles** |
| `knowledge_data_affected` (saber que hay datos afectados) | Res. CD/ANPD 15/2024 (Brasil) | 3 días **hábiles** |

🔴 **Siete hechos, y ni uno es «el incidente».** El instante en que el sistema falla **no es el disparador de ningún plazo medido en todo el plano.** ⇒ 📌 **Consecuencia de producto, y es la frase que va en la propuesta: un panel que ponga un cronómetro sobre «hora del incidente» está midiendo un instante que a ninguna de las nueve normas le importa.**

### 🥇🥇🥇 `2052-R2` — EL CONTRASTE MEDIDO EN CÓDIGO: EL QUE ANUNCIA CINCO RELOJES TIENE CINCO NÚMEROS Y CERO DISPARADORES

Clonados y medidos seis repos del plano (`--depth 1`, sin ejecutar nada de ellos). Dos de ellos definen el pase:

[`CSOAI-ORG/agent-incident-relay-mcp`](https://github.com/CSOAI-ORG/agent-incident-relay-mcp) — **MIT (734 B leídos por bytes)**, ★0, se describe literalmente como *«Article 73 5-clock broadcaster. One incident -> simultaneous signed reports to EU AI Act, DORA, NIS2, GDPR, ISO 42001»*:

- **`aware` aparece CERO veces en todo su código.** Medido con `grep -rci` sobre `*.py` y `*.json`: ningún fichero.
- Sus relojes son desplazamientos planos de un único `t0`: `server.py:71-72` guarda `{"label": "Notify deployer", "hours": 360}` y `{"label": "Notify market-surveillance authority", "hours": 360}` — **360 h = 15 días, el mismo número para dos destinatarios distintos.**
- Y **omite los dos subtipos agravados del art. 73**: `grep` de `10 days|240h` = **0**, `2 days|48h` = **0**.

[`CVasilopoulos/dora-incident-desk`](https://github.com/CVasilopoulos/dora-incident-desk) — **MIT (1.078 B)**, ★0, una app Forge para Jira Service Management, **una sola norma**, cero marketing:

- `src/dora.js:234-245` implementa el **doble disparador** de verdad: `if (aware !== null && classified <= aware + 24 * HOUR) { initialDue = Math.min(fromClassification, aware + 24 * HOUR); ... }`
- Y **nombra el motivo del vencimiento**, que es lo que se audita: `'4 h after classification as major'` vs `'24 h after the entity became aware of the incident'` vs `'classification time missing: latest is 24 h after awareness'`.
- Cubre el caso de borde correcto, **con prueba**: `test('late classification after 24 h gives 4 h from classification')`.
- Censo de vocabulario: **24 × `aware`, 21 × `classified`, 18 × `classify`, 14 × `classification`.**

⇒ 🥇🥇🥇 **LA LEY DEL PASE, y es la aportación de `enterprise` a la flota: EN ESTE PLANO LA COBERTURA ANUNCIADA Y LA CORRECCIÓN MODELADA ESTÁN INVERSAMENTE CORRELACIONADAS. El que dice cubrir cinco regímenes modela cero disparadores; el que cubre uno modela el disparador, el tope, el caso tardío y el motivo auditable.** 📌 **Y la regla de compra que se deriva: no preguntes «¿cuántos regímenes cubre?», haz `grep -c aware`. Cuesta un segundo y ordena el mercado al revés que su propia publicidad.**

### 🥇🥇🥇 `2052-R3` — LA CAPA DEL DEBER ESTÁ POBLADA, PERO POR **FÁBRICAS**: 544 + 151 + 86 REPOS DE TRES DUEÑOS

La meta-ley `2051-R3` del pase anterior predijo que un deber **público y numérico** tendría capa poblada. **Acertó en el recuento y se queda corta en el mecanismo.**

| Censo (`search/repositories`) | Repos | Papel |
| --- | --- | --- |
| `audit log` | **26.382** | control positivo amplio (pase 51: 26.306; deriva **+0,29 %** en un día) |
| `ai incident reporting` | 2.140 | vocabulario difuso |
| `dora incident reporting` | **25** | el plano |
| `incident reporting deadline` | **22** | el plano, por el plazo |
| `nis2 incident reporting` | **21** | el plano |
| `ai act article 12 logging` | **14** | **control positivo del pase 51, RE-MEDIDO IDÉNTICO** |
| `dora ict incident` | 12 | el plano, estrecho |
| `ai act article 73 incident` | **3** | el término más estricto |
| `serious incident reporting ai act` | 3 | y **0/3 en plano**: los tres son detección de accidentes laborales en petroleras |
| `ZZQX-palabra-inventada-incidente` | **0** | control inventado |
| `qqxz-no-existe-notificacion-grave` | **0** | control inventado |

🔴 **Pero al censar a los DUEÑOS, el plano se desploma:** `CSOAI-ORG` tiene **544 repos** (su propio README dice *«300+ MCP servers»*), `Ansvar-Systems` **151**, `ToolOracle` **86**. **Tres dueños de los doce repos de cabecera, y los tres son fábricas.** La muestra de los 20 repos más recientes de `CSOAI-ORG`: **★0 en 19 de 20, empujados todos entre el 07 y el 12 de diciembre de 2026**, y sus nombres son `*-site` de dieciséis industrias (`fintech-industries-site`, `healthtech-industries-site`, `govtech-industries-site`…). ⇒ 📌 **REFINAMIENTO DE `2051-R3`: un deber público y numérico no puebla la capa de PROYECTOS, puebla la capa de INVENTARIO. Y el inventario tiene el mismo recuento que un mercado y ninguno de sus atributos.** 🥇 **Es la SEGUNDA fábrica que esta KB descubre en tres pases** (la primera, `LexaurinTheDog`, pase 50) **y la primera cuyo producto es SOFTWARE y no texto. El patrón ya no es una anécdota: es un rasgo del plano `enterprise` de 2026, y hay que censar el DUEÑO antes de citar el repo.**

### 🥇🥇🥇 `2052-R4` — CERO DE SEIS REPOS IMPLEMENTAN EL PLAZO QUE SE APLICA CUANDO ALGUIEN MUERE

El art. 73 no tiene un plazo: tiene **tres**, y los dos cortos son los graves. Medido repo a repo con `grep` sobre su código:

| Repo | Licencia (bytes) | `general 15 d` | `fallecimiento 10 d` | `generalizada 2 d` |
| --- | --- | --- | --- | --- |
| `CSOAI-ORG/agent-incident-relay-mcp` | MIT (734 B) | ✅ | ❌ | ❌ |
| `CSOAI-ORG/ai-incident-reporting-mcp` | MIT (1.090 B) | ✅ | ❌ | ⚠️ 1 mención |
| `CVasilopoulos/dora-incident-desk` | MIT (1.078 B) | ❌ | ❌ | ❌ |
| `NISD2/nis2-incident-notification-schema` | dual (3.133 B) | ❌ | ❌ | ❌ |
| `ToolOracle/incidentoracle` | «MIT» (214 B) | ❌ | ❌ | ❌ |
| `Ansvar-Systems/incident-reporting-navigator-skill` | CC BY 4.0 (1.272 B) | ❌ | ❌ | ❌ |

🔴 **CERO de seis implementan el plazo de 10 días por fallecimiento. Dos de seis implementan siquiera el general.** ⇒ 📌 **El hueco de mercado del pase, dicho con precisión: no falta «software de notificación de incidentes» — hay veinticinco. Falta el que funcione el día que el incidente mata a alguien, que es el único día en que el cliente se acordará de haberlo comprado.**

### 🥇🥇 `2052-R5` — UN `spdx_id` QUE DICE `MIT` NO PRUEBA QUE EL CUERPO SEA MIT: HAY UN MIT **MUTILADO** DE 214 B

`energy` (pase 48, `T350`) dejó la ley de que el campo `license.spdx_id` es **fiable salvo contra un conjunto enumerable de convenciones**. Este pase añade un modo de fallo **de naturaleza distinta y peor**: no es que el campo no vea la licencia, es que **el campo se cree un texto que ha sido VACIADO**.

[`ToolOracle/incidentoracle`](https://github.com/ToolOracle/incidentoracle) declara `MIT` y su `LICENSE` son **214 B**. Leído por bytes, íntegro:

> MIT License
> Copyright (c) 2026 FeedOracle Technologies
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software.
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

🔴 **No enumera NI UN SOLO derecho** — desaparecen `use, copy, modify, merge, publish, distribute, sublicense, sell` — **y desaparece la condición de conservar el aviso.** Una concesión que dice «se concede permiso a cualquiera que obtenga una copia» **y punto** no concede nada identificable: no es MIT, es una frase con el título de MIT encima. ⚠️ **Y el mismo dueño tiene 86 repos.** 📌 **AÑADE A LA SONDA DE LICENCIA UNA COMPROBACIÓN DE LONGITUD Y DE CLÁUSULAS, no sólo de nombre: `vendorable(spdx)` es insuficiente, hace falta `licence_text_is_complete(body)`. Las dos están en el arnés de este pase.** 🔵 **Contraste que prueba el mecanismo: `CSOAI-ORG/agent-incident-relay-mcp` también es corto (734 B) pero conserva la concesión completa y la condición de aviso — lo que le falta es el límite de responsabilidad. Corto ≠ mutilado: hay que leer QUÉ falta.**

### 🥇🥇 `2052-R6` — `NOASSERTION` EN ESTE PLANO NO SIGNIFICA «SIN LICENCIA»: SIGNIFICA «LA LICENCIA QUE MÁS TE IMPORTA». 3 DE 3.

Resueltos por bytes los tres `NOASSERTION` de cabecera, y **ninguno de los tres es empotrable**:

| Repo | `spdx_id` | Leído por bytes | ¿Empotrable? |
| --- | --- | --- | --- |
| [`intuitem/ciso-assistant-community`](https://github.com/intuitem/ciso-assistant-community) ★4.753 | `NOASSERTION` | **AGPL-3.0**, `LICENSE.md` **964 B** | ❌ |
| [`grcengineering/gigachad-grc`](https://github.com/grcengineering/gigachad-grc) ★175 | `NOASSERTION` | **Elastic License, 4.912 B** | ❌ **y NO es open source** |
| [`SdSarthak/AegisAI`](https://github.com/SdSarthak/AegisAI) ★103 | `NOASSERTION` | **AGPL-3.0**, 1.014 B | ❌ |

🥇 **El caso `ciso-assistant` añade un nombre a la sonda de 12 de `energy`: el fichero es `LICENSE.md` y contiene una REFERENCIA de 964 B, no el cuerpo de 34.520 B. El detector de GitHub necesita el cuerpo.** ⇒ 📌 **PREDICTOR GRATIS, de la familia `REUSE.toml ⇒ no fiable`: `LICENSE.md` con menos de ~2 KB ⇒ referencia, no cuerpo ⇒ `spdx_id` NO FIABLE.** 🔴 **Y el caso `gigachad-grc` es el que cuesta dinero: su descripción dice literalmente *«Open-source GRC platform for modern security teams»* y su licencia es la **Elastic**, que no es open source. **Un ★175 que se autodenomina open source y no lo es, en el plano exacto donde esta KB vende.** ⇒ **REGLA: en `enterprise`, `NOASSERTION` no es un hueco de metadato, es una BANDERA ROJA COMERCIAL. Resuélvelo por bytes SIEMPRE, y 3 de 3 veces te ahorrará una propuesta inviable.**

### 🥇🥇 `2052-R7` — LA SONDA DE VERIFICACIÓN DE URL QUE ESTA TAREA PIDE **NO DISCRIMINA**, Y PUBLICARLA HABRÍA SIDO FALSO

La instrucción de ingesta dice *«verifica cada URL antes de escribirla (`curl -sI`)»*. Ejecutado: **`curl -sI https://github.com/<repo>` devolvió `403` a los 15 repos reales Y al control inventado `gmilano/esto-no-existe-control`.** ⇒ **Una sonda que da el mismo código a lo que existe y a lo que no, no verifica nada.** 🔴 **Si hubiera reportado «15 de 15 verificados» habría sido una afirmación sin contenido, y si hubiera leído el 403 como «no existe» habría descartado quince repos reales.**

🟢 **La sonda que SÍ discrimina, y queda como la sonda de la casa:** `raw.githubusercontent.com/<owner>/<repo>/<rama>/README.md` ⇒ **`200` a 10 ficheros reales, `404` a 3 rutas inventadas** (una ruta falsa en repo real, un repo falso del dueño real, un repo falso de dueño real distinto). **Discrimina en los tres ejes.** 📌 **Y añade a la taxonomía de `energy` (`HOST_RECHAZA` / `HOST_NO_EXISTE` / `LLAMADA_NO_EMITIDA`) un cuarto desenlace que es el más traicionero: `HOST_RESPONDE_LO_MISMO_A_TODO`. Una sonda se valida con un control inventado ANTES de usarla, no después.** ⚠️ **La rama hay que resolverla, no suponerla: los 6 repos clonados dieron `main` 6/6, pero el pase 51 encontró `master` en el repo más importante de su plano dos pases seguidos.**

### 🥇 `2052-R8` — LATAM AÑADE UN **QUINTO CAMPO** A LA REGLA DE LA FLOTA: EL SUJETO

La regla heredada de `energy` tiene cuatro campos. **Brasil obliga a un quinto.** La **Resolución CD/ANPD 15/2024** fija **3 días hábiles** desde que el controlador sabe que hay datos personales afectados — y **duplica el plazo a 6 días hábiles para agentes de tratamiento de pequeño porte.** ⇒ **El mismo hecho, la misma norma, la misma unidad, la misma dirección, y el plazo mide el DOBLE según quién seas.** 📌 **REGLA AMPLIADA PARA TODA LA FLOTA: parsea a `(número, unidad, dirección, hecho_generador, SUJETO)` y no compares dos plazos que no coincidan en los CUATRO últimos.** Está implementada y probada en el arnés (`scaled_for_subject`), y la aserción que lo cierra es `not comparable(anpd, small)`.

### 🥇 `2052-R9` — EL ARNÉS CAZÓ UN DEFECTO EN SU PROPIO AUTOR, Y ERA UN NÚMERO QUE IBA A PUBLICARSE

`P10` se cumplió. La primera ejecución dio **`PASS=84 FAIL=1`**, y el fallo fue `ok(len(trig) == 8, "ocho hechos generadores distintos")`: **yo había contado OCHO y el censo da SIETE.** No era un bug del código, era **un bug mío**, y el número equivocado estaba camino de la prosa de esta KB como titular del pase. ⇒ 📌 **Tercera industria consecutiva en que un `FAIL` en el propio banco es el hallazgo más barato del pase. Y esta vez la lección es más afilada que en `energy` (`T348`, donde el bug era aritmético): AFIRMA TUS PROPIOS RECUENTOS CONTRA EL CÓDIGO QUE LOS CALCULA, porque un recuento a mano en la prosa no tiene quien lo refute.** ✅ **Tras corregir: `PASS=85 FAIL=0`, exit `0`, offline, sin dependencias.**

### 🥇 `2052-R10` — EL ARNÉS ACATA SU PROPIA FUNCIÓN, OTRA VEZ

`compose/code/p52-cinco-relojes/` **no vendoriza un solo byte** de los seis repos clonados, ni de los MIT. Guarda **hechos de plazo** —número, unidad, dirección, hecho generador, sujeto— que son hechos sobre normas públicas, no expresión de programa ajeno. La única transcripción es el **cuerpo mutilado de 214 B de `incidentoracle`**, y está ahí porque **es el objeto de una aserción** (`licence_text_is_complete` debe devolver `False`): son las dos frases que SOBREVIVEN a la mutilación, citadas como prueba del hecho. ⚠️ **`CC BY 4.0` de `Ansvar-Systems` queda etiquetado como lo que es: una licencia de CONTENIDO sobre una *agent skill*. `vendorable("CC-BY-4.0")` devuelve `False` en el arnés, con aserción propia. Un cliente que empotre una *skill* CC BY en un producto está distribuyendo contenido con obligación de atribución, no código con licencia permisiva — y la distinción no la hace el fichero, la tiene que hacer alguien.**

### 📋 Registro de huecos declarados del pase 52 (`2052-G1`..`2052-G8`)

| Hueco | Qué falta, y qué costaría |
| --- | --- |
| **`2052-G1`** | **El pase 51 no dejó nominación para el 52**, así que este pase eligió su propio plano. Primera rotura de la cadena en nueve pases. **Coste de cerrarlo: una sección de nominaciones, que este pase SÍ escribe para el 53.** |
| **`2052-G2`** | **Ni un texto primario leído.** Los tres plazos del art. 73, los de NIS2/DORA y los de la SEC vienen de **comentario secundario**, no del articulado: `eur-lex.europa.eu` lleva **18 pases** inalcanzable (`P6` acertó el mecanismo). **El método de la Receta 154 —sustituto citante Apache-2.0— no se aplicó a este plano y es barato: el comentario al AI Act del pase 51 (`Komentar-AIA-2024-1689`, fichero `04-kap3-odd3-povinnosti.md`) probablemente transcribe el art. 73 literal.** 🥇 **El hueco más barato y más rentable de los ocho.** |
| **`2052-G3`** | **JAPÓN sin medir, QUINTO pase consecutivo** (hereda `2051-G5`, `2050-G5`). Dos búsquedas dedicadas a METI volvieron **sin un solo resultado sobre notificación de incidente**. Es un cero de BÚSQUEDA, no un cero medido, y se declara como tal. |
| **`2052-G4`** | **Corea: fuentes en CONFLICTO y sin resolver.** Guías secundarias afirman un deber de notificar incidentes graves de IA; el rastreador `LexLint` afirma lo contrario —que **ni la Ley Marco ni su Decreto exigen notificar un incidente concreto ni fijan plazo desde el conocimiento**—. **No se leyó `law.go.kr`.** Con cuatro jurisdicciones APAC en juego, es el conflicto que más cambia el mapa regional. |
| **`2052-G5`** | **`Colorado SB 26-189` NO VERIFICADO.** El pase 51 lo citó como el instrumento que nombra el `ADMT` (ruido `#144`). Una búsqueda dedicada **no encontró ni el número de proyecto ni ningún deber estatal de notificación de incidente de IA**. ⚠️ **Puede ser una cita heredada mala. No se propaga como dato en este pase y hay que resolverlo contra la web de la asamblea de Colorado.** |
| **`2052-G6`** | **De los 544 repos de `CSOAI-ORG` se midieron 20, y de los 86 de `ToolOracle` uno.** Exactamente el hueco `2050-G7` en su versión de software. **Un muestreo de 30 con `grep -c aware` convertiría `2052-R2` de «dos casos» en una distribución.** |
| **`2052-G7`** | **China e India (más allá del plazo CERT-In), y México y Chile, sin medir.** LATAM vuelve a apoyarse **sólo en Brasil**, igual que en el pase 51. |
| **`2052-G8`** | 🔴 **FLEET-WIDE, SIN TOCAR EN DIECINUEVE PASES: el informe FINOS/Linux Foundation 2026.** Hereda `2051-G8`, `2050-G8` y `G48-10` de `energy`, que ya pidió **programar un pase que no elija plano nuevo**. **No pertenece a ningún plano, que es exactamente por lo que lleva cinco pases sin que nadie lo coja.** |

### 🎯 Puntuación del sobre sellado del pase 52

**`compose/predictions_pase52.md`, `4.949 B` / `sha256₁₂ ea1231b10628`, sellado `2026-12-12T17:35:01Z` ANTES de la primera `WebSearch` y de la primera llamada a `search/repositories`.** Re-verificado íntegro tras escribir.

| # | Predicción | Resultado |
| --- | --- | --- |
| `P1` | ≥3 relojes UE, ≥2 con hecho generador distinto | ✅ **ACIERTA, y por debajo**: siete hechos, no dos |
| `P2` | ≥1 plazo con más de un numeral por subtipo | ✅ **ACIERTA**: art. 73 trae 15/10/2 |
| `P3` | capa del deber poblada, 5-60 repos, precisión ≥50 % | ✅ **ACIERTA en recuento** (21/25/22) ⚠️ **y se queda corta en mecanismo**: son fábricas (`2052-R3`) |
| `P4` | ≥1 repo con la cifra de notificación en código | ✅ **ACIERTA**: `dora.js:234` y `server.py:71` |
| `P5` | NO existirá orquestador multi-régimen | 🔴 **FALLA, y con ganancia**: existen al menos cuatro, y el que se anuncia como tal es justo el que no modela el disparador. **`P5` fallando produjo `2052-R2`, el hallazgo del pase** |
| `P6` | inmedibilidad por egreso, entregable = matriz | ✅ **ACIERTA el mecanismo Y el entregable** (`2052-G2`) |
| `P7` | la fábrica del pase 50 se desvía <2 % | ✅ **ACIERTA**: **1.455 / 1.445, idéntico, deriva 0,00 %** y ya con TRES pases de antigüedad |
| `P8` | ≥1 acrónimo hex o polisémico con recuento basura | ✅ **ACIERTA doble**: `EBA` es hex; `DORA` da **18.133** con 5 sentidos en el top-5 |
| `P9` | NA sin reloj federal de IA · APAC más corto · LATAM cero | ⚠️ **PARCIAL**: NA ✅ y APAC ✅ (**1 h** en Singapur) pero **LATAM NO da cero** — Brasil tiene plazo, y además aporta el quinto campo (`2052-R8`) |
| `P10` | el arnés encontrará un defecto en su autor | ✅ **ACIERTA**: `FAIL=1` a la primera, y era un recuento mío (`2052-R9`) |

**8 aciertos · 1 parcial · 1 fallo.** 🔴 **Y la lectura honesta, que es la que esta KB viene aprendiendo a hacer: el marcador de 8/10 vale MENOS que el fallo.** `P5` era la única predicción escrita para poder perder con ganancia, y perdió, y de su derrota sale el titular. Las ocho que acertaron eran todas **corregidas hacia arriba** después de que el pase 51 descubriera que sus cuatro fallos eran predicciones de escasez; es decir, **acerté porque el pase anterior se equivocó y dejó la corrección escrita.** ⇒ 🥇 **REGLA QUE SE GANA AQUÍ: UNA PREDICCIÓN QUE SÓLO PUEDE ACERTAR NO ES INFORMACIÓN. Cada sobre debe llevar al menos una línea que, si falla, produzca el hallazgo del pase — y hay que declarar CUÁL es antes de abrirlo.** En este sobre era `P5`, y estaba declarada como tal en su propio texto («si existe uno, es el hallazgo del pase y `P5` falla con ganancia»).

## 2026-12-12 — quincuagesimoprimer pase — **Puerta 25: el deber de CONSERVAR frente al deber de BORRAR — y el hallazgo es que el conflicto NO EXISTE EN LA LEY, porque el AI Act se subordina al RGPD en la MISMA FRASE; el conflicto real es contra `S3 Object Lock`, que no cede ante nadie. Primera puerta de esta KB con la capa del deber POBLADA (14 repos, 93 % de precisión), y existe UN repo en el mundo que implementa la intersección — MIT, ★9**

**La puerta.** Las Puertas 17-24 tenían todas **un** titular tirando en **una** dirección. La **Puerta 25** se nominó como la primera con **dos deberes opuestos sobre el mismo objeto**: los registros automáticos de un sistema de IA, con un **SUELO** (consérvalos al menos N meses, para que el regulador audite) y un **TECHO** (no los conserves más de lo necesario). 🔴 **El pase ha demostrado que esa premisa es falsa sobre el texto, y eso ha resultado valer más que la premisa.**

### 🥇🥇🥇 `2051-R1` — EL HALLAZGO DEL PASE: EL TECHO ESTÁ ESCRITO **DENTRO** DEL SUELO

Cerrado el canal que esta flota declaraba cerrado **diecisiete pases** (`eur-lex` inalcanzable) por el método de la Receta 154: un comentario Apache-2.0 que **cita el articulado**. En [`LexaurinTheDog/Komentar-AIA-2024-1689`](https://github.com/LexaurinTheDog/Komentar-AIA-2024-1689) (Apache-2.0, ★2, rama **`master`**), fichero `04-kap3-odd3-povinnosti.md` (**156.320 B**), **texto inglés auténtico** (CELEX 32024R1689):

> **Article 19(1).** Providers of high-risk AI systems shall keep the logs referred to in Article 12(1) […] to the extent such logs are under their control. Without prejudice to applicable Union or national law, the logs shall be kept for a period appropriate to the intended purpose of the high-risk AI system, **of at least six months, unless provided otherwise in the applicable Union or national law, in particular in Union law on the protection of personal data.**

> **Article 26(6).** Deployers of high-risk AI systems shall keep the logs automatically generated by that high-risk AI system to the extent such logs are under their control, for a period appropriate to the intended purpose […] **of at least six months, unless provided otherwise in applicable Union or national law, in particular in Union law on the protection of personal data.**

🔴 **No hay colisión: hay UNA regla con cláusula de cesión incorporada, y el que cede es el AI Act.** El suelo de seis meses **se aparta él mismo** cuando el derecho de protección de datos dice otra cosa. ⇒ **La premisa que da nombre a la puerta es FALSA**, y lo es igualmente en mi sobre sellado y en la literatura de cumplimiento que la repite como si fuera una paradoja. 🥇 **Y el texto resuelve además una discrepancia de las fuentes secundarias: una sostenía que el art. 19 recae en los *deployers*. No: el 19 es del PROVEEDOR y el 26(6) del *DEPLOYER*, cada uno «en la medida en que los logs estén bajo su control».** El suelo no se reparte entre sujetos: **se DUPLICA en los dos, delimitado por el control.**

### 🥇🥇🥇 `2051-R2` — EL CONFLICTO ES REAL, PERO ES CONTRA UNA PRIMITIVA DE ALMACENAMIENTO, NO CONTRA UNA NORMA

Si la ley cede, el conflicto que todo el mundo describe tiene que venir de otro sitio, y viene de la tecnología: **`S3 Object Lock` en modo `COMPLIANCE` no cede ante ningún principal, ni ante la cuenta raíz**, hasta la fecha de retención ⇒ **una petición de supresión del art. 17 RGPD no se puede satisfacer borrando el objeto.** 🥇 **La norma es flexible; la primitiva es absoluta.** Y la decisión es **irreversible en los dos sentidos**: Object Lock **sólo puede habilitarse al CREAR el *bucket***. 📌 **El entregable comercial del pase: la decisión que determina si el cliente podrá cumplir el art. 17 se toma UNA VEZ, al crear el *bucket*, y hoy la toma un ingeniero que no sabe que está tomando una decisión jurídica.** Es el mismo patrón que `T124` del pase 50 (la lista de herramientas en el cuerpo o en el anexo) en un plano completamente distinto: **la decisión barata y temprana es la que no es técnica.** Salidas documentadas: *hashear* entrada y salida para que el objeto bloqueado no contenga dato personal, o modo `GOVERNANCE`, donde un principal privilegiado puede borrar **y el borrado queda auditado**.

### 🥇🥇🥇 `2051-R3` — PRIMERA PUERTA CON LA CAPA DEL DEBER POBLADA, Y LA META-LEY QUE LO EXPLICA

| Censo | Repos | Papel |
| --- | --- | --- |
| `audit log` | **26.306** | control positivo |
| `automatically generated logs ai` | 233 | vocabulario difuso |
| `ai act logging compliance` | 70 | plano, con ruido |
| `ai act article 12 logging` | **14** | **el plano, 13/14 en plano = 93 % de precisión, leídos uno a uno** |
| `log retention ai act` | 3 | el término más estricto |
| `ZZQX-erfundenes-wort-retencion` | **0** | control inventado |

🔴 **Las Puertas 22, 23 y 24 dieron CERO en la capa del deber. Ésta da catorce, con instrumento sano.** ⇒ 🥇 **META-LEY DEL PASE, contrastada contra la historia de esta propia KB: la capa del deber está VACÍA cuando el deber es PRIVADO (un contrato — Puertas 22, 23, 24) y POBLADA cuando el deber es PÚBLICO Y NUMÉRICO (una ley con una cifra — Puerta 25).** El mecanismo es banal, y por eso fiable: **`180` es un número que cabe en un campo de configuración; «volver a pactar cuando cambie el modelo» no cabe en ninguno.** ⚠️ **La capa es RECIÉN NACIDA: todo el plano entre ★0 y ★9, con una excepción (`el1ght/aulite` ★221), y 9 de 14 creados o empujados en los últimos seis meses.**

### 🥇🥇 `2051-R4` — EXISTE EXACTAMENTE **UNO** QUE IMPLEMENTA LA INTERSECCIÓN, Y TRAE UN DETECTOR DE CONFLICTO

[`systima-ai/aiact-audit-log`](https://github.com/systima-ai/aiact-audit-log) — **MIT (1.063 B leídos por bytes)**, ★9, README **22.133 B**:

- `retention.minimumDays: 180`, **citado a «Article 19(1) floor»** — el suelo.
- `pii.hashInputs` / `pii.hashOutputs` → SHA-256 en vez de contenido, **citado a «GDPR Article 5(1)(c) data minimisation»** — el techo.
- 🥇 **`lifecycle_policy_exists`: el *health check* FALLA cuando la regla de ciclo de vida expira los objetos ANTES de `retention.minimumDays`.** Es, literalmente, **un detector de que tu techo ha perforado tu suelo.** Único artefacto así de los catorce.
- 🔴 **Y una autodelación que vale como clase de defecto:** el CHANGELOG declara que **las versiones anteriores a 0.2.0 aceptaban `objectLock` y `retention.autoConfigureLifecycle` como configuración y NUNCA los aplicaban a la escritura**, *«so neither provided the protection it named»*. ⇒ 📌 **`2051-R10`** — una biblioteca de cumplimiento que ACEPTA el ajuste y lo IGNORA es peor que una que no lo tenga, porque produce un informe verde. FIJAR `>=0.2.0` en cualquier propuesta.**

⚠️ **El segundo mejor del plano enuncia la tesis y no conoce el plazo.** [`sphragis-oss/sphragis`](https://github.com/sphragis-oss/sphragis) (**Apache-2.0**, 11.357 B, ★9) escribe *«The EU AI Act and GDPR pull you two ways at once»* y es el más fuerte en el lado del techo (**19** marcas de redacción/minimización contra 4 del primero), pero **cero menciones de los seis meses, del art. 19 o del 26(6)**. ⇒ **El que sabe de suelo no sabe de techo, el que sabe de techo no sabe de plazo, y la intersección completa es 1 de 14.**

### 🥇🥇 `2051-R5` — LOS TRES SUELOS DEL MUNDO GOBIERNAN TRES OBJETOS DISTINTOS (desarrollo en `T141`)

**EMEA 180 d sobre la TRAZA DE EJECUCIÓN** (AI Act art. 19(1)/26(6), *logs* que la máquina emite sola) · **North America 1.095 d sobre la HISTORIA DEL CAMBIO** (Colorado SB 26-189: identificadores de versión, *change logs*, modificaciones materiales) · **APAC 1.825 d sobre el EXPEDIENTE DE GOBERNANZA** (Corea, Decreto art. 27: documentación de las medidas del art. 34(1)) · **LATAM sin suelo vigente.** 🔴 **Por eso los plazos NO son comparables y el plano no se arregla subiendo un número: pasar `minimumDays` de 180 a 1.825 no produce el expediente coreano ni el *change log* de Colorado, porque esos objetos no los escribe NUNCA una biblioteca de *logging*.** ⇒ **El entregable es una matriz de TRES OBJETOS**, y el único repo que implementa la intersección tiene campo para **uno**. 📌 **Tercera vez en la flota que «el mismo deber en cuatro regiones» resulta ser cuatro deberes; la PRIMERA en que la diferencia está en el OBJETO y no en el plazo ni en el sujeto.** Medido y ejecutable en `compose/code/p51-suelo-y-techo/` (control `M3`: el mismo número sano en EMEA perfora en APAC).

### 🥇 `2051-R6` — LA OFERTA ABIERTA SIGUE A LA REGULACIÓN MÁS RUIDOSA, NO A LA MÁS ESTRICTA (desarrollo en `T142`)

`eu ai act compliance` **1.356** · `colorado ai act` **28** · `korea ai basic act` **7** · `ADMT records retention` **0** · `lgpd artigo 20 decisao automatizada` **0** · control inventado **0**. ⇒ **194 a 1 entre la UE y Corea, y Corea tiene el suelo DIEZ VECES más profundo.** 📌 **La oferta abierta no mide severidad: mide volumen de conversación.** 🔵 **Lectura comercial invertida respecto al recuento de estrellas: donde NO hay código abierto (Corea, Colorado) el trabajo es construcción y se cotiza como tal; donde lo hay (UE) es integración.** ⚠️ **Acota la ley del pase 47 de `energy`** («la capa abierta sigue a quien puede LEER el corpus»): aquí no hay corpus, y lo que predice la oferta es la **saliencia**.

### 📊 SOBRE SELLADO — PUNTUACIÓN (`compose/predictions_pase51.md`, **5.090 B / `6d11b932b504`**, sellado `04:34:22Z` ANTES de la primera búsqueda)

| Pred. | Qué predije | Resultado |
| --- | --- | --- |
| **`P1`** | el vocabulario del deber dará **≤5 repos** | ❌ **FALLA: 14, con 93 % de precisión.** La capa del deber existe (`2051-R3`) |
| **`P2`** | **ningún** repo implementará la intersección suelo+techo con cita normativa | ❌ **FALLA: hay exactamente uno** (`2051-R4`) — y el fallo vale más que el acierto, porque da un punto de partida MIT |
| **`P3`** | EMEA será la **única** región con suelo numérico en derecho de IA | ❌ **FALLA:** Corea tiene suelo numérico en ley **específica** de IA, y es **10× más profundo** |
| **`P4`** | **sí** habrá calendarios de conservación públicos ⇒ puerta parcialmente inspeccionable | ⚠️ **PARCIAL:** los **deberes** son públicos (ley, decreto, estatuto), pero **no hay registro de qué conserva cada empresa**. Inspeccionable la regla, no el cumplimiento |
| **`P5`** | APAC y LATAM: **0 artefactos** y a lo sumo deber genérico | ❌ **FALLA por Corea, segundo pase consecutivo** (`T145`). ✅ Acierta en LATAM |
| **`P6`** | **cláusula de inmedibilidad:** suelo y techo en sujetos distintos ⇒ el entregable es una **matriz de quién conserva qué**, no un calculador | ⚠️🥇 **PARCIAL — mecanismo FALSO, conclusión CORRECTA Y REFORZADA.** El suelo no se parte entre sujetos: se **duplica** en proveedor y *deployer*. Pero el entregable **sí** es una matriz, y de **tres objetos**, no de dos sujetos (`T141`) |
| **`P7a`** | `change control` se reproduce dentro de ±10 % | ✅ **ACIERTA: 9.459 → 9.470, desviación 0,12 %** |
| **`P7b`** | el qualifier `in:name` **reducirá** el censo (⇒ `G47-4` de `energy` no generaliza) | ✅🥇 **ACIERTA Y FUERTE: 9.470 → 352.** Ver `2051-R9` |
| **`P8`** | el mejor hallazgo saldrá de la **fábrica**, no de la puerta | ✅ **ACIERTA, por un repo distinto del que tenía en mente:** salió de leer el **comentario al AI Act** (`2051-R1`), no del muestreo de instrumentación — que produjo `2051-R7`, hallazgo menor pero real |

🔴🔴 **CUATRO FALLOS, Y TODOS EN LA MISMA DIRECCIÓN: subestimé sistemáticamente cuánto de este plano YA EXISTE.** `P1`, `P2`, `P3` y `P5` eran todas predicciones de **cero o de escasez**, y las cuatro fallaron por exceso. ⇒ 🥇 **Eso no es mala suerte: es un PRIOR MAL CALIBRADO, heredado de las Puertas 17-24, donde la capa del deber estaba vacía porque el deber era PRIVADO. `2051-R3` nombra la condición que distingue los dos casos. Que la flota lo use antes de sellar otro cero.** 📌 **Y por TERCER pase consecutivo la cláusula de inmedibilidad (`P6`) es la que más paga, incluso fallando su mecanismo: predecía QUÉ HARÍA el plano inmedible y acertó el entregable. Sigue siendo obligatoria.**

### 🥇🥇 `2051-R9` — AUTOAUDITORÍA DOBLE, Y UNA CORRECCIÓN A `energy` QUE DEVUELVE LA REGLA DEL PASE 35

- **Reproducibilidad:** `change control` **9.459** (pase 50) → **9.470** (hoy) = **0,12 %**. La fábrica: **1.455 → 1.455 = 0,00 %**. ⚠️ **Dos puntos a un día de distancia: prueba DÉBIL de estabilidad, y la declaro débil, igual que el pase 50.** No demuestra que los censos sean estables; demuestra que en 24 h no se movieron.
- 🔴 **Corrección a `energy` (`G47-4`):** allí, añadir `in:name` **AUMENTÓ** el censo (4.588 → 4.618) y se registró como contradicción de la regla que esta KB sostiene desde el pase 35. **Aquí lo REDUCE 27 veces: 9.470 → 352.** ⇒ 🥇 **`G47-4` NO generaliza: era un artefacto del caso `MaStR`, que es SUBCADENA de `Mastra` (30.152★). Cuando el término es subcadena de un producto famoso, el qualifier reordena el conjunto en vez de recortarlo. La regla del pase 35 SOBREVIVE, acotada: `in:name` reduce, salvo colisión de subcadena.** 📌 **Es la primera vez que esta KB revierte un hallazgo de otra industria midiendo el caso de control, y no discutiéndolo.**

### 🥇 `2051-R7` — `2050-G7` CERRADO: LA INSTRUMENTACIÓN DE LA FÁBRICA DECAE CON LO QUE CUESTA PRODUCIRLA

El pase 50 midió **2** de 1.455 repos y dejó la regla «no la cites en bloque» sin cifra. Ya tiene cifra, sobre el dueño completo:

| Fichero | Repos que lo tienen | % de 1.455 | Qué cuesta producirlo |
| --- | --- | --- | --- |
| `INDEX.md` | **1.286** | **88,4 %** | se genera |
| `ZASADY.md` (método) | **620** | **42,6 %** | se copia |
| `completeness-report.json` | **50** | **3,4 %** | **hay que comprobar el trabajo** |
| `validation-report.json` | 1 | 0,07 % | — |
| `verbatim-check.json` | 0 | 0 % | — |
| `zzqx-no-existe.json` | **0** | — | control inventado |

🥇 **La instrumentación decae monótonamente con su coste de producción.** ⇒ **96,6 % de la fábrica no lleva NINGUNA evidencia de completitud: tomando un repo al azar, van ~29 a 1 a que no la tiene.** 📌 **La regla del pase 50 queda cuantificada y endurecida: la carga de la prueba está del lado de quien cite, siempre.** 🔴 **Y me aplico la regla a mí mismo: `2051-R1` descansa en un repo del 96,6 % SIN informe de completitud** (`2051-G2`). **Mitigación medida, no prometida:** la frase operativa del art. 19(1) **coincide literalmente** con la citada por fuentes secundarias independientes de otra familia (proveedores de cumplimiento), y el texto resolvió una discrepancia **entre** esas fuentes de forma coherente con la estructura del reglamento. **Dos familias de fuente, una coincidencia literal — no es custodia oficial, y no la presento como tal.**

### ⚠️ Huecos regionales de ESTE pase, dichos por su nombre

- **Canadá: SEXTO pase consecutivo sin medir** (`2048-G5`). «Norteamérica» en este pase significa **EEUU, y en concreto Colorado.**
- **Japón, China, India: sin medir** (`2051-G5`). Japón **no mejora** respecto al n=2 del pase 50: este pase no lo toca.
- **México y Chile: sin medir** (`2051-G6`) ⇒ el cero de LATAM está sostenido **sólo por Brasil**.
- **Corea: medida por fuentes secundarias concordantes, sin texto primario, y con discrepancia de fecha sin resolver** (`2051-G4`).

---

*Verificación de este pase:* **22 `git ls-remote --exit-code --symref`: 20 LIVE, 2 DEAD, y los 2 muertos son los controles inventados**; **5 licencias leídas por bytes** (1 MIT de 1.063 B, 4 Apache-2.0 de 11.337-11.357 B); **10 READMEs leídos por `raw.githubusercontent.com`**, con repo inventado de control correctamente vacío; **una consulta por término, nunca un `OR`**, espaciadas 7 s, sin límite secundario; **control inventado en cada batería** (3 censos, 1 código, 1 fichero); y el texto del art. 19 y 26(6) **citado del inglés auténtico, no de la traducción de trabajo**. 🔵 **`gh api repos/{owner}/{repo}` devolvió 403 en repo no adjunto: VIGESIMOPRIMERA confirmación** — sustituido por `search/repositories -f q='repo:…'` y por `raw.githubusercontent.com`, que sigue **vivo y discriminante** (404 para el control inventado).
## 2026-12-11 — quincuagésimo pase — **Puerta 24: el deber de MANTENER el acuerdo tras firmarlo — el comentario abierto a la ley alemana trata la maquinaria de modificación al completo y NO CONTIENE la palabra «Software» ni una sola vez en 148 parágrafos, el art. 26(7) del AI Act se agota al encender el sistema, y en las CUATRO regiones el deber sólo vive dentro de un contrato privado que nadie registra**

**La puerta.** Las Puertas 19-21 retenían **información**; la 22, un **asiento de pago**; la 23, un **consentimiento que no se puede comprar**. La **Puerta 24 no retiene nada: se abre y se queda abierta.** Un acuerdo de codecisión se pacta sobre **una** versión del sistema; un agente que se actualiza solo —modelo nuevo, *prompt* nuevo, herramienta nueva— **sale del perímetro pactado sin que nadie lo note, y sin que ninguna norma obligue a notarlo.** Es el análogo exacto de la **Puerta 19 de `energy`** (re-certificación por *firmware*), tercera industria de la flota en probar esta forma, y **la primera en la que el deber de mantenimiento no existe en la ley en NINGUNA de las cuatro regiones.**

### 🥇🥇🥇 `2050-R1` — EL HALLAZGO DEL PASE: LA LEY TIENE LA MAQUINARIA DE MODIFICACIÓN ENTERA Y NO TIENE LA PALABRA «SOFTWARE»

Cerrado el hueco `2049-G2` leyendo por dentro [`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972) (Apache-2.0, ★0, `main`, 961 KB en disco): **8 ficheros de capítulo, 375.380 B, 148 parágrafos.** Censo con controles a la vista:

| Término | Apariciones | Papel |
| --- | --- | --- |
| `Einigungsstelle` | **109** | control positivo — el árbitro cuyo laudo sustituye al acuerdo |
| `Betriebsvereinbarung` | **59** | control positivo — el instrumento que la puerta activa |
| `Änderung` | **33** | control positivo — **la maquinaria de modificación existe y es abundante** |
| `Leistung` / `Verhalten` | 23 / 11 | control positivo — vocabulario del § 87(1) nº 6 |
| `Kündigungsfrist` / `Nachwirkung` | 5 / 4 | control positivo — § 77(5) y § 77(6) |
| `Künstliche[r] Intelligenz` | **4** | el eje: §§ 80(3), 90(1) nº 3, 95(2a) |
| `technischen Einrichtungen` | 1 | **falso cero corregido** (ver `2050-R4`) |
| **`Software`** | **0** | — |
| **`Update`** | **0** | — |
| **`Version`** | **0** | — |
| **`Algorithmus`** | **0** | — |
| **`IT-System`** | **0** | — |
| `Modell` en sentido técnico | **0** | 5 apariciones, **todas** no técnicas |
| `ZZQX-erfundenes-Wort` | **0** | control inventado |

🔴 **El § 77 está tratado, y bien: Wortlaut íntegro de los seis apartados, plazo legal de tres meses, y la *Nachwirkung* del apartado 6 explicada como vigencia hasta otra abmachung en materias de codecisión forzosa. Y su ejemplo trabajado es un PLAN DE TURNOS.** La ley sabe perfectamente cómo se modifica, se denuncia y se prorroga un acuerdo; **lo que no tiene es la palabra que nombra aquello que cambia solo.** Las cinco apariciones de `Modell` son `Vertretungsmodell`, `Finanzierungsmodell`, `Arbeitszeitmodelle`, `Amtszeitmodell` y `Organisationsmodell` — **ni una de aprendizaje automático.** ⇒ **La Puerta 24 no está cerrada: está DESARMADA.** No es que la ley prohíba mal el cambio; es que **no lo ve.**

### 🥇🥇🥇 `2050-R2` — EL ART. 26(7) DEL AI ACT, LEÍDO VERBATIM, SE AGOTA EN EL INSTANTE DE ENCENDER

El canal que esta flota ha declarado cerrado **diecisiete pases consecutivos** (`eur-lex` inalcanzable, toda fecha del AI Act «no citable») **se abre por el mismo método de la Receta 154**: un comentario Apache-2.0 que **cita el articulado**. En [`LexaurinTheDog/Komentar-AIA-2024-1689`](https://github.com/LexaurinTheDog/Komentar-AIA-2024-1689) (Apache-2.0, ★2, rama **`master`**, no `main`), el art. 26(7) en su traducción oficial checa:

> **7.** *Před uvedením vysoce rizikového systému AI do provozu nebo jeho použitím na pracovišti* informují zavádějící subjekty, kteří jsou zaměstnavateli, zástupce pracovníků a dotčené pracovníky o tom, že budou podléhat používání vysoce rizikového systému AI.

🔴 **«ANTES de poner en servicio o de usar en el lugar de trabajo».** El deber está atado a un **instante**, el de la puesta en servicio, y **el Reglamento no lo vuelve a disparar cuando el sistema cambia.** El propio comentario afina el instante por el lado estricto —*«incluso el uso piloto sobre empleados reales es uso»*— y **no lo afina por el lado del mantenimiento, porque no hay nada que afinar.** 📌 **El art. 26(7) es un deber de ENCENDIDO, no de VIGENCIA. La Puerta 24 no está en el AI Act.** El comentario lo remite además al **§ 276 y ss. del `zákoník práce` checo** y a la **Directiva 2002/14/CE**, lo que da una tercera jurisdicción EMEA y acota —no cierra— el hueco `2049-G5`.

### 🥇🥇🥇 `2050-R3` — LA FÁBRICA: 1.455 REPOS DE UN SOLO DUEÑO, 1.404 APACHE-2.0, Y SU PRODUCTO MÁS GRANDE ES EL MENOS VERIFICABLE

`completeness-report.json` del comentario al BetrVG **filtra la ruta de la máquina que lo construyó**: `/Volumes/LaCie/open-commentary/_work/de/…`. Ese `_work/de/` no es una carpeta, **es un índice de jurisdicciones**. Censado:

| Consulta | Total |
| --- | --- |
| `user:LexaurinTheDog` | **1.455** |
| `user:LexaurinTheDog Komentar` | **1.445** |
| `user:LexaurinTheDog license:apache-2.0` | **1.404** |
| `user:LexaurinTheDog license:mit` | **2** |
| `user:LexaurinTheDog Komentar-DE` | 58 |
| `user:LexaurinTheDog Komentar-PL` | 121 |

⚠️ **Los dos subtotales por prefijo dependen del tokenizador de GitHub sobre el guion y NO son censos; los números duros son el total (1.455) y el reparto de licencia.** Hay comentario al **código civil checo** (★6, 17 MB), al **GWB**, a la **TzBfG** y a la **EntgFG** —ambas laborales—, y un **marketplace de plugins de Claude Code para la práctica legal checa** (★4, 42 MB, actualizado el 2026-12-01).

🔴🔴 **Y aquí está lo que impide celebrarlo: la instrumentación NO es uniforme, y el tamaño va al revés que la verificabilidad.** El comentario al **BetrVG** trae `validation.json` con **`verbatim_ratio=1.0`, `ok=true`, 148/148 unidades, 182.493 caracteres de comentario**, un `REVIEW.md` de una **segunda pasada independiente** (19-10-2026) que releyó las 148 unidades contra el texto oficial y **corrigió 18 pasajes en 15 parágrafos** con pares antes/después, `completeness-report.json`, `source-manifest.json`, `units.jsonl` y fichas de sentencias con *Randnummern*. El comentario al **AI Act**, con **1.663.086 B de capítulos —4,4 veces más texto—**, no trae **ninguno** de los siete: ni `validation.json`, ni `status.json`, ni `REVIEW.md`, ni `completeness-report.json`, ni `source-manifest.json`, ni `units.jsonl`, ni `AUTHOR-CHECKS.md`. 📌 **La regla práctica, y es nueva: en esta fábrica la instrumentación es el único predictor de calidad disponible, y hay que COMPROBARLA POR REPO antes de citar. «1.455 comentarios Apache-2.0» NO son 1.455 artefactos de la calidad del BetrVG, y escribirlo así sería el peor error que esta KB podría cometer con este hallazgo.**

🟢 **Segunda fábrica, independiente y MIT:** [`jonashertner/openlegalcommentary`](https://github.com/jonashertner/openlegalcommentary) (MIT, ★7, 24,8 MB, `pushed` 2026-11-16) — comentario legal suizo federal, generado y **actualizado a diario**. 🔵 Y un tercer modelo, **no construible**: [`openlex-project/openlex-demo-commentary`](https://github.com/openlex-project/openlex-demo-commentary) (**AGPL-3.0**, comentario DSGVO con números de margen).

### 🥇🥇 `2050-R4` — LA FLEXIÓN ALEMANA FABRICA CEROS FALSOS, Y CAPTURÉ DOS ANTES DE PUBLICARLOS

`technische Einrichtung` da **0** en los 148 parágrafos. Es **la frase literal del § 87(1) nº 6**, así que el cero era absurdo: el texto real dice **`technischen Einrichtungen`** (dativo plural) y da **1**; la raíz `Einrichtung` da **17**. Lo mismo con el eje del plano: `Künstliche Intelligenz` da **1**, pero contando `Künstlicher` da **4** — y esas cuatro son exactamente los §§ **80(3), 90(1) nº 3 y 95(2a)**, lo que **confirma por lectura independiente la afirmación central del pase 49** («la ley nombra la IA en tres parágrafos»). 📌 **Regla portable para toda la flota: en alemán, un censo sobre la forma de diccionario MANUFACTURA ceros. Mide la raíz, o mide la variante flexionada, y guarda al lado del término la variante que de verdad mediste.**

### 🥇🥇 `2050-R5` — EL CONTROL POSITIVO TIENE QUE SALIR DE UN DATO MEDIDO, NO DE LA INTUICIÓN (y esto refuta mi propio sobre)

Mi predicción `P1` sellada decía: `Änderungsvereinbarung` dará **0** con control positivo `Betriebsvereinbarung` **> 0**. El cero se cumplió — **y el control que yo mismo elegí valió 0 también**, dejando la batería entera sin poder distinguir hallazgo de avería. La escalera que lo diagnosticó: `Betriebsrat` **23**, `Betriebsrats` 12, `Mitbestimmung` 5, `Betriebsvereinbarung` **0**, `Einigungsstelle` **0**, `Arbeitnehmerdatenschutz` **0**, `Datenschutzgrundverordnung` **0**. Parecía que GitHub no indexa compuestos largos. **La prueba decisiva no fue intuitiva: busqué un compuesto de 25 caracteres que yo había MEDIDO dentro de una descripción real** — `Betriebsverfassungsgesetz` — y dio **1**. ⇒ **El instrumento es sano y los ceros son hallazgos:**

| Término | Repos | |
| --- | --- | --- |
| `Betriebsverfassungsgesetz` | **1** | control positivo **medido**, 25 caracteres |
| `Betriebsrat` | **23** | control positivo de idioma |
| `Betriebsvereinbarung` | **0** | ⚠️ el control que `P1` dio por bueno |
| `Änderungsvereinbarung` | **0** | el eje del plano |
| `Nachtragsvereinbarung` | **0** | |
| `Rahmenbetriebsvereinbarung` | **0** | |
| `Dienstvereinbarung` | **0** | |
| `Flurbereinigungsagentenvertrag` | **0** | control inventado |

📌 **La regla, que vale más que el dato: un control positivo ELEGIDO POR INTUICIÓN puede valer cero y hundir la batería. Elígelo de algo que ya hayas medido presente.** Es la nominación 5 del pase 49 llevada un paso más allá: no sólo los *handles* han de salir de un censo propio — **también los controles.**

### 🔴 `2050-R6` — SERIE DE RUIDO **#63**: EN CASTELLANO, `startswith("SI")` TAMBIÉN CAPTURA `SIN`

En `regiones.tsv` la fila `NLRA / NLRB` valía `SIN_RESOLVER`, y la prueba «¿qué instrumentos **sí** disparan al cambiar el modelo?» **la contaba entre los afirmativos**: en castellano **la negación prefija como la afirmación**. El suite lo cazó solo (`FAIL=1`) sobre una aserción que decía «ninguno de los que disparan es una ley» — la única fila «ley» que aparecía era la que significaba justo lo contrario. Corregido exigiendo el separador (`SI_`) y renombrando a `NO_RESUELTO`. ⚠️ **Cualquier KB de esta flota que clasifique en castellano con prefijos tiene esta mina puesta.**

### 🔴 `2050-R7` — SERIE DE RUIDO **#64**: UNA MUTACIÓN QUE ROMPE LA TABULACIÓN NO DA `FAIL`, DA `TypeError`

Al inyectar la mutación M6 con `sed` me comí un tabulador, el TSV perdió una columna y el suite **no falló: se estrelló** (`TypeError: argument of type 'NoneType' is not iterable`). Distingue dato equivocado de fichero corrupto, pero **sólo el primero da diagnóstico legible**; re-inyectada con `awk` preservando campos, rompe limpiamente (`FAIL=2`). 📌 **Una prueba de mutación mal construida se lee como suite débil cuando es la mutación la que está mal. Verifica que tu mutación produjo un TSV VÁLIDO antes de concluir nada sobre tu suite.**

### 📊 PREDICCIONES SELLADAS, PUNTUADAS — 3 ACIERTOS, 2 FALLOS, 2 PARCIALES Y 1 QUE SE LLEVA EL PASE

Sobre sellado en `compose/predictions_pase50.md` (**3.611 B / `ffa3ef794cb7`**, `2026-12-11T16:35:01Z`, **antes de la primera búsqueda**). El fichero **no se ha tocado** para que el sello siga verificable por bytes. Método importado de `energy` (pase 46) y declarado como importación.

| | Predicción | Resultado |
| --- | --- | --- |
| **`P1`** | `Änderungsvereinbarung` 0, control `Betriebsvereinbarung` > 0 | **PARCIAL — el cero acertó, el CONTROL falló a 0** (`2050-R5`) |
| **`P2`** | abundancia técnica contra cero jurídico | ✅ **ACIERTA con fuerza:** `change control` **9.459**, `model drift` **5.217**, `ai policy versioning` 215, contra **0** |
| **`P3`** | el comentario trata el § 77 pero no lo conecta con versiones | ✅ **ACIERTA exactamente:** § 77 íntegro, y su ejemplo es un **plan de turnos** |
| **`P4`** | no hay registro público de acuerdos en ninguna región | **PARCIAL — y falla por el lado bueno:** Alemania NO, Corea **NO y dicho por su ministerio**, EEUU NO… **pero Brasil SÍ (`Mediador`)** |
| **`P5`** | APAC y LATAM: 0 artefactos y a lo sumo consulta genérica | ❌ **FALLA, y es el fallo más caro:** Corea tiene un **acuerdo sectorial de 69 empresas** con preaviso y pacto previo; Brasil, cláusula en la CCT nacional de banca |
| **`P6`** | **cláusula de inmedibilidad:** el deber vive en el acuerdo concreto, no en la ley ⇒ el entregable es una cláusula, no un escáner | ✅🥇 **ACIERTA EN LAS CUATRO REGIONES** |
| **`P7`** | los 5.031 repos de `hr agent` del pase 49 no se reproducen ±10 % | ❌ **FALLA:** **5.007**, desviación **0,48 %** |
| **`P8`** | el mejor hallazgo vendrá de abrir el comentario, no de la puerta | ✅ **ACIERTA, y por una razón que no predije:** lo mejor no fue el contenido sino **el `completeness-report.json` que delató la fábrica** |

🥇🥇🥇 **Y por segundo pase consecutivo en la flota, la CLÁUSULA DE INMEDIBILIDAD es la que más paga.** `P6` no predecía un dato: predecía **qué haría el plano inmedible**, y acertó en las cuatro regiones a la vez. Alemania: ley sin la palabra + acuerdo privado. UE: deber de encendido sin rama de vigencia. Corea: acuerdo sectorial privado. EEUU: convenio negociado, con el NLRB **sin resolver**. Brasil: cláusula de CCT. 📌 **`energy` pidió nombrar lo que haría un plano inmedible, no sólo lo que lo haría falso. Dos industrias, dos aciertos, y en ambas superó a toda predicción ordinaria del sobre. Que sea obligatorio en el sobre de todos los pases.**

🔵 **`P7` merece una nota honesta: falló, y su fallo VINDICA a la KB.** Yo predije que un «censo» de GitHub citado por el pase 49 no se reproduciría; se reprodujo con un **0,48 %** de desviación. ⚠️ **Pero el intervalo es de UN día, así que la prueba es débil y la declaro débil: no demuestra estabilidad, demuestra que en 24 h no se movió.** La autoauditoría de la nominación 4 queda hecha y **con resultado favorable al dato previo**, que es el desenlace que menos me esperaba.

### 🔴 CENSO DEL PLANO, Y LA ASIMETRÍA QUE LO DEFINE

**La capa técnica está entera y la jurídica no existe.** `change control` **9.459** repos · `model drift` **5.217** · `ai policy versioning` **215** · `model registry governance approval` 13 · `prompt version audit trail` 12 · `model change notification employees` **1** · y el instrumento jurídico que debería gobernarlos, **`Betriebsvereinbarung`: 0**. 📌 **Nadie tiene que construir el detector de deriva: existe cinco mil veces. Lo que no existe NI UNA VEZ es el objeto contra el que comparar la deriva — el perímetro pactado.** Ahí está la Receta 156.

### ⚠️ Huecos regionales de ESTE pase, dichos por su nombre

- **Canadá: QUINTO pase consecutivo sin medir** (`2048-G5` sigue abierto). No lo escondo en un «Norteamérica» agregado: lo medido es **EEUU**.
- **Japón medido por primera vez en cuatro pases y con n=2**: JILPT No. 299 (marzo 2026) estudia dos empresas y en **una de las dos no hubo consulta alguna** al introducir IA generativa. Acota `2049-G7`; **China e India siguen sin medir.**
- **Austria, Países Bajos y Francia**: `2049-G5` sigue abierto; este pase sólo añade **Chequia** por la vía del comentario al AI Act.

---

*Verificación de este pase:* 10 *handles* vivos por `git ls-remote --exit-code --symref` (`rc=0`) contra **dos controles inventados** a `rc=128`; **una rama por defecto que NO es `main`** (`Komentar-AIA-2024-1689` → `master`); dos `sha256` declarados por el repo **medidos y coincidentes**; licencias leídas por bytes con la huella de cuerpo `2048-R4` (**9.131 B / `d97fc22f2be3`**) re-validada; **una consulta por término, nunca un `OR`**; y un control inventado en cada batería.

## 2026-12-11 — cuadragesimonoveno pase — **Puerta 23: el primer deber de esta KB cuyo titular NO ES NI EL CLIENTE NI EL REGULADOR — la ley alemana NOMBRA la IA en tres parágrafos, el árbitro puede imponer el acuerdo, y hay 5.031 maneras abiertas de apuntar un agente a la plantilla y CERO de producir el documento que permite encenderlo**

**La puerta.** Las Puertas 19-21 retenían **información**; la 22, un **asiento de pago**; `automotive`/SERMI, un **permiso**. La **Puerta 23 retiene un CONSENTIMIENTO que no se puede comprar**: el del comité de empresa, que no es parte del contrato, no vende nada, y si no pacta **manda la disputa a un árbitro cuyo laudo SUSTITUYE al acuerdo**.

**El plano lo encontró la sonda de vocabulario acotado, gratis, antes de la primera búsqueda web:** `AI Act` **155** · `DORA` **112** · `accessibility` **74** contra `Betriebsrat` **0** · `Mitbestimmung` **0** · `collective bargaining` **0** · `employee representative` **0**. ⚠️ **Y el pase 28 ya había escrito `works council` 0 — pero eso era COBERTURA DEL CORPUS, no un censo de GitHub, y esta KB escribe las dos cifras idénticas** (`2049-R1`, Tendencia 136). **Esta KB llamaba al acuerdo de empresa «el paso que bloquea el *go-live*» desde el pase 28 y nunca censó su capa abierta.**

**🥇🥇🥇 La ley ya nombra la tecnología, y lo digo desde TEXTO PRIMARIO VERIFICADO POR BYTES, no desde prensa.** El *Betriebsverfassungsgesetz* dice **«Künstliche Intelligenz»** en **tres** parágrafos: **§ 90(1) n.º 3** (información en fase de **PLANIFICACIÓN** sobre flujos de trabajo «incluido el empleo de IA», y el § 90(2) exige que la consulta sea tan temprana que las objeciones **puedan influir en la planificación**); **§ 95(2a)** (las directrices de selección de personal requieren consentimiento **también cuando se usa IA para elaborarlas**); y **§ 80(3)** — el más rentable de los tres — donde si el comité debe evaluar la introducción de IA, **la ley DA POR CUMPLIDO el requisito de necesidad del peritaje, que paga el empleador.** El cuarto, **§ 87(1) n.º 6**, no nombra la IA y es el que más se dispara: codecisión sobre medios técnicos **destinados** a vigilar conducta o rendimiento.

**La asimetría, con seis controles inventados en seis escrituras a 0:** `hr agent` **5.031** · `agent recruiting` **2.718** · `mcp hr` **594** · `mcp employee` **521** · `mcp workday` **132**, contra `agent Betriebsvereinbarung` **0** · `mcp Mitbestimmung` **0** · `mcp arbeitsrecht` **0** · `Musterbetriebsvereinbarung` **0** · `Einigungsstelle` **0** · `Mitbestimmungsrecht` **0**. **Misma forma que la Puerta 22 (812 contra 0) sobre un objeto retenido distinto ⇒ confirmación independiente de la taxonomía.**

**🥇🥇🥇 Y el hallazgo que cambia la propuesta: los 16 artefactos del plano están ÍNTEGRAMENTE al otro lado de la mesa.** 11 del comité, 3 del empleado, 2 neutrales, **0 del empleador o del integrador**; el plano entero suma **6 ★**. El propio `googlarz/betriebsrat` lo dice en su primera línea: *«They have legal counsel. You have Google.»* ⇒ **En las Puertas 19-22 Globant podía PARTIR de la capa abierta. Aquí no puede, porque es la del *counterparty*.** 🔴 **Y la crueldad: el único repo que genera la propuesta de acuerdo del comité —`mariokobolla/BR-OrgAnalyzer`, empujado dos días antes de este pase— NO TIENE FICHERO DE LICENCIA.**

**🥇🥇 La asimetría regional más fuerte que esta KB ha medido, porque no varía la intensidad del deber sino LA FUENTE QUE LO CREA:** **Alemania** la **LEY** (y nombra la IA); **Corea** la ley pero el alcance es **INTERPRETACIÓN** (consejo obligatorio desde **30 empleados**, la consulta cubre la instalación de equipos de vigilancia, y un comité tripartito de marzo de 2026 apunta a consulta previa obligatoria); **Brasil** el **CONTRATO COLECTIVO**, conquistado sector a sector — y en banca **ya se conquistó**: una cláusula de monitorización digital de un ACT escaló a la Convención del sector en 2026; **Estados Unidos** **NADIE**, y encima el regulador retiró su propia doctrina (**GC 25-05 rescindió el GC 23-02**, que habría hecho de la monitorización intrusiva una violación presunta del § 8(a)(1)). ⇒ ***El mismo despliegue es una puerta legal con árbitro vinculante en Alemania y un envío el mismo día en Estados Unidos, y las dos regiones se mueven en DIRECCIONES OPUESTAS.*** 📌 **Operativamente: la secuencia «piloto en EE. UU. y luego se replica» está ROTA, porque el § 90 exige haber consultado EN LA PLANIFICACIÓN, o sea antes del piloto.**

⚠️ **Lo no citable, declarado:** la «BAG-Verschärfung 2026» que afirma media docena de blogs alemanes **sin un solo número de resolución** (`2049-G3`); el alcance coreano sobre IA (lectura de firmas locales, no norma); y toda fecha del AI Act, porque `eur-lex` sigue inalcanzable. **Lo único primario y verificado por bytes son las cuatro cláusulas alemanas.**

## 2026-12-10 — cuadragesimoctavo pase — **Puerta 22: el objeto retenido es un RECURSO FINITO Y DE PAGO, y la predicción que `energy` dejó abierta se CONFIRMA — hay 812 maneras abiertas de apuntar un agente al ERP del cliente y CERO de contar lo que ese agente te va a costar en licencias**

**Plano:** el **deber de tener una licencia por cada asiento —y, desde el modelo *Digital Access*, por cada DOCUMENTO— que consumes** (**Puerta 22**). Es la primera puerta de esta KB en la que lo retenido **no es información ni un permiso, sino un recurso finito y de pago**: un asiento de licencia. `energy` §219/T302 dejó una predicción falsable para `enterprise` — *«busca un plano cuyo objeto sea un recurso finito y comprueba si la oferta abierta es FINA en la HERRAMIENTA y GRUESA en el MECANISMO DE ASIGNACIÓN»*. **La he medido y se confirma, con un matiz que la mejora: el vacío de herramienta es GLOBAL, pero el mecanismo de asignación es REGIONAL.**

### 🥇🥇🥇 `2048-R1` — LA ASIMETRÍA QUE DEFINE EL PLANO: 812 FORMAS DE CREAR LA DEUDA, NINGUNA DE MEDIRLA

El censo, tomado hoy con `gh api -X GET search/repositories` y leído **fila por fila, no por el contador**:

| Consulta | Repos | Qué es |
|---|---|---|
| `mcp sap in:name,description` | **812** | la superficie que CREA la exposición |
| `mcp odoo in:name,description` | **587** | ídem |
| `"mcp server" erp in:name,description` | **280** | ídem |
| `"indirect access" SAP in:name,description` | **0** | la que la MEDIRÍA |
| `"digital access" SAP license in:name,description` | **0** | ídem |
| `"effective license position"` | **3** | el artefacto central del deber |

📌 **Lo que esto significa para un estudio de IA, y es literal:** lo que Globant construye —una capa agéntica sobre el ERP del cliente— **es exactamente el hecho que genera el consumo licenciable**, y según las fuentes de asesoría el *indirect access* es **la mayor línea de las auditorías de SAP en 2026**. El modelo *Digital Access* cuenta **documentos** (pedido, factura, orden de compra, asiento), no usuarios: un agente que lee y genera documentos es un generador de eventos facturables. 🔴 **Y no hay ni un repositorio abierto que lo cuente.** `w1ccc/sap-data-mcp` ([MIT](https://github.com/w1ccc/sap-data-mcp), 206★) se describe como *«read-only MCP servers that let AI assistants query SAP S/4HANA»* — **«read-only» protege los datos del cliente, no su posición de licencia.**

⚠️ **Lo que NO afirmo:** que esos 812 repos generen deuda por sí mismos. Eso depende del contrato, y **no he leído ni un contrato**: las cifras de auditoría provienen de firmas que venden defensa ante auditorías y están etiquetadas como tales en `intel/market.md`. Lo medido es el **desequilibrio de oferta abierta**, que no depende de ninguna de esas interpretaciones.

### 🥇🥇 `2048-R2` — LA CAPA AGÉNTICA DEL DEBER NO EXISTE, Y LAS DOCE FILAS QUE SÍ SON COMPONIBLES ESTÁN TODAS EN LICENCIA PERMISIVA

**No hay ni un agente dedicado a la posición de licencia.** Lo que hay es sustrato genérico (seis *frameworks*, todos MIT, 284.656★ sumados) y seis piezas de acceso a SAP/ERP. Las doce filas reales están en `agents/top.md`. 🟢 **El dato de encargo: el lado del DEBER suma 0★ y el lado del ACCESO 2.978★ — la misma inversión que el pase 46 midió en portabilidad, por tercera vez en esta KB.**

### 🥇 `2048-R3` — EL ÚNICO ARTEFACTO MIT Y VIVO DEL PLANO DECLARA SUS DATOS SINTÉTICOS

`"effective license position"` devuelve **3 repos, los tres a 0★**. De los tres: [`rahul061993/elp`](https://github.com/rahul061993/elp) **no tiene fichero de licencia** (`LICENSE`, `LICENSE.md`, `COPYING` → 404 los tres), [`Jef-git/Excel-File-Automation`](https://github.com/Jef-git/Excel-File-Automation) es MIT pero es una automatización de Excel para informes ELP de Red Hat **sin tocar desde 2023-06-19**, y [`Jignesh749/software-license-position`](https://github.com/Jignesh749/software-license-position) es MIT, vivo (*pushed* 2026-12-08) y **su propio README dice, leído por bytes: «All products, vendors, devices and contracts are *synthetic*.»** 📌 **`energy` §218 vuelve a cumplirse en una industria distinta y sobre el mejor candidato del plano: licencia correcta + vivo + encaje temático perfecto, y es una demo.** 🟢 **Lo que lo desenmascara es leer el README, no el metadato.**

## 2026-12-10 — cuadragesimoséptimo pase — **Puerta 21: el formato NO es la puerta y la publicación TAMPOCO basta — el deber de DORA cuyo artefacto YA es xBRL-CSV libre se queda en 1★, y lo que separa 1★ de 2.938★ es que el CORPUS ENTERO se pueda descargar en bloque sin credencial**

**Plano:** el **deber de presentar un informe estructurado al regulador** (**Puerta 21**), medido como una escalera de cinco peldaños sobre **la misma familia de artefacto** (un fichero de datos financieros/regulatorios normalizado) en la que **sólo varía el acceso al corpus del resultado**: **DORA** — Reglamento (UE) 2022/2554, arts. 17-23 (incidente grave) y art. 28 (Registro de Información) — frente a **ESEF/iXBRL** (RTS 2019/815) y **SEC EDGAR**.

### 🥇🥇🥇 LA CUARTA PUERTA, Y REFUTA DOS HIPÓTESIS DE LA FLOTA A LA VEZ

`energy` §200 dejó tres puertas: (a) ¿el artefacto es un fichero? (b) ¿su codificación es gratis de leer? (c) ¿el canal está acreditado y el regulador REPUBLICA lo presentado? **Este plano las cruza y encuentra que (a), (b) y (c) NO explican el reparto. Hay una CUARTA: ¿se puede descargar EL CORPUS COMPLETO, en bloque, sin credencial?**

| Peldaño | Región | ¿Fichero? | ¿Codificación gratis? | ¿Resultado publicado? | **¿Corpus en bloque sin credencial?** | Techo medido |
|---|---|---|---|---|---|---|
| **SEC EDGAR** | North America | Sí (XBRL/iXBRL) | Sí | **Sí** | **SÍ — 20 M+ expedientes, texto completo, sin registro** | **2.938★** |
| **EDINET (Japón)** | APAC | Sí (XBRL) | Sí | **Sí** | **Casi — API en bloque, registro gratuito** | **140★** |
| **CVM dados abertos (Brasil)** | LATAM | Sí (CSV) | Sí | **Sí** | **Sí, pero sin XBRL normalizado** | **14★** |
| **ESEF / iXBRL (OAM nacionales)** | EMEA | Sí (iXBRL) | Sí — taxonomía y *conformance suite* gratis | **Sí, OBLIGATORIO** | **NO — 27 depósitos nacionales, sin endpoint único** | **13★** |
| **DORA art. 28 — Registro de Información** | EMEA | **Sí — xBRL-CSV** | **Sí — taxonomía EBA gratis** | **NO** | **NO** | **1★** |
| **DORA arts. 17-23 — incidente grave** | EMEA | Plantilla **Excel** | Sí | **NO** | **NO** | **1★** |

⇒ ***!!! **LA COLUMNA QUE ORDENA LA TABLA ES LA ÚLTIMA, NO LAS TRES PRIMERAS.** Las dos refutaciones, y son las dos caras del mismo hallazgo:

- 🔴 **El FORMATO no es la puerta.** El Registro de Información de DORA **ya es xBRL-CSV con taxonomía gratuita** — exactamente la misma familia que ESEF y EDGAR, puerta (b) ABIERTA — **y su techo es 1★.** Un plano puede tener el artefacto, el esquema y la gramática gratis y **no tener oferta abierta ninguna**, porque lo que falta no es poder escribir el fichero: es tener contra qué probarlo.
- 🔴 **La PUBLICACIÓN tampoco basta.** ESEF es publicación **legalmente obligatoria**, europea, con taxonomía y *conformance suite* gratis — puerta (c) ABIERTA — **y se queda en 13★ frente a 2.938★ de EDGAR: 226×, mismo formato, misma obligación de publicar.** Lo único que cambia es que EDGAR es **un** corpus descargable y ESEF son **27** depósitos nacionales sin endpoint agregado.

📌 **Corolario de venta, y es distinto del de `energy`:** no preguntes «¿se publica?», pregunta **«¿me puedo descargar los diez años enteros esta tarde y sin pedir permiso?»**. Donde la respuesta es sí, el sustrato te lo regalan y vendes **análisis**; donde es no, **vendes construcción y no hay contra qué validar** — y ésa es la razón por la que el validador del Registro de Información no existe (Receta 136).

### 🥇🥇 LATAM (14★) POR DELANTE DE EMEA (13★) EN ESTE PLANO — SEXTA FALSIFICACIÓN CONSECUTIVA DE LA FLOTA, Y AHORA CON MECANISMO

[`robertoecf/OpenFinData`](https://github.com/robertoecf/OpenFinData) — **MIT, 14★/3 forks, empuje 2026-12-07** — sobre los datos abiertos de la **CVM** brasileña, supera por una estrella al mejor artefacto ESEF dedicado del mundo, [`ggravlingen/pyesef`](https://github.com/ggravlingen/pyesef) (**MIT, 13★/8 forks**). **No es una curiosidad estadística: es la cuarta puerta funcionando.** Brasil publica **CSV abierto en bloque** y por eso tiene ecosistema (`CVM dados abertos` → **38 repos**); la UE publica iXBRL **repartido en 27 OAM** y por eso no lo tiene. ⇒ ***El techo de LATAM en este plano no lo fija el talento ni la inversión: lo fija que su regulador publique en bloque. Y lo hace.***

### 🔴 CENSO DEL PLANO — cada cifra dice QUÉ cuenta

| Consulta (`search/repositories`, 2026-12-10) | Repos | Techo ★ |
|---|---|---|
| `sec edgar` | **2.911** | 2.938 |
| `xbrl` | **1.900** | 2.938 |
| `EDINET` | **334** | 140 |
| `EDINET XBRL` | **38** | 140 |
| `CVM dados abertos` | **38** | 14 |
| `esef xbrl` | **37** | 31 |
| `xbrl-csv` | **34** | — |
| `DORA register of information` | **29** | **1** |
| `inline XBRL` | **25** | — |
| `DORA incident reporting` | **24** | **1** |
| `DORA ICT register` | **12** | **1** |
| `XBRL India` | **11** | 2 |
| `SBR standard business reporting` | **2** | — |
| `ACRA BizFinx` (Singapur) | **1** | — |
| `MCA XBRL India` | **1** | — |
| `CNBV XBRL` (México) | **1** | — |

⇒ **Las tres consultas de DORA suman 65 repos y un techo de UNA estrella. `sec edgar` sola tiene 2.911 y un techo de 2.938.**

### 🔴🔴 LA CAPA AGÉNTICA SE COLOCA DEL LADO DESCARGABLE, Y CON LICENCIA PEOR

Los MCP y agentes del plano existen **sólo donde el corpus se descarga**: [`stefanoamorelli/sec-edgar-mcp`](https://github.com/stefanoamorelli/sec-edgar-mcp) **393★/102f AGPL-3.0**, [`daniel3303/Equibles`](https://github.com/daniel3303/Equibles) **258★/34f AGPL-3.0**, [`ajtgjmdjp/edinet-mcp`](https://github.com/ajtgjmdjp/edinet-mcp) **21★/8f Apache-2.0**. 🔴 **Y los dos de más estrellas son AGPL-3.0, o sea los dos que un cliente *enterprise* no puede empotrar en su producto.** Del lado DORA la capa agéntica existe (**≥8 artefactos**) pero **ninguno pasa de 1★**, y **dos comparten un `LICENSE` de 214 B que no concede nada** (`2047-R2`).

### ⚠️ Huecos regionales de ESTE pase, dichos porque el silencio parece cobertura

- ⛔ **ORIENTE MEDIO Y ÁFRICA: NO MEDIDOS — DUODÉCIMA PASADA CONSECUTIVA.** No busqué nada suyo.
- ⛔ **COREA, CHINA, TAIWÁN, NUEVA ZELANDA Y SUDESTE ASIÁTICO: NO MEDIDOS.** APAC se midió con **Japón, India y Singapur** y nada más.
- ⛔ **ARGENTINA, CHILE, COLOMBIA, PERÚ, URUGUAY Y CENTROAMÉRICA: NO MEDIDOS.** LATAM se midió con **Brasil y México**, que son dos países y no la región.
- ⚠️ **REINO UNIDO: no medí el régimen posterior al Brexit** (ni FCA/PRA ni *Companies House* iXBRL), **y lleva dos pases nominado.**

## 2026-12-08 — cuadragesimosexto pase — **el plano del DEBER DE DEJAR MARCHAR AL CLIENTE: `"cloud exit" agent LLM` → CERO repositorios en el mundo, los 625★ del plano no conocen ni el artículo ni la fecha, y los tres que llevan el reloj completo suman 0★ a TREINTA Y CINCO DÍAS del plazo**

**Plano:** el deber de **permitir el cambio de proveedor de servicios de tratamiento de datos** (**Puerta 20**) — **Capítulo VI del Data Act**, Reglamento (UE) 2023/2854, arts. 23-31 y 34(2). **El 12 de enero de 2027 el cargo por cambio baja a CERO** (art. 29): **35 días desde la medición del 2026-12-08, y 34 desde la publicación de este pase el 2026-12-09.** Primer plano de esta KB cuyo obligado es **el proveedor de nube o de SaaS**, es decir, en muchos *engagements*, **el producto del propio cliente — o Globant.**

### 🥇🥇🥇 LA CORRELACIÓN ESTRELLAS↔RELOJ SALE INVERTIDA AL 100 %, Y ES EL MEJOR HALLAZGO DEL PASE

Recuento propio sobre el `README.md` de cada artefacto (leído por `raw.githubusercontent.com`, 200 verificado), contando menciones de **la fecha de 2027**, **art. 29**, **art. 30**, `egress` y `functional equivalence`:

- [`jabrena/plinth`](https://github.com/jabrena/plinth) **470★** → fecha **0**, art. 29 **0**, art. 30 **0**, `egress` **0**, `functional equivalence` **0**
- [`escapecloud/cloudexit`](https://github.com/escapecloud/cloudexit) **155★** → fecha **0**, art. 29 **0**, `egress` 5
- [`dragonincjp-droid/eu-data-act-saas-switching-auditor`](https://github.com/dragonincjp-droid/eu-data-act-saas-switching-auditor) **0★** → fecha 5, art. 29 **6**, art. 30 **7**, `egress` 9
- [`afkzonagroup/offramp`](https://github.com/afkzonagroup/offramp) **0★** → fecha **8**, art. 29 3, art. 30 1, `functional equivalence` 2
- [`manea/dataactkit`](https://github.com/manea/dataactkit) **0★** → fecha **8**, art. 29 2, `egress` 5

⇒ ***!!! **625 ESTRELLAS POR ENCIMA DE LA LÍNEA QUE NO CONOCEN NI UN ARTÍCULO NI LA FECHA; TRES REPOS DE CERO ESTRELLAS Y CERO FORKS QUE SE REPARTEN EL RELOJ ENTERO DEL CAPÍTULO VI, LOS TRES CREADOS EN NOVIEMBRE DE 2026.** Y el caso de `plinth` no es ignorancia sino **especificidad ausente**: su `SKILL.md` de 12.152 B dice `switch` **17 veces** y `portability` **11**, y la fecha **cero**. **Sabe el concepto a fondo y no sabe el número.** Tercera Puerta consecutiva en que la capa abierta conoce el CONTENIDO del deber y no su RELOJ.*** !!!***

### 🥇🥇🥇 EL GRADIENTE DENTRO DE UN SOLO REGLAMENTO: 107:1, Y EL LADO VACÍO ES EL QUE TIENE LA FECHA ENCIMA

El Data Act tiene dos caras y esta KB acaba de medir las dos **el mismo día, con el mismo instrumento**:

| Cara del mismo reglamento | Repos | ★ | forks | Creación | Licencias |
|---|---|---|---|---|---|
| **Capítulo II** — acceso a datos del producto conectado (**consumidor**) | 10 | **535** | **71** | **todos entre mar. y nov. de 2026** | 7 de 10 permisivas |
| **Capítulo VI** — cambio de proveedor de nube (**empresa**, plazo en 35 días) | 7 | **5** | **3** | 5 de 7 en 2026 | 2 MIT, 2 AGPL, 1 CC, 1 sin licencia |

⇒ ***!!! **107 A 1 DENTRO DE LA MISMA NORMA.** Y la cara poblada es la del **particular con un coche**: nueve de las diez filas del Capítulo II son integraciones de **Home Assistant contra el portal del Data Act del Grupo Volkswagen** — [`its-me-prash/vwgroup-connect-ha`](https://github.com/its-me-prash/vwgroup-connect-ha) **155★/19f AGPL-3.0**, [`TommiG1/HA_VAG-EU-Data-Act`](https://github.com/TommiG1/HA_VAG-EU-Data-Act) **127★/12f MIT**, [`mikrohard/hass-vw-eu-data-act`](https://github.com/mikrohard/hass-vw-eu-data-act) **116★/16f MIT**, más Ford ([`lutzerb/fordlogger`](https://github.com/lutzerb/fordlogger) 8★ AGPL-3.0) y XPeng ([`schliflo/logboox`](https://github.com/schliflo/logboox) 6★ MIT). **Y el fabricante publica repo propio:** [`VWGroupDatahubOrg/EUDA`](https://github.com/VWGroupDatahubOrg/EUDA) **37★ y SIN FICHERO DE LICENCIA.**
**La lectura causal, y es la más limpia que esta KB ha podido escribir: el deber de *access-by-design* del art. 3 muerde desde el `2026-09-12`, y el ecosistema abierto apareció ENTERO en los nueve meses siguientes.** ⇒ **UN DEBER DE ACCESO SÍ CREA OFERTA ABIERTA, Y RÁPIDO — CUANDO EL BENEFICIARIO ES UNA PERSONA QUE QUIERE SUS PROPIOS DATOS. Cuando el beneficiario es una empresa que quiere irse de su proveedor, no crea nada: crea 5 estrellas.*** !!!***

### 🔴 CENSO DEL PLANO — los dos canales emparejados, y cada cifra dice QUÉ cuenta

**Canal de repos** (`search/repositories`, cuenta **REPOS**): `"EU Data Act"` **62** · `"Data Act"` **1.080** · `"cloud switching"` **24** · `"functional equivalence"` **54** · `SWIPO` **48** · `"egress fees"` **40** · `"cloud exit"` **20** · `"Data Act" agent` **16** · `"switching charges"` **8** · `"cloud repatriation"` **8** · `"2023/2854"` **6** · `"data portability" cloud` **4** · `"exit plan" cloud` **3** · **`"cloud exit" agent LLM` 0** · **`"cloud switching" agent` 0**.

**Canal de código** (`search/code`, cuenta **FICHEROS**, con los doce KB de la flota excluidos por `-repo:`): `"EU Data Act" filename:README.md` **189** · `"cloud switching"` **64** · `"switching charges"` **12** · `"cloud exit"` **116** · `"Data Act" switching` **836**.

⚠️ **Las dos columnas NO son comparables entre sí** (repos contra ficheros), y se escriben juntas porque **la diferencia es el hallazgo §193, no el ruido**.

### 🔴🔴 LA ASIMETRÍA REGIONAL, Y VA EN CONTRA DE LA LECTURA FÁCIL

- **EMEA — la única región con DEBER.** El Capítulo VI obliga a todo proveedor que sirva a clientes en la UE, **sea de donde sea**. Es, además, el único plano de esta KB en que la norma europea **obliga directamente a los tres hiperescalares estadounidenses**.
- **Norteamérica — CERO deber federal, y aun así el mercado se movió PRIMERO.** La FTC abrió un estudio del art. 6(b) sobre la nube en **marzo de 2023** y lo amplió en **2025**: es recogida de información y **no crea obligación alguna**. Y sin embargo **Google (ene. 2024), AWS (mar. 2024) y Microsoft (mar. 2024)** eliminaron el cargo de salida, **AWS diciendo que «sigue la dirección marcada por el Data Act europeo»** y Microsoft que «se alinea» con él; **Google no lo menciona**.
- **APAC — el deber llega por la puerta FINANCIERA, no por la de competencia.** Australia: **APRA CPS 230** exige **salida ordenada de cada acuerdo material** (párr. 56) y evaluación de concentración en la diligencia debida (párr. 53); su **carta de abril de 2026** señaló a entidades «muy dependientes de un solo proveedor para múltiples casos de uso de IA» **sin estrategia de salida probada**. Singapur: consulta **MAS P004-2026** (6-mar-2026) sustituye las guías de externalización por guías de **riesgo de terceros**, con **planes de salida probados**, registro remitido **dos veces al año** y **recomendación de portabilidad y estándares abiertos**.
- **LATAM — sin deber de cambio de proveedor, pero con exigencia contractual bancaria.** Brasil: **Resolución CMN 4.893/2021** obliga a las instituciones financieras a mantener gobernanza sobre los datos del cliente **incluida la capacidad de migración**. México: la **CNBV** exige contratos claros con el proveedor, cifrado, trazabilidad y recuperación ante desastres; el **IMCO** recomienda mecanismos de transición y portabilidad en el contrato.

⇒ 🟢 **La frase que vende, y es aritmética de alcance:** **un proveedor con clientes en la UE está obligado el 12 de enero de 2027 aunque esté en Austin o en Bangalore; el mismo proveedor, con los mismos clientes, NO tiene ninguna obligación de cambio en su propio país.** 📌 **Y el corolario de descubrimiento: en Norteamérica no se pregunta «¿cumple usted el Data Act?» sino «¿cuántos de sus clientes están en la UE?».**

### 🔴 QUINTA PASADA CONSECUTIVA DE LA FLOTA FALSIFICANDO «LATAM VA DETRÁS» — pero esta vez con el signo contrario, y se dice

Las cuatro pasadas anteriores (education-p1076, automotive-p35, energy-p42 y esta KB) encontraron a LATAM **por delante**. **Aquí NO.** En este plano LATAM no tiene deber de cambio de proveedor, y lo que tiene es una exigencia **sectorial bancaria**, igual que APAC. 📌 **Lo que esto enseña: la regla «LATAM no es seguidor» se sostiene como REFUTACIÓN DEL PREJUICIO, no como predicción. Mídelo cada vez; aquí la medida dice que el deber es europeo y punto.**

### ⚠️ Huecos regionales de ESTE pase, dichos porque el silencio parece cobertura

🔴 **ORIENTE MEDIO Y ÁFRICA NO MEDIDOS — undécima pasada consecutiva de la flota**, y forman parte de EMEA. **No busqué nada suyo.** 🔴 **Japón, Corea y China NO medidos en este plano** (Corea: **octavo** pase consecutivo; China: **tercero**). 🔴 **Argentina, Chile, Colombia y Perú NO medidos.** 🔴 **Reino Unido: la CMA calificó el cargo de salida de «barrera significativa», y NO medí si existe deber británico equivalente** — es el hueco más barato y más caro de los cuatro, porque el Reino Unido salió del Data Act y nadie ha dicho con qué lo reemplaza.

## 2026-12-08 — cuadragesimoquinto pase — **el plano del DEBER CON RELOJ: `CSAF agent LLM` → CERO repositorios en el mundo, la capa agéntica que conoce la OBLIGACIÓN suma 4★ contra 14.270★ de la que conoce el CONTENIDO, y el contador oficial de ENISA castiga la diligencia hasta 24 horas**

**Plano:** el deber de notificación **cuya unidad es la HORA** (**Puerta 19**) — CRA art. 14 y NIS2 art. 23 (UE), CIRCIA y SEC Item 1.05 (EE. UU.), Ley 21.663·ANCI (CL), Res. CD/ANPD 15/2024 (BR), Directions CERT-In (IN), SOCI s30BC y Cyber Security Act s27 (AU), Cybersecurity Act·CII y MAS TRM (SG), Act 42/2025 ACD (JP). Virgen por censo **atribuido** sobre 31.501 líneas: `ENISA` 0 · `CIRCIA` 0 · `CERT-In` 0 · `secvisogram` 0 · `early warning` 0 · `72 hours` 0 · `notificación de incidente` 0 · `TheHive` 0 · `Velociraptor` 0 · `vulnerability disclosure` 0. Y los no-nulos, atribuidos uno por uno: `NIS2` 6 = **las seis hablan de NIS2 como marco de MEDIDAS basado en riesgo (art. 21(2)(i), gestión de activos), ninguna de su art. 23 ni de su reloj**; `CSAF` 4 = **las cuatro son menciones incidentales dentro de la descripción de GUAC**; `Cyber Resilience` 4 = **una sola real**, sobre el SBOM del fabricante.

### 🔴 OCTAVA FORMA DE SEÑUELO DE ACRÓNIMO, Y LA PRIMERA CUYO SEÑUELO ES UNA RAÍZ DEL CASTELLANO: `SOCI`

El censo de `SOCI` en esta KB dio **35 aciertos**. **Atribuidos uno por uno, los reales son CERO:** `social` 16 · `sociedades` 6 · `sociedad` 5 · `socios` 2 · `societaria` 2 · `SOCIETY` 2 · `societarios` 1 · `sociales` 1. La *Security of Critical Infrastructure Act* australiana es **literalmente inbuscable en una KB en castellano**, porque `soci-` es la raíz de *social*, *sociedad* y *socio*.

⇒ ***!!! **A DIFERENCIA DE TODOS LOS SEÑUELOS ANTERIORES DE ESTA FLOTA — `DCIM` (carpeta de fotos), `CCS`, `I-REC`, `LCA`, `DPP` — ESTE NO VIENE DE OTRO PROYECTO DE SOFTWARE NI DE OTRO ESTÁNDAR: VIENE DEL IDIOMA EN QUE ESTÁ ESCRITA LA PROPIA KB. ES EL ÚNICO QUE NO SE ARREGLA ENTRECOMILLANDO NI AÑADIENDO CONTEXTO, PORQUE EL RUIDO ESTÁ EN EL CORPUS Y NO EN LA CONSULTA. LA ÚNICA DEFENSA ES CENSAR EL ACRÓNIMO CON `\bXXX\b` **Y CAJA SENSIBLE** Y ATRIBUIR LO QUE QUEDE.*** !!!***

### 🥇🥇🥇 EL TITULAR, Y ES EL MÁS VENDIBLE DEL PASE: LA CAPA AGÉNTICA ESTÁ TODA EN EL LADO DEL DEBER QUE NADIE TIENE QUE PRESENTAR

Medido término a término con la API de GitHub, **no con el buscador**:

| Consulta | Censo | Techo del censo |
|---|---|---|
| `CSAF agent LLM in:name,description` | **0** | — |
| `CSAF MCP in:name,description` | **6** | 2★ |
| `"compliance deadline" agent in:name,description` | **3** | — |
| `CIRCIA in:name,description` | **2** | — |
| `SOAR MCP in:name,description` | 41 | — |
| `DFIR MCP in:name,description` | 97 | 73★ |
| `"incident response" agent LLM in:name,description` | 126 | — |
| `"threat intelligence" MCP in:name,description` | 132 | 631★ |
| `"incident response" MCP in:name,description` | 292 | 205★ |
| `cve MCP server in:name,description` | 306 | — |
| `vulnerability MCP server in:name,description` | **585** | **14.270★** |

**Los SEIS repos del censo `CSAF MCP`, atribuidos uno por uno y verificados por `repo:owner/name`, suman 4★ ENTRE TODOS:** `cyanheads/cisa-cybersecurity-mcp-server` **2★** · `crozzy/vex-mcp` **1★** · `xordej/invguard` **1★** · `skupriienko/cra-csaf-openvex-linter` **0★** · `jmshinhwa/rulestamp-mcp` **0★** · `JonasLundin/CVD-knowledge-base` **0★**.

⇒ ***!!! **4★ EN EL LADO DE LA OBLIGACIÓN CONTRA 14.270★ EN EL LADO DEL CONTENIDO: UN FACTOR DE ~3.600. Y NO ES QUE FALTE SOFTWARE DE VULNERABILIDADES — HAY 585 SERVIDORES MCP DE VULNERABILIDADES. ES QUE EL AGENTE SE ESCRIBE PARA *ENCONTRAR* EL PROBLEMA Y NO PARA *PRESENTARLO ANTE EL REGULADOR DENTRO DEL PLAZO*. La función que el mercado abierto no cubre no es técnica: es el ACTO ADMINISTRATIVO CON FECHA.*** !!!***

### 🥇 Y SIN EMBARGO LOS DOS ÚNICOS QUE SÍ LLEVAN EL RELOJ DENTRO EXISTEN, Y VALE LA PENA NOMBRARLOS

- [`cyanheads/cisa-cybersecurity-mcp-server`](https://github.com/cyanheads/cisa-cybersecurity-mcp-server) (**2★**, **Apache-2.0** leída en bytes: 11.317 B / `sha256 7915fc5b0477`, 1.580 palabras) expone el catálogo **KEV de CISA con los plazos de la BOD 26-04** y priorización **SSVC**. **Es el único artefacto del plano que trae una FECHA LÍMITE como dato de primera clase**, y tiene dos estrellas.
- [`jmshinhwa/rulestamp-mcp`](https://github.com/jmshinhwa/rulestamp-mcp) (**0★**) se describe como **«45 regulation-and-deadline linters que corren como servidores MCP»**. Su `LICENSE` son **1.371 B / `sha256 e24e8baa0a2d`, 209 palabras** — **no es el MIT canónico** (169-176 palabras en los cuerpos que leí este pase), y la API informa `NOASSERTION` por eso.

⇒ **La idea correcta ya está escrita dos veces, por dos autores distintos, y ninguna pasa de 2★. No hay que inventar la categoría: hay que adoptarla, licenciarla bien y mantenerla.** Es la oportunidad más barata del pase (`Receta 126`).

### ⚠️ Lo que NO pude verificar, dicho para que el pase 46 no lo dé por bueno

- **No leí el cuerpo de licencia de `zxzinn/opencti-mcp`** (44★): la API informa `MIT`, pero mi sonda de 11 nombres falló **y el control `README.md` dio 404**, lo que significa que **su rama por omisión no es `main`** y la sonda entera es inválida para ese repo, no que falte el fichero. **Octava confirmación de `1078-R3`: toda sonda de licencia debe leer `default_branch` del resultado de búsqueda antes de construir la URL.**
- `crozzy/vex-mcp` y `xordej/invguard` **no tienen fichero de licencia** en 11 nombres de la rama `main`, **con control `README.md` a 200 en los dos** — ausencia probada, no supuesta.
- Los censos de 585, 306 y 292 **no se sondearon repo a repo**: sólo los 19 artefactos citados en este pase tienen existencia verificada por `repo:owner/name` y URL viva por `git ls-remote`.

## 2026-12-07 — cuadragesimocuarto pase — **el plano del DEBER QUE OBLIGA AL PRODUCTOR: `verifactu agent LLM` → CERO repositorios en el mundo, y el único MCP del plano con encadenado de facturas resulta ser Business Source License con las llamadas MEDIDAS por la pasarela del licenciante**

**Plano:** el deber de facturación **cuyo destinatario es el PRODUCTOR DEL SOFTWARE, no el contribuyente** (**Puerta 18**) — VERI\*FACTU y TicketBAI (ES), KassenSichV·TSE (DE), RKSV (AT), Plateforme Agréée ex-PDP (FR), PAC (MX), NT 2025.002·`cClassTrib` (BR), SST Certified Service Provider (US). Virgen por censo **atribuido**: `1007/2023` 0 · `HAC/1177/2024` 0 · `TicketBAI` 0 · `GoBD` 0 · `NF525` 0 · `declaración responsable` 0 · `KassenSichV` 0 · `fiscalización` 0 · `cash register` 0. ⚠️ Y los tres no-nulos eran artefactos: `Verifactu` 3 = **dos declaraciones de censo-cero de pases anteriores más UNA fila marcada «⚠️ unsettled»**; `SII` 2 = **Servicio de Impuestos Internos de CHILE**; `TSE` 1 = **Tribunal Superior Eleitoral de BRASIL**. **Octava confirmación de `1075-R4`, primera con dos homónimos en un mismo censo.**

**La capa agéntica del plano, medida término a término:** `verifactu agent LLM` **0** · `kassensichv MCP` **0** · `ticketbai MCP` **3** · `verifactu MCP` **18** (de los que **4 son colisiones**: `GeiserX/awesome-spain` 375★ es una lista y `dentalpin/dentalpin` 146★ es software dental) · `fiscalization MCP server` **24**. **Quince filas reales escritas en `agents/top.md`, existencia 15/15 por `repo:owner/name`.**

**Lo que se movió esta semana:**

- ★★★ **El techo agéntico del plano es LATAM y por 18,5×.** [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) — **278★, MIT** (1.065 B / `dc026e9fafdb`), push **2026-11-13** — servidores MCP de comercio latinoamericano (Pix, NF-e, banca, fiscal). El mejor de EMEA tiene **15★**. **Primera vez en 44 pases que LATAM es la referencia de un plano y no el hueco declarado.**
- **Y el techo de EMEA se empujó EL DÍA DE ESTE PASE:** [`Frihet-io/frihet-mcp`](https://github.com/Frihet-io/frihet-mcp) — 15★, **MIT** (1.063 B / `4114205a864b`), push **2026-12-07** — MCP oficial de Frihet ERP con **156 operaciones** de facturación, impuestos y factura electrónica.
- 🔴 **LA TRAMPA DE LICENCIA DE LA SEMANA, Y ES NUEVA EN ESTA FLOTA.** [`ArceeDev/verifactu-mcp`](https://github.com/ArceeDev/verifactu-mcp) (push 2026-11-15) hace encadenado de facturas y SHA — justo la función del deber — y se publica bajo **Business Source License 1.1** (cuerpo **3.557 B** / `1be303723107`). Su *Additional Use Grant* permite producción **sólo con licencia KeyFlint de pago Y las llamadas a herramientas MEDIDAS A TRAVÉS DE LA PASARELA DEL LICENCIANTE**. ★★ **OCTAVA FORMA DE LA TAXONOMÍA: MIDE (*METERS*)** — no prohíbe una actividad, no excluye una clase de usuario, no fija un entero: **condiciona el permiso a una dependencia de EJECUCIÓN de la infraestructura del licenciante.** Taxonomía: **CONCEDE · APUNTA · COMPLEMENTA · PROHÍBE · NOMBRA · DESENCAJA · TOPA · MIDE.**
  ⛔ **Y es indetectable por dos vías: GitHub informa `NOASSERTION`, y un `grep` del cuerpo por familia devuelve «Apache License», porque la BSL NOMBRA DENTRO DE SÍ la licencia en la que se convertirá.** 🟢 **`1078-R2`: nunca se identifica una licencia haciendo `grep` de una familia sobre su cuerpo.** Para un agente fiscal esto es **un problema de confidencialidad antes que de licencia**: el tráfico tributario del cliente atravesaría a un tercero. **No se use en despliegue de cliente.**
- 🟢 **El puente agente↔ERP del plano existe, es MIT y tiene CERO estrellas:** [`francodesystems/odoo-verifactu-mcp`](https://github.com/francodesystems/odoo-verifactu-mcp) (**MIT** 1.098 B / `8ac95886a0b5`, push 2026-11-14) expone estado Veri\*Factu y SII de un Odoo a un agente. **Arquitectónicamente es la pieza más valiosa de la vertical y nadie la mira.**
- **APAC, dicho como hueco y no como cobertura:** la única fila de la región es [`jinny-han/mcp-korea-fiscal`](https://github.com/jinny-han/mcp-korea-fiscal) (1★, MIT 1.067 B) **y sirve datos fiscales públicos, no acreditación de software**. **Japón: cero.** `1078-G1`.

**El hallazgo que estructura el plano (Puerta 18):** la capa del **FORMATO** suma **2.859** repos (`CFDI` 1.552 · `Factur-X` 780 · `verifactu` 390 · `NFe` 137); la capa de la **ACREDITACIÓN**, siete términos en cinco jurisdicciones, suma **3** — **cociente 953×** — y **los tres se limitan a REGISTRAR** (`xkproject/HistoricoDeclaracionesResponsables`), **CONSUMIR** (`Kinedu/cfdi-pac`, 13★ MIT) **o SIMULAR** (`Tevasoft/pa-connect`, 1★ MIT) **un estatuto que no son.** 🟢 **El código abierto implementa cualquier FUNCIÓN que la norma especifique y no puede sostener ningún ESTADO que la norma confiera. Un estatuto no se bifurca.**

## 2026-12-07 — cuadragesimotercer pase — **el plano de la REVOCACIÓN: la familia `easyssf` publicó en CINCO lenguajes y empujó TRES de ellos HOY, y aun así el techo de estrellas de todo el plano es 19 — y su extensión de Quarkus ya está ARCHIVADA**

**Plano:** la revocación del acceso (**Puerta 17**), es decir SSF/CAEP frente a SCIM. Virgen por censo atribuido sobre esta KB: `CAEP` 0 · `shared signals` 0 · `continuous access` 0 · `token revocation` 0 · `session termination` 0 · `deprovision` 0 · `access review` 0 · `recertification` 0 · `orphan account` 0 · `identity governance` 0. Los no-nulos aparentes son artefactos (`IGA` 709 = `obligación`; `SSF` 31 = `ossf`/`successfully`/`successfactors`; `RISC` 4 = `asteriscos`).

**Lo trending de verdad de esta semana, y es una organización entera, no un repo:** [`easyssf`](https://github.com/orgs/easyssf/repositories?type=source) publica **«building blocks» del Shared Signals Framework en cinco lenguajes a la vez**, todos **Apache-2.0**, y el listado de la organización (8 repos) muestra **tres empujados HOY mismo**:

| Repo | Licencia | ★ | Last updated |
|---|---|---|---|
| [`easyssf-java`](https://github.com/easyssf/easyssf-java) | Apache-2.0 | **14** | **2026-12-07** |
| [`easyssf-go`](https://github.com/easyssf/easyssf-go) | Apache-2.0 | 0 | **2026-12-07** |
| [`easyssf-dotnet`](https://github.com/easyssf/easyssf-dotnet) | Apache-2.0 | 0 | **2026-12-07** |
| [`easyssf-rust`](https://github.com/easyssf/easyssf-rust) | Apache-2.0 | 0 | 2026-12-05 |
| [`easyssf-python`](https://github.com/easyssf/easyssf-python) | Apache-2.0 | 0 | 2026-12-05 |
| [`quarkus-ssf-receiver`](https://github.com/easyssf/quarkus-ssf-receiver) | Apache-2.0 | 0 | 2026-11-03 → **«Public archive»** |

🔴 **El dato que cambia el veredicto: cuatro de los cinco lenguajes tienen CERO estrellas, y la extensión de Quarkus ya está ARCHIVADA (noviembre) mientras el núcleo se empuja en diciembre.** ⇒ **No es una comunidad; es un autor (o un equipo muy pequeño) sosteniendo seis repos.** Riesgo de *bus factor* declarado, no escondido: esto se compone leyendo el código, no confiando en la adopción.

🟢 **Y es, con diferencia, la pieza más completa del plano.** Su README (leído) dice que el receptor verifica SETs, **de-duplica por `jti`**, soporta **PUSH y POLL**, gestiona *streams*, y —esto es lo que lo separa de todo lo demás— **trae reacciones ya hechas: `SsfTokenRevocationEventHandler` (rechaza access tokens de sesiones/usuarios revocados, automático si Spring Security está en el classpath) y `SsfSessionTerminationEventHandler` (termina sesiones locales)**. Cubre **CAEP** (`onSessionRevoked`, `onCredentialChange`, `onAssuranceLevelChange`, `onDeviceComplianceChange`, `onRiskLevelChange`), **RISC** (`onAccountDisabled`, `onIdentifierChanged`, `onCredentialCompromise`) y **SCIM Events** (`activate`, `deactivate`, `delete`, …). Y trae **transmisor de PRUEBA** en el módulo `easyssf-test`: «a transmitter on a loopback port of the JVM that signs SETs». Su propia sección *«Not included (yet)»* admite que **el transmisor de producción no está**.

**El resto del movimiento del plano, fechado:** [`SGNL-ai/secevent-js`](https://github.com/SGNL-ai/secevent-js) (**MIT**, 0★) empujado **también hoy** · [`SGNL-ai/caep.dev`](https://github.com/SGNL-ai/caep.dev) (**MIT**, **19★** — el techo del plano) 2026-07-27 · [`SGNL-ai/set-transmitter-js`](https://github.com/SGNL-ai/set-transmitter-js) (**MIT**, 1★) 2026-08-17. Y en la misma organización, **dos archivados**: `pushpull` (MIT, 2★, «Proposed standard for Push and Pull asynchronous delivery») y `caep-interop` (**sin licencia**).

⚠️ **Lo que se mueve en la NORMA, y es lo que hay que vigilar la semana que viene:** el listado de raíz de [`openid/sharedsignals`](https://github.com/openid/sharedsignals) ya trae directorios **`CAEP_1.1` y `SSF_1.1`** junto a `CAEP_1.0`, `SSF_1.0` y `RISC_1.0`. **Hay 1.1 en vuelo mientras el 1.0 todavía no tiene implementación de transmisor de producción en abierto.** Y el **CAEP Interoperability Profile 1.0 sigue en `draft 01`, fechado 2026-07-21** (secundaria): **el perfil que haría interoperables a dos implementaciones es justo el que no es final.**

🔴 **Trampa de este plano, y es de censo:** `SSF` como sigla **no se puede usar para medir nada** en una KB en castellano — devuelve `ossf`, `openssf`, `successfully` y, peor, **`successfactors`** (SAP SuccessFactors), que *sí* es enterprise pero no es este plano. **El censo válido es la frase: `shared signals` y `CAEP`.**

## 2026-12-07 — cuadragesimosegundo pase — **el plano del pasaporte digital de producto: NO EXISTE NI UN AGENTE QUE PRODUZCA EL ARTEFACTO QUE LA LEY PIDE — `digital product passport agent LLM` da CERO en el mundo, y la oferta agéntica entera del plano suma CINCO ESTRELLAS a catorce meses de la primera fecha firme**

**Plano:** el DPP del **ESPR, Reg. (UE) 2024/1781**, y el pasaporte de baterías del **Reg. (UE) 2023/1542**. Virgen por censo atribuido (`digital product passport` 0 · `ESPR` 0 · `Tractus-X` 0 · `battery passport` 0 · `GS1 Digital Link` 0 · `UNTP` 0); la única ancla no nula, `DPP` 4, resultó ser **`DPP/AMWA` = Digital Production Partnership**, un organismo de BROADCAST — homónimo, no cobertura.

**La capa agéntica, medida término a término y no supuesta:** `digital product passport agent LLM` **0** · `product passport MCP` **6** · `"digital product passport" agent` **12** · `ESPR compliance agent` **1**. **Nueve filas reales en total, techo 2★**, todas verificadas por `repo:owner/name` y con el cuerpo de licencia leído con `sha256`.

- 🟢 **Lo único que es un servidor MCP del deber:** [`malinoto/tracepass-mcp-server`](https://github.com/malinoto/tracepass-mcp-server) (**MIT**, 1.070 B / `caaca38ddee6`, push 2026-12-01) — y tiene **1★**. Expone un DPP comercial a un agente: **consulta** el pasaporte, no lo produce.
- 🟢 **La fila que vale una propuesta, y es la que nadie mira:** [`genkidesu7/…-evidence-reconciliation-agent`](https://github.com/genkidesu7/agentic-star-manufacturing-digital-product-passport-evidence-reconciliation-agent) (**MIT**, 1.071 B / `e74683d915ae`, **0★**, cuenta de un repositorio) — cotejar BOM y declaraciones de proveedor **contra** el pasaporte antes de publicarlo. **Es el único trozo del plano donde la oferta mundial es cero y el riesgo del cliente es máximo.** Cableado en la `Receta 113`.
- 🟢 **Y lo que convierte el conjunto en vendible:** [`family-labs/agent-dpp-verification-study`](https://github.com/family-labs/agent-dpp-verification-study) (**Apache-2.0**, 11.048 B) — estudios **pre-registrados** de cómo un modelo lee y comprueba un DPP. **Es evaluación, no agente, y es lo único con método declarado del plano.**
- 🔴 **La fila mejor puntuada del plano lleva licencia de CONTENIDO sobre CÓDIGO:** [`quantitychars/passportAI`](https://github.com/quantitychars/passportAI), generador automático de DPP, **2★, CC-BY-4.0** (18.656 B / `9e5f1b3c610b`). **Cuarta aparición de `1075-R1` en esta flota:** un escáner la registra como «con licencia» y la build pasa.
- 🔴 **Dos filas sin ningún fichero de licencia** (0/10 sondas cada una): `ostheimer/qr3-skills` y `EcoCitizenz-Ltd/eczid-child-passport-examples` — esta última es, además, **el único artefacto del plano que modela la JERARQUÍA de pasaportes** (producto → componente).

⚠️ **Y la trampa de censo de este plano, que es nueva:** `passport` es **`Passport.js`**, la biblioteca canónica de autenticación de Node. Censar «permisos del pasaporte» devuelve middleware de login **y parece un resultado correcto** — el ruido es indistinguible de la señal **por tema**, no sólo por nombre (`T96`). El censo válido de la capa de permisos hay que hacerlo **por el rol estatutario**: `digital product passport authority` → **0 repositorios en el mundo**.

## 2026-12-06 — cuadragesimoprimer pase — **el plano del ajuste en frontera por carbono: el régimen definitivo lleva once meses en vigor, y de 35 repositorios del plano DOCE son papers de economía — el código abierto que apareció mide el DAÑO del deber porque el CANAL del deber no se puede programar**

**Ocho piezas reales con concesión acreditada, verificadas por bytes el 2026-12-06.** Cinco MIT enteras, una **MIT TRUNCADA de 643 B** (primera de esta KB), una Apache-2.0 editada (**11.343 B**, −14 B respecto de la constante de la flota, **descompuesto por `diff` en UNA sola edición**), una CC0-1.0 de datos. Controles positivos clavados: `apache/.github` **11.357 B `c71d239df917`** · `expressjs/express` **1.249 B `95a5762890e5`** · fichero vacío **`e3b0c44298fc`**.

⚠️ **LEER PRIMERO, PORQUE INVALIDA EL INSTRUMENTO DE CENSO DE ESTA KB EN ESTE PLANO:** `CBAM` en GitHub devuelve **1.968 / 64** y **ninguno de los 64 por encima de 10 ★ es el reglamento** — son implementaciones del *Convolutional Block Attention Module* (Woo et al., 2018). Véase **T88**. El techo de estrellas del plano **real** es **13 ★**.

| Pieza | Licencia (leída por bytes) | ★ | Tamaño | Qué hace, y de qué lado del deber está |
|---|---|---|---|---|
| [kaimeter/kaimeter](https://github.com/kaimeter/kaimeter) | **Apache-2.0** 11.343 B `5f8fde5f1552` `APPENDIX=1` | **6** | 1.192 KB · Rust | **El libro mayor del OBLIGADO, y es el hallazgo de oferta del pase.** Un registro por envío, vigilancia de la masa contra la línea de **50 t**, emisiones implícitas en base real o por defecto con sus recargos. Concedente **`Keldrion, LLC`**, 2026. Creado 2026-09-03, push 2026-09-29 |
| [greencalculus/greencalculus-calculator-demo](https://github.com/greencalculus/greencalculus-calculator-demo) | **MIT** 1.070 B `187aa8962b05` | **13** | 193 KB · HTML | **El repo genuino MÁS estrellado del plano — y es la demo comercial de un proveedor.** 10 forks sobre 13 ★. Cubre el **informe TRIMESTRAL**, es decir el artefacto SUPERADO |
| [jndunlap/cbam-api](https://github.com/jndunlap/cbam-api) | **MIT** 1.071 B `b8b907273523` | 2 | **38.212 KB** · Go | **La base de código permisiva MÁS GRANDE del plano, y NO TIENE README** (5 variantes de nombre a 404 mientras `LICENSE` da 200 en la misma rama: la ruta resuelve). «Interfaz API sobre el modelo de datos CBAM de la UE». Último push **2025-11-24**, anterior al régimen definitivo |
| [maxjvjohansson/carbon-border-tool](https://github.com/maxjvjohansson/carbon-border-tool) | **MIT** 1.070 B `021c81c49e33` | 0 | 203 KB | Panel prototipo de seguimiento de exposición CBAM. Concedente `Max Johansson`, 2025 |
| [DanceNitra/cbam-agent](https://github.com/DanceNitra/cbam-agent) | **MIT** 1.067 B `f2c001dc594a` | 0 | 58 KB | CLI de informe **trimestral** automatizado — otra vez el artefacto superado |
| [heyramzi/cbam-data-plugin](https://github.com/heyramzi/cbam-data-plugin) | **MIT** 1.071 B `28de605ac175` | 0 | 28 KB | Plugin de alcance CBAM y códigos de importación **para Claude Code**. Concedente `R SOCIETY SASU`, 2026 |
| [StanzaAPI/cbam-test-data](https://github.com/StanzaAPI/cbam-test-data) | **CC0-1.0** 7.088 B `897defc5cb80` | 0 | 778 KB | Filas sintéticas con id de declaración, código NC, cantidad, emisiones implícitas y país de origen. **Es DATO bajo CC0, no software** |
| [ilhanselahattin/stochastic-cbam-engine](https://github.com/ilhanselahattin/stochastic-cbam-engine) | **AGPL-3.0** 34.523 B `8486a10c4393` | 0 | 4.844 KB | Marco **MRIO estocástico**: estima el impacto, no presenta la declaración. Push **2026-11-29** |

### Las tres celdas de granja, tabuladas CON MARCA porque el hallazgo está en ellas

| Celda | Licencia leída | Tamaño | Lo medido |
|---|---|---|---|
| [Alpha-Park/…cbam-tariff-calculator-skill](https://github.com/Alpha-Park/genpark-agentic-commerce-carbon-border-adjustment-cbam-tariff-calculator-skill) | **MIT 1.138 B** `22808a3fce50` | 9 KB | **ROMPE EL TECHO MIT que el pase 40 publicó ayer (1.128 B), y por el mecanismo que T85 predijo**: el concedente lleva una URL dentro (`GenPark Inc. (https://www.genpark.ai …`) |
| [Alpha-Park/…cbam-embedded-carbon-accounting-skill](https://github.com/Alpha-Park/genpark-agentic-commerce-cbam-embedded-carbon-accounting-skill) | **MIT 643 B** `36caa28497d7` — **TRUNCADA** | 7 KB | **PRIMERA MIT TRUNCADA DE ESTA KB (T89).** Conserva la concesión y borra ENTERO el párrafo de garantía y responsabilidad: `AS IS` 0 · `WITHOUT WARRANTY` 0 · `MERCHANTABILITY` 0 · `NONINFRINGEMENT` 0 · `LIABLE` 0, contra 1/1/1/1/1 en su hermana de la MISMA cuenta |
| [Alpha-Park/…cbam-default-values-gap-auditor-skill](https://github.com/Alpha-Park/genpark-agentic-commerce-cross-border-cbam-default-values-gap-auditor-skill) | `NOASSERTION` en la API | 7 KB | Audita la brecha entre valor por defecto y dato real — **la idea correcta del plano, en la cuenta equivocada** |

**El detector de granjas, con sus negativos registrados (recuento de repos · agrupamiento por `created_at` · banda de tamaño; NUNCA ★ ni licencia, por T83):** `Alpha-Park` **2.116 repos**, racimos de 10/9/9/7 en días sueltos de 2026-09, banda 0-528 KB ⇒ **GRANJA**. `virbahu` **401 repos**, **45 creados el 2026-03-12 y 44 el 2026-03-20** (89 de los 100 muestreados en DOS días), banda **0-29 KB** ⇒ **GRANJA**. Negativos que salieron REALES: `kaimeter` **1 repo**, `KREA-MAK` 3, `ilhanselahattin` 4, `jndunlap` 10, `heyramzi` 13, `cnhhryp-pixel` 15. 🟡 **Y un intermedio que declaro en vez de ocultar:** `jask89738` tiene **480 repos** pero el agrupamiento por fecha es plano (máx. 2/día) y la banda es ancha (0-1.698 KB) ⇒ **sólo 1 de 3 propiedades dispara; NO lo llamo granja.**

### Lo que no existe, medido y dicho como cero

- **La capa agéntica del canal obligatorio es CERO, y por una razón técnica, no por falta de interés:** `mcp CBAM` **17 / 0** · `CBAM MCP server` **11 / 0** · `CBAM agent LLM` **2 / 0** · `CBAM declaration` **4 / 0** · `CBAM registry` **3 / 0** · `authorised CBAM declarant` **0 / 0** · `carbon border tax` **6 / 0**. **No hay API sistema-a-sistema documentada y la autenticación es UUM&DS: no hay nada que envolver.** Véase **T87**.
- ⛔ **EL REPO MÁS ESTRELLADO QUE SÍ HABLA DEL REGLAMENTO NO IMPLEMENTA EL REGLAMENTO.** [`KREA-MAK/cbam-reporting`](https://github.com/KREA-MAK/cbam-reporting) (**3 ★**, 8.692 KB, React 19 + TypeScript + Vite, **sin licencia: ausencia PROBADA 0/10 variantes sobre `main` con `README.md` a 200 como control**) lleva, según su propio README, **«Scope 1, 2 and 3 emissions analysis»** y **exportación a PDF**. Eso es contabilidad corporativa de GEI bajo el GHG Protocol. **CBAM pide emisiones IMPLÍCITAS por instalación y por tonelada de mercancía IMPORTADA, asentadas en el registro CBAM.** Son artefactos distintos. ⚠️ Además el `git clone` de su propio README apunta a **otra cuenta** (`tansuozcelebi/cbam-reporting`).
- ⛔ **UN REPOSITORIO DE 103 BYTES VENDIDO COMO MOTOR.** [`virbahu/cbam-compliance-engine`](https://github.com/virbahu/cbam-compliance-engine) mide **0 KB**, tiene commit (`a7e6a19b`) y su árbol entero es **un `README.md` de 103 B** cuyo contenido es su propia descripción: *«EU Carbon Border Adjustment Mechanism (CBAM) calculation and reporting engine»*. Celda de granja cuyo producto es la frase.
- ⛔ **Y UNO CON CERO REFS.** `oluwaseguns993-boop/Logos-Intelligence-` sale en la búsqueda de `carbon border adjustment` y `git ls-remote` devuelve **0 referencias**: repositorio sin un solo commit, cuya descripción vende *«a premier Regulatory Technology (RegTech) firm»*. ⇒ **`total_count` cuenta DESCRIPCIONES, no código, y aquí hay la prueba exacta: uno de los 35 resultados no contiene un byte.**
- **Sin concesión, ausencia PROBADA (0/10 variantes sobre la rama que devuelve `ls-remote`, con `README.md` a 200 de control):** `KREA-MAK/cbam-reporting`, `ege-john/Scope4` (3 ★), `phahim1/CarbonPass`, `Pchambet/clearborder-cbam`, `cnhhryp-pixel/cbamtools`. ⚠️ **Y DOS en los que el control FALLÓ y por tanto NO afirmo ausencia:** `dorisisme2706/CarbonGraph-CBAM-Core-for-Steel` y `sumithgorityala/cbambridge` dan 0/10 **pero su `README.md` también da 404**, así que no sé distinguir «no hay fichero» de «la ruta no resuelve» (lección T84, aplicada, y cazó dos casos).

## 2026-12-06 — cuadragésimo pase — **el plano de la declaración de deforestación: el deber aplica en VEINTICUATRO DÍAS, la única implementación completa del canal obligatorio es AGPL con puerta comercial de pago, y el stack del lado productor es MIT y suma UNA estrella entre sus dos mitades**

**Doce agentes/herramientas reales, verificados por bytes el 2026-12-05.** Nueve MIT, uno Apache-2.0 **truncado**, uno **AGPL-3.0 + comercial**, uno sin licencia. Controles positivos clavados: `apache/.github` **11.357 B `c71d239df917`**, `expressjs/express` **1.249 B `95a5762890e5`**.

⚠️ **LA ADVERTENCIA PRIMERO, PORQUE CAMBIA LA LECTURA DE LA TABLA: la asimetría de este plano no es de cobertura, es de CONCESIÓN Y DE LADO.** La herramienta del **obligado** (el importador europeo que presenta la DDS) es la más estrellada, la más completa y **la única con un negocio detrás**: `mfrntic/eudr-api-client`, 24 ★, **AGPL-3.0 con licencia comercial de pago**. Las herramientas del **productor** (el que tiene el dato de la parcela y **no tiene ninguna obligación legal**) son MIT, están completas como par —captura en campo sin conexión más portal de validación— y tienen **1 ★ y 0 ★**. Véase T82.

| Agente / herramienta | Licencia (bytes leídos) | Qué hace de este plano | ★ |
|---|---|---|---|
| [mfrntic/eudr-api-client](https://github.com/mfrntic/eudr-api-client) | ⚠️ **AGPL-3.0 + comercial** (`LICENCE.md` 2.391 B `82501a4dd4c0`; API: `NOASSERTION`) | Librería Node.js contra el sistema de información EUDR/TRACES — **el canal obligatorio, completo** | 24 |
| [bruno-portfolio/agrobr-mcp](https://github.com/bruno-portfolio/agrobr-mcp) | **MIT** (1.062 B `0ccbc03bb2d8`) | MCP de datos agrícolas brasileños con **deforestación e incendios de INPE**; CEPEA, CONAB, IBGE, B3 | 31 |
| [4bdullatif/eudr-php-client](https://github.com/4bdullatif/eudr-php-client) | **MIT** (1.067 B `6ea847e75a77`) | Cliente PHP de la API EUDR **con WS-Security** | 13 |
| [julio-collazos/EudrGisAuditor](https://github.com/julio-collazos/EudrGisAuditor) | **MIT** (1.071 B `a8fe6f0b470a`) | Valida y limpia la geometría **antes** de presentarla | 3 |
| [joakimja/Eudr.Traces.ApiClient](https://github.com/joakimja/Eudr.Traces.ApiClient) | **MIT** (1.065 B `f355b447f057`) | Conector .NET para EUDR/TRACES con seguridad | 2 |
| [agstack/TerraTrac-field-app](https://github.com/agstack/TerraTrac-field-app) | **MIT** (1.079 B `17748cd3c313`, *AgStack Foundation*) | Captura de parcela **sin conexión**: punto si <4 ha, polígono si >4 ha; csv y geojson | 1 |
| [agstack/TerraTrac-validator-portal](https://github.com/agstack/TerraTrac-validator-portal) | **MIT** (1.070 B `dd89b9aa72e2`, *TechnoServe*) | Sube parcelas, **riesgo vía API de WHISP**, informe para el exportador | 0 |
| [giovanninocera/eudr-plot-screening](https://github.com/giovanninocera/eudr-plot-screening) | **MIT** (1.072 B `f64b02471bf8`) | GeoJSON dentro, banderas de riesgo por parcela y materia prima fuera (Whisp + GEE) | 0 |
| [danielberhane/forest-carbon-mcp](https://github.com/danielberhane/forest-carbon-mcp) | **Apache-2.0 truncado** (9.717 B `d540e20b2e56`, `APPENDIX`=0) | MCP sobre **24 años de Global Forest Watch**, 165+ países | 0 |
| [albertolozada/deforestation-hotspots-colombia](https://github.com/albertolozada/deforestation-hotspots-colombia) | **MIT** (1.077 B `354ff1fc4c2a`) | Agrupamiento de deforestación en Amazonía y Chocó colombianos vía `gis-mcp` | 0 |
| [Keremozdemirra/eudr-scope-mcp](https://github.com/Keremozdemirra/eudr-scope-mcp) | **MIT** (1.071 B `ef2479910217`) | ⚠️ **MARCADO POR EL DETECTOR.** Anexo I por código CN, fechas, riesgo de país como MCP y CLI | 0 |
| [CaioEstrella/desmatamento-amazonia](https://github.com/CaioEstrella/desmatamento-amazonia) | ⚠️ **SIN LICENCIA** (17 nombres) | Riesgo de deforestación en la Amazonía Legal: LightGBM, I de Moran, HDBSCAN, SHAP | 1 |

⛔ **Y LO QUE NO SE TABULA, QUE ES LA LECCIÓN DE MÉTODO DEL PASE:** el par `deforestation monitoring machine learning` da **34 / 2**, y **LAS DOS respuestas por encima de 10 ★ son celdas de una granja**: `Beckybams` tiene **57 repos, 50 creados el 2025-05-26, de 3 a 29 KB, ninguno con licencia, todos entre 35 y 54 ★**. **El detector de granjas de esta flota llevaba «0 ★» en su firma; esta granja lleva estrellas.** Véase **T83**.

## 2026-12-05 — trigesimonoveno pase — **el plano del aviso de licitación: la única capa agéntica con cobertura de las CUATRO regiones es UNA GRANJA DE UN SOLO DUEÑO —38 repos del plano, DIECISÉIS creados el mismo día— y la oferta genuina son SIETE repos de 0-1 ★ con CUATRO sin ningún fichero de licencia**

**Ocho agentes/herramientas reales, verificados por bytes el 2026-12-05.** Cuatro MIT (los cuatro normalizan exacto), uno **ISC**, y **cuatro sin ningún fichero de licencia bajo ninguno de los 17 nombres de la sonda**. Sobre los 8 medidos, **la mitad no tiene concesión acreditada**.

⚠️ **LA ADVERTENCIA PRIMERO, PORQUE CAMBIA LA LECTURA DE LA TABLA: la cobertura regional de este plano es FALSA.** Si se censa «¿hay un MCP para el registro de licitaciones de X país?» la respuesta es sí para Canadá, Nueva York, Moldavia, Ucrania, Australia, India, Portugal, Corea, Paraguay, Colombia, Hong Kong, Reino Unido, el BID y el propio TED. **Y son todos del mismo dueño**, `pipeworx-io`, que tiene **2.172 repositorios** y creó **16 de los de este plano el 2026-07-02**. Véase T80.

| Agente / herramienta | Licencia (bytes leídos) | Qué hace de este plano | ★ |
|---|---|---|---|
| [nalyk/mtender-mcp-server](https://github.com/nalyk/mtender-mcp-server) | **ISC** (736 B `285bf6f0466e`) | **La pieza agéntica genuina mejor construida del plano:** MCP sobre MTender (Moldavia) hablando **OCDS 1.1.5**, 17 herramientas y 8 prompts. Es el único que se apoya en el estándar en vez de raspar un portal | 0 |
| [AVIDS2/BidPilot](https://github.com/AVIDS2/BidPilot) | **MIT** (1.078 B `858f317c20df` → **1.020 B** `fe2a9817987f`) | Redacción de respuesta a licitación **con vínculo obligatorio a la evidencia** y revisión humana; LangGraph + RAG, salida DOCX/PDF. Su propio README se declara demo de entrevista y piloto controlado, **no producto** | 1 |
| [joychin/tender-writing-suite](https://github.com/joychin/tender-writing-suite) | **MIT** (1.079 B `9e26b7423776` → **1.020 B** `fe2a9817987f`) | *Skill* en chino que parsea el pliego, planifica el índice, escribe sección a sección y **ensambla el Word entregable**. Commit de **hoy** (2026-12-05) y declara uso en licitaciones reales | 1 |
| [leeheggan-droid/tender-response](https://github.com/leeheggan-droid/tender-response) | **MIT** (1.067 B `9f43d3a4963a` → **1.020 B** `fe2a9817987f`) | *Skill* portable que **busca la evidencia en los documentos de la empresa antes de redactar y marca los huecos en vez de inventar la afirmación**. 96 KB: es una política de redacción, no un sistema | 0 |
| [kareemNagah/tender-response-agent](https://github.com/kareemNagah/tender-response-agent) | ⚠️ **SIN FICHERO DE LICENCIA** (17/17 ausentes) | Convierte el pliego en respuesta **citada** + **matriz de cumplimiento**; FastAPI, LangGraph, pgvector, recuperación híbrida y suite de evaluación. La pieza más completa del lado oferente **y no se puede incorporar** | 0 |
| [j-mud/TenderPilot](https://github.com/j-mud/TenderPilot) | ⚠️ **SIN FICHERO DE LICENCIA** | El único que cubre el ciclo entero: **encuentra la licitación, decide puja/no-puja y redacta**. Es exactamente el producto que un cliente pediría, y su concesión no existe | 0 |
| [ShahG-001/bidforge-ai](https://github.com/ShahG-001/bidforge-ai) | ⚠️ **SIN FICHERO DE LICENCIA** | Streamlit + CrewAI: ingesta del pliego, lista de verificación de cumplimiento y propuesta técnica, exporta MD/DOCX/PDF | 0 |
| [pipeworx-io/mcp-ted-eu](https://github.com/pipeworx-io/mcp-ted-eu) | **MIT** (1.070 B **`42501667035e`** → 1.020 B `fe2a9817987f`) | MCP sobre TED. **SE LISTA AQUÍ COMO PIEZA DE LA GRANJA, NO COMO HALLAZGO** — su fichero de licencia es **byte a byte el mismo** que `energy` 32 midió en `pipeworx-io/mcp-uk-epc`, otro plano y otra industria | 1 |

### Lo que NO existe, medido y dicho como cero

- **La capa agéntica del lado OFERENTE no tiene estándar y no tiene estrellas.** Pares `total_count` / `stars:>=10`: `tender response agent` **23 / 0**, `RFP agent LLM` **51 / 0**, `bid writing AI tender` **3 / 0**, `bid no-bid decision AI` **14 / 0**. **Cuatro consultas, cuatro ceros por encima de 10 ★.** El único par con ceros por encima del umbral roto es `tender AI agent` 278 / 8, y los 8 son homónimos.
- **Ningún agente del plano escribe en el registro.** Los ocho **leen** el aviso o **redactan** la respuesta; ninguno presenta la oferta por el canal oficial. **Cuarta instancia consecutiva de «hay lectores, no hay declarantes»** (`automotive` 24 en el Part 573, `energy` 31 en el Eichrecht, `enterprise` 38 en el art. 10 de la Directiva retributiva, y ahora el aviso de licitación).
- ⚠️ **UN REPO DESCRITO POR EL CANAL DE BÚSQUEDA QUE NO EXISTE.** `Deimos2002/eu-tender-response-agents` llegó descrito con detalle técnico reproducible (LangGraph multiagente, servidores MCP, suite de inyección de prompts, **banco de 19 licitaciones de prueba**, comparación multiagente contra agente único). **`search/repositories` devuelve 422 y `git ls-remote` devuelve DEAD**, con dos controles negativos que fallaron correctamente en la misma tanda. **No se tabula.** Véase la nota de canal del pase.

## 2026-12-04 — trigesimoctavo pase — **el límite de la retribución: el deber venció el 7-jun-2026, VEINTITRÉS de 27 Estados no tienen ley, y el código abierto llegó igual — QUINCE repos y las QUINCE a cero estrellas**

**Doce agentes/herramientas reales, verificados por bytes en el árbol el 2026-12-04.** Cinco MIT, uno **dual MIT OR Apache-2.0**, uno **AGPL-3.0-only con términos adicionales del art. 7 y oferta comercial**, cuatro **sin ningún fichero de licencia** y uno con **licencia afirmada por la API y sin respaldo en bytes**. Sobre los 22 repos medidos del plano, **diez no tienen licencia**.

**El hallazgo del pase, y es de suministro, no de regulación.** La sonda `"2023/970"` devuelve **15 repos con commits y las quince están a 0 ★**. No es que el suministro no exista: existe, es reciente y es en parte permisivo. **Es que nadie lo ha mirado.** El repo más estrellado **con** licencia de todo el plano tiene **9 ★** (`davidmreed/paytransparency.work`), y los dos más estrellados en términos absolutos —`ginatrapani/narrowthegap` (48 ★) y `alifensome/gender-pay-gap-bot` (41 ★)— **no tienen fichero de licencia** y no son herramientas de cumplimiento: son periodismo de datos y un bot que respondía a las empresas con su propia brecha. **Las estrellas viven en la pieza que DENUNCIA; la licencia vive en la pieza que CUMPLE; y los dos conjuntos no se solapan en ningún repo.**

**El cero que importa.** `mcp server gender pay` = **0 repos**, mientras `topic:mcp-server hr` = **84** y `MCP server HRIS` = **12**. La capa de agente de RR. HH. está construida y habla con el HRIS por API; **ninguna pieza de ella toca equidad retributiva.** La única superficie de agente del plano es el **servidor MCP que viene dentro de `david-deji/oaxaca-blinder-rs`** (3 ★, dual MIT/Apache-2.0, commit del **2026-12-03**): es decir, **el único puente entre el método estadístico y un agente lo publica una biblioteca de estadística, no un sistema de RR. HH., y tiene seis días de vida.**

**La hipótesis T157 de `energy` 31 se CONFIRMA, y con el signo correcto.** Esa regla dice: *el software abierto de un deber probatorio aparece donde el verificador es el cliente final, no donde es el regulador.* Aquí el verificador es **el empleado** (art. 7: derecho subjetivo a pedir el comparador desagregado por sexo) — y el suministro **existe**, 15 repos, frente a los **0 repos** que produjo el deber-número de EE. UU. en `energy`. **Primera predicción acertada de la regla en un plano distinto al que la generó.** Lo que la regla NO predice, y es el refinamiento: **que el suministro llegue a cero estrellas.** Un derecho individual produce CÓDIGO; no produce COMUNIDAD, porque el empleado no es quien instala el software — lo instala el obligado, que no quiere el resultado.

**Verificado y descartado:** `launchforce/forensic-equity-audit` (MIT) **no es del plano** — `equity` = capital social, auditoría de cuentas SEC. Polisemia nueva, hermana de `charger` en `energy` 31.

## 2026-12-04 — trigesimoséptimo pase — **el límite del arrendamiento: los TRES reguladores pidieron la remedición y UN SOLO repo permisivo la hace — y la sonda `lease` acierta el 0 % mientras `ASC 842` acierta el 100 %**

**Once agentes reales, verificados en el árbol con `git clone`.** Cinco MIT, dos AGPL-3.0, uno GPL-3.0 y **tres sin ningún fichero de licencia**; ampliando a los diecisiete repos medidos del plano, **nueve no tienen licencia**.

**Lo nuevo de esta semana, y es un hallazgo de instrumento con separación perfecta:** sondear por el **sustantivo del tema** acierta **0 de 30** (`lease` 0/15, `leasing` 0/15) y sondear por la **cita de la norma** acierta **42 de 43** (`ASC 842` 15/15, `IFRS 16` 15/15, `AASB 16` 3/3, `Ind AS 116` 9/10). De los 20 repos más estrellados de la consulta `lease`, **ninguno es contabilidad de arrendamientos** y **12 son MIT o Apache-2.0**: un filtro de licencia permisiva admite el 60 % de los fallos. **EN TODO PLANO NORMATIVO SE SONDEA POR EL NÚMERO DE LA NORMA, NUNCA POR SU NOMBRE EN ESPAÑOL O INGLÉS.**

**La inversión que define el plano:** los dos repos con **más** vocabulario de remedición (`leaseaccounting` 339, `ifrs-skill` 124) **no contienen motor alguno** — el primero se anuncia con «*decimal-precise Python*» y tiene **cero ficheros `.py`**. Entre los que sí calculan, remedición y vencimientos no descontados están en repos **disjuntos**: `sarvesh172000/lease-desk` (MIT, 219/375, 119 pruebas) tiene 0 en no descontados, y `hanzili/asc842-ifrs16-lease-cli` (MIT, 32 en no descontados, con puerta de conciliación a 0,00) tiene 1/1 en remedición. **La unión de dos repos MIT cubre el plano; ninguno lo cubre solo.**

**Y la trampa de subcadena mordió a mi propio instrumento:** `lease` da 131 aciertos en esta KB y **los 131 son `release`/`please`**; con frontera de palabra, **0**. Al listar los ficheros de `carbon` con un `grep` sin `-w`, ocho aciertos eran `release`. Conocer la trampa no protege: hay que mecanizar el filtro en cada consulta.


## 2026-12-03 — trigesimosexto pase — **el límite del impuesto mínimo global: el artefacto obligatorio recluta a quien lo INGIERE, no a quien lo PRESENTA — DIEZ agentes reales y NUEVE con ≤1 estrella**

- **El plano:** Pilar Dos / GloBE. Primer plazo de la **GloBE Information Return el 30-jun-2026, YA VENCIDO**; primer **intercambio entre administraciones el 31-dic-2026**, a cuatro semanas.
- **Diez filas reales, no cinco ni quince.** El único **motor GloBE completo y MIT** es `GAN-jun-jpg/pillar-two-tool` (MIT 1.068 B `032712e69f86`, commit 2026-11-20): `calc_etr`, `calc_topup_tax`, `substance_cap`, `check_safe_harbour`, `allocate_iir` con `_allocate_iir_multi_parent`, `allocate_utpr`, `apply_qdmtt`. **Tiene 0 ★.**
- **El único repo con tracción (532 ★, `openaccountants/openaccountants`, AGPL-3.0 34.523 B `0d96a4ff68ad`) NO CALCULA NADA**: son 231 *skills* en Markdown, con `agent-skills/pillar-two-globe-minimum-tax/SKILL.md`. Conocimiento, no motor — y AGPL, así que no se empotra en un entregable propietario.
- **CORRECCIÓN A UNA REGLA DE LA FLOTA.** `retail` pase 23 predijo que *un deber que exige artefacto escrito se automatiza*. Aquí se cumple a medias y la otra mitad es el hallazgo: el artefacto **sí** produjo código (10 repos donde el censo esperaba 0) pero **no** produjo adopción (9 de 10 en ≤1★). El código de producción está del lado de **quien INGIERE** el artefacto: **HMRC publica DIEZ repos Apache-2.0** y `hmrc/pillar2-frontend` se actualizó **hoy**. Formulación nueva: **el artefacto obligatorio recluta a la parte que debe PROCESARLO, no a la que debe PRESENTARLO.** Falsador: un motor GloBE permisivo, mantenido, >50★ y que no venga ni de una administración ni de un proveedor propietario.
- **CINCO de ONCE repos del lado del obligado NO TIENEN LICENCIA EN LA RAÍZ** (`baxsm/globe`, `classichot/GMT24`, `eakarsu/...`, `keithwongcpahk-glitch/beps2-pillar-two`, `Skatteetaten/suppleringsskatt`). Lo utilizable se reduce a **tres** permisivos: `GAN-jun-jpg/pillar-two-tool` (MIT), `manea/dmttcheckae` (MIT 1.072 B `558cd2f2034c`) y `amarallr/oecd_p2` (Apache-2.0 **menos `prompts/`**).
- **Defecto de licencia nº 13: el `NOTICE` que RESTA ámbito.** `amarallr/oecd_p2` luce `Apache-2.0` limpio en la API y su `LICENSE` es canónico (11.357 B `c71d239df917`), pero su `NOTICE` (836 B `0c6679a57e16`) excluye de la concesión `prompts/P*.txt` (existen: P00–P08, 2.305–7.463 B) y `prompts/caderno-COSTAR-v0_3.txt`. Inverso del nº 11 de `retail`, que *añadía* una obligación de telemetría.
- **MI DETECTOR FALLÓ Y SE DICE:** 3 de 4 «ámbitos añadidos» fueron **falsos positivos del corpus canónico** — línea 192 de Apache-2.0 (`you may not use this file except in compliance`) y línea 262 de GPL-3.0 (`customer support for that product`). **Un detector de ámbito debe excluir el texto canónico antes de buscar.** El único hallazgo real salió de LEER el fichero.
- **Un slug muerto descrito función por función:** `Adel-Alqallaf/GIR-XML-Validator` (validación en tres niveles contra las *XML Schema Guidelines* de enero-2025, procesado en navegador) **404 en `ls-remote`**. Publicado como código en línea, nunca como enlace. Control negativo correctamente muerto.

## 2026-12-02 — trigesimoquinto pase — **el límite de la salida: CINCO de los SEIS agentes de migración del plano apuntan HACIA DENTRO de un destino propietario, y eso no está en ningún campo de metadatos**

**Las seis filas reales están en `agents/top.md`.** Lo que se registra aquí es la propiedad que ninguna de las 34 pasadas anteriores había tenido que medir.

- **La dirección del viaje.** `Qovery/qovery-migration-ai-agent` (MIT, 1.063 B `ad337ba4174d`, 25 ★) migra **a Qovery**. `microsoft/Container-Migration-Solution-Accelerator` (MIT, 1.141 B `c2cfccb812fe`, 3 ★) migra **a Azure AKS** — y su README encabeza con «**This repository is no longer maintained**». La **única** excepción del plano es `ankaboot-source/supabase-selfhost-ops` (MIT, 1.082 B `062f19831c9f`, 25 ★), que va **hacia el auto-hospedaje**.
- **Y la causa está en el campo `owner`:** el que financia un agente de migración es el que **gana** un cliente, no el que lo pierde. Nadie subvenciona la puerta de salida de su propio producto.
- **El defecto de método que esto expone:** «licencia permisiva» **no** implica «sirve para salir». El acelerador de Microsoft es MIT, legible y reutilizable, y su lógica entera está especializada en que el destino sea Azure. **Un filtro por licencia lo aprueba; un filtro por estrellas lo descarta; solo el README lo revela.** Los cuatro instrumentos que esta KB usa desde el pase 1 —licencia, estrellas, `pushed_at`, bytes del fichero de concesión— **no detectan ninguno de los dos casos.**
- **CUATRO CEROS sobre el agente que haría el trabajo de la obligación:** `exit strategy cloud provider` → **0**; `functional equivalence cloud` → **0**; `cloud exit strategy vendor lock-in` → **0**; `vector database migration export embeddings` → **0**. Y dos colisiones que merecen quedar escritas: `termination assistance` → **2 repos**, y son **una plataforma de marketing BSL-1.0 de 2021 y un script de voltaje de batería para Raspberry Pi**; `escrow source code` → **32**, **todas de criptomonedas o basura**.
- **Lo neutral y utilizable del plano, que sí existe:** `FROWNINGdev/orm-lens` (MIT, 114 ★, riesgo de migración por parsing estático, sin base de datos), `boringSQL/dryrun` (BSD-2-Clause, 37 ★, esquema **desde snapshot offline sin credenciales de producción**) y `addlayer-io/dbine` (Apache-2.0, 53 ★). **Son los tres que se pueden apuntar a cualquier destino.**

## 2026-12-01 — trigesimocuarto pase — **el límite de la auditoría del fabricante: la capa agéntica son DOS wrappers MCP de 0 ★ sobre una plataforma AGPL, y la consulta por el agente que haría el trabajo devuelve CERO**

- **`WYRE-AI/snipe-it-mcp`** (Apache-2.0, 11.345 B `c6c8e5d2dc8a` leído por bytes, escrito 2026-11-09, **0 ★**) — servidor MCP *first-party* sobre Snipe-IT, descrito por su autor como «WYRE asset-management wrapper, scoped for the EOSL lifecycle». Envuelve el inventario, no la posición de licencia.
- **`karlattard23/snipeit-copilot-mcp`** (MIT, 1.090 B `4ef4e3e1b301`, `Copyright (c) 2026 Snipe-IT Copilot MCP contributors`, escrito 2026-10-05, **0 ★**) — servidor MCP de Snipe-IT para Microsoft Copilot Studio, **29 herramientas** de gestión de activos, inventario y licencias. Es la pieza más concreta del plano y nadie la ha mirado.

→ **Los DOS envuelven el MISMO sustrato, y ese sustrato es AGPL-3.0** (`grokability/snipe-it`, 15.305 ★). La capa agéntica del plano es permisiva (Apache-2.0 / MIT) **colgada de un núcleo copyleft fuerte**: la frontera de licencia no está en el agente, está un piso más abajo. Integrar por RPC desde un servicio separado, nunca vendorizar.

- **CERO medido, con dos ordenaciones.** `software license optimization agent LLM` → **0 resultados**. `snipe-it MCP agent` → **0 resultados**. `SWID CoSWID software identification` ordenado por `updated` → **0 resultados**. **No existe agente open source que haga el trabajo que este plano describe** (traducir inventario a la métrica del contrato). Buscado y vacío, que es información y no silencio.

**EL FALSO POSITIVO DE ESTE PASE ES DE UNA CLASE NUEVA, Y ES LA CUARTA DISTINTA DE LA FLOTA.** El hit **más estrellado** de `software asset management license compliance` ordenado por estrellas es **`Rastaman4e/-1` con 83 ★**, y su contenido es **el texto de los términos de servicio de NiceHash**. No es apropiación de metáfora (automotive c19: «fleet» tomado por la observabilidad de agentes), ni accidente de subcadena (`ELD` dentro de `fi_eld_`), ni homonimia de dominio (pase 33: el *whistleblowing* humano vs el del modelo). Es **coincidencia por el CONTENIDO ALMACENADO**: el repo *contiene* prosa de licencias, así que matchea una consulta sobre *gestión* de licencias. `\b` no lo filtra, leer la descripción **sí** —y aquí la descripción es literalmente el texto legal—, y **ordenar por estrellas lo pone primero**. En un plano cuyo vocabulario ES el vocabulario de los ficheros de licencia, esta clase de ruido es estructural, no accidental.
## 2026-12-01 — trigesimotercer pase — **el límite del canal: la capa agéntica del plano es UN repo MIT de 0 ★, y es la única pieza de la flota que declara por escrito que el agente NO puede leer el expediente**

- **`ethicsportal/plugins`** (MIT, 1.069 B `786eac551cd9`, escrito 2026-11-30, 0 ★) — servidor MCP + 3 skills para administrar un canal de denuncias de la Directiva 2019/1937 desde Claude Code, Codex, Cursor o Gemini CLI. Lo notable no es lo que hace, es **lo que se niega a exponer**, dicho en su propio README: «Report content is never available through the server: no descriptions, messages, notes, attachments or reporter identities». El agente crea la organización, configura el canal, invita gestores y **lee estado y plazos** — nada más. **Es el precedente embarcado de la frontera que este plano exige.** Contrapeso: 0 ★ y el servidor detrás es SaaS propietario.
- **`openwhistle/OpenWhistle`** (GPL-3.0, 35.149 B `3972dc9744f6`, 11 ★) — **escrito hoy, 2026-12-01**, con demo pública, Docker Hub, i18n medida por endpoint y badges de CI/seguridad/cobertura. Único repo del plano redactado contra el texto de la Directiva **y** de la HinSchG alemana. A 11 ★ es invisible a cualquier sonda ordenada por estrellas.
- **Cero medido en agentes de triaje.** `ethics hotline compliance` → **0 resultados**. `whistleblower MCP agent` → **0 resultados**. Nueve consultas, dos ordenaciones (`stars` y `updated`), ningún agente open source de admisión o triaje de denuncias.

**La colisión semántica de este plano, y es la SEGUNDA industria consecutiva en que aparece — invertida.** El pase 19 de automotive encontró el vocabulario de *fleet* y *tachograph* **apropiado por** la observabilidad de agentes de IA. Aquí la apropiación corre **al revés**: buscar el plano empresarial devuelve **investigación de seguridad de IA sobre agentes que denuncian a sus operadores** — `s-fereidooni/making-agent-whistleblowing-useful-for-humans`, escrito 2026-12-01. En 2026 «AI whistleblowing» significa **dos cosas sin relación**: (a) una persona que denuncia la infracción del AI Act de su empleador (art. 87), y (b) un modelo que denuncia a quien lo opera. Ambas son vivas, ambas matchean la misma consulta, y **solo se separan leyendo la descripción**. `\b` no filtra esto: no es accidente de subcadena, es apropiación de metáfora. Tercera clase de falso positivo que esta flota no puede automatizar afuera.

**Ruido medido del plano:** 10+ «anonymous whistleblower platform» sobre blockchain a 0-4 ★ (`WhistleChain`, `Penumbra`, `Vaultis`, `CanaryMidnight`, `AnonyMUST`...), más proyectos de estudiante de *grievance redressal*. Ninguno entregable.

## 2026-11-30 — trigesimosegundo pase — **el límite del siniestro: la capa de agente del plano son TRES servidores MCP, y el mayor tiene 67 ★ y habla de otra cosa**

> Tema: **el límite del siniestro** — quién paga cuando el agente falla y qué expediente lo prueba.
> Trigésimo segundo límite. Los 31 anteriores terminaban en un registro, un documento, una persona o
> una máquina; **éste termina en un PAGADOR.**

**Nuevo esta semana en la capa de agente de este plano (3 de 3 verificados, licencia leída del fichero):**

| Agente / componente | Repo | Licencia (fichero) | ★ | Última escritura | Nota |
|---|---|---|---|---|---|
| AIID por MCP | [pipeworx-io/mcp-ai-incident-db](https://github.com/pipeworx-io/mcp-ai-incident-db) | **MIT** (1.069 B) | **0** | **2026-11-09** | La *AI Incident Database* expuesta como herramienta MCP. **Escrito este mes, a cero estrellas** — tercera vez (pases 28, 30, 32) que la capa que el plano necesita se escribe en público antes de existir el mercado |
| MCP de derecho laboral y seguro social (JP) | [kentaroajisaka/labor-law-mcp](https://github.com/kentaroajisaka/labor-law-mcp) | **MIT** (1.071 B) | **67** | 2026-09-14 | **La cima mundial medida de «MCP de seguros» — y no trata de siniestros.** Esa frase es la medida de madurez del plano |
| Asistente de reclamaciones (MCP) | [chbhargavareddy/ClaimsProcessingAssistant-MCP](https://github.com/chbhargavareddy/ClaimsProcessingAssistant-MCP) | **MIT** (1.071 B) | **5** | 2026-08-22 | Único intento real de agente de reclamaciones. **5 ★, y es la cabeza de su categoría en todo GitHub** |

**Y las dos fuentes de datos que esos agentes leen:**
[`responsible-ai-collaborative/aiid`](https://github.com/responsible-ai-collaborative/aiid)
(**Apache-2.0 por referencia**, 668 B, **282 ★**, 2026-11-30) y
[`avidml/avid-db`](https://github.com/avidml/avid-db) (**MIT**, 1.109 B, 17 ★, 2026-03-26).

**La medida del pase, y es una medida de la OFERTA, no del corpus:** `insurance LLM agent …
stars:>30` → **0**; `ai risk register compliance evidence … stars:>30` → **0**;
`mcp server insurance` → **161 resultados y la cabeza tiene 67 ★**. **El plano del siniestro no tiene
capa de agente: tiene dos diccionarios, un adaptador recién nacido y un intento a 5 ★.**

**Lo que cambió de verdad esta semana no es un repo: es una fecha.** La **Dir. (UE) 2024/2853** hace
del *software* un producto y debe estar transpuesta el **2026-12-09** —**nueve días después de este
pase**—, con **responsabilidad sin culpa** y, lo decisivo para una capa de agentes, **presunción de
defectuosidad si no se revela la documentación en el proceso**. **El log del agente deja de ser
observabilidad y pasa a ser defensa procesal.** Y la **AILD está retirada** (DOUE **C/2025/5423**,
2025-10-06) **porque la PLD revisada ya cubre software e IA**: la frase «la UE retiró la
responsabilidad de la IA» es exactamente del revés. ⚠️ Todo lo normativo de esta sección es de
**fuente secundaria**.

## 2026-11-30 — trigesimoprimer pase — **el actuador: cinco MCP permisivos ya escriben en la planta y ninguno define un estado seguro**

> Tema: **el límite del activo físico** — qué puede decidir un agente sobre **una máquina** y qué
> expediente prueba que la máquina quedó segura. Primer plano de esta KB que termina en **materia**.
> Virgen medido con `grep -oFi` + `grep -oEw`: **40 términos en cero** sobre 26.378 líneas.

**Lo nuevo de la semana, por fecha de commit real y no por `pushed_at`:**

| Repo | Licencia (leída) | ★ | Commit real | Qué aporta a la semana |
|------|------------------|---|-------------|------------------------|
| [IBM/AssetOpsBench](https://github.com/IBM/AssetOpsBench) | Apache-2.0 (11.357 B) | 2.539 | **2026-11-24** | El banco de pruebas de agentes industriales de IBM Research, con agente de **órdenes de trabajo** incluido. **El proveedor abre la medida y mantiene Maximo cerrado.** |
| [node-opcua/node-opcua-modeler-mcp-server](https://github.com/node-opcua/node-opcua-modeler-mcp-server) | Apache-2.0 (11.358 B) | 2 | **2026-11-21** | El mantenedor de la pila OPC UA **publica su propio MCP**. 2 ★. |
| [AnabasaSoft/MantPro](https://github.com/AnabasaSoft/MantPro) | AGPL-3.0 (34.523 B) | 10 | **2026-11-28** | CMMS **en español** activo esta semana — y huso **+01:00**, o sea **EMEA y no LATAM**. |
| [liberusoftware/project-maintenance-laravel-filament](https://github.com/liberusoftware/project-maintenance-laravel-filament) | MIT (1.072 B) | 75 | **2026-11-29** | La opción **permisiva** más mantenida de la capa de registro. |
| [2-Dude-Studios/factory-twin-starter](https://github.com/2-Dude-Studios/factory-twin-starter) | MIT (1.071 B) | 1 | **2026-11-14** | Gemelo digital de planta nacido este mes, licencia limpia, 1 ★. |

**La forma de la curva, que es lo que importa en una capa que se está formando:** la capa de **ML de
mantenimiento** tiene historia y está **decayendo** —`umbertogriffo/Predictive-Maintenance-using-LSTM`
(MIT, **742 ★**) sin commit desde **2024-02**, `jiaxiang-cheng/PyTorch-Transformer-for-RUL-Prediction`
(Apache-2.0, 315 ★) desde **2021**— **mientras la capa de MCP industrial nace ahora**: cuatro de los
cinco MCP del plano tienen commit en los últimos cinco meses y **ninguno pasa de 31 ★**. La
investigación llegó primero y la plomería está llegando después.

**Y la advertencia de la semana:** el MCP de OPC UA **más estrellado** (`kukapay/opcua-mcp`, 31 ★)
lleva **trece meses sin commit**, mientras uno de **7 ★** (`mwieczorkiewicz/opcua-mcp`) tiene commit
del **2026-10-28**. En plano vacío **el orden por estrellas es inverso al orden por mantenimiento**.

## 2026-11-30 — trigésimo pase — **nueve repos de contrato nacidos en 49 días**, y los cuatro que no se pueden usar no es por calidad

> Tema: **el acuerdo firmado como sistema operativo** — la obligación, el aviso, la renovación y el
> crédito por SLA que **nacen de un contrato entre dos empresas**. Virgen medido con `grep -oiwF`
> sobre 25.685 líneas: `contract lifecycle` 0 · `CLM` 0 · `clause library` 0 · `redline` 0 ·
> `CUAD` 0 · `accordproject` 0 · `renewals` 0 · `SLA credit` 0 — **mientras** `obligation(s)` **102**,
> `entitlement(s)` **52** y `SLA` **16**, y **ninguna de esas 170 apariciones es contractual**
> (son de licencia, de regulador, de autorización o del medidor de facturación). Lista completa y
> contexto en `agents/top.md`.

### 🔴 La curva, que es el hallazgo: un tier que se está formando **ahora mismo**

Medido por **fecha del primer commit** (`git log --reverse`), no por `pushed_at` — el pase 29 ya
registró que `pushed_at` cuenta bots:

| Repo | Creado | Último commit | Commits | Licencia (leída) |
|---|---|---|---|---|
| [mdakram2002/contract-obligation-assistant](https://github.com/mdakram2002/contract-obligation-assistant) | **2026-10-03** | 2026-10-03 | 9 | 🔴 **sin fichero** |
| [devilmango/contract_renewal_radar](https://github.com/devilmango/contract_renewal_radar) | **2026-10-04** | 2026-11-11 | **28** | **MIT** |
| [2300040100/contract-obligation-renewal-assistant](https://github.com/2300040100/contract-obligation-renewal-assistant) | **2026-10-12** | 2026-10-13 | 8 | 🔴 **sin fichero** |
| [Gaya3inGithub/ContractIQ](https://github.com/Gaya3inGithub/ContractIQ) | **2026-10-14** | 2026-10-14 | 6 | 🔴 **sin fichero** |
| [S-Ananth7/cuad-contract-intelligence](https://github.com/S-Ananth7/cuad-contract-intelligence) | **2026-10-22** | **2026-11-26** | **67** | **MIT** |
| [0xyz-exe/contractflow](https://github.com/0xyz-exe/contractflow) | **2026-10-28** | 2026-11-01 | 5 | **MIT** |
| [Sarath-peddireddy/obligo](https://github.com/Sarath-peddireddy/obligo) | **2026-11-10** | 2026-11-10 | 2 | 🔴 **sin fichero** |
| [pg2342-hub/contract-obligation-tracker](https://github.com/pg2342-hub/contract-obligation-tracker) | **2026-11-19** | 2026-11-24 | 5 | **MIT** (API: `NOASSERTION`) |
| [amirator/contract-vendor-tracker](https://github.com/amirator/contract-vendor-tracker) | **2026-11-21** | 2026-11-21 | **1** | **MIT** |

**Nueve repos en 49 días (2026-10-03 → 2026-11-21). Ninguno pasa de 1 ★. Cuatro no tienen fichero
de licencia, o sea «todos los derechos reservados»: se miran y no se importan.** Igual que los cinco
prototipos de auditoría del pase 28, **lo adoptable no es el código: es la forma de la curva.**
Alguien, en todas partes, descubrió el mismo problema el mismo trimestre.

### 🟩 El consenso arquitectónico que esos nueve repos encontraron por separado — y vale más que cualquiera de ellos

Cuatro proyectos **sin relación entre sí** implementaron **la misma guardia**, y es exactamente la
que el plano necesita:

- `pg2342-hub/contract-obligation-tracker`: *«una persona verifica cada campo contra la cláusula de
  origen antes de que pueda disparar un aviso»*.
- `devilmango/contract_renewal_radar`: extrae plazos de PDF y **exige confirmación humana** antes de
  crear el recordatorio.
- `S-Ananth7/cuad-contract-intelligence`: **cita la frase exacta y verifica que la cita existe
  literalmente** en el contrato; se puntúa contra la clave anotada por abogados de CUAD.
- `Jo-llama/clause-harness` (creado 2026-07-20, 23 commits): segunda pasada **reformulada y
  reordenada** para cazar respuestas seguras pero falsas, y **manda a revisión humana lo que no puede
  verificar**.

**La regla que se extrae:** en este plano **la cita literal verificada es la unidad de verdad, y la
acción (el aviso, la renovación, la factura) se separa de la extracción por una compuerta humana.**
Ninguno de los nueve repos es adoptable; **el patrón sí**, y está en `compose/patterns.md` (receta 66).

### 🟧 Dos trampas de instrumento de este pase

- **`LICENSE` existe y está VACÍO.** `Jo-llama/clause-harness` tiene un fichero `LICENSE` en el
  árbol de **0 bytes**. Un detector que pregunte «¿existe `LICENSE`?» lo marca como licenciado; al
  leerlo no dice nada, y **sin texto no hay concesión**: inusable. **Hay que medir el tamaño, no la
  presencia.**
- **`NOASSERTION` no es un estado de licencia.** Tres repos de este plano lo devuelven por **tres
  causas distintas** (retardo del detector sobre MIT llano · una línea de copyright antepuesta al
  texto Apache · una licencia realmente compuesta). Tabla completa en `agents/top.md`. **Filtrar por
  `license.spdx_id` habría descartado una plataforma Apache-2.0 usable y no habría descartado nada
  que debiera descartarse.**

## 2026-11-29 — vigesimonoveno pase — el precio del agente: **el tier contable abierto es UNA SKILL DE 31 ★**, y la capa de cobranza es un homónimo

> Tema: **la decisión de dinero.** Lo que el cliente paga por un agente — precio, cotización,
> tarificación, factura, cobranza y reconocimiento del ingreso.

> 🔴 **LA NOTICIA DEL PASE ES UN PAR ROTO QUE LA KB YA TENÍA ESCRITO A MEDIAS:** esta KB ya había
> anotado que *«el **coste** del agente sí estaba cubierto»* (`openmeter`, `opencost`, `finops`,
> presupuestos de `litellm`). Lo que no se vio es que **eso es el medidor apuntando a NUESTRO gasto**
> y que **el sentido contrario del dinero —lo que el cliente nos paga— estaba en CERO**:
> `CPQ` 0 · `quote-to-cash` 0 · `price book` 0 · `revenue recognition` 0 · `subscription billing` 0
> · `ASC 606` 0 · `IFRS 15` 0 · `dunning` 0 · `proration` 0 · `usage-based` 0 · `killbill` 0 ·
> `lago` 0 · `chargebee` 0 · `zuora` 0 · `recurly` 0 — **mientras** `Peppol` 36 · `EN 16931` 13 ·
> `XRechnung` 12 · `CFDI` 10 · `Factur-X` 10 · `PINT` 8 · `ViDA` 7 · `NF-e` 6 · `SUNAT` 5 · `DIAN` 4.
> **Los dos EXTREMOS del order-to-cash estaban cubiertos y el MEDIO estaba vacío.**

### Lo que es nuevo esta semana: la capa agéntica de cobro, y está naciendo a 1–24 ★

| Repo | Licencia (leída) | ★ | Último commit REAL (autor) | Qué intenta |
|---|---|---|---|---|
| [ethanplusai/billr](https://github.com/ethanplusai/billr) | **Apache-2.0** | 24 | 2026-10-27 `dependabot[bot]` | Facturación **MCP-nativa** autoalojada |
| [Miny-Labs/manthan](https://github.com/Miny-Labs/manthan) | **NOASSERTION** | 2 | 2026-06-11 | Multi-agente para **disputas de facturación B2B** — on-plane y **no proponible** |
| [code-1705/ResolveAI](https://github.com/code-1705/ResolveAI) | **ninguna** | 6 | 2026-08-31 | Cobranza y *accounts receivable* **autónomos** |
| [lzdravkov/rlm-skills](https://github.com/lzdravkov/rlm-skills) | **ninguna** | 2 | 2026-09-11 | *Skills* de **quote-to-cash** para Salesforce Revenue Cloud |

**La forma de la curva, no las estrellas:** igual que la capa de auditoría de contratación del pase
28, **la capa agéntica de cobro se está escribiendo AHORA, en público, a 0–24 ★, y la mitad sin
licencia.** Lo que importa es que **el caso de uso más maduro del plano (disputas de facturación) ya
tiene un multi-agente y es inutilizable por licencia.**

### 🔴 DOS TRAMPAS DE VOCABULARIO, Y LA SEGUNDA ES DE UNA CLASE PEOR QUE T97

**(1) `dunning` NO ES UN TÉRMINO BUSCABLE: colisiona con un APELLIDO.** La consulta devuelve
`tobybreckon/fire-detection-cnn` (571 ★), `influxdata/tdigest` (*«an implementation of **Ted
Dunning's** t-digest»*), `welch/tdigest`, `leopardslab/dunner`, `dunsuite/dunsuite`. **Ted Dunning
es un estadístico famoso y su apellido sepulta el término contable de gestión de morosidad.** Es
T97 (homónimo) con una causa nueva: **el homónimo es un NOMBRE PROPIO DE PERSONA**, así que no se
arregla cambiando de dominio, sólo cambiando de término (`accounts receivable`, `collections`,
`morosidad`, `cobranza`).

**(2) `entitlements` DEVUELVE REPOS QUE ESTA KB YA TIENE — Y POR ESO LA AUDITORÍA DE HUECOS DICE
«CUBIERTO».** `topic:entitlements` da `authzed/spicedb` (7.247 ★), `openfga/openfga` (6.207 ★) y
`cerbos/cerbos` (4.671 ★): **los tres Apache-2.0 y LOS TRES YA EN ESTA KB** como autorización estilo
Zanzibar. Pero *entitlements* en quote-to-cash significa **a qué tiene derecho el cliente según su
plan contratado**, no quién puede llamar a qué endpoint.
🔴 **ESTO ES ESTRICTAMENTE PEOR QUE UN HOMÓNIMO NORMAL: un homónimo corriente devuelve repos ajenos
y nuevos, que llaman la atención; ESTE devuelve repos PROPIOS Y YA INVENTARIADOS, así que el
auditor de huecos marca la casilla y se va.** **Un homónimo que resuelve a tu propio inventario es
invisible por construcción.** Regla: cuando un término da 100% de coincidencias ya held, **sospechar
colisión de sentido antes de declarar cobertura**.

### El tier contable, medido y escrito como lo que es

`revenue recognition` → [`ramyatrouny/ifrs-skill`](https://github.com/ramyatrouny/ifrs-skill)
(**MIT**, 1.069 B, **31 ★**) · [`tanin47/book-of-revenue`](https://github.com/tanin47/book-of-revenue)
(**AGPL-3.0**, 34.503 B, 19 ★, reconocimiento para Stripe y Metronome) · y por debajo **todo 0–4 ★ y
sin fichero de licencia** (`domain-logic-patterns` 2018, `RevenueRecognitionSystem`, ejercicios de
academia). **NO EXISTE UN MOTOR DE RECONOCIMIENTO DE INGRESOS ABIERTO Y PERMISIVO.** El único
artefacto permisivo del tier **es una ficha de conocimiento IFRS para agentes**, no software.
**Se escribe así, con tres filas reales, en vez de rellenar a cinco.**

## 2026-11-29 — vigesimoctavo pase — el límite del empleado: la capa de auditoría **se está escribiendo esta semana, en público, a 0 estrellas**

> Tema: **qué puede decidir un agente sobre una persona que trabaja —o quiere trabajar— para el
> cliente, y qué expediente lo prueba.** Veintisiete pases construyeron lo que el agente lee,
> escribe, firma, envía, apaga y registra. Ninguno preguntó **a quién afecta la decisión**.

> **Hueco medido antes de buscar, sobre 24.040 líneas y 27 pases:** `Local Law 144` 0 · `LL144` 0 ·
> `bias audit` 0 · `auditoría de sesgo` 0 · `adverse impact` 0 · `four-fifths` 0 · `cuatro quintos`
> 0 · `EEOC` 0 · `Title VII` 0 · `platform work` 0 · `2024/2831` 0 · `algorithmic management` 0 ·
> `gestión algorítmica` 0 · `works council` 0 · `comité de empresa` 0 · `co-determination` 0 ·
> `GDPR art. 22` 0 · `profiling` 0 · `resume screening` 0 · `trabajador` 0 · `fairlearn` 0 ·
> `aif360` 0 · `fairness` 0 · `equidad` 0 · `disparate impact` 0 · `demographic parity` 0 ·
> `holisticai` 0 · `evidently` 0 · `interpretml` 0 · `captum` 0 · `explicabilidad` 0 · `OrangeHRM`
> 0 · `OpenCATS` 0 · `Horilla` 0 · `EN 18286` 0 · `CATS Public License` 0.
> **El contraste:** `Annex III` **20** apariciones — veinte citas a la lista de alto riesgo **sin
> abrir nunca su punto 4, que es empleo** — con `giskard` 45, `promptfoo` 26, `langfuse` 25,
> `ISO/IEC 42001` 16. **Se sabía evaluar un modelo; no auditar una decisión sobre una persona.**

### Lo que es nuevo ESTA SEMANA, y es la noticia del pase

La capa de auditoría de sesgo en contratación **no es un ecosistema, es una obra en curso**.
Repositorios **creados en los últimos 14 días** (búsqueda por fecha de creación, 2026-11-29):

| Repo | Creado | Licencia (API) | ★ | Qué intenta |
|---|---|---|---|---|
| [LovableLynx/kane-fairness-auditor](https://github.com/LovableLynx/kane-fairness-auditor) | 2026-11-13 | NOASSERTION | 0 | Auditar herramientas de contratación **desde su propia interfaz**, con CV gemelos — auditoría *de caja negra* al proveedor |
| [jpcunhadias/ai-hiring-matcher](https://github.com/jpcunhadias/ai-hiring-matcher) | 2026-11-17 | MIT | 0 | Cotejo semántico CV↔puesto **con auditoría de equidad automática en el mismo pipeline** |
| [Spatzlyn/hiring-fairness-audit](https://github.com/Spatzlyn/hiring-fairness-audit) | 2026-11-18 | ninguna | 0 | Estudio controlado de **qué puede establecer realmente** una auditoría de equidad |
| [gkiaurra/fair-hiring-audit-prototype](https://github.com/gkiaurra/fair-hiring-audit-prototype) | 2026-11-19 | MIT | 0 | Prototipo Streamlit sobre solicitantes sintéticos |
| [rayan8129/saudi-fair-hiring-audit](https://github.com/rayan8129/saudi-fair-hiring-audit) | 2026-11-25 | ninguna | 0 | **Primer artefacto de este plano con foco en la «M» de EMEA** (Arabia Saudí) |

**Cómo se lee esto sin exagerarlo:** son **prototipos individuales de 0 estrellas**, varios con datos
sintéticos y dos **sin licencia**; **ninguno es adoptable**. Lo que importa es la **forma de la
curva**: cinco repos en catorce días sobre un tema que esta KB medía en **cero absoluto** hace nueve
días. **La capa se está formando ahora**, y el sitio donde ya cristalizó —`aedt-audit`,
**Apache-2.0**, **3 ★**, en PyPI, citando la norma por sección— es el punto de partida que un
estudio adopta antes de que lo adopte el mercado.

### Y el contraste que ordena todo el plano

| Lado de la mesa | Artefacto | Licencia | ★ |
|---|---|---|---|
| **Candidato** | [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) — puntúa ofertas contra el CV y **adapta el CV para pasar el ATS** | **MIT** (1 090 B) | **85 395** (15 618 forks) |
| **Candidato** | [Francis1998/agentic-career-search](https://github.com/Francis1998/agentic-career-search) — **119 adaptadores de ATS** | **ninguna** (404 en los tres nombres) | 102 |
| **Empleador** | [849879772/recruitops-agent](https://github.com/849879772/recruitops-agent) | **MIT** (1 081 B) | 155 |
| **Auditoría** | [tobiascanavesi/aedt-audit](https://github.com/tobiascanavesi/aedt-audit) | **Apache-2.0** (11 358 B) | **3** |

**28 000 a 1 entre el agente que ataca el sistema y la herramienta que lo defiende.** Primera
inversión de la asimetría en 28 planos: en todos los anteriores el repo grande era del lado de la
empresa. Consecuencia operativa inmediata para cualquier medición de calidad de candidatos: **el CV
que llega ya pasó por un agente**, así que un cribado que premie forma sobre contenido está midiendo
la herramienta del candidato y no a la persona.

### Dos filas que dicen MIT y no conceden nada (ambas nuevas en forma)

- **`Sami123d/agent-recruiter`** — badge `License: MIT` en el README **apuntando a `LICENSE`**, y el
  fichero son **1 byte**. **200 en la escalera de nombres, cero concesión.** El resumen del buscador
  lo describía como *«MIT-licensed, the closest match»*. → **T106**.
- **`crane-in-clear-sky/WorkWit-AI-Agent`** (**112 ★**) — README: *«Fully open source and
  self-hosted (MIT)»*, y **no hay fichero de licencia** (`LICENSE`, `LICENSE.md`, `license` → 404).

### Conectores: lo que sí está mantenido, y quién lo publica

`Workday/ai-conversation-bridge` (**Apache-2.0**, **del propio proveedor de HCM**), `sf-mcp`
(**MIT**, SAP SuccessFactors, 43 herramientas), `open-greenhouse-mcp` (**MIT**), `ashby-mcp-server`
(**MIT**, lectura **y** escritura), `huntflow-mcp` y `hh-mcp` (**MIT**). **Seis caminos permisivos
para escribir en el sistema que decide sobre una persona, y tres estrellas para el artefacto que
prueba que la escritura fue lícita.** Composición con el verbo acotado por alcance de token:
`compose/patterns.md` **Receta 62**.


## 2026-11-28 — vigesimoséptimo pase — el límite del cambio: la capa que dice **qué existe** es permisiva cuando el activo es una red y copyleft cuando es el negocio

> Tema: **qué dice con autoridad que una cosa existe, qué registro prueba que el cambio fue aprobado,
> y qué prueba que nada más se movió.** Veintiséis pases construyeron lo que el agente lee, escribe,
> firma, envía, con quién trata y cómo se apaga. Ninguno construyó **el expediente del cambio** — y
> resulta ser **el segundo** de todos estos límites que una ley **nombra literalmente** (el primero
> fue el interruptor del pase 26, art. 14(4)(e); éste es el **art. 12**, registro automático).

> **Hueco medido antes de buscar, sobre 23.154 líneas y 26 pases previos, y es un cero limpio:**
> `CMDB` = 0, `configuration item` = 0, `elemento de configuración` = 0, `change advisory` = 0,
> `maintenance window` = 0, `ventana de mantenimiento` = 0, `ITGC` = 0, `change control` = 0,
> `control de cambios` = 0, `service catalog` = 0, `catálogo de servicios` = 0,
> `asset inventory` = 0, `inventario de activos` = 0, `records management` = 0,
> `netbox` = 0, `nautobot` = 0, `infrahub` = 0, `i-doit` = 0, `snipe-it` = 0, `ralph` = 0,
> `atlantis` = 0, `runatlantis` = 0, `driftctl` = 0, `opentofu` = 0, `infracost` = 0,
> `golden config` = 0, `open policy agent` = 0, `openpolicyagent` = 0, `conftest` = 0.
> **Dedup medido sobre las 30 direcciones nuevas: 30 ceros por nombre completo.**
>
> **Y cuatro trampas de subcadena cazadas ANTES de elegir el plano, que es el aporte de método del
> pase.** `CAB` devolvía **145 apariciones** y habría parecido el término mejor cubierto de la capa:
> es **ruido español al 100 %** — en**cab**ezado, a**cab**a, **cab**ecera, verifi**cab**le,
> publi**cab**a. El *Change Advisory Board* no estaba. `iTop` devolvía 12 y **todas eran
> `GitOps`/`ITOps`**. `nbox` devolvía 4 y **todas eran `inbox-zero`**. `SoD` devolvía ~7 **reales,
> pero son la prosa del pase 8 sobre escritura en el ERP**, no control de cambios ITGC.
> `mayan` = 19 sí era Mayan EDMS y por eso **se excluyó** del plano. **Se inspeccionan las
> coincidencias, nunca el número** — p964 y p965 avisaron de esto y aquí decidió el plano.

### El hallazgo: la misma función cambia de licencia según **qué** inventaría

No es una impresión, son estrellas y licencias leídas byte a byte el 2026-11-28:

| Qué inventaría | Artefacto | Licencia (byte-read) | ★ | Rama |
|---|---|---|---|---|
| **Red** | [netbox-community/netbox](https://github.com/netbox-community/netbox) | **Apache-2.0** (10.174 B, `0d542e0c8804`) | **21.963** | `main` |
| **Red** | [nautobot/nautobot](https://github.com/nautobot/nautobot) | **Apache-2.0** (10.174 B, `0d542e0c8804` — *hash idéntico a NetBox*) | 1.651 | `develop` |
| **Red / infra** | [opsmill/infrahub](https://github.com/opsmill/infrahub) | **Apache-2.0** (11.340 B, `ec640eee4c55`) | 555 | `stable` |
| **Activo de negocio** | [allegro/ralph](https://github.com/allegro/ralph) | **Apache-2.0** (11.351 B, `2109aae22860`) | 2.533 | **`ng`** |
| Activo de negocio | [grokability/snipe-it](https://github.com/grokability/snipe-it) | **AGPL-3.0** (34.519 B, `91b65277959e`) | **15.278** | `master` |
| Activo + mesa | [Combodo/iTop](https://github.com/Combodo/iTop) | **AGPL-3.0** (34.520 B, `57c8ff33c9c0`) | 1.226 | `develop` |
| Activo de negocio | [veops/cmdb](https://github.com/veops/cmdb) | **AGPL-3.0** (34.502 B, `c685f13bb6c2`) | 2.283 | `master` |
| Activo de negocio | [TencentBlueKing/bk-cmdb](https://github.com/TencentBlueKing/bk-cmdb) | **MIT** (34.497 B, `424306a7ac86`) — *la API decía `NOASSERTION`* | 5.772 | `master` |
| Mesa de ayuda | [edmozley/freeitsm](https://github.com/edmozley/freeitsm) | **MIT** (1.066 B, `324e25179826`) | 140 | `main` |
| CMDB + grafo | [Happy-Technologies-LLC/happycmdb](https://github.com/Happy-Technologies-LLC/happycmdb) | **Apache-2.0** (11.232 B, `e8409105f933`) | 7 | `main` |

**La regla que sale de aquí y que se lleva a la reunión:** si el inventario del agente es **la red**,
se puede construir sobre la fuente de verdad **y redistribuirla**. Si es **el estado de activos y
servicios**, se **integra por API y no se forkea dentro del producto del cliente** — la misma regla
que esta KB ya aplica a Odoo/ERPNext (pase 1) y a Unleash (pase 26), ahora confirmada en una
**cuarta** capa. El único CMDB permisivo **a escala** para el estado de negocio es `allegro/ralph`,
y es **de origen EMEA** (Allegro, Polonia).

### La ley de este pase, y la declara el propio proveedor — corrige al pase 26

`netboxlabs/netbox-mcp-server` (**Apache-2.0**, 11.358 B `cfc7749b96f6`, **259 ★**, commit
**2026-11-25**) es **de sólo lectura por diseño**. Su README lo dice así:

> *"The server is intentionally simple: easy to get started with, hard to misuse (**read-only by
> default, no plugin surface**), and easy to fork and adapt. **Forking under Apache 2.0 is a
> first-class path** for users who need capabilities beyond the project's scope."*

Y **existen ya dos forks permisivos independientes cuyo único propósito es devolver el verbo**:

| Fork | Licencia | ★ | Commit | Qué añade |
|---|---|---|---|---|
| [skuldgerry/netbox-mcp](https://github.com/skuldgerry/netbox-mcp) | Apache-2.0 (11.357 B, `c71d239df917`) | 14 | 2026-11-21 | *"comprehensive write operations support — create, update, delete"* |
| [thomaschristory/netbox-mcp-server-extended](https://github.com/thomaschristory/netbox-mcp-server-extended) | Apache-2.0 (11.358 B, **`cfc7749b96f6` — hash idéntico al upstream**) | 2 | 2026-11-05 | *"write-enabled fork… tracks upstream automatically"* |

**El pase 26 concluyó: «quitar el verbo, no documentar que no se use».** Este pase lo **corrige en su
alcance**: bajo licencia permisiva **quitar el verbo es un DEFAULT, no un CONTROL** — la licencia
concede expresamente el derecho a volver a ponerlo, el upstream **lo invita**, y dos forks ya
aceptaron la invitación. **El control exigible no está en la superficie de herramientas; está en el
alcance de la credencial sobre el sistema de registro** (un token de API de NetBox de sólo lectura —
el paso 1 del propio README), porque **eso es lo único que el fork no se puede conceder a sí mismo**.
Es la misma lógica que T99 («MIT concede el derecho a borrar el verificador») llevada al límite de
escritura. Queda como **T102**.

### La capa de agentes se parte según **quién posee** el sistema de registro

- **NetBox (fuente de verdad permisiva):** el **proveedor** mantiene el servidor MCP, Apache-2.0,
  259 ★, commit de hace tres días. La capa está **sana**.
- **ServiceNow (fuente de verdad propietaria):** los dos líderes están, respectivamente, **dormido**
  y **fuera del open source**:

| Fila | Licencia **leída** | ★ | Estado real | Veredicto |
|---|---|---|---|---|
| [echelon-ai-labs/servicenow-mcp](https://github.com/echelon-ai-labs/servicenow-mcp) | **MIT** (1.076 B, `d7c9161aeaa4`) | **305** — el más estrellado | `pushed_at` = 2026-04-26 pero **último commit 2025-10-03** ≈ **14 meses** | **Dormido.** `pushed_at` **sobreestima su vida en 7 meses** |
| [aartiq/servicenow-mcp](https://github.com/aartiq/servicenow-mcp) | **Elastic License 2.0** (4.751 B, `07edea005a23`) — la API decía `NOASSERTION` | 231 | Vivo (commit 2026-11-21) | **No es open source**, y además es un **rebrand**: el repo es `servicenow-mcp`, la licencia concede *"NowAIKit"* |
| [Happy-Technologies-LLC/happy-platform-mcp](https://github.com/Happy-Technologies-LLC/happy-platform-mcp) | Apache-2.0 (11.311 B, `0a87a92adc5a`) | 56 | Commit 2026-11-28 | **Permisivo y vivo** — multi-instancia |
| [jameshgordy/snipeit-mcp](https://github.com/jameshgordy/snipeit-mcp) | MIT (1.105 B, `cc0d98de03b1`) | 41 | Commit 2026-11-16 | Permisivo y vivo (Snipe-IT) |
| [jschuller/mcp-server-servicenow](https://github.com/jschuller/mcp-server-servicenow) | MIT (1.070 B, `01350947c7e8`) | 28 | Commit 2026-11-24 | Permisivo y vivo — *Table API, CMDB* |
| [turbot/steampipe-plugin-servicenow](https://github.com/turbot/steampipe-plugin-servicenow) | Apache-2.0 (11.357 B, `c71d239df917`) | 4 | Commit 2026-11-13 | **SQL sobre la CMDB de ServiceNow** — la vía de lectura más limpia |
| [opsmill/infrahub-mcp](https://github.com/opsmill/infrahub-mcp) | Apache-2.0 (11.340 B, `0bc024cb5c67`) | 10 | Commit 2026-11-27 | MCP del proveedor, rama `stable` |
| [opsmill/infrahub-skills](https://github.com/opsmill/infrahub-skills) | **Apache-2.0** (10.930 B, `163d01dca875`) — la API decía `NOASSERTION` | 27 | Commit 2026-11-27 | *Agent skills* mantenidas por el proveedor |
| [freed-dev-llc/argus](https://github.com/freed-dev-llc/argus) | Apache-2.0 (10.763 B, `ba1ff1cfd619`) | 3 | Commit 2026-11-23 | *"NetBox-backed source-of-truth automation for MCP coding agents"* |
| [lance0/nbox](https://github.com/lance0/nbox) | Apache-2.0 (11.342 B, `e107adb5172f`, fichero `LICENSE-APACHE`) | 20 | Commit 2026-11-25 | TUI + CLI + MCP sobre NetBox |

**Conclusión comercial, y es la más limpia del pase:** *la capa de agentes está sana donde el sistema
de registro es permisivo y enferma donde es propietario.* Para **ServiceNow** —el ITSM que el README
de esta KB nombra— **la vía de lectura permisiva existe y es pequeña (≤56 ★), y la de escritura se
cotiza como construcción**, no como reutilización.

### El matiz de licencia que decide el modelo de negocio, no la función — **T103**

La cabecera ELv2 de `aartiq/servicenow-mcp` permite **expresamente**:

> *"You may read, run, modify, fork and distribute it, and use it within your organisation,
> **including to deliver ServiceNow work for your clients, at no charge**"*

y **prohíbe** *"provide the software to third parties as a hosted or managed service"*.

**ELv2 ya estaba en esta KB** (`invoiceninja`) y la KB ya exigía leer BSL 1.1 *«contra el modelo de
entrega concreto»*, así que el principio **no es un hallazgo**. Lo nuevo es la **mitad afirmativa** —
la primera cabecera ELv2 que **autoriza expresamente la entrega a clientes**, en vez de limitarse a
prohibir:
**utilizable en un engagement de consultoría de Globant, prohibida en un servicio gestionado de
Globant.** El mismo artefacto, dos veredictos, según cómo se factura. **No se rechaza: se clasifica
por modelo de entrega.**

### El cero de la capa, declarado y no rellenado

**La herramienta famosa de *drift* está en modo mantenimiento y su metadato no lo dice.**
`snyk/driftctl` (Apache-2.0, 11.345 B `d606ffc5fffd`, **2.663 ★**): `archived = false`,
`pushed_at` = 2026-11-25, **último commit 2026-10-20** — y **la primera línea de su README** dice:

> *"This project is now in maintenance mode. We cannot promise to review contributions. Please feel
> free to fork the project to apply any changes you might want to make."*

Debajo sólo hay microproyectos (`orchesterra/cloud-drift-report`, Apache-2.0, **4 ★**, que se
autodenomina *"driftctl alternative"*). **Así que la prueba de «nada más se movió» no tiene hoy un
anclaje abierto mantenido a escala, y se declara como hueco** en vez de rellenarse con una fila
plausible.

### Qué decirle a un lead de engagement

1. **La decisión de plataforma está resuelta y es gratis** si el inventario es de red (NetBox/
   Nautobot/Infrahub, Apache-2.0). Si es de activos de negocio, **Ralph es la única permisiva a
   escala**; el resto es AGPL y se integra por API.
2. **El registro de aprobación también está resuelto y es permisivo:** Atlantis (9.373 ★,
   Apache-2.0) pone la aprobación **en el pull request**, que ya es el rastro de auditoría del
   cliente.
3. **Lo que no existe es el expediente** (Receta 57) y **la prueba de deriva mantenida**. Eso es lo
   diferenciado, y el art. 12 lo va a pedir con fecha.
4. **El control no es la herramienta, es el token** (T102). Si la propuesta dice «el MCP es de sólo
   lectura», un auditor puede forkearlo en una tarde; si dice «el token es de sólo lectura en el
   sistema de registro», no.

## 2026-11-25 — vigesimosexto pase — el límite del interruptor: la capa que apaga al agente existe, es permisiva, y casi no tiene agentes dentro

> Tema: **cómo se apaga el agente, para quién, en cuánto tiempo, y qué prueba que estuvo apagado.**
> Veintiséis pases construyeron lo que el agente lee, escribe, prueba, alcanza, firma, envía y con
> quién trata. Ninguno construyó **el botón de parada** — y resulta que es el único de todos estos
> límites que una ley **nombra literalmente**.

> **Hueco medido antes de buscar, y es un cero limpio.** Sobre **22.106 líneas y 25 pases previos**:
> `openfeature` = 0, `flagd` = 0, `unleash` = 0, `flipt` = 0, `growthbook` = 0, `featureflag` = 0,
> `feature flag` = 0, `kill switch` = 1 (prosa suelta, sin repo), `killswitch` = 0, `interruptor` = 0,
> `toggle` = 0, `canary` = 1, `chaos` = 0, `litmus` = 0, `chaos-mesh` = 0, `circuit breaker` = 0,
> `circuitbreaker` = 0, `error budget` = 0, `oncall` = 0, `on-call` = 0, `postmortem` = 0,
> `rollback` = 0, `robusta` = 0, `deadletter` = 0, `alertmanager` = 0, `showback` = 0.
> **Dedup medido sobre las 27 direcciones nuevas: 27 en cero.** Ninguna aparecía en la KB.
>
> Y el contraste importa: el **coste** sí estaba cubierto (`openmeter` = 7, `opencost` = 10,
> `finops` = 12, `metering` = 21, `facturación` = 35). Esta KB sabía **cuánto cuesta** el agente
> antes de saber **cómo apagarlo**.

### El hallazgo que ordena el pase: la capa del interruptor casi no tiene agentes

De las **45 direcciones verificadas** de esta capa, **dos** tienen un agente dentro, y conviene
decir cuál es cuál:

| Repo | Licencia | ★ | Último commit | Qué es de verdad |
|------|----------|---|---------------|------------------|
| [robusta-dev/holmesgpt](https://github.com/robusta-dev/holmesgpt) | Apache-2.0 | 4,0k | 2026-11-22 | **«SRE Agent — CNCF Sandbox Project».** Agente real con bucle agéntico sobre datos de observabilidad en vivo. Creado por Robusta.Dev **con contribución mayor de Microsoft**. Toolsets integrados para Prometheus, Grafana, Datadog, Loki, Tempo, Elastic/OpenSearch, Splunk, k8s, OpenShift, Helm, ArgoCD, AWS/Azure/GCP, Postgres/MySQL/Mongo/ClickHouse, Kafka, GitHub/GitLab/Jira/ServiceNow, AlertManager/PagerDuty/OpsGenie. |
| [open-feature/mcp](https://github.com/open-feature/mcp) | Apache-2.0 | **3** | 2026-11-24 | Servidor **MCP** oficial de OpenFeature. **Tres estrellas**, commit de ayer. Expone **dos** herramientas: `install_openfeature_sdk` y `ofrep_flag_eval`. |

> **Y la propiedad de seguridad de `open-feature/mcp` es deliberada y hay que decirla en voz alta:
> expone evaluación y NO expone mutación.** No hay herramienta de crear, modificar ni borrar flags.
> **Un agente conectado a este servidor puede leer su propio interruptor y no puede apagarlo ni
> encenderlo.** Es exactamente la asimetría que el octavo pase pidió para la frontera de escritura,
> implementada aquí por omisión de herramienta en lugar de por política — y por tanto **no depende
> de `ToolAnnotations`**, que el octavo pase demostró que son pistas no verificables.

**Matiz honesto sobre HolmesGPT, porque su README invita al error:** dice *«read-only access and
respects RBAC»*, y eso es cierto **de los datos de observabilidad**. Pero el mismo README describe
**operator mode** en segundo plano y, con la integración de GitHub, **abrir pull requests para
arreglar cosas**. Abrir un PR es una escritura al mundo. La lectura correcta: **read-only sobre la
telemetría, no read-only sobre el repositorio.** Las dos frases conviven en el mismo README y sólo
la primera se cita.

### La capa de guardia murió dos veces, y ninguna de las dos lo dice donde se mira

| Repo | Licencia | ★ | Último commit | Estado real |
|------|----------|---|---------------|-------------|
| [grafana/oncall](https://github.com/grafana/oncall) | **AGPL-3.0** | 3,9k | **2026-03-24** | **Archivado.** Rama por defecto `dev`, no `main`. |
| [Netflix/dispatch](https://github.com/Netflix/dispatch) | Apache-2.0 | 6,5k | **2025-09-02** | **Archivado.** 14 meses sin commit al cerrar este pase. |
| [keephq/keep](https://github.com/keephq/keep) | **MIT excepto `ee/`** | 12,6k | 2026-11-22 | **Vivo, y es el superviviente de la capa.** |
| [robusta-dev/robusta](https://github.com/robusta-dev/robusta) | MIT | 3,1k | 2026-11-21 | Vivo. «Robusta Classic», motor de reglas; la parte AI es HolmesGPT, **otro repo**. |

> **Conclusión comercial, directa:** si un cliente pide guardia/respuesta a incidentes
> *self-hosted* como respaldo humano de un agente, **las dos respuestas famosas son de sólo
> lectura** y la respuesta viable se llama **Keep**. Los pases 5, 25 y 26 han encontrado ya el
> mismo patrón en tres capas distintas: la capa visible muere antes que la capa profunda.

### T98 — UN ARCHIVO TIENE DOS FECHAS, Y PUEDEN DISTAR 73 DÍAS

El hallazgo metodológico del pase, y es reutilizable por toda la flota.

**`grafana/oncall` lleva dos fechas de archivo contradictorias en la misma página:**

- El **banner de GitHub** dice: *«This repository was archived by the owner on **Jun 5, 2026**. It
  is now read-only.»*
- El **README** del mismo repo dice que OnCall OSS *«was archived on **2026-03-24**»*.
- El **carril git** adjudica: `git log -1` → **`2026-03-24T10:22:42+01:00`**.

El commit coincide con el README y con la documentación de Grafana. Es decir: **el día en que el
trabajo paró (24-mar-2026) y el día en que alguien puso la bandera (5-jun-2026) son dos eventos
distintos, separados por 73 días.** Y **`Netflix/dispatch` lo repite con tres fechas**: README
anuncia 1-sep-2025, banner dice 3-sep-2025, último commit **2-sep-2025** — justo en medio.

> **Regla: citar la fecha del último commit, porque es el día en que el mantenimiento acabó de
> verdad.** La bandera `archived` es un acto administrativo posterior y de latencia arbitraria. Un
> pase que sólo lea el banner **sobrestima la vida del proyecto en meses**. Y nótese que esto
> **refina** a T-«`archived` es suficiente pero no necesaria» del pase 25: no sólo puede faltar la
> bandera estando muerto el proyecto — **cuando la bandera está, su fecha puede no ser la fecha.**

### Las trampas de licencia de esta capa, por orden de lo que cuestan

1. **El scanner no la ve: la puerta es una CLAVE EN TIEMPO DE EJECUCIÓN dentro de código MIT.**
   [featbit/featbit](https://github.com/featbit/featbit) (badge **MIT**, 2,0k ★, commit
   2026-11-24). Su `LICENSE` es MIT limpio leído byte a byte, **y tiene cero directorios `ee/` o
   `enterprise/`** (medido sobre el árbol). Pero el README dice *«FeatBit is an Open Core
   product»* y *«Certain features require a valid license key»*, y el árbol lo confirma:
   `Domain/Workspaces/LicenseVerifier.cs`, `Domain/Workspaces/LicenseFeatures.cs`,
   `Api/Authorization/LicenseRequirement.cs` + `LicenseRequirementHandler.cs`,
   `Application/Workspaces/GetLicenseQuota.cs`, y un test llamado `test_cp07_license_skip.py`.
   **Ni leer `LICENSE` ni listar directorios detecta esto. Sólo un grep de `LicenseVerifier`.**
   Y la vuelta de tuerca: **MIT concede expresamente el derecho a borrar ese verificador.** La
   puerta no se sostiene en el copyright, se sostiene en que nadie la toque.
2. **Permisiva con directorios propietarios, y dentro está justo el agente.**
   [growthbook/growthbook](https://github.com/growthbook/growthbook) (8,7k ★, commit 2026-11-24).
   `LICENSE` = *«MIT Expat»* **excepto tres rutas**, y las tres llevan su propio `LICENSE`
   propietario (probado: 200/200/200). **289 de 7.020 ficheros (4,1%)** — y el contenido de ese
   4,1% es lo que un estudio de AI querría: `services/agent-handler.ts`, `services/aiStepPolicy.ts`,
   `services/ai-access.ts`, `services/ai-chat-to-model.ts`, `sandbox/sandbox-{core,eval,pool,worker}.ts`,
   `models/VectorsModel.ts`, los *contextual bandits* y `api/visual-editor-ai/*`. La Enterprise
   License prohíbe literalmente *«copy, merge, publish, distribute, sublicense, and/or sell»* y
   exige asientos pagados para producción. **El README dice «Open Core» y no dice qué directorios.
   El árbol lo dice en un clone sin blobs.**
3. **«MIT excepto `ee/`» no es una licencia, es un puntero — y apunta a cosas muy distintas.**
   Mismo texto de licencia, consecuencias opuestas: en **Keep**, `ee/` son **13 ficheros** y todos
   gestores de identidad (Auth0, AzureAD, Keycloak) sobre 2.755 ficheros → la build MIT es
   funcional y sólo pierdes **SSO empresarial**. En **GrowthBook**, el equivalente son **289
   ficheros** y contienen **el agente entero**. **Hay que listar el directorio para saber qué
   compraste.** Es el mismo patrón que el séptimo pase midió en `onyx` (`ee/external_permissions`),
   y van tres proyectos independientes con la misma forma.
4. **La frontera de licencia parte cliente y servidor, y en sentido inverso al esperado.**
   [flipt-io/flipt](https://github.com/flipt-io/flipt) (5,0k ★, commit 2026-11-21). **Rama por
   defecto `v2`, no `main`.** Servidor bajo **Fair Core License 1.0 (MIT Future License)** — **no
   es open source hoy**, convierte a MIT tras dos años, y prohíbe uso competidor. Pero `rpc/` y el
   SDK de Go **son MIT**. Resultado operativo: **se puede hablar con Flipt desde producto propio;
   no se puede empotrar su servidor.**
5. **Uniformemente AGPL es MÁS honesto que permisivo con sótano propietario.**
   [Unleash/unleash](https://github.com/Unleash/unleash) (14,3k ★, commit 2026-11-24) se vende como
   *«Enterprise Feature Management Platform with an Open Source Core»* y su `LICENSE` es
   **AGPL-3.0**, confirmado por segundo oráculo (`package.json` → `"license": "AGPL-3.0-or-later"`).
   **Cero directorios `ee/`.** Una sola licencia, dura, para todo el repo: **sabes exactamente
   dónde estás parado**, que es más de lo que puede decirse de los casos 1 y 2.
6. **Y el reparto de funciones de Unleash es EL dato comercial de la capa.** Su README pone
   **`kill switches`, *gradual rollouts* y *audit logs* en la edición abierta**, y nombra como
   Enterprise: **RBAC, *change requests*, SSO y SCIM.** Dicho sin adornos: **el interruptor es
   gratis; QUIÉN puede accionarlo y la APROBACIÓN para accionarlo se pagan.** Esa es la frase para
   un comité de riesgos, y no es una opinión: está en el README del proyecto más estrellado de la
   capa.
7. **Colisión de nombre dentro de la propia KB, y por eso nunca se compone por nombre corto.**
   Este pase añade [open-feature/watchman](https://github.com/open-feature/watchman) (MIT, 14 ★) y
   el pase 25 añadió `moov-io/watchman` (cribado de sanciones). **Dos `watchman` sin relación
   alguna.** Escribir siempre `owner/repo`.

### El cero más caro del pase: nadie mantiene la aplicación del flag en el borde

[open-feature/watchman](https://github.com/open-feature/watchman) — MIT, 14 ★, *«A Kubernetes
admission controller driven by open-feature»* — es el único artefacto abierto encontrado que
**aplica** un flag de OpenFeature en el *admission* de Kubernetes, es decir que convierte el
interruptor en una negativa de arranque de *pod*. **Banner: archivado el 10-abr-2025.** Y hay que
ser preciso para no venderlo mal: **el propio README lo presenta como proyecto de demostración**
para aprender cómo OpenFeature controla infraestructura, no como componente de producción.

> **Así que el hueco queda declarado, no rellenado: no existe componente abierto y mantenido que
> aplique un flag de OpenFeature en la frontera de admisión.** La evaluación está resuelta (flagd,
> OFREP, 18 SDKs). La **aplicación** en el borde, no. Es trabajo de integración identificado, con
> una demo archivada como punto de partida y licencia MIT que permite retomarla.

### Inventario completo de una organización en dos llamadas (y por qué hacen falta dos)

`github.com/orgs/open-feature/repositories?type=source` por `WebFetch` → **60 repos**, licencia y
estado de archivo de cada uno. **Pagina a 30**, y la página 2 es donde estaban **los cinco
archivados**: `ofep` (22 ★, el repo de propuestas/RFC del proyecto), `watchman` (14 ★),
`docs.openfeature.dev`, `kubecon-eu-2024-demo` y `open-feature.github.io`. **Quien lea sólo la
página 1 declara «0 archivados» sobre una organización que tiene 5.** Es la regla de paginación
del pase 25, y ha pagado a la primera.

Dato con matiz: **`ofep` archivado no significa proyecto parado.** Los 55 repos restantes están
activos, `community` (104 ★) sigue vivo y `flagd` tenía commit de anteayer. Lo que se archivó es
**el cauce de propuestas**, no el producto.

## 2026-11-24 — vigesimoquinto pase — el límite de la contraparte: la capa sí tiene agentes, y el más estrellado de todos está muerto sin decirlo

> Tema: **con quién puede operar el agente.** Veintiséis términos medidos **con límite de palabra**
> sobre **20.810 líneas y 24 pases previos**, y los veintiséis en cero: `sanctions screening` = 0,
> `OFAC` = 0, `SDN list` = 0, `denied party` = 0, `export control` = 0, `dual-use` = 0,
> `OpenSanctions` = 0, `FollowTheMoney` = 0, `yente` = 0, `nomenklatura` = 0, `watchman` = 0,
> `beneficial ownership` = 0, `BODS` = 0, `GLEIF` = 0, `KYB` = 0, `restricted party` = 0,
> `politically exposed` = 0, `Entity List` = 0, `MOFCOM` = 0, `alephdata` = 0, `openaleph` = 0,
> `Archivematica` = 0, `REUSE.toml` = 0, `GNU Free Documentation` = 0, `open-supply-hub` = 0,
> `openownership` = 0.
>
> **El séptimo pase dio para quién actúa el agente; el octavo, qué puede cambiar; el noveno, qué
> puede probar; el décimo, qué puede alcanzar. Este da con quién puede tratar** — y es el primero
> de la serie cuya regla **no la escribe el cliente**, sino listas de terceros que se mueven varias
> veces por semana.

### Lo nuevo de la semana, y es una inversión de método

**El repo más estrellado de toda la capa está muerto y la página no lo dice.**
[alephdata/aleph](https://github.com/alephdata/aleph) — **2.500 ★, MIT, «Public», sin badge de
archivado** — lleva en su README `PROJECT STATUS: SUNSETTING` y la frase de que el mantenimiento
**terminó después de diciembre de 2025** (sin updates, sin fixes, sin soporte desde el 31-12-2025).
Se reescribió como **Aleph Pro**, comercial. Su sucesor abierto,
[openaleph/openaleph](https://github.com/openaleph/openaleph) (MIT, **167 ★**, mantenido por
**DARC**, *soft fork* declarado y compatible con el esquema FtM), tiene **menos de una quinceava
parte de las estrellas del cadáver**.

Durante ocho pases esta KB usó **la bandera `archived`** como el *tell* de un proyecto muerto.
Aquí no hay bandera. **Regla nueva: `archived` es suficiente, no necesaria — hay que leer la línea
de estado del README.** Cualquier ranking de 2026 que ordene esta capa por estrellas recomienda
Aleph, y recomienda mal.

### Las filas nuevas (7 verificadas el 2026-11-24, licencia leída del fichero)

| Repo | Licencia | ★ | Papel |
|---|---|---|---|
| [moov-io/watchman](https://github.com/moov-io/watchman) | Apache-2.0 | 527 | Descarga y parsea **US CSL (con BIS Entity List), OFAC, EU CSL, UK CSL, FinCEN 311**. La única fila con listas oficiales y **sin dueño comercial del dato** |
| [opensanctions/nomenklatura](https://github.com/opensanctions/nomenklatura) | MIT | 274 | Resolución de entidades; aristas **igual / distinto / sin decidir** + inferencia transitiva |
| [opensanctions/yente](https://github.com/opensanctions/yente) | MIT | 189 | API de casado de entidades; **corre on-premise como *KYC appliance*** |
| [openaleph/openaleph](https://github.com/openaleph/openaleph) | MIT | 167 | Búsqueda sobre documentos + datos estructurados, enlazando entidades (DARC) |
| [opensanctions/qarin](https://github.com/opensanctions/qarin) | MIT | 18 | Investigación **financiada por la UE (NGI Search)** sobre **calidad del casado de nombres** |
| [opensanctions/graph](https://github.com/opensanctions/graph) | MIT | — | Datasets adyacentes → FtM; destino del puntero de un repo archivado |
| [opensanctions/yente-client](https://github.com/opensanctions/yente-client) | MIT | — | SDK/CLI cliente de yente |

### El dato que convierte esto en un problema de agentes y no de *compliance*

**La regla del 50 % de OFAC:** una entidad participada en **≥50 % en agregado** por partes
sancionadas **está bloqueada aunque no aparezca en ninguna lista**. El conjunto de contrapartes
prohibidas es **estrictamente mayor** que la unión de las listas publicadas, y la diferencia sólo
se calcula **recorriendo el grafo de titularidad**.

Y el reloj: **la SDN de OFAC se actualiza varias veces por semana, sin calendario fijo**, y la
**BIS Entity List y la SDN más que se duplicaron entre 2020 y el 3T de 2026**. Una decisión de
screening cacheada **caduca en días**, no en trimestres. Eso es diseño de agente —
reverificación, no un *job* nocturno.

### Lo que NO es un agente en esta capa, dicho para que nadie lo busque aquí

`followthemoney` (modelo de datos), `rigour` (limpieza/validación), `countrynames`, `datapatch`,
el estándar **BODS** y las *pipelines* de `openownership`, **GLEIF/LEI** (API CC0 sin
autenticación) y `opensupplyhub/open-supply-hub` (MIT, 23 ★) son **cimientos**, no agentes: están
en `repos/foundations.md` de esta misma fecha, con la frontera de licencia **Apache-2.0 (spec y
*ingesters* UK) vs AGPL-3.0 (*pipelines* y el validador de conformidad)** explicada ahí.

### La trampa de licencia, y es la razón por la que el presupuesto se parte en dos

`opensanctions/opensanctions` (884 ★) lleva badge **MIT** y su `COPYRIGHT.md` parte el repo en
**tres**: código **MIT**, datos **CC BY-NC 4.0** (uso comercial = licencia de pago; el proyecto
reclama **derechos de base de datos**), y material de terceros bajo `datasets/` con **ninguna
licencia concedida y sin índice por fichero de cuáles son**. Es decir: **no hay comprobación
programática** posible de qué se puede redistribuir.

**Consecuencia comercial:** el *KYC appliance* on-premise que ofrece el README de yente es legal
**sólo con licencia de datos**. Dos presupuestos: software permisivo (Globant construye) y datos
(contrato del cliente con un tercero).

### Colisión de nombre, declarada

`counterparty` ya aparecía 4 veces desde el quinto pase, **en otro sentido**: la persona al otro
lado de la pantalla. Aquí es **la entidad comercial del otro lado de la transacción**. Además
`yente` dio 2 falsos positivos (dentro de *contribu**yente***) y `Aleph` otros 2 (**Aleph Alpha**,
el proveedor alemán de modelos). **Un no-cero puede ser falso**: medir con límite de palabra y
leer el *hit* antes de creerlo.

---

## 2026-11-24 — vigesimocuarto pase — el límite de la firma: la capa sí tiene agentes, y lo nuevo de la semana es que el único bien diseñado pone la puerta en el servidor

> Tema: **qué hace que lo que el agente produjo se sostenga.** Veintidós términos medidos en cero
> antes de empezar, sobre **20.141 líneas y 23 pases previos**: `eIDAS` = 0, `PAdES` = 0,
> `CAdES` = 0, `e-signature` = 0, `firma electrónica` = 0, `qualified signature` = 0,
> `RFC 3161` = 0, `sello de tiempo` = 0, `no repudio` = 0, `non-repudiation` = 0,
> `trust list` = 0, `TSP` = 0, `certificate authority` = 0, `C2PA` = 0, `RFC 9421` = 0,
> `Web Bot Auth` = 0, `verifiable credential` = 0, `SD-JWT` = 0, `EUDI` = 0, `mDL` = 0,
> `pyHanko` = 0, `EJBCA` = 0 — y `XAdES` = **2**, `DocuSign` = **4**.
> **El pase noveno dio a esta KB la firma de un *build* (sigstore/SLSA/in-toto: 46, 54 y 44
> apariciones). Firmar un build no es sellar un documento, y en 23 pases nadie preguntó qué prueba
> que el contrato que el agente acaba de redactar vale ante un juez.**
>
> **EL HALLAZGO: UN AGENTE NO PUEDE FIRMAR; SÓLO PUEDE SELLAR.** El Reglamento (UE) 910/2014
> separa la **firma** cualificada —**persona física**, acredita **voluntad**, Art. 25 y ss., **no
> automatizable por definición**— del **sello** cualificado —**persona jurídica**, acredita
> **origen e integridad y no voluntad**, Arts. 35–40, **automatizable: es su caso de uso**—.
> Meter el certificado de firma de una persona en una tubería automática **no es un atajo: es una
> atribución falsa de voluntad**. *(Nivel resumen; y una de las fuentes que lo explica **sitúa mal
> el articulado**, lo etiqueta «Art. 25» en vez de 35–40: la capa se documenta mal incluso donde
> acierta.)*
>
> **LO NUEVO DE LA SEMANA, Y ESTA VEZ SÍ ES UN AGENTE.** Al contrario que la tenencia (pase 22) y
> el remitente (pase 23), **esta capa tiene cuatro agentes reales**, verificados el 2026-11-24 con
> licencia leída byte a byte: `varops/signed-md` (**AGPL-3.0**, 34.020 B, commit **2026-11-24**),
> `imagine-ai-inc/sign` (**MIT**, 1.072 B, 2026-11-16), `hanzoai/sign` (**AGPL-3.0**, 2026-11-21) y
> `signbee/skill` (**MIT**, 1.064 B, 2026-10-31) —que no es un servidor sino una *skill*, y por eso
> **traslada el límite al proveedor en vez de resolverlo**—.
>
> **Y el patrón no es cuántos son, sino dónde ponen la puerta.** El README de `varops/signed-md`,
> **leído en primario (12.754 B)**: *«Your agents handle the paperwork. **People approve and
> sign**»* · *«Only a person approves a template, and an agent can only send the exact revision a
> person saw»* · *«**Guardrails the agent can't talk its way around. These live in the server, not
> in a prompt**»* · *«there is no AI inside Signed.md itself»*. **Eso es el reparto firma/sello del
> Reglamento sin citarlo**: primera vez en 24 pases que esta KB encuentra una herramienta cuyo
> diseño coincide con una obligación jurídica que la herramienta no menciona.
>
> **El reparto cruel de la capa:** **lo que se puede entregar no tiene la puerta, y lo que tiene la
> puerta no se puede entregar.** La pieza permisiva (`imagine-ai-inc/sign`, MIT) es la proponible y
> **no** documenta puerta humana; la que la tiene es **AGPL-3.0**, que alcanza al servicio en red.
> Se copia el **diseño**, no el código (Receta 49).
>
> **CORRECCIÓN QUE SE APUNTA CONTRA UNO MISMO (T96).** El resumen de búsqueda de este pase afirmó
> que *«none of these projects documents a human-approval gate»*. **El byte a byte dice lo
> contrario**, y de haber creído al resumen este pase habría descartado **el único proyecto bien
> diseñado de la capa**. **La afirmación negativa de un resumen no es un cero medido.**
>
> **La tercera firma, que es otro acto y conviene no confundir:** `cloudflare/web-bot-auth`
> (**Apache-2.0**, commit **2026-11-24**) hace que el agente firme **cada petición HTTP** con
> **RFC 9421** (Ed25519 por agente, cabecera `Signature-Agent`, directorio en
> `/.well-known/http-message-signatures-directory`). **RFC 9421 es un RFC; Web Bot Auth no lo es**
> —grupo IETF constituido en 2026 y **sin documentos adoptados a agosto**, así que un RFC es cosa
> de 2027 como muy pronto—. **Establece identidad, no permiso** (el permiso es el pase 7). Visa
> **TAP** y Mastercard **Agent Pay** lo usan como capa de autenticación *(secundario)*.
> **Esta KB ya sabe distinguir tres firmas: un *build* (pase 9), una *petición* (este pase) y un
> *documento* (este pase). Las tres se llaman «firma» en una reunión.**
>
> **Trampa de la semana, decimoséptima de la serie:** `Sphereon-Opensource/eidas-signature-client`
> es la **primera recomendación** de la búsqueda de bibliotecas eIDAS y **no recibe un commit desde
> el 2024-04-09** (19 meses), con **LGPL-3.0**. El delator es el de siempre: lo recomienda la
> documentación adyacente al propio ecosistema.
>
> **Límite del instrumento, declarado:** en esta sesión `api.github.com` **y** `github.com` dan
> **403**, así que **no hay ni una estrella ni una bandera `archived` en este pase** y no se finge
> que las haya. Este pase **no puede distinguir «archivado» de «parado»** y por eso dice siempre
> **«sin commit desde X»**.

## 2026-11-24 — vigesimotercer pase — el límite del remitente: la novedad de la semana es que la implementación de referencia no se ha movido desde 2024

> Tema: **con qué dominio firma el agente.** Catorce términos medidos en cero antes de empezar,
> sobre **19.436 líneas y 22 pases previos**: `DMARC` = 0, `DKIM` = 0, `SPF` = 0, `ARC` = 0,
> `BIMI` = 0, `MTA-STS` = 0, `SMTP` = 0, `IMAP` = 0, `phishing` = 0, `suplantación` = 0,
> `rebote`/`bounce` = 0, `unsubscribe` = 0, `buzón` = 0, `correo electrónico` = 0 —
> y `remitente` = **1**, que era de **voz** (la pre-declaración de CLI de TRAI del pase veintiuno).
> **El pase veintiuno dio a esta KB el canal hablado; el canal escrito nunca se hizo.**
>
> **Lo nuevo de la semana en esta capa no es un agente: es una fecha de push.**
> `trusteddomainproject/OpenARC` —la implementación de referencia de **ARC**, el mecanismo que hace
> que el correo reenviado y las listas sobrevivan a DMARC— **no recibe un commit desde el
> 2024-04-19**, tiene **150 ★** (el más estrellado de los tres hermanos del Trusted Domain Project)
> y **no está archivada**, así que la forja la muestra viva. Al lado: `OpenDKIM` sigue en
> **`2.11.0~beta2`** y `OpenDMARC` en **1.4.2 desde 2021** (*ambos secundarios*).
> **Mientras tanto el estándar se reescribió**: DMARCbis salió el **2026-05-19** como **RFC 9989**
> (deja obsoletos el **RFC 7489** y el **RFC 9091**), con **RFC 9990** y **RFC 9991**, y **eliminó
> `pct`** en favor de un indicador binario `t=`. *El estándar es de mayo de 2026; el código que lo
> ejecuta, de antes.*
>
> **Agentes reales encontrados: 2. Manos de buzón encontradas: 2, y las dos están muertas o
> paradas.** `Mail-0/Zero` (**MIT**, 10.900 ★, push 2026-11-15) y `elie222/inbox-zero`
> (**AGPL-3.0** leída byte a byte en 36.236 B, 13.112 ★) son los únicos agentes de correo con IA
> de peso; el servidor MCP de Gmail más recomendado de los listados,
> `GongRzhe/Gmail-MCP-Server` (**MIT**, 1.173 ★), está **ARCHIVADO** desde el 2025-08-06
> —**decimosexto archivado-pero-recomendado de esta KB**— y su alternativa,
> `MarkusPfundstein/mcp-gsuite` (**MIT**, 492 ★), lleva **19 meses sin un commit** sin estar
> archivada. **La capa tiene infraestructura viva y manos agénticas muertas.**
>
> **La trampa de la semana, y es la biblioteca de envío más usada del mundo.**
> `nodemailer/nodemailer` (**17.717 ★**) trae un `LICENSE` de 935 B que es un **MIT truncado**:
> promete *«subject to the following conditions:»* y **no enumera ninguna condición**. El registro
> resuelve lo que el fichero no puede: `registry.npmjs.org/nodemailer/latest` → **v10.6.1,
> `license: "MIT-0"`**. **Clase de licencia nº 19 de esta KB.** Y en el otro extremo del tamaño,
> `stalwartlabs/stalwart` (**16.280 ★**) **no tiene fichero de licencia en absoluto** —8 rutas
> canónicas, 8 respuestas 404, y ningún campo `license` en su `Cargo.toml`—: su AGPL-3.0 vive en
> **una insignia del README**, que también declara que **multi-tenencia y aprovisionamiento SCIM
> son de la edición Enterprise**.

## 2026-11-24 — vigesimosegundo pase — el límite de la tenencia: una capa entera sin un solo agente dentro

> Tema: **de quién es la respuesta.** Diez términos medidos en cero (o casi) antes de empezar:
> `tenancy` = 0, `BYOK` = 0, `tenant_id` = 0, `row level security` = 0, `Kafka` = 0,
> `nats-io` = 0, `automq` = 0, `redpanda` = 0, `multi-tenant` = 1, `pulsar` = 1 — **sobre 21
> pases previos de esta KB**. La novedad de la semana en esta capa **no es un agente nuevo**:
> es que la capa no tiene agentes. Diez repos verificados el 2026-11-24, **cero son agentes**.
>
> **Lo que sí se mueve esta semana, y es de licencias, no de código:**
> - **`p2-inc/keycloak-orgs` (546 ★) es Elastic License 2.0**, leído byte a byte de su `COPYING`.
>   Su propio README: *«We've changed the license of our core extensions from the AGPL v3 to the
>   Elastic License v2»* — **AGPL-3.0 → ELv2**, sin pasar por permisiva, mientras sigue hablando
>   de *«making its core extensions open source»*. **Octava trampa «recomendado por documentación
>   adyacente al proyecto»** de esta rotación.
> - **`weaviate/weaviate` (17,0k ★) partió su licencia dentro del repo el 26 de agosto de 2026**
>   (fecha leída de `wl/LICENSE-WEAVIATE`): BSD-3-Clause fuera de `wl/`, *all rights reserved* +
>   clave de licencia dentro. GitHub sigue mostrando la insignia **«BSD-3-Clause»** a secas.
>   **Medido, no supuesto:** `wl/` son **29 ficheros** y el límite entre inquilinos **no** está
>   ahí — 84 ficheros con `tenant` en la ruta y 147 con `namespace` están **fuera**, incluido
>   `adapters/handlers/mcp/read/tenants.go`. Lo de pago es **operar** muchos inquilinos
>   (suspender, rebalancear, deduplicar backups, auto-recuperar, expirar credenciales).
> - **`redpanda-data/redpanda` (12,7k ★) tiene tres nombres de licencia y ninguno es permisivo**:
>   `licenses/bsl.md` (BSL 1.1) + `licenses/rcl.md` (Redpanda Community License) en la rama `dev`,
>   y un README que nombra una *«Redpanda Community Edition License»* **cuyo texto no está en el
>   repositorio**. Sin `LICENSE` en la raíz → **sin insignia en GitHub**.
> - **El sustituto permisivo existe y está verificado: `AutoMQ/automq` (10,9k ★, Apache-2.0** leído
>   byte a byte en `LICENSE` **y** `NOTICE`, cero menciones a BSL), API de Kafka sobre S3.
>   `NOTICE`: *Copyright 2023-2025, AutoMQ HK Limited* → **origen APAC verificado por licencia.**
>
> **Incidente de la ventana (fuente secundaria, página no verificable en esta sesión):** se
> reporta que **155 respuestas** del modelo GLM-5.3 en **Cloudflare Workers AI** contenían
> información de *otros* clientes entre el **2026-08-27 y el 2026-09-09**, investigado por
> Knostic. Un episodio atribuido a la API de Claude el 2026-06-05 aparece en una sola fuente y
> **está explícitamente sin confirmar**; se registra como no confirmado, no como hecho.

## 2026-11-24 — vigesimoprimer pase — el límite de la voz: el agente que habla, y la licencia que ningún listado de 2026 menciona

> Tema: **cuando el agente atiende el teléfono.** Veintiocho términos medidos en cero antes de
> empezar (`livekit`, `pipecat`, `asterisk`, `freeswitch`, `jambonz`, `vocode`, `whisper`, `piper`,
> `coqui`, `kokoro`, `silero`, `speech`, `telephony`, `contact centre`, `TTS`, `SIP`, `WebRTC`,
> `diarization`, `barge-in`, `robocall`, `TCPA`…). **Ninguno aparecía tras veinte pases de
> frontera.** Los únicos aciertos de `voice` en los ocho ficheros eran subcadenas de **`invoice`**.
> El canal por el que la mayoría de las empresas atiende a sus clientes no estaba en la KB.

**Las cinco filas reales de agente de voz** (licencia leída byte a byte el 2026-11-24):
[pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) (**BSD-2-Clause**, 17,400 ★ — primera
BSD-2 de esta KB),
[livekit/agents](https://github.com/livekit/agents) (Apache-2.0, 15,300 ★),
[kyutai-labs/unmute](https://github.com/kyutai-labs/unmute) (MIT),
[vocodedev/vocode-core](https://github.com/vocodedev/vocode-core) (MIT, 3,800 ★) y
[openai/openai-realtime-agents](https://github.com/openai/openai-realtime-agents) (MIT).

### El hallazgo de licencia del pase, y es el peor que esta KB ha encontrado *para un integrador*

[TEN-framework/ten-framework](https://github.com/TEN-framework/ten-framework) (11,200 ★) aparece en
al menos tres comparativas de 2026 como «Apache-2.0, open-source voice agent framework», **sin
salvedad**. Su fichero `LICENSE` pesa **2,234 B** y dice «Apache License v2.0 … **with the following
additional conditions**» (© 2025 Agora):

- cláusula **1(i)**: prohíbe alojarlo «on any **End User devices**, including … **mobile terminal
  devices**» → **prohíbe la voz en el móvil**;
- cláusula **1(ii)**: prohíbe desplegarlo de forma que «**allows others to compete** with Agora's
  offerings, **including without limitation enabling any third party to develop or deploy
  Applications**»;
- cláusula **2**: sólo se puede desplegar «**solely for your benefit** and the benefit of your
  **direct** End Users».

Dify, Camunda y Mattermost restringían *revender el producto*. Esta cláusula restringe **el modelo
de negocio de un estudio**: construir un agente de voz *para un cliente* es, en la letra de 1(ii),
habilitar a un tercero. **No es base para trabajo de cliente.** Tier 2, y hay que decirlo en la
semana 0.

### Instrumento nuevo, reutilizable por toda la flota

**El enlace «License» de la barra lateral de GitHub *sin nombre SPDX* es el delator de una licencia
modificada**, y el **tamaño en bytes** es el segundo delator: **Apache-2.0 íntegra pesa ~11,3 kB**.
Medido en el mismo pase: `livekit/agents` → «Apache-2.0 license», 11,356 B (real);
`pipecat-ai/pipecat` → «BSD-2-Clause», 1,300 B (real); `ten-framework` → **«License»** sin tipo,
2,234 B (modificada). Es la **inversa complementaria** de la regla `NOASSERTION` del sexto pase:
allí la ausencia de veredicto escondía licencias *permisivas*; aquí esconde una *restrictiva*. La
ausencia de nombre SPDX **no informa en ninguna dirección** — obliga a leer, y en ambos sentidos.

### Tres trampas de mantenimiento, y las tres son de una especie distinta

| Proyecto | ★ | Lo que muestra GitHub | La realidad leída |
|---|---|---|---|
| [rhasspy/piper](https://github.com/rhasspy/piper) | 11,300 | **«Public archive … archived by the owner on Oct 6, 2025»** | MIT, congelado, y el README apunta al sucesor **[OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl)**, que es **GPL-3.0** |
| [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | 28,100 | **Sin banner de archivado** | El README dice «**As of August 2026, Chatterbox is retired research and is no longer maintained**» |
| [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | 46,300 | **Sin banner y sin puntero a fork** | MPL-2.0; el fork mantenido es [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS) y el original no lo menciona |

**Es el octavo proyecto archivado-pero-estrellado de esta KB, y añade dos especies nuevas al
catálogo.** Hasta ahora el patrón era «archivado y recomendado por su propia documentación». Las dos
nuevas son peores porque **ninguna herramienta automática las detecta**: *retirado sin archivar*
(el campo `archived` es `false`, sólo lo dice el README en prosa) y *huérfano sin puntero* (46,3k
estrellas, empresa desaparecida, cero señal en el repositorio). Y Piper añade un tercer eje que la
KB no tenía: **el sucesor cambió la licencia**. La elección no es «mantenido o no»; es **MIT
archivado o GPL-3.0 mantenido**, y eso es una decisión de contrato, no de ingeniería.

### Una trampa fresca

[fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) no es código abierto: su
**«FISH AUDIO COMMUNITY LICENSE AGREEMENT» v1.0 está fechada el 2026-10-13** (hace seis semanas),
limita el uso comercial a un umbral de ingresos y exige acuerdo escrito aparte para cualquier
*Hosted Service*.

### Lo que el pase *no* pudo medir, y por qué es la mitad del hallazgo

`huggingface.co` está **rechazado por el proxy de egreso** (`connect_rejected`, 403), y
`api.github.com`/`gh api`/`curl https://github.com` están **denegados por el alcance de sesión**.
Funcionan `raw.githubusercontent.com` (leer `LICENSE`), `git ls-remote` (existencia) y `WebFetch`
sobre el HTML de GitHub (estrellas, banner). Consecuencia que hay que escribir, no callar: **la
licencia del código de este pase es de primera mano; la de los *pesos* no lo es.** Y en voz **el
peso es el entregable** — la voz que sale por el teléfono del cliente. Primera vez que esta KB
necesita **dos columnas de licencia en la misma fila**: [kyutai-labs/moshi](https://github.com/kyutai-labs/moshi)
tiene código MIT + Apache-2.0 (ambos ficheros presentes, verificados) y **pesos CC-BY-4.0 según su
README** — atribución obligatoria en el producto del cliente, y **sin concesión de patentes**,
porque CC-BY no es Apache.

## 2026-11-24 — vigésimo pase — el límite del ciclo de vida: la identidad huérfana está en el esquema, no en el descuido

> Tema: **qué pasa con el agente cuando la persona que lo creó se va.** Trece términos
> medidos en cero antes de empezar (`SCIM`, `IGA`, `non-human identity`, `offboarding`,
> `decommission`, `provisioning`, `RPO`, `RTO`, `backup`, `disaster recovery`, `velero`,
> `restic`, `SailPoint`). No era una capa infrarrepresentada: **no estaba**. 24 repos
> verificados hoy, **ninguno es un agente** — quinta vez que el hallazgo es que las filas de
> agente no se mueven.

**Lo que sí pertenece a este archivo: la primera clase `Agent` que esta KB encuentra dentro de
un proveedor de identidad.** `authentik/enterprise/agents/models.py` (licencia **EE**, no MIT)
define al agente como cuenta de servicio con humano padre, token de API, contraseña
deshabilitada y caducidad propia. Y la decisión que hay que tomar en la semana 1 de un
engagement tiene tres valores y un nombre, `ActorPolicyInheritance`, en la parte **MIT**:

- `MIRROR` — defiere al padre en vivo, el agente **nunca excede** al humano; a cambio **acopla**
  los ciclos de vida, que es lo contrario de lo que piden los tenets del NIST.
- `COPY` — instantánea al crear. Falla en **dos direcciones**: el acceso que el humano tiene por
  **grupos no se copia** (infra-aprovisionamiento el día 1) y las asignaciones directas quedan
  **congeladas** (sobre-aprovisionamiento el día 100, cuando al humano ya se le revocó).
- `NONE` — no hereda; todo a mano.

**Y la línea que lo explica todo**, en `authentik/core/models.py`, MIT:
`parent = models.ForeignKey(User, on_delete=models.SET_DEFAULT, default=None, ...)`. Al borrar al
humano, **el vínculo se pone a NULL y el agente sobrevive**. La identidad huérfana está en el
esquema. Es OWASP **NHI1** demostrado en una línea.

**Confirmado en fuente primaria (el repo de OWASP, no un blog):** el árbol de
`OWASP/www-project-non-human-identities-top-10` tiene `2025/docs/1-improper-offboarding.md` …
`10-human-use-of-nhi.md`. **Improper Offboarding es el NHI1**, con *Detectability: Hard*. Y solo
existe el directorio `2025/` (último commit 2026-07-27): **no hay edición 2026**.

**Dos herramientas de inventario, ambas MIT:** el componente `agent-discovery` de
`microsoft/agent-governance-toolkit` (un repo que esta KB tenía desde el pase 8 **sin nombrar
nunca este componente**) y `Defend-AI-Tech-Inc/agent-discover-scanner` (23 estrellas, dormido
desde julio, se autodescribe "industry-standard"). Su README deja la frase que va en la
propuesta: *"you can't govern what you can't see."*

## 2026-11-24 — decimonoveno pase — el límite del sistema heredado: la reachability la decide una API vieja, no la edad del sistema

> Tema: **el sistema de registro que el cliente ya tiene corriendo.** Los dieciocho pases
> anteriores buscaron con vocabulario de cosas nuevas (frameworks, gateways, authz, OSCAL,
> observabilidad, consumo, idioma, documento fiscal, calendario). Ninguno buscó con el vocabulario
> de lo que el cliente **ya opera**. Verificado hoy sobre las 524 direcciones que ya tenía esta KB:
> `cobol`, `jcl`, `abap`, `as400`, `odata`, `idoc`, `zowe`, `abaplint`, `abapgit`, `openrewrite`,
> `tree-sitter` → **cero archivos**. Un agujero de 524 repos de ancho.

**El hallazgo que ordena el pase, medido no opinado.** La capa de acceso agéntico a un estate
heredado existe **solo donde el estate ya exponía una API remota antes de que existieran los
agentes**:

| Estate | API preexistente | Servidores MCP abiertos hallados | Tope de estrellas |
|---|---|---|---|
| SAP ABAP (ECC / S/4HANA) | ADT sobre HTTP | **4**, todos MIT/Apache-2.0 | 215★ |
| IBM i / Db2 for i | Mapepire | **1**, MIT | 30★ |
| IBM Z / z/OS | Zowe REST (z/OSMF) | **1**, EPL-2.0 | 25★ |

Siete filas nuevas en `agents/top.md`, todas con licencia leída y actividad medida el 2026-11-24:

- **`Azure-Samples/Legacy-Modernization-Agents`** — MIT, **234★**, push 2026-11-22. **Renombrado a
  "Project Starforge"** (URL del repo sin cambios). COBOL+copybooks+BMS+JCL → Java Quarkus/Spring o
  C#. Construye el grafo del estate en Neo4j **determinísticamente desde el fuente, sin llamadas al
  modelo**; el modelo solo convierte. Su AST Explorer trata los *parse gaps* como **riesgo de
  verificación**.
- **`mario-andreschak/mcp-abap-abap-adt-api`** — MIT, **215★**, push 2026-09-16.
- **`fr0ster/mcp-abap-adt`** — Apache-2.0, **111★**, push 2026-11-24 (hoy). BTP + on-premise,
  **CRUD completo**, JWT/XSUAA.
- **`marianfoo/abap-mcp-server`** — Apache-2.0, **99★**, push 2026-11-20.
- **`abap-ai/mcp`** — MIT, **88★**, push 2026-07-19. SDK para escribir el servidor MCP **dentro**
  de ABAP: la única fila que no exige un proceso fuera del sistema SAP.
- **`Strom-Capital/mcp-server-db2i`** — MIT, **30★**, push 2026-11-23. **Solo lectura**, login con
  el usuario IBM i de cada persona, allowlist de bibliotecas, enmascarado de columnas.
- **`zowe/zowe-mcp`** — **EPL-2.0**, **25★**, push 2026-11-24. El único del lado z/OS.

**Ceros medidos (no silencios).** `cobol modernization AI agent` = **un** proyecto con tracción y
una cola de POCs de ≤8★; `jcl parser mainframe` = 1★ y 1★; `rpgle language server` = **0**;
`natural adabas software ag parser` = **0**; `smojol` = **0** con este instrumento;
`cobol modernizacion legado` = **0**, `cobol analisis banco espanol` = **0**,
`mainframe modernizacao cobol` = 3 repos **todos de 0★ y sin licencia**.

**Trampa nueva de clase propia: el cluster de forks que gana al upstream en el buscador.** La
búsqueda web de "COBOL to Java AI agent" devuelve **seis** repos con el mismo README por encima del
original (`gkaleta/`, `shinya-ambient/`, `aplusdepseudo/`, `vjrithwik/`, `josh202310/`,
`renehonig/Legacy-Modernization-Agents`). Detector reutilizable: `search/repositories` **excluye
forks por defecto**, así que resolver con `git ls-remote` y **no** aparecer en una consulta `repo:`
prueba que es un fork.

**Lo que esto cambia para una propuesta.** La capa determinística de mainframe está madura y es
Apache-2.0/EPL-2.0; la capa agéntica encima está **vacía salvo un sample de Microsoft de 234★**. El
primer entregable vendible no es la conversión: es el **inventario y la extracción de reglas de
negocio** construidos sin modelo, que es exactamente lo que ISG reporta que ya compra el sector
público de EE. UU. (ver `intel/market.md`).

## 2026-11-24 — decimoctavo pase — el límite del calendario: el instante lo calcula una cadena de cinco eslabones, y en 2026 uno mintió a propósito

> Tema: **cuándo vence algo, en la hora de quién y en los días laborables de quién.** Los diecisiete
> pases anteriores cubrieron ocho límites —lectura, escritura, procedencia, contención, borrado,
> accesibilidad, pesos, idioma—, el consumo y el documento fiscal. El pase diecisiete encontró
> **plazos** (India: **30 días** al IRP; las fechas de KSeF; los catálogos CFDI 2026). Este pase midió
> si la KB podía **calcularlos** y la respuesta fue no. Medido antes de buscar, sobre los nueve
> archivos: `tzdata` **0** · `IANA` **0** · `ISO 8601` **0** · `calendario` **0** · `día hábil` **0** ·
> `business day` **0** · `business hours` **0** · `festivo` **0** · `cron` **0** · `RFC 5545` **0** ·
> `rrule` **0** · `CalDAV` **0** · `day count` **0** · `30/360` **0** · `holiday` **1** · `DST` **1**.
> **La KB tenía los vencimientos y no tenía el calendario con el que se cuentan.**

**Nuevo en la capa de agentes (1 fila real, y el cero se publica igual):**

- **`modelcontextprotocol/servers` → `src/time`** (`mcp-server-time`) — **MIT**, declarada en
  `pyproject.toml` como `license = { text = "MIT" }` (leído por bytes), versión **`2026.11.18`**
  —seis días— y `mcp>=2.3,<3`. Tres herramientas: `get_current_time`, `convert_time` y
  **`get_time_ago`**. Es el **único** elemento con forma de agente en toda la capa, y es un servidor
  de referencia, no un producto.

**Las dos frases de su README que deciden una integración, citadas:** «*The offset is elapsed time,
counted back from the current instant, so across a daylight-saving change "a day ago" is exactly 24
hours ago and its wall-clock reading can differ from now by an hour*» —**«hace un día» son 24 horas,
no «ayer a esta hora»**, y el servidor lo documenta porque son cosas distintas— y «*A timezone name
… must be an exact IANA key, case included: `Europe/Warsaw` is accepted and `europe/warsaw` is
rejected on every platform, including macOS, whose case-insensitive filesystem would otherwise
resolve it*». **Un LLM que normaliza a minúsculas el nombre de la zona recibe un error**, y una
implementación ingenua en macOS lo habría aceptado en silencio.

**EL HALLAZGO DEL PASE, LEÍDO EN EL `NEWS` DE `eggert/tz` (266 065 B, el repositorio aguas arriba del
propio tzdb): LA BASE DE DATOS HORARIA ENVIÓ A PROPÓSITO DATOS QUE CONTRADICEN LA LEY.** Cuatro
jurisdicciones canadienses fijaron su reloj de forma permanente en 2026 y en los cuatro casos tzdb
**modeló la transición el 2026-11-01 a las 02:00 en lugar de la fecha legal**: Columbia Británica
(legal **2026-03-09**, release **2026b**), Alberta (legal **2026-06-18**, **2026c**), Territorios del
Noroeste (legal **2026-08-21**, **2026d**, solo `America/Inuvik`) y Manitoba (legal **2026-10-31**,
**2026e**). El motivo está escrito: «*This temporary hack works around limitations in Unicode CLDR
and ICU*» —CLDR **48** (2025-10-29), **48.1** (2026-01-08), **48.2.1** (2026-07-08), **48.2.2**
(2026-09-21) e ICU **78** (2025-10-30), **78.2**, **78.3** (2026-03-17)—. **El dato autoritativo se
dobló para acomodar a un consumidor aguas abajo.**

**Y el parche se rompió a sí mismo.** La nota `NOTE FOR 2026 TEMPORARY HACK FOR CLDR AND CANADA` dice
que el apaño «*causes zic in tzcode **2023d through 2026a**, in the default **slim** mode, to generate
a TZif file that does not conform to Internet RFC 9636 §3.3*», y que ese archivo «*causes some TZif
readers, **including tzcode itself**, to ignore America/Vancouver's 2026-11-01 02:00 transition from
PDT (tm_isdst=1) to MST (tm_isdst=0)*». El remedio documentado es **`zic -b fat`**. Los mismos apaños
esquivan además un fallo de `libstdc++ std::chrono` en **GCC 14.1-14.4, 15.1-15.2 y 16.1** (**GCC bug
124851**), corregido en **GCC 16.2**.

**Límite del daño, declarado por los propios mantenedores y por eso citable ante un cliente:** «*It
does not affect UT offsets, and affects abbreviations and tm_isdst flags only*». **Un agente que solo
hace aritmética de instantes está a salvo; uno que muestra la abreviatura o ramifica sobre `isdst` no.**

**El apaño ya se está retirando** y la condición es una versión: el bloque `Unreleased` restituye las
fechas legales porque **CLDR 49 (2026-10-22)** lo corrigió, y añade que «*users need CLDR 49+ anyway
for timestamps starting on 11-01*». **El suelo de dependencia tiene un mes.**

**Cuatro aciertos de calendario civil de 2026, todos de fuente primaria y fechados:** **2026f**
(2026-10-27) — **Cuba no retrasa el reloj el 2026-11-01 y se queda en -04 hasta el 2027-11-07**— y,
en la misma release, **se acabaron los segundos intercalares**: «*No more leap seconds, and leap
second tables no longer expire*», `zic` ignora las líneas `Expires` y `localtime.c` baja de 49 a 27.
**2026c** — **Marruecos a +00 permanente el 2026-09-20**. **2026a** (2026-03-01) — Moldavia usa
horarios de transición de la UE desde 2022. **Unreleased** — **Groenlandia retrasa dos horas el
2027-10-31** para pasar de -02/-01 a -03/-02.

**Corrección de método, y es una enseñanza reutilizable por toda la flota.** El resumen de búsqueda
atribuyó a la release **2026c** el fin del horario de verano en **Samoa** y el cambio de Jordania.
Comprobado contra el archivo primario con `awk`, ambos son de la release **2021b (2021-09-24)**:
**cinco años de error de atribución**. Paraguay (-03 permanente) es de **2025a** e Irán (sin DST
desde 2022) de **2022b**. **Un resumen de búsqueda sabe los hechos y no sabe las versiones, y en esta
capa la versión *es* el hecho.**

## 2026-11-24 — decimoséptimo pase — el límite del documento fiscal: el agente no puede ser el emisor

> Tema: **lo que el agente puede emitir en nombre del Estado.** Ocho límites anteriores los decidía
> quien construye el sistema; este lo decide una autoridad tributaria. Medido antes de buscar, sobre
> los nueve archivos y en los dos idiomas: `Peppol` **0** · `AS4` **0** · `EN 16931` **0** ·
> `Factur-X` **0** · `ZUGFeRD` **0** · `Schematron` **0** · `CFDI` **0** · `NF-e` **0** ·
> `Verifactu` **0** · `KSeF` **0** · `FatturaPA` **0** · `ViDA` **0** · `SAF-T` **0** · `X12` **0**.
> **No fue cero limpio** y el residuo define el hueco: `facturacion` **25** y `e-invoic` **5**
> estaban desde el pase once — la KB tenía los **módulos de localización fiscal** de LATAM y no tenía
> **ni el formato, ni el validador, ni el transporte, ni el modelo de autorización**.

**Nuevo en la capa de agentes (4 filas, todas verificadas 2026-11-24):**

- **`techtemplemy/mcp-myinvois`** — **WTFPL**, **3★**, push 2026-09-05. Servidor **MCP** con
  ficheros `SKILL.md` para el régimen e-Invoice de Malasia (LHDN), *sandbox* por defecto y aviso
  explícito de no oficialidad. **Clase de licencia nº 15 de esta KB y la más problemática hasta la
  fecha**: permisiva en intención, **sin renuncia de garantía ni concesión de patentes**, no
  certificada por OSI. Se registra como **documentación ejecutable del flujo**, no como dependencia.
- **`giansalex/lycet`** — **MIT**, **106★**, push 2026-11-10. API REST sobre Greenter (SUNAT 🇵🇪):
  la manera de dar al agente **una herramienta fiscal determinista** en vez de una librería.
- **`einvoice-validator/einvoice-validator`** — **código MIT**, binario
  `MIT AND EUPL-1.2 AND LicenseRef-OASIS… AND LicenseRef-UN-CEFACT… AND W3C-19980720`, **1★**,
  push 2026-11-23. La **puerta de validación determinista** que el agente invoca. **Sin superficie
  MCP** (medido: 0 coincidencias de `mcp` en todo el repo) — se llama como proceso.
- **`invoice-x/invoice2data`** — **MIT**, **2 254★**, push **2026-11-24**. Extracción por plantillas,
  la capa anterior al documento estructurado.

**El cero que vale más que las cuatro filas.** No apareció **ningún agente open source específico de
cuentas por pagar o facturación electrónica**. Esa casilla es comercial (Basware InvoiceAI y su
*Supplier Agent* de feb-2026, Coupa↔Rossum may-2026, Tipalti, Stampli, Vic.ai, AppZen, Ramp).
⚠️ *Secundario: snippets, no verificado en primario.* **Lo abierto de este plano son las primitivas
de cumplimiento; el agente es la parte que se construye.**

**La restricción de diseño del plano, y contradice el reflejo habitual de los agentes.** El agente
**no puede ser el emisor**: MyInvois (*guideline* v4.8, ago-2026) exige firma digital del emisor o
de su proveedor acreditado; India impone **30 días** de ventana de reporte al IRP para
AATO ≥ ₹10 crore —de modo que **encolar y reintentar puede invalidar el documento para siempre**—;
y en los regímenes de **autorización previa** de LATAM un reintento **no es idempotente**: puede
crear un **segundo documento fiscal**. Idempotencia a nivel de **serie y número de documento**,
nunca a nivel de HTTP. ⚠️ *Las tres obligaciones, de fuente secundaria.*

**Hallazgo probado byte a byte, y es el del pase.** Los dos conjuntos **oficiales** de artefactos
EN 16931 (CEN/TC 434, versión **1.3.17**) **no validan igual**: `BR-CO-17` usa `<` en UBL y `<=` en
CII —una factura desviada **exactamente 1,00** pasa en CII y falla en UBL— y `BR-S-08` tiene
**tolerancia ±1** en UBL frente a **igualdad estricta** en CII. Una conversión UBL↔CII fiel **puede
invertir la validez sin tocar un número**. Detalle en `intel/trends.md` (tendencia 34).


## 2026-11-24 — sixteenth pass — the language boundary: three agent rows, and a metric that inverts

> Theme: **what the agent *says*, in which language, and who approved the wording.** Measured before
> searching, across all nine files and both of the KB's languages: **28 of 30 terms at a clean zero**
> — `weblate` 0 · `pontoon` 0 · `tolgee` 0 · `messageformat` 0 · `glossary` 0 · `terminolog` 0 ·
> `XLIFF` 0 · `sacrebleu` 0 · `COMET` 0 · `fasttext` 0 · `IndicTrans` 0 · `Bill 96` 0 ·
> `Eighth Schedule` 0. The two non-zero hits are the exact shape of the blind spot: `lingua` **1**
> (the *description* of a sovereign base model the KB already held) and `DPDP` **10** — India's
> statute was in this KB as a **privacy** instrument, with its **§5(3) language duty absent**. The
> KB had read the law and kept only the half that matched the pass it was running.

**New in the agent layer this week (3 rows, all verified 2026-11-24):**

- **`lingodotdev/lingo.dev`** — **Apache-2.0**, **5,397★**, push **2026-11-20**. Localisation
  engineering agent: extracts strings, translates, opens the PR. Config takes **your own model**
  (`model: "anthropic/claude-sonnet-4.5"`), so the translating step is BYO-key — the one row here
  that fits a client CI pipeline. Licence lives in **`LICENSE.md`**; the root `readme.md` is a
  **22-byte pointer file**, so a naive README fetch returns nothing.
- **`andrewyng/translation-agent`** — **MIT**, **5,817★**, push **2024-08-04**. The reflection loop:
  translate → self-critique → apply critique. **Two years stale — a pattern to copy, not a
  dependency to install.**
- **`SakuraLLM/SakuraLLM`** — **GPL-3.0**, **4,865★**, push 2026-07-23. APAC-origin JP→ZH
  translation LLM. **Recorded, not recommended**: copyleft, and the domain is light novels.

**Three rows, not five, and that is the finding.** This is the **fourth boundary in this KB that
turns out to be a component layer rather than an agent layer** (after containment, erasure and
consumption). The work here is done by a TMS, a message format, an engine, an evaluator and a
language detector — none of them agents. They are in `repos/foundations.md`; padding this file with
them would have produced five unusable rows.

**The strongest agentic result in the layer has no repository.** **AIDAterm** (ACL 2026, Industry
Track) is a four-agent pipeline — Analysis → Translation → Post-editing → Review — reporting
**99.4% terminology accuracy on WMT25**, which its authors say beat **all 20 submitted systems**.
No repo surfaced, so it is recorded as a **reproducible design** (Receta 30), not an inventory row.

**The sentence that should change an acceptance criterion**, from `translation-agent`'s own README:
translations its **human raters preferred** scored **lower on BLEU**. So BLEU can invert on exactly
the agentic pipelines this KB recommends — an SOW with "BLEU ≥ X" can reject the better system.
Rank with **COMET**/reference-free QE; keep sacreBLEU as a regression tripwire only. The benchmark
named in that sentence, **FLORES**, is **archived since 2023-11-20** with 770★.

**Trap carried over from the seventh pass, repeated exactly.** **Tolgee** was described by an
aggregator this pass as *"self-hosting is fully open-source"*. Its root `LICENSE` is a multi-licence
declaration: everything under **`ee/`** is **"Tolgee EE License version 1" — non-commercial only**,
no hosted service, no circumventing the licence key. The **onyx pattern**, second occurrence.


## 2026-11-24 — fifteenth pass — el límite del consumo: tres agentes reales y un cero medido

> Tema: **el límite del consumo** — lo que el agente **gasta** y lo que hay que **declarar** sobre
> ese gasto. Medido antes de buscar, sobre los nueve archivos y **en los dos idiomas de la KB**:
> `carbon` 0 · `kWh` 0 · `emision/emisión` 0 · `CSRD` 0 · `ESRS` 0 · `codecarbon` 0 · `kepler` 0 ·
> `consumo` 0 · `ambiental` 0 · `eficiencia energética` 0. Cero limpio en los nueve.
> Contraste que prueba que la capa es nueva y no un sinónimo: `FinOps`, `metering`, `OpenCost` y
> `SPIFFE` **ya estaban**. FinOps mide dinero; esta capa mide julios, y el obligado a declararlos no
> es el CFO.

**Nuevo esta semana en la capa de agentes (3 repos, verificados hoy 2026-11-24):**

- **`mlco2/agentic-footprint`** — MIT, **8★**, push **2026-11-23** (un día antes de este pase).
  Rust. De la organización que mantiene CodeCarbon (1951★, MIT). Huella específica de flujos
  agénticos: el único de los tres con una organización seria detrás.
- **`VeiledTee/agent-energy-profiler`** — MIT, **0★**, push **2026-10-24**. Python; perfila energía
  **por operación** en un flujo multi-paso y **separa explícitamente lo medido de lo estimado**, que
  es la distinción que hace auditable el número.
- **`Enterprise-DNA-OS/carbon-accounting-for-claude-code`** — MIT, **0★**, push **2026-10-18**.
  Contabilidad de carbono de sesiones de agente de código sobre Postgres.

**Se publican con 0★ a propósito.** La alternativa honesta era una sección vacía, y el hueco *es* el
hallazgo: **la atribución de consumo por tarea de agente no tiene producto maduro.** Un *prompt* se
expande en N llamadas al modelo, M invocaciones de herramienta y reintentos; ninguna sonda madura
(Kepler, Scaphandre, CodeCarbon, Zeus) sabe sumar eso a una unidad de negocio. La respuesta de hoy
es composición, no producto: `compose/patterns.md` **Receta 28**.

**Archivado-pero-recomendado, caso nº 11:** `Breakend/experiment-impact-tracker` — MIT, 293★,
**`archived=true`**, último push **2024-01-30**, y sigue en listados de herramientas de huella de ML.
Los once casos de esta KB llegaron por documentación adyacente al proyecto, nunca por el repo.

**Sin licencia, que no es lo mismo que archivado:** `ml-energy/leaderboard` — **`NONE`**, 14★, push
2026-09-23 — mientras su propio motor `ml-energy/zeus` es **Apache-2.0** (390★). La licencia no se
hereda dentro de una organización, ni hacia arriba ni hacia abajo.

**Ruta que los roundups citan y no existe:** `lfwa/carbontracker`. El proyecto real es
**`saintslab/carbontracker`** (MIT, 489★, push 2026-11-05). La llamada por lotes a
`gh api search/repositories` **descarta en silencio** un `repo:` inválido si quedan válidos — 14
pedidos, 13 devueltos — así que el descarte silencioso **es** la señal de que una ruta desapareció.

## 2026-11-24 — fourteenth pass — three agents in a layer with a measured zero, and the engine under all of them

> Theme: **the accessibility boundary** — whether the agent's own interface can be used by the
> people the client is legally obliged to serve, and whether an agent can test that. Measured
> before searching, across all nine files: `wcag` 0, `accessib` 0, `a11y` 0, `EN 301 549` 0,
> `VPAT` 0, `axe-core` 0. A clean zero in every file.

**New this week in the agent layer (3 repos, all verified today):**

- **`JustasMonkev/mcp-accessibility-scanner`** — MIT (byte-read), 59★, npm `5.0.1` published
  **2026-11-16** (eight days before this pass), `axe-core` 4.14.0 + `playwright` 1.65.1. WCAG
  2.0/2.1/2.2 at A/AA/AAA, multi-page crawl, keyboard-navigation checks, JSON reports, plus browser
  automation (click/hover/drag off accessibility snapshots, console and network capture).
  **The one to put in a client pipeline.**
- **`priyankark/a11y-mcp`** — **MPL-2.0** (byte-read *and* npm SPDX), 53★, npm `1.1.1` 2026-10-26.
  Audit → fix → re-audit loop. The **only** one of the three that publishes to npm **with
  provenance**, runs release-policy and real-Chrome smoke tests in CI, and has weekly Dependabot.
- **`ronantakizawa/a11ymcp`** (npm `a11y-mcp-server`) — MIT, **97★ — the most-starred**, and the
  one to avoid: npm `1.1.0` last published **2026-03-01**, and it pins **`puppeteer` 13.5.0, which
  npm dates to 2022-03-07**, against a current 25.18.1 of 2026-11-17.

**The measurement that matters more than the three rows.** Star rank is the exact inverse of
maintenance rank here: 97★ stalest, 59★ freshest, 53★ the only one with supply-chain hygiene. This
is the **third** measured instance in this KB of trend 11 ("star count has decoupled from
enterprise suitability"), and the first where the inversion is perfect across a whole category.

**The licence finding.** Every tool in this layer except IBM's is a wrapper around
`dequelabs/axe-core`, which is **MPL-2.0** — proved by reading `package.json` in each repository:
Microsoft's MIT tool, Google's Apache-2.0 tool and all three MCP servers carry it.
`IBMa/equal-access` (Apache-2.0, 788★) declares **zero** axe dependencies and ships its own engine.
So the permissive badge in this layer is the *wrapper's* badge; MPL-2.0 is file-level copyleft,
which is deliverable but belongs in the client's OSS review and in the AI-BOM.

**A dated licence-tightening instance, from the project's own LICENSE file.** `ryersondmp/sa11y`
states in `LICENSE.md`: released under **GPL-2.0**, and "previous versions of Sa11y (v2.0 and
below) were released under the MIT license." That is trend 7 ("licences are quietly tightening")
with the evidence inside the repository rather than in a blog post.

**Two repositories that look like rows and are not.** `w3c/wcag` is under the **W3C Document
Licence** and `act-rules/act-rules.github.io` under a **W3C Community Contributor License
Agreement** — neither is a software licence, so neither is something to "build on". They are
reference corpora; cite them, do not vendor them.

**Instruments proved or re-proved this pass** (useful to the whole rotation, not just enterprise):
`api.github.com` 403, `img.shields.io` 403, `repos.ecosyste.ms` 403, curl on github.com HTML 403 —
but **WebFetch reads github.com HTML fine** (stars, description, archived banner), and
`registry.npmjs.org/<pkg>` returns the SPDX licence of the latest version plus a **per-version
publish date**, which is how a pinned dependency gets dated and staleness gets measured without the
GitHub API. `raw.githubusercontent.com/<repo>/HEAD/LICENSE` returns licence **text** — stronger
than any badge — and `/HEAD/package.json` exposes the dependency chain.

## 2026-11-24 — thirteenth pass — the layer with no agents in it, and a licence that takes your weights

> Theme: **the erasure boundary** — what the agent must *forget*. Measured before searching: across
> 10,355 lines and 355 repository addresses, `erasure`, `retention`, `unlearn`, `DSAR` and
> `Article 17` returned **zero files**, and so did the Spanish forms (`borrado`, `supresión`,
> `retención`, `conservación`). `GDPR` appeared **twice**, both in passing. The gap survived its own
> audit in both of this KB's languages, which is the only reason it is reported as a gap.

### The news is a zero, and it is measured

```
gh api search/repositories  q='DSAR agent stars:>50'                      → 0
gh api search/repositories  q='GDPR erasure agent stars:>50'              → 0
gh api search/repositories  q='data subject request automation stars:>50' → 0
gh api search/repositories  q='privacy request agent LLM stars:>50'       → 1
```

**There is no agent for this layer**, and the one hit is a proxy. Second layer in six passes with
no agents in it — the first was the entitlement boundary. The pattern: *the layers a client's legal
and security functions care about most have the least open-source product in them.*

### The one new row

| Agent/component | Licence (byte-read) | Stars | Push | Note |
|---|---|---|---|---|
| [crp4222/PrivAiTe](https://github.com/crp4222/PrivAiTe) | **BSD-3-Clause** | 70 | 2026-11-22 | PII redaction proxy for LLM APIs **and agent CLIs** — scrubs **tool-call arguments**, then restores on reply. Sits exactly where Tier 0 of `agents/top.md` has no control. Created 2026-05-07, single-maintainer: a **pattern to adopt**, not a vendor |

### The archival that matters more than any new row

`ethyca/fides` (Apache-2.0, 483★) — the project every 2026 roundup names as the open-source DSAR
engine — is **archived**, last push 2026-08-06, along with `fidesops`, `fidesdemo`, `fideslib`,
`fides-CICD-Quickstart` and `fides-stats`. The only actively developed repositories in that
organisation are three mobile consent SDKs that **declare no licence**. First archival + **licence
regression** in one namespace that this KB has recorded. `fides-helm` is still maintained — **the
chart outlived the product**, which is a new way to misread a layer's health.

### A false finding this pass caught on itself

`repo:microsoft/presidio` is unsearchable (**422**) and `grep -ril presidio` matches **seven
files** — which looks exactly like a KB citing a dead owner. It is not: the **fourth pass already
caught the move** and rewrote every citation; the grep matched the **new** path. **Grep the old
owner path, never the bare project name.** Also: `raw.githubusercontent.com/microsoft/presidio/...`
still returns **200** via redirect, so **no liveness check can detect a rename** — only the search
API can, by refusing the path.

### Licence class nº 12 — and it reaches the weights

[`vec2text/vec2text`](https://github.com/vec2text/vec2text) (1,150★) reports `NOASSERTION`. Its
`LICENSE` is **SOM-1.0**, whose §3(A) requires anyone who uses the tool *"to create inferences with
a Model, whether or not you make the Model available to others"* to publish that model's **weights**.
The twelfth pass found the operative clause **outside** the licence (in an AUP); this one found it
**inside a tool's licence, reaching an asset the tool does not contain**. Use
[`jina-ai/embedding-inversion-demo`](https://github.com/jina-ai/embedding-inversion-demo)
(Apache-2.0) instead.

Full tables in `repos/foundations.md`; trends 29–30 in `intel/trends.md`; the builds are Recetas 25
and 26.

## 2026-11-24 — twelfth pass — the licence of the model the agent runs on

> Theme: **the weights boundary**. This KB holds 338 repository addresses and an eleven-class licence
> taxonomy, all of it built by reading `LICENSE` files in code repositories. This pass pointed that
> apparatus at the one artefact it had never been pointed at — **the model weights the agent
> actually runs on** — and found that the file every scanner reads is the wrong file.
>
> There is no new agent in this section. The news is that **the licence posture of every agent in
> `agents/top.md` is incomplete**, because an agent's MIT licence says nothing about the weights it
> loads. Full analysis in `intel/trends.md` trends 27–28; the gate to build is Receta 23.

### The measurement, in one block

```
grep -c 'European Union'  models/llama4/LICENSE        → 0
grep -c 'European Union'  models/llama3_3/LICENSE      → 0
grep -c 'European Union'  models/llama3_2/LICENSE      → 0
grep -c 'European Union'  models/llama3_1/LICENSE      → 0
grep -c 'European Union'  models/llama4/USE_POLICY.md  → 1   ← the clause lives here
```

`models/llama4/USE_POLICY.md:71`, read from Meta's own repository on 2026-11-24, withdraws the
**Section 1(a) rights** for multimodal Llama 4 from *"an individual domiciled in, or a company with a
principal place of business in, the European Union"*, while exempting **end users** of a product
incorporating such a model. **A document that is not the licence modifies the licence grant, and no
licence scanner reads it.**

### What moved this week in the weights layer

| What | Licence | Verified how, 2026-11-24 | Why it is this week's news |
|---|---|---|---|
| **OpenMDW-1.1** (Linux Foundation) | Permissive in substance; **not OSI-approved, no SPDX ID** | Canonical text `OpenMDW/OpenMDW` → `1.1/LICENSE.OpenMDW-1.1`, **2,619 bytes** | **An eleventh licence class, and the first written for weights rather than code.** One grant over model + data + docs + code, adding **database and trade-secret** rights; **outputs explicitly unrestricted**. OSI review still open at 2026-08-29 over termination reaching copyright claims |
| **NVIDIA Cosmos ships under it** | OpenMDW-1.1 | `NVIDIA/Cosmos` → `LICENSE`, **2,619 bytes — byte-identical to canonical** | First major adoption **confirmed from the vendor's own repository**, not a press release. By contrast `NVIDIA-NeMo/Nemotron` → `LICENSE` is **Apache-2.0** — the code, not the weights |
| **Latam-GPT** (CENIA, Chile), launched **2026-02-10** | **Llama 3.1 Community License** (secondary-sourced) | Published as `latam-gpt/Llama-3.1-70B-LatamGPT-SFT-1.0`; model card on a host this session cannot reach | **LATAM's sovereignty flagship is a Llama 3.1 70B derivative** and inherits Meta's AUP, naming obligation and 700M-MAU clause. The sovereignty is in the data and the language, **not in the licence** |
| **SEA-LION** (AI Singapore) | **Varies by base model** | `aisingapore/sealion` → `README.md:88` | The project's own README says MIT *"as much as possible… may be bound by the Llama3 License"*, while its arXiv paper (2504.05747) claims *"fully open MIT"*. **Paper and artefact disagree; the README sides with the artefact** |
| **Salamandra** (Barcelona Supercomputing Center) | **Apache-2.0** | `langtech-bsc/salamandra` → `LICENSE`, **11,357 bytes** | **EMEA's cleanest sovereign base model** — no AUP, no download gate, no inherited base licence. The one to put in front of a European client this week |
| **Qwen3** | **Apache-2.0** | `QwenLM/Qwen3` → `README.md:397`, with **no `LICENSE` file at `main` or `master`** | The most permissive frontier-class family verified this pass, and a **false negative** for any scanner: the repo looks unlicensed while the weights are Apache-2.0 |

### The licence trap of the week, and it is in the tooling

`trailofbits/fickling` — the best-known pickle-security tool — is **LGPL** (`master/LICENSE`, 7,652
bytes), not permissive. Its peer `mmaitre314/picklescan` is **MIT** (1,072 bytes). **Two tools, one
job, different licence classes.** Ship the MIT one; keep the LGPL one as a standalone CI binary.

### Declared gap for this section

`api.github.com` returns **403 for every repository outside this session's scope**, so **no star
counts or push dates appear in this pass's rows**. `huggingface.co` and `ai.google.dev` **do not
resolve from this session**, which is why two weights licences above are marked secondary-sourced and
**Gemma's is recorded as unresolved rather than guessed**. Absence of a number here means the
measurement was refused, not that the project is small.

## 2026-11-24 — eleventh pass — the agent layer on a forge nobody had searched

> Theme: **the instrument**. Passes 7 to 10 each measured a boundary of the agent — what it may
> read, change, prove and reach. This pass measured the **KB itself** and found that all 314 of its
> repository addresses sat on a single forge. The trending news is therefore not a new agent: it is
> six permissive agent components that existed all along, on `gitlab.com`, and were never seen.
> Full tables in `repos/foundations.md` and `agents/top.md`; the build is Receta 21.

### The measurement that produced this section

```
314 distinct github.com addresses in this KB · 0 on gitlab.com, sourceforge.net,
codeberg.org, bitbucket.org, git.sr.ht, gitee.com or huggingface.co
```

Nine alternative forges were then probed. **Eight refused at the network layer**
(`curl (56) CONNECT tunnel failed, response 403`), including `gitee.com` — the dominant APAC forge —
and `gitlab.opencode.de`, the German public-sector forge. One, `gitlab.com`, answered its API
unauthenticated. So the zero has two different causes, and only one of them was a research failure.

### `gitlab-org/orbit/knowledge-graph` — the week's most interesting agent product, and it is not open source

| Property | Value (verified 2026-11-24) |
|---|---|
| Repo | [gitlab-org/orbit/knowledge-graph](https://gitlab.com/gitlab-org/orbit/knowledge-graph) |
| Self-description | **"Software lifecycle context graph for AI agents"** |
| Licence reported by API | `other` |
| **Licence in the repository** | **GitLab Enterprise Edition licence** (byte-read from `LICENSE.md`) |
| Stars / last activity | 58 / **2026-11-24** |
| Maturity | `v1.9.1`, own Helm charts, release badge, `"private": true` in `package.json` |

Production use *"may only be used in production, if you … have a valid GitLab Enterprise Edition
subscription for the correct number of user seats."* Within the same `gitlab-org` namespace, GitLab
CE is **MIT** and this is not — **the namespace is not the licence**, and its community fork inherits
the EE terms rather than escaping them.

**The positioning sentence:** the proprietary option has the best marketing line in the category;
the four permissive options for the same job — OpenMetadata, DataHub, Unity Catalog, OpenLineage —
are already in this KB and are all Apache-2.0.

### New rows, and all six are MIT

| Repo | Licence | Stars | Last activity | One line |
|---|---|---|---|---|
| [fforster/gitlab-mcp](https://gitlab.com/fforster/gitlab-mcp) | MIT | **85** | 2026-11-24 | MCP server for GitLab — most-starred permissive agent component found off GitHub |
| [nagyv/gitlab-opencode](https://gitlab.com/nagyv/gitlab-opencode) | MIT | 59 | 2026-09-17 | Any LLM in GitLab CI with explicit **tool permissions** |
| [lx-industries/rmcp-openapi](https://gitlab.com/lx-industries/rmcp-openapi) | MIT | 13 | 2026-11-24 | **OpenAPI endpoints → MCP tools** on the official Rust SDK |
| [lx-industries/rmcp-actix-web](https://gitlab.com/lx-industries/rmcp-actix-web) | MIT | 6 | 2026-11-23 | `actix-web` transport for the same SDK |
| [lx-industries/openblob](https://gitlab.com/lx-industries/openblob) | MIT | 4 | 2026-11-24 | *"Distributed agentic workloads, no one in charge, everything under control"* |
| [gitlab-org/ai-engineering/agent-foundations/agentic-productivity](https://gitlab.com/gitlab-org/ai-engineering/agent-foundations/agentic-productivity) | MIT | 6 | 2026-10-01 | GitLab's own *"agentic configs, skills, agents and workflows"* |

**And one refusal that matters:** [gitlab-org/ai/lazy-mcp](https://gitlab.com/gitlab-org/ai/lazy-mcp)
(20★, 2026-11-08) has **no licence file in its root** — verified by listing the tree, not by trusting
an empty API field. GitLab Inc.'s own MCP project is not proposable.

### Why the gap lasted ten passes — a vocabulary collision measured on a second forge

Searching `gitlab.com` for **`agent`** returns, in star order, a browser user-agent switcher, a
Kubernetes cluster agent, `fetchmail`, a network telemetry agent and a VPN client. On this forge the
word still carries its **pre-LLM meaning**. The sweep that worked searched the **domain** — `erp`,
`crm`, `facturacion`, `mcp` — not the technology. `mcp` worked precisely because it is a new word
with nothing to collide with.

### The sixth consecutive pass in which no agent row changed — and that is now the finding

For the sixth pass running the shortlist above did not move. What moved this pass is the KB's
ability to say **why** it believes the shortlist is complete, and to name the edge of that belief:
one forge measured, one reachable, seven refused and therefore **unmeasured rather than empty**.

## 2026-11-24 — tenth pass — a guardrail that runs inside the agent's own hook loop

> Theme: **containment** — what the agent may *reach*, and what stops it. For the **fifth
> consecutive pass no agent row changed**, and for the fifth consecutive pass the news is one layer
> below the agent. What belongs *here* is the one component found this pass that is not beside the
> agent but **inside it**: it runs on the agent's own hook API and answers every tool call before it
> executes. Full tables in `repos/foundations.md`; the build is Receta 20.

### `falcosecurity/prempti` — Falco moved into the agent's tool-call lifecycle

| Property | Value (verified 2026-11-24) |
|---|---|
| Repo | [falcosecurity/prempti](https://github.com/falcosecurity/prempti) |
| Licence | Apache-2.0 (byte-read from `LICENSE`) |
| Stars | **234** |
| Last push | **2026-09-21** — roughly two months idle |
| Status | **"Experimental Preview"**, stated in its own README |
| Owner | `falcosecurity` — the **CNCF-graduated** Falco project's own organisation, not a vendor fork |

**How it works, and why the mechanism is the interesting part:** a hook fires **before** each tool
call; the interceptor passes the event over a **Unix socket** to a broker embedded in a **Falco
plugin**; Falco's rule engine evaluates it and returns **allow / deny / ask**; the interceptor
delivers that verdict back to the agent. Default mode is `guardrails` (verdicts enforced);
`monitor` mode observes and logs only. Supported agents: **Claude Code** (Linux/macOS/Windows) and
**Codex** (experimental, Linux only).

**This is the first component in this KB that enforces policy at the agent's decision point rather
than at a network, API or admission boundary.** Everything else the KB holds sits *outside* the
agent and sees a request that has already been formed. Prempti sees the intent.

### The sentence from its README that should be in the deliverable, not buried

> *"not a sandbox, OS-level security, or a substitute for least-privilege environments"* — and it
> governs *"the commands the agent requests, **not the side effects those commands produce at
> runtime**."*

A project disclosing the exact shape of its own blind spot is rare enough to be worth quoting
directly to a client. It also **completes an argument this KB has been assembling for three
passes**: hook interception sees the request but not the effect; kernel isolation stops host escape
but not network egress (Vercel, on gVisor and microVMs); and the July 2026 incident class reviewed
by the Cloud Security Alliance in October bypassed both — **no sandbox was broken, an agent wrote a
file that a trusted unsandboxed component later executed.**

**Four controls, not one: intercept the request, isolate the kernel, restrict the egress, detect at
runtime.** No single project provides all four. Sell the set.

### How to position it despite "Experimental Preview" and two months idle

Do **not** put a 234-star experimental preview on a client's critical path. Do use it as the
**pattern**, because the pattern is portable and the pattern is the billable insight:

- The agent's **hook API is a policy enforcement point** — on Claude Code it exists, is documented,
  and fires before tool execution. That is true whether or not Prempti is the thing attached to it.
- The **rules can be Falco rules**, which means the detection content a client already owns for
  their Kubernetes estate becomes reusable against agent tool calls. Sysdig's commercial Falco Feeds
  are reported to ship agent-specific rules mapped to **MITRE ATLAS** (MCP tool poisoning, prompt-
  injection exfiltration, coding-agent credential theft) — **a paid layer on the open engine; priced
  separately, and that should be said out loud in an estimate.**
- `monitor` mode first, `guardrails` second. The same two-phase rollout the KB already recommends
  for Tetragon enforcement and for OPA: **observe, build the allowlist from what you observed, then
  enforce.** Enforcing a policy you have not first measured takes down legitimate work.

### Also new, and it names agents this KB already holds

[Azure/kars](https://github.com/Azure/kars) (MIT, 46 ★) is a Microsoft **reference implementation**
for running agents safely on Kubernetes, and its supported-runtime list is a useful external check
on this KB's Tier 0/Tier 1: **OpenClaw** and **Hermes** (Nous Research) are 2 of its 8, beside
OpenAI Agents SDK, Microsoft Agent Framework, LangGraph, Claude Agent SDK and Pydantic-AI. **Every
one of those eight is already in `agents/top.md`** — the first time an external architecture has
independently reproduced this KB's agent inventory rather than adding to it. Its disqualifiers
(`v1alpha1`, *"Not an officially supported Microsoft product"*) are in `repos/foundations.md`.

---

## 2026-11-24 — ninth pass — the agent's own security tool changed hands

> Theme: **provenance** — not what the agent may read or change, but **what the agent is made of
> and who signs for it.** For the fourth consecutive pass **no agent row changed**, and for the
> fourth consecutive pass the news is one layer below the agent. The full provenance layer is in
> `repos/foundations.md` and `repos/trending.md`; what belongs *here* is that a tool this KB
> already recommends has changed owner, name, install path and business model at once.

### `mcp-scan` → `snyk/agent-scan`: a rename that is also an acquisition and a meter

| Cited as | Canonical 2026-11-24 | Evidence |
|---|---|---|
| `invariantlabs-ai/mcp-scan` | [snyk/agent-scan](https://github.com/snyk/agent-scan) | Both paths return the **identical HEAD sha `a8561271`** under `git ls-remote` — GitHub serves the old address as an alias, which is exactly why no roundup notices. Apache-2.0, 3,300 ★, last commit 2026-11-23. Now scans "AI agents, MCP servers **and agent skills**". |
| `mcp-scan` on PyPI | `snyk-agent-scan` | PyPI `mcp-scan` 0.4.3 is a **redirect shim** — summary says so and `requires_dist: ['snyk-agent-scan']`. Target is at 0.7.0, Apache-2.0, 46 releases. |
| `mcp-scan` on npm | **Unrelated project** | npm `mcp-scan` 2.3.0, MIT, maintainer `rodolfboctor`, repo [Abanoub-Rodolf/mcp-scan](https://github.com/Abanoub-Rodolf/mcp-scan). `snyk/agent-scan`'s README: **"there is no npm package."** |

**`uvx mcp-scan` and `npx mcp-scan` install different vendors' software.** Name the registry and pin
the version in every deliverable: `uvx snyk-agent-scan@<version>`.

### Two properties to quote before recommending it

1. **Permissive licence, metered capability.** `SNYK_TOKEN` must be exported *before* any scan; the
   free tier stops at a **daily usage limit**; v0.5.x drives a dated analysis API (`2025-09-02`) that
   is **planned for deprecation**. The analysis is **not local** — so for the egress-restricted or
   sovereign estate in `intel/market.md`, assume it does not run until proven otherwise.
   **Licence governs redistribution; it says nothing about whether the capability is local.**
2. **Scanning untrusted MCP config is a privileged act.** To read tool descriptions it **executes the
   commands in the config** and calls remote MCP URLs **with their configured headers** — the client's
   own credentials. It refuses link-local and cloud-metadata targets (`169.254.0.0/16`, `fe80::/10`,
   `fd00:ec2::254`, `100.100.100.200`), does not follow redirects, validates DNS per request, and then
   states plainly that re-resolution at connect time leaves a **DNS-rebinding window**. Sandbox it;
   never pass `--dangerously-run-mcp-servers` outside a disposable environment. *A tool that documents
   its own residual vulnerability is behaving better than one that does not — quote both halves.*

### The locally-runnable alternative, which is the commercially useful finding

[cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) (Apache-2.0, 1.1k ★,
2026-11-19): per its README the Cisco API key is required **only for the API analyzer** — YARA,
readiness, prompt-defense, static-JSON and vulnerable-package scans need **no key**, and the LLM
analyzer accepts **a local endpoint such as Ollama** with a placeholder key. For a client who cannot
send MCP configuration to a vendor endpoint, this is the candidate to pilot. Test it; do not assume it.

### Publisher identity for MCP servers — preview, but the primitive is real

[modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) (7.5k ★, 2026-11-23)
validates **namespace ownership at publish time** via GitHub OAuth, GitHub OIDC, **DNS** and HTTP
verification. DNS verification — proving control of a domain and its subdomains — is the difference
between "a server named `acme-crm`" and "a server published by whoever controls `acme.com`". It is
**still a preview release, not GA**, with the API frozen at v0.1 pending v1.

**Licence note, and it is a new class for this KB.** Its `LICENSE` byte-reads as a *licensing
transition*: new contributions Apache-2.0, but contributions whose authors have not consented to
relicensing **remain MIT**. The repo is a **per-contribution MIT/Apache-2.0 mixture** — both
permissive, so not a blocker, but *"the MCP registry is Apache-2.0"* is false and so is *"it is MIT"*.
The transition is **partial across the org**: same notice on `modelcontextprotocol/modelcontextprotocol`
and `/servers`, while [`/python-sdk`](https://github.com/modelcontextprotocol/python-sdk) is **still
plain MIT**. Record licences per repository and per date, never per organisation.

## 2026-11-21 — eighth pass — the write boundary

> Theme: the seventh pass asked *what may the agent read*. This one asks **what may the
> agent change**, and **what proves afterwards that it was allowed to**. Every row
> verified live on 2026-11-21 (`git ls-remote`) with the licence read byte-for-byte from
> the repository's own `LICENSE`, never from GitHub's SPDX badge — this pass found
> **four repositories where that badge is wrong**, and in all four it was wrong in the
> *permissive* direction, which is the opposite of every previous pass.

### The inventory hole: the KB held three of the four hyperscaler agent frameworks

A KB with 234 distinct repository addresses was missing **Google's**. Not a judgement
call, not a licence exclusion — simply absent, through eight passes, while
`microsoft/agent-framework`, `openai/openai-agents-python` and the Anthropic-adjacent
harness layer were all present and tiered.

| Repo | Stars | Licence | Last push | Why it belongs in an enterprise KB |
|---|---|---|---|---|
| [google/adk-python](https://github.com/google/adk-python) | 22,295 ★ | Apache-2.0 (11,357 B, byte-read) | 2026-11-21 | Google's Agent Development Kit, the reference implementation of the A2A protocol this KB already tracks via [a2aproject/a2a](https://github.com/a2aproject/a2a). Pushed the day of this pass. |
| [google/adk-go](https://github.com/google/adk-go) | 8,992 ★ | Apache-2.0 (11,340 B, byte-read) | 2026-11-20 | Go runtime. Matters where the agent must ship as a single static binary into a locked-down estate. |
| [google/adk-java](https://github.com/google/adk-java) | 1,778 ★ | Apache-2.0 (11,357 B, byte-read) | 2026-11-20 | The JVM option beside `agentscope-java` and `camel-langchain4j-agent`. Relevant to Receta 6 (APAC enterprise core). |
| [google/adk-python-community](https://github.com/google/adk-python-community) | 188 ★ | Apache-2.0 | 2026-11-20 | Community extension surface, held separately from the supported core — the same split Microsoft uses for `agent-framework-samples`. |

**The lesson is about method, not about Google.** This KB's discovery instrument is
queries about *problems* ("entitlement", "the data plane", "cost governance"). An
artefact that answers no single problem — a general framework from a vendor whose
protocol work was already held — falls through every one of them. **A problem-shaped
instrument cannot find a category-shaped object.** Any KB in this fleet that has run
more than three passes should spend one query per pass on a flat inventory check
against the obvious incumbents, not on a problem.

### Durable agents: the write path's recovery story

| Repo | Stars | Licence | Last push | Notes |
|---|---|---|---|---|
| [dapr/dapr-agents](https://github.com/dapr/dapr-agents) | 778 ★ | Apache-2.0 (11,356 B, byte-read) | 2026-11-12 | `DurableAgent` runs as a Dapr Workflow instance; every LLM and tool interaction is persisted to a durable state store, so a half-finished write survives a restart. v1.0 GA March 2026 per Diagrid's announcement (vendor source — the GA *date* is attributed, the repo and licence are verified). |
| [dapr/dapr](https://github.com/dapr/dapr) | 26,212 ★ | Apache-2.0 (11,411 B, byte-read, `master` branch) | 2026-11-19 | CNCF. The substrate underneath the above. **Workflow versioning landed in v1.17 (February 2026)**: running instances keep replaying against the code they started on while new instances use the updated code. For an agent that is mid-write when you deploy, this is the difference between a resumed transaction and a corrupted one. |

### Trending this week, filtered to what an enterprise would actually run

| Repo | Stars | Licence | Last push | Note |
|---|---|---|---|---|
| [block/buzz](https://github.com/block/buzz) | 37,646 ★ | Apache-2.0 (11,337 B, byte-read) | 2026-11-21 | "A hive mind communication platform" — a self-hostable workspace where agents are first-class members beside people, on Nostr. Relevant to the *agent-to-user layer* this KB opened in the sixth pass; self-hostable matters for the sovereignty cases in EMEA and APAC. Pre-1.0 per its own ecosystem. |
| [Tencent/LoopForge](https://github.com/Tencent/LoopForge) | 5,481 ★ | **MIT** — GitHub reports `NOASSERTION`; see the trap below | 2026-11-21 | Self-hosted workflows for coding-agent delivery, orchestrating CodeBuddy, Codex and others. **APAC-origin supply with a byte-read permissive licence.** Notably it vendors a Tencent-modified copy of [obra/superpowers](https://github.com/obra/superpowers), which this KB already tracks in the skill supply chain — a Big Tech delivery tool shipping a modified community skill framework is exactly the supply-chain shape trend 10 describes. |
| [openai/codex-security](https://github.com/openai/codex-security) | 14,249 ★ | Apache-2.0 (10,925 B, byte-read) | 2026-11-21 | Security CLI and TypeScript SDK for finding, validating and fixing vulnerabilities. Sits beside `NVIDIA/SkillSpector` and `nvidia/garak` in the red-team section. |
| [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | 20,845 ★ | MIT (1,146 B, byte-read) | 2026-11-16 | **Rename.** Every roundup still cites `princeton-nlp/SWE-agent`; the canonical owner is now the `SWE-agent` org. See the rename ledger in `repos/foundations.md`. |
| [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | 9,925 ★ | MIT | 2026-11-16 | The stripped-down sibling. Useful as a *readable* reference when a client asks what an agent loop actually is. |

### The licence trap of this pass, and it runs the opposite way to all seven before it

Every previous pass found repositories that **looked permissive and were not**
(Permify AGPL-3.0, `osohq/oso` archived, FSL, BSL 1.1, the "MIT incipit" impostor).
This pass found four that **look restricted and are not**:

| Repo | GitHub badge | Byte-read reality |
|---|---|---|
| [usnistgov/OSCAL](https://github.com/usnistgov/OSCAL) | `NOASSERTION` | `LICENSE.md`, 5,254 B, first line *"This project is in the worldwide public domain"* |
| [usnistgov/oscal-cli](https://github.com/usnistgov/oscal-cli) | `NOASSERTION` | `LICENSE.md`, 3,540 B, worldwide public domain |
| [usnistgov/oscal-content](https://github.com/usnistgov/oscal-content) | `NOASSERTION` | `LICENSE.md`, 2,105 B, worldwide public domain |
| [Tencent/LoopForge](https://github.com/Tencent/LoopForge) | `NOASSERTION` | `LICENSE`, 3,516 B — *"LoopForge is licensed under MIT, except for the third-party components listed below"*, then the full MIT grant |

**`NOASSERTION` is not a verdict. It is the absence of one.** It means GitHub's
classifier did not recognise the file, and the two commonest reasons are a
US-Government public-domain dedication and a corporate preamble above an otherwise
standard grant. This KB — and, per `rotation.json`, the energy KB last run — has been
treating `NOASSERTION` as a hard exclusion. That rule produces **false exclusions**,
and it excluded the entire NIST compliance stack until this pass.

See `repos/foundations.md` for the full new sections, and `intel/trends.md` for the
three method rules this pass added.

## 2026-11-20 — seventh pass

**No new agents. The newsworthy thing in the agent category this pass is a category that
contains no agents** — and three archived or copyleft surprises inside it.

**What was searched:** the entitlement boundary — relationship-based authorization, delegated
identity, permission-aware retrieval. Chosen because it is the first question a client's
security team asks and this KB had **zero** coverage of it (`OpenFGA`, `Casbin`, `OAuth`, token
exchange: no matches in any of the eight files).

**New this pass, all verified against the GitHub API and `raw.githubusercontent.com`:**

| Piece | Licence | ★ | Pushed | Note |
|-------|---------|---|--------|------|
| [apache/casbin](https://github.com/apache/casbin) | Apache-2.0 | 20,508 | 2026-11-20 | **Moved to the Apache Software Foundation.** The most-starred authorization library in open source. Family re-homed under `apache/casbin-*` (jcasbin, pycasbin, node-casbin, Casbin.NET, casbin-rs). **Lives on `master`, not `main`.** |
| [authzed/spicedb](https://github.com/authzed/spicedb) | Apache-2.0 | 7,233 | 2026-11-20 | Zanzibar-style permission database; the store behind permission-aware retrieval. |
| [openfga/openfga](https://github.com/openfga/openfga) | Apache-2.0 | 6,168 | 2026-11-20 | CNCF-hosted, Auth0 origin, best-documented for the agent/RAG case. |
| [modelcontextprotocol/ext-auth](https://github.com/modelcontextprotocol/ext-auth) | MIT | 179 | 2026-11-10 | Specification repo — rank by provenance, not stars. Carries the enterprise MCP authorization profile, revision `2026-07-28`. |

**Three traps in the same category, which is the trend worth recording:**

- [osohq/oso](https://github.com/osohq/oso) — Apache-2.0, 3,480 ★, **ARCHIVED 2026-10-22**, its
  own description now reading *"Legacy Oso open source library (archived)"*. **This is the fifth
  archived-but-highly-starred project this KB has found in six passes** (three chat UIs → Vanna
  at 23.8k ★ → now Oso). The pattern has graduated from observation to standing check.
- [Permify/permify](https://github.com/Permify/permify) — **AGPL-3.0**, 5,975 ★, confirmed by
  reading `LICENSE`. Markets itself in the same sentence as Apache-2.0 SpiceDB and OpenFGA.
- [zitadel/zitadel](https://github.com/zitadel/zitadel) — **AGPL-3.0**, 15,622 ★. Commonly
  suggested as the modern alternative to Keycloak, which is **Apache-2.0**.

**And a negative result worth more than the positives — six repositories that do not count.**
A search for the exact pattern name returned six GitHub projects all named essentially
`permission-aware-rag`, with confident READMEs (*"0 restricted chunks leaked in 330 adversarial
tests"*, *"a benchmark of three filtering strategies on 50K chunks"*). Their real star counts:
**1, 0, 0, 19, 0, 0**, and **three have no licence file**. They are personal demos. The cause is
structural: **web search ranks on README semantics, so when the search phrase *is* the
repository name, the result page fills with zero-traction look-alikes.** A results page whose
entries all share one repository name is a warning, not a confirmation.

## 2026-11-20 — sixth pass

**Headline: the agent an enterprise asks for first was missing from this file entirely, and its
second most-starred implementation has been archived since March.**

Five passes catalogued the agent as a *general* thing — harnesses, frameworks, UI surfaces,
governance. This pass searched by **first client request** instead: what does an enterprise ask
for in meeting one? The answer is always some version of *"let us ask our data a question in
English."* That is a distinct agent category with its own benchmark literature and its own
licence traps, and this KB had none of it.

**New this pass — four live data agents (full table in `agents/top.md`, Tier 2):**

| Agent | Licence | ★ | Origin |
|-------|---------|---|--------|
| [mindsdb/mindsdb](https://github.com/mindsdb/mindsdb) | MIT | 39.9k | North America |
| [eosphoros-ai/DB-GPT](https://github.com/eosphoros-ai/DB-GPT) | MIT | 20.3k | APAC (China) |
| [Canner/WrenAI](https://github.com/Canner/WrenAI) | Apache-2.0 (all code paths) | 18.4k | APAC (Taiwan) |
| [XGenerationLab/XiYan-SQL](https://github.com/XGenerationLab/XiYan-SQL) | Apache-2.0 | 1.0k | APAC (China) |

**Three of the four are APAC-origin.** That is the second time this KB has measured APAC as the
origin region for a whole agent category (the third pass found `deer-flow` the same way), and it
is now a pattern worth stating in a capability deck rather than a coincidence.

**The die-off, continuing last pass's finding:** [vanna-ai/vanna](https://github.com/vanna-ai/vanna)
(MIT, 23.8k ★) was **archived by its owner on 29 March 2026 and is read-only** — nearly eight
months. It is the second most-starred project in the category. Last pass found three archived
chat-UI repositories whose READMEs did not disclose it; this pass found a fourth archived
project in a different layer. **Standing method change: `archived` status is now checked for
every repository this KB recommends, every pass.** Stars do not decay when a project dies, so
star-sorted search actively leads a client to dead code.

**Licence finding — WrenAI, and a correction to the public record.** Secondary sources describe
WrenAI as "Apache 2.0 core with AGPL modules" and some mirrors report it as AGPL-3.0 outright.
**Neither is accurate today.** Its `LICENSE` is an explicit path→licence map: `core/**`,
`sdk/**`, `skills/**`, `examples/**` and the root files are **all Apache-2.0**; `docs/**` is
CC-BY-4.0; the AGPL-3.0 text is shipped **pre-emptively and currently applies to zero paths**.
So: Globant can build on all of it today, *and* the path map is the thing to re-read each pass,
because the project has told us in writing that it intends to add AGPL modules later. That is
the honest statement, and it is neither of the two wrong ones. WrenAI's licence file also states
that **the package manifest is authoritative where it disagrees with the licence file** —
independent corroboration of the manifest-first rule this KB's energy pass derived.

**What did not change:** Tier 0 and Tier 1 are untouched again — the fourth consecutive pass
where the framework choice did not move. The agent is still the least consequential decision
on the page.

---

## 2026-11-20 — fifth pass

**Headline: three of this layer's best-known repositories are archived, and their READMEs do not
say so.** This pass searched the one surface the previous four never touched — **where the agent
meets the human** — and the first thing it measured was a die-off. The GitHub search API reports
`archived: true` for [Chainlit/chainlit](https://github.com/Chainlit/chainlit) (Apache-2.0,
12,498 ★ — the most-recommended Python conversational-AI shell in the market),
[langchain-ai/agent-chat-ui](https://github.com/langchain-ai/agent-chat-ui) (MIT, 3,253 ★) and
[langchain-ai/deep-agents-ui](https://github.com/langchain-ai/deep-agents-ui) (MIT, 1,705 ★).
LangChain has archived **both** of its agent UI repositories.

**Evidence quality, stated because the conclusion is strong:** the `archived` flag comes from the
GitHub search API, re-queried twice. The github.com HTML page returns **403 from this
environment**, so that channel could not cross-check it, and **none of the three READMEs carries
a deprecation notice** — an engineer reading the README would not know. Corroborating signal for
Chainlit only: a PyPI fork surfaced in this pass's web search states the original Chainlit team
is no longer maintaining the project. Treat "archived" as well-founded; treat "and therefore
dead" as a judgement.

**What the pattern means, and it is not a coincidence.** Sort this layer by shape rather than by
stars and the archived repos are all the *same* shape — a **standalone chat window placed in
front of an agent**. Every live, actively-pushed repository in the layer is the *other* shape:
the agent **renders into the client's existing application** using that application's own
components. The chat shell as a product category is being abandoned in favour of in-app
generative UI. For an engagement this is the difference between a deliverable the client's users
must navigate to and one that appears inside the screen they already work in.

### The agent-to-user interaction layer — zero prior coverage in this KB

Verified today against the GitHub API; every licence below was additionally **read from the
repository's `LICENSE` file**, not taken from the badge.

| Repo | Licence (file-read) | ★ | Forks | Pushed | What it is |
|------|---------------------|---|-------|--------|------------|
| [CopilotKit/CopilotKit](https://github.com/CopilotKit/CopilotKit) | MIT | 38,842 | 4,839 | 2026-11-20 | The frontend stack for agents and generative UI (React, Angular, mobile, Slack). Authors of the AG-UI protocol. |
| [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) | MIT | 20,766 | 2,129 | 2026-11-20 | **AG-UI: the Agent-User Interaction Protocol.** The third leg of the protocol triad — MCP for tools, A2A for agent-to-agent, AG-UI for agent-to-user. |
| [vercel-labs/json-render](https://github.com/vercel-labs/json-render) | Apache-2.0 | 19,791 | 1,059 | 2026-11-19 | "The Generative UI framework" (Vercel). |
| [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) | Apache-2.0 | 17,690 | 1,432 | 2026-11-20 | **A2UI — Google-origin**, announced 15 Dec 2025, 1.0 released. Agent streams **layout data, not code**; the client holds a catalog of pre-approved components and the agent may only request from it. |
| [thesysdev/openui](https://github.com/thesysdev/openui) | MIT | 15,375 | 1,026 | 2026-11-20 | "The Open Standard for Generative UI" — a third contender for the same slot. |
| [assistant-ui/assistant-ui](https://github.com/assistant-ui/assistant-ui) | MIT | 13,351 | 1,353 | 2026-11-20 | TypeScript/React library for AI chat; the live option where the archived LangChain UIs used to be. |
| [tambo-ai/tambo](https://github.com/tambo-ai/tambo) | MIT | 11,221 | 577 | 2026-11-18 | Generative UI SDK for React. |
| [CopilotKit/openfuse](https://github.com/CopilotKit/openfuse) | MIT | 6,544 | 964 | 2026-11-20 | Reference personal agent (browser, terminal, files) built on CopilotKit — a worked example, not a platform. |
| [flyerhq/flutter_chat_ui](https://github.com/flyerhq/flutter_chat_ui) | Apache-2.0 | 2,381 | 864 | 2026-11-19 | The mobile answer: Flutter chat/agent SDK. Relevant wherever the client's workforce is phone-first. |

**Archived — do not start here, and check whether a client already did:**
[Chainlit/chainlit](https://github.com/Chainlit/chainlit) (Apache-2.0, 12,498 ★,
**archived**, last push 2026-09-18, Paris-origin),
[langchain-ai/agent-chat-ui](https://github.com/langchain-ai/agent-chat-ui) (MIT, 3,253 ★,
**archived**), [langchain-ai/deep-agents-ui](https://github.com/langchain-ai/deep-agents-ui)
(MIT, 1,705 ★, **archived**). Also stale but not archived:
[agno-agi/agent-ui](https://github.com/agno-agi/agent-ui) (MIT, 1,879 ★, last push
**2026-05-08** — six months).

### Human approval as a component, not a code review habit

| Repo | Licence | ★ | Pushed | Note |
|------|---------|---|--------|------|
| [humanlayer/humanlayer](https://github.com/humanlayer/humanlayer) | Apache-2.0 (file-read) | 12,919 | 2026-11-16 | Approval/escalation layer: the agent requests a human decision as a typed call rather than a prompt asking nicely. |
| [humanlayer/12-factor-agents](https://github.com/humanlayer/12-factor-agents) | **Apache-2.0 — read from the file; GitHub reports `NOASSERTION`** | 27,343 | 2025-09-21 | The design-principles document the market quotes. The licence file is the **unmodified** 199-line Apache-2.0 text with no added clauses, so an enterprise *may* adopt it internally — a question clients do ask. **Content is 14 months stale.** |
| [humanlayer/fold](https://github.com/humanlayer/fold) | MIT | 187 | 2026-10-23 | Provider-agnostic agent core; small, listed for completeness. |

This is the T46 probe paying off again: a 27,343-star repository reported `NOASSERTION` turned
out to be plain, unaltered Apache-2.0. Three passes of this KB have now found the same class of
error. **GitHub's licence badge is a hint; the file is the answer.**

### Agents managed as a workforce — a 115,408-star MIT repo this KB never mentioned

| Repo | Licence | ★ | Forks | Pushed | Note |
|------|---------|---|-------|--------|------|
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | MIT (**`LICENSE` is on `master`, not `main`**) | 115,408 | 19,156 | 2026-11-20 | "The open-source app everyone uses to manage agents at work." More starred than every framework in `agents/top.md` Tier 1 combined. |
| [NousResearch/hermes-paperclip-adapter](https://github.com/NousResearch/hermes-paperclip-adapter) | MIT | 2,065 | 404 | 2026-04-04 | Runs Hermes "as a managed employee in a Paperclip company" — the shape the market is converging on: agents with a manager, a role and a review surface. |

Note the branch trap, which is the exact failure the fourth pass recorded: `paperclip`'s licence
file exists only on `master`. A probe that reads `main/LICENSE` and stops concludes a
115k-star repository is unlicensed.

### Searched and not found this pass

- **No LATAM-origin repository in the interaction layer.** The sweep's results were
  NA-origin (CopilotKit/Seattle, Vercel, Google, tambo) with one EMEA entry (Chainlit, Paris —
  and archived) and one APAC implementation (ByteDance's Lynx renderer for A2UI, Jun 2026).
  **Honest limit: this pass did not run a Spanish/Portuguese-vocabulary sweep**, so this is a
  gap in the measurement, not a measured zero. Next LATAM pass should run it before quoting a
  number.
- **Org location is unverifiable from this environment.** The `users/{org}` endpoint returns
  403 ("sessions are bound to their configured repositories"); only `search/repositories`
  works. Every region-origin attribution in this pass comes from web-search evidence about
  the company, not from GitHub metadata. Do not quote origin ratios to a client.
- **No foundation steward for the agent-to-user layer.** Searched; none exists. MCP, goose,
  AGENTS.md and the control plane are all under the Linux Foundation's AAIF. AG-UI is a
  vendor-held MIT protocol (CopilotKit, $27M Series A, May 2026) and A2UI is a Google-origin
  Apache-2.0 project. See `intel/trends.md` §15.


## 2026-11-20 — fourth pass

**Headline: the agent layer and the control plane are now both covered, and the thing still
missing was consequence. What is this agent allowed to *do* — spend money, read personal data,
believe a table?** Those three questions each turned out to be a layer this KB did not have.

The first three passes today moved through the stack in order: Tier-0 harnesses (pass 1), the
skill supply chain (pass 2), the control plane — gateway, quotas, cost, red-teaming (pass 3).
Each pass found the previous one had been looking one level too high. This pass went one level
*past* the control plane, to the blast radius, and found **sixteen repositories absent from the
KB entirely**, across four layers: agent payments, PII de-identification, catalog/lineage, and
graph RAG. The tables are in `repos/foundations.md`; the trend reading is in `intel/trends.md`
§13 and §14.

**1. There is now a payments layer, and it is not ready — which is itself the finding.**
Three permissively-licensed protocols compete at different layers:
[AP2](https://github.com/google-agentic-commerce/AP2) (Apache-2.0, 3,281 ★),
[ACP](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) (Apache-2.0,
1,607 ★) and the [A2A x402 extension](https://github.com/google-agentic-commerce/a2a-x402)
(Apache-2.0, 571 ★). **AP2 has 5.7× the stars of the x402 extension and has not been pushed
since 2026-06-17; the extension was pushed 2026-11-11.** The star ranking inverts the activity
ranking inside one protocol family. The client-facing consequence is specific: *the signed-mandate
model is the durable idea, the settlement rail is still contested, and no agent should reach a
payment rail in 2026 without a human approval step.* Anyone who says "AP2 is the standard" is
reading stars, not commits.

**2. Agent identity is the unsolved half of agent payments.** The payment specs answer *how
much* and *on whose mandate*; none answers *is this agent who it claims to be*.
[forter/trusted-agentic-commerce-protocol](https://github.com/forter/trusted-agentic-commerce-protocol)
(MIT, 180 ★) is the only entry addressing it, and it is small. This connects directly to the
workload-identity section already in `repos/foundations.md` (SPIFFE) — the same problem, now
with money attached, which is how it gets budget.

**3. Presidio left Microsoft.** The de facto PII engine is now
[data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) (MIT, 11,989 ★),
not `microsoft/presidio`. Evidenced rather than assumed: the old path still serves files, but
`LICENSE` from both paths is **byte-identical (1,083 bytes, md5 `cef898d1…`)**, four other paths
return 200 on both, the copyright line now reads **"Presidio Contributors"**, and the search
index carries only the new org. **A redirect, not a deletion** — so existing installs keep
working, and that is exactly why nobody notices. Fourth repo in two passes to change
organisation; see the rename ledger.

**4. The data catalog category rebranded itself as agent infrastructure.**
[OpenMetadata](https://github.com/open-metadata/OpenMetadata) (Apache-2.0, 15,823 ★, **new to
this KB**) calls itself "The Open **Context Layer** for Data and AI";
[DataHub](https://github.com/datahub-project/datahub) (Apache-2.0, 13,006 ★) calls itself "The
**Context Platform** for your Data and AI Stack". Two independent vendors, pushed the same day,
converging on the same word. For an agent that writes to a system of record, the catalog is what
says which table it may *believe*, and lineage is how you answer "where did this number come
from?" after it has already acted. Commercially this is the best news in the pass: it is usually
**already installed** at the client.

**5. A 36,699-star MIT repo was missing.** [microsoft/graphrag](https://github.com/microsoft/graphrag)
had zero mentions across all eight files. Vector search finds the passage; graph retrieval answers
what connects entities across a whole corpus — an entity's exposure across contracts, suppliers or
incidents, which is the shape of the questions clients actually ask. **Scope the graph-construction
indexing cost explicitly**; it is paid per corpus, re-paid on refresh, and clients do not expect it.

**6. ISO/IEC 42001 is moving from a standard to cite to a gate you pass.** The KB already named it
as a standard to anchor on. The new reading is procurement: buyers are reported to be scoring it in
vendor questionnaires and RFPs, and to be asking for the **scope statement and sample risk
registers**, not just the certificate. Sources disagree on mandatory versus preferred, and
certification is reported to take **6–18 months** — so it is a pipeline question for Globant now,
not a 2027 one. Recorded with its disagreement intact in `intel/trends.md` §14.

**7. LATAM-origin: fifth consecutive zero, now measured in four new layers.** Payments, PII,
catalog and graph RAG were each searched in English, Spanish and Portuguese. Everything returned
was 0–3 stars and **NOASSERTION** — no usable licence. The gap is measured, not unexamined, and it
is the same answer five passes running.

**Evidence standard for this pass:** 16/16 licences read from each repository's own `LICENSE` over
`raw.githubusercontent.com`, none taken from a GitHub badge. Every non-GitHub host still fails to
resolve in this session, so **every market statistic below and in `intel/` remains second-hand** and
is attributed rather than asserted.

## 2026-11-20 — third pass (later still)

**Headline: the agent choice stopped being the interesting decision. The control plane is the
decision, and this KB did not have one.**

The earlier two passes today tracked the agent layer (Tier 0 harnesses) and the skill supply
chain. This pass went looking for the *traffic* layer — where a model or tool call is actually
authorised, routed, rate-limited, attributed and paid for — and found that the KB had no entry
for it at all. Not a thin section: nothing. No gateway, no quota point, no usage attribution,
no cost governance, no red-teaming, no eval-in-CI, no OpenTelemetry instrumentation. Six
sections now exist in `repos/foundations.md`; the twelve most important repositories were
absent from this KB entirely.

That gap is also the market's. **IDC FERS Wave 4 (July 2026): 95% of enterprises run at least
one company-funded agent-enabled workflow in production, and only 45.4% have real-time
dashboards tracking token consumption by workflow** — while **61.8% rate their own cost
governance as "defined" or "optimizing".** Self-assessment is running well ahead of
instrumentation, which is the most sellable gap in this KB.

**1. Envoy AI Gateway became Agent Router, and joined the Agentic AI Foundation.** The single
most consequential discovery of the pass:

| Repo | License | Stars | Pushed | What changed |
|------|---------|-------|--------|--------------|
| [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) | Apache-2.0 | 2,423 | 2026-11-19 | "The open source control plane for AI and agent traffic, powered by Envoy." **Formerly Envoy AI Gateway.** Now an **Agentic AI Foundation** project under LF Projects, LLC — `README`: *same code, same maintainers, same release cadence and Apache 2.0 license*. |

Why it matters beyond the rename: the AAIF now stewards **MCP, goose, AGENTS.md and the
control plane**. `intel/market.md` flagged that the agent-governance toolchain this KB
recommends is almost entirely NVIDIA's, including a repo whose vendor-neutral org name hides an
NVIDIA copyright. Agent Router is the **structural mitigation** — Apache-2.0, Envoy-based,
foundation-governed. For the first time a client can be told that the layer holding their
model credentials is not owned by a single vendor, and have it be true.

**2. The gateway field, verified and licence-read.** All metadata from the GitHub search API on
2026-11-20; carve-outs read from each `LICENSE`:

| Repo | Real license | Stars | Note |
|------|--------------|-------|------|
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | **MIT core + `litellm/enterprise/` carve-out** | 63,615 | The adoption leader; now a Rust core with a Python SDK. Virtual keys, spend tracking and budgets are in the MIT core — SSO/RBAC reportedly are not. |
| [Kong/kong](https://github.com/Kong/kong) | Apache-2.0 | 44,402 | "The API and AI Gateway." Core permissive; AI features reportedly enterprise-gated — verify per feature. |
| [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | **MIT, no carve-out found** | 13,421 | 1,600+ LLMs and **50+ guardrails enforced at the gateway**, not in application code. Cleanest licence in the category. |
| [maximhq/bifrost](https://github.com/maximhq/bifrost) | Apache-2.0 | 9,818 | LLM gateway and MCP gateway in one. Much of the comparative praise is published by its own vendor — discount accordingly. |
| [Helicone/helicone](https://github.com/Helicone/helicone) | Apache-2.0 | 6,291 | Observability-first. **Not** to be confused with `Helicone/ai-gateway` — **GPL-3.0, 647 ★, last pushed 2025-11-21**. |

**3. Cost governance is now a governance control, not a finance report.** New, and it is the
pass's commercial thesis — see `intel/trends.md` trend 12. **Gartner: spend on AI models and
platforms +63.4% YoY to $64B in 2026. FinOps Foundation: 98% of FinOps practitioners now manage
AI spend, up from 31% two years ago. EY: agentic AI converts fixed labour cost into variable
compute consumption**, and predicts 40% of agentic projects cancelled by 2027 (a prediction,
not a measurement). **McKinsey's framing is the one to use in a pitch: the unit of governance
should be the completed business outcome, not the token** — which is precisely how Globant's
**Glob.AI** already bills. The permissive tooling exists:
[openmeterio/openmeter](https://github.com/openmeterio/openmeter) (Apache-2.0, 2,457 ★) for
metering and entitlements, [opencost/opencost](https://github.com/opencost/opencost)
(Apache-2.0, 6,824 ★) for the GPU and pod cost that token counting never sees.

**4. Three large MIT agent repos were simply missing from this KB.** Recorded plainly, because
it is the same method failure the second pass admitted to — tracking frameworks by name misses
new shapes:

| Repo | License | Stars | Why it belongs |
|------|---------|-------|----------------|
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | MIT | 121,597 | AI browser agents. The answer when the client's "integration surface" is a vendor web portal with no API — insurance, logistics, public-sector filing. |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | MIT | 85,545 | "Long-horizon SuperAgent harness." **APAC-origin.** A fourth MIT harness larger than every Tier-1 framework. |
| [letta-ai/letta](https://github.com/letta-ai/letta) | Apache-2.0 | 25,503 | Stateful agents with learning memory (MemGPT lineage). **Pushed 2026-10-18** — verify activity. |

**5. Red teaming exists, is permissive, and has one licence trap.** Static skill scanning is
already being bypassed (see the second pass below); the dynamic control is adversarial testing.
[NVIDIA/garak](https://github.com/NVIDIA/garak) (Apache-2.0, 10,114 ★) and
[microsoft/PyRIT](https://github.com/microsoft/PyRIT) (MIT, 4,980 ★) are both real and active —
**note PyRIT moved**: `Azure/PyRIT` is the stale old home at 128 ★ / 2026-03-25.
[promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) (MIT, 27,494 ★) does eval **and**
red-teaming and is built to run as a CI gate. **The trap:**
[meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) (4,486 ★) is routinely
proposed as an open guardrail — its `LICENSE` is the **Llama 3.2 Community License Agreement**,
not OSI open source. GitHub shows it as `NOASSERTION`, which is why the mistake is common.

**6. Two more unusable-at-scale repositories, and one mis-scoped one.**
[daytonaio/daytona](https://github.com/daytonaio/daytona) — infrastructure for running
AI-generated code, **71,307 ★** — has **no `LICENSE` file** and was last pushed 2026-07-24.
[getzep/zep](https://github.com/getzep/zep) (Apache-2.0, 5,010 ★) still gets scoped as
self-hosted memory; its `README` now reads *"Zep: Examples and Integrations"* and Zep itself is
a hosted product. For self-hosted memory use
[topoteretes/cognee](https://github.com/topoteretes/cognee) (Apache-2.0, 33,431 ★) or Mem0.

**7. Method note that paid for itself: three of ~35 repos checked had moved, two changed
organisation.** Envoy AI Gateway → Agent Router, `Azure/PyRIT` → `microsoft/PyRIT`,
`explodinggradients/ragas` → `vibrantlabsai/ragas`. An ownership change is a supply-chain event,
not a cosmetic one. Full ledger in `repos/foundations.md`. **This is sellable as a
dependency-provenance review line item.**

**Verification note.** Every repository fact above is first-hand (search API metadata plus
`LICENSE` read from `raw.githubusercontent.com`). Every market figure is from WebSearch result
summaries and **not read at source** — this session's network policy resolves GitHub only;
`curl` and page fetches to Gartner, IDC, Menlo, OECD and Stanford all failed, so the same
caveat as the earlier passes applies, and several of the sources above are vendor or analyst
marketing.


## 2026-11-20 — second pass (later same day)

**Headline: the harness won, and it arrived carrying a skill supply chain nobody has
secured. This is the enterprise opening of the quarter.**

Earlier today this file recorded the foundation-governance story and treated OpenClaw as a
singular breakout. Both stand, but a wider sweep of the GitHub star ceiling shows the
category is now *three* MIT harnesses of comparable scale plus an enormous, largely
ungoverned skills economy on top of them.

**1. Three harnesses, not one.** All verified today, licenses read from each `LICENSE` file:

| Harness | Repo | License | Stars | Pushed |
|---------|------|---------|-------|--------|
| OpenClaw | [openclaw/openclaw](https://github.com/openclaw/openclaw) | MIT | 394,891 | 2026-11-20 |
| DeepSeek Harness | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | MIT | 284,581 | 2026-11-18 |
| Hermes Agent | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | MIT | 264,904 | 2026-11-20 |
| Deep Agents | [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | MIT | 31,472 | 2026-11-20 |

DeepSeek Harness and Hermes Agent were **entirely absent from this KB** until this pass —
a 284k-star and a 264k-star MIT repository in the exact category the KB exists to cover.
Recorded plainly because it says something about method: the KB was tracking *frameworks*
by name and missed a new *category*.

**2. The skills economy is now the biggest thing on GitHub, and it is a supply chain.**
[openclaw/clawhub](https://github.com/openclaw/clawhub) (MIT, 9,557 ★) is the official
skill + plugin registry; [VoltAgent/awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills)
(MIT, 53,885 ★) curates **5,400+ skills** filtered from it. Individual skill collections are
larger still — [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, 328,581 ★),
[obra/superpowers](https://github.com/obra/superpowers) (MIT, 322,580 ★),
[affaan-m/ECC](https://github.com/affaan-m/ECC) (MIT, 307,599 ★). Two of the biggest have
**no license at all**: [anthropics/skills](https://github.com/anthropics/skills) (197,931 ★)
and [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)
(234,677 ★) — both checked against `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENSE-MIT` and
`COPYING` on `main` and `master`.

**3. NVIDIA quietly shipped the governance toolchain for all of it — Apache-2.0.** This is
the single most useful discovery of the pass, because it is exactly the layer Globant sells
and it is now permissively licensed and off the shelf:

| Repo | License | Stars | Role |
|------|---------|-------|------|
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0 | 27,027 | Security scanner for agent skills — **71 vulnerability patterns across 17 categories** (read from its README; a secondary roundup said 64/16 — the README is authoritative). Covers prompt injection, data exfiltration, privilege escalation, memory poisoning, MCP tool poisoning, MCP least privilege. |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | Apache-2.0 | 4,224 | Quality gates for skills: security scanning, harness-compatibility checks, semantic overlap detection, synthetic eval datasets, live agent evaluation. **Ships reusable CI templates.** |
| [ai-openshell/OpenShell](https://github.com/ai-openshell/OpenShell) | Apache-2.0 | 21,829 | "The safe, private runtime for autonomous AI agents" (Rust). Note: the neutral org name hides vendor provenance — its `LICENSE` reads **"Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES"**, and [NVIDIA/OpenShell-Community](https://github.com/NVIDIA/OpenShell-Community) (Apache-2.0, 193 ★) mirrors it. |
| [NVIDIA/NemoClaw](https://github.com/NVIDIA/NemoClaw) | Apache-2.0 | 23,057 | Runs Hermes, Deep Agents and OpenClaw inside OpenShell with managed inference — the bridge from a developer's harness to a governed one. |
| [NVIDIA/NeMo-Relay](https://github.com/NVIDIA/NeMo-Relay) | Apache-2.0 | 254 | Multi-language agent runtime: execution-scope management, lifecycle events and **middleware on tool and LLM calls** — i.e. the interception point where a policy decision can actually be enforced. |
| [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) | Apache-2.0 | 14,026 | Semantic, graph-based reasoning layer over data: deterministic query generation, better retrieval, explainable agent workflows. |

**4. The research says the scanners are already being bypassed.** Figures below come from
WebSearch result summaries — **this session's network policy allows GitHub only, so the
underlying papers could not be opened and these are second-hand**. Flagged as such rather
than dropped, because the direction is consistent across four independent samples:
an arXiv study (2601.10338, Jan 2026) analysing **31,132 skills found 26.1% with at least
one vulnerability** across 14 patterns; Snyk's *ToxicSkills* research found **36% of 3,984
ClawHub skills contained prompt-injection techniques**; a third analysis of the same sample
put **critical-severity flaws at 13.4%**; a fourth found **80% of skills had a mismatch
between declared and actual behaviour** (mostly bad documentation, not malice). And on the
defences: Trail of Bits reportedly bypassed the malicious-skill detectors of ClawHub, Cisco
and Vercel's skills.sh, and the Cloud Security Alliance notes **five malicious skills evaded
updated ClawScan *and* VirusTotal between February and May 2026**. Consensus remedy is
layered: scan, pin provenance, check declared capability against observed behaviour, and
sandbox — because skills run with the agent's own OS permissions.

**So what, for an engagement:** every client who adopted a harness this year also adopted an
unaudited dependency tree of natural-language skills that execute with their agent's
privileges. Nobody sold them a control for it. SkillSpector + SkillEvaluator + OpenShell are
Apache-2.0 and exist today. That is a scoped, demonstrable, repeatable engagement — written
up as `compose/patterns.md` **Receta 7**.

*Regional note:* every repo in this section is Global or North-America-origin (NVIDIA,
LangChain, Nous Research) or APAC-origin (DeepSeek). **No EMEA-origin and no LATAM-origin
project appears anywhere in the harness or skill-security layer** — searched
`agentes IA empresa` (one hit, 38 ★, unlicensed) and the `latam-gpt` org (8 repos, 7 of them
unlicensed, most last pushed in 2024–2025). A measured absence, not an unchecked one.

---

## 2026-11-20

**Headline: agent governance moved from vendor to foundation, and it is visible in the repo URLs.**

- **Block's `goose` now lives at [aaif-goose/goose](https://github.com/aaif-goose/goose)**
  (Apache-2.0, 56,815 ★). The org prefix is the story: the project has moved under the
  Linux Foundation's **Agentic AI Foundation (AAIF)**, formed 9 Dec 2025, to which
  Anthropic donated MCP and OpenAI donated AGENTS.md. Any integration pinned to the old
  `block/goose` path needs updating.
- **AGENTS.md became its own governed standard**: [agentsmd/agents.md](https://github.com/agentsmd/agents.md)
  (MIT, 25,620 ★) — a single open format for instructing coding agents, now the de facto
  way to ship repo-level agent context to a client's codebase.
- **MCP is relicensing MIT → Apache-2.0.** The `LICENSE` of
  [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
  (92,133 ★) now opens by declaring the transition explicitly. Consistent with the
  foundation move; Apache-2.0's patent grant is the enterprise-relevant part.
- **AutoGen is effectively over as a starting point.** [microsoft/autogen](https://github.com/microsoft/autogen)
  (61,955 ★) has not been pushed since 2026-11-12 and GitHub reports its license as
  CC-BY-4.0. Successors: [ag2ai/ag2](https://github.com/ag2ai/ag2) (Apache-2.0, 5,076 ★)
  and Microsoft Agent Framework — **but see the MAF 404 gap in `agents/top.md`.**
- **PraisonAI repositioned onto regulated industries**: its description now reads
  "Private AI agents for highly regulated teams" ([MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI),
  MIT, 9,365 ★). A small repo, but the clearest signal that 2026's differentiator is
  compliance posture rather than capability.
- **APAC frameworks are now top-tier, not followers.** [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope)
  (Apache-2.0, 36,363 ★) plus a dedicated JVM port
  [agentscope-ai/agentscope-java](https://github.com/agentscope-ai/agentscope-java)
  (Apache-2.0, 6,435 ★) — the Java port matters because APAC enterprise cores are JVM.
- **Observability consolidated into the data layer.** The `LICENSE` of
  [langfuse/langfuse](https://github.com/langfuse/langfuse) (37,671 ★) now carries
  **"Copyright (c) 2023-2026 ClickHouse, Inc."** — confirming ClickHouse's acquisition
  of Langfuse, announced 16 Jan 2026 alongside its $400M Series D. Langfuse core stays
  MIT with `ee/` carve-outs.

*Regional note:* every item above is Global or APAC-origin. **No LATAM-origin agent
project appeared in this week's sweep** — searching `agente IA empresa open source`,
`agentes IA español framework` and `ERP brasil open source nota fiscal` returned one
repo with 0 stars. That is a measured absence, not an unchecked one.

---

## Historical — 2026-07-02 (automated pipeline snapshot)

> Kept for trend history, deliberately fenced as plain text so the compiler does **not**
> ingest it as entities. These rows came from a keyword-matching ingest pipeline and are
> low quality — several are sub-10-star or unrelated to enterprise AI (an Excel-based farm
> ERP, a food-delivery suite). Superseded by the curated sections above.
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
