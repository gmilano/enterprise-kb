---
industry: enterprise
region: Global
updated: 2026-12-24
---

# 🎯 Agentes AI — Enterprise

> ## 🔄 Pase 68, 2026-12-24 — **la Puerta 42 TIENE respuesta y está en el artículo que la Puerta 41 no leyó: el art. 26 (5) nombra el caso conforme CON SUS PALABRAS —*«in accordance with the instructions»*— y le pone remedio. El deber de MIRAR existe, es del DESPLEGADOR, y el remedio es SUSPENDER**
>
> La Puerta 41 cerró con que no hay **categoría** para *«hizo lo que se le dijo y eso fue el daño»*:
> el art. 3 (13) lo excluye por definición, porque si es conforme no es *misuse*. La Puerta 42 movió
> la pregunta río arriba —**¿alguien está obligado a MIRAR?**— y la respuesta estaba **dos capítulos
> más adelante, en texto que esta KB nunca había leído por bytes.**
>
> 🥇🥇🥇 **EL HALLAZGO DEL PASE, Y REFUTA MI PROPIO SOBRE (`P1`, mitad b).** Sellé que *«ninguno de
> los dos artículos nombra el caso intra-ámbito»*. **El art. 26 (5) lo nombra literalmente**
> (10.209 B, `sha256_12 46323d6479cf`, leído por bytes del espejo tipado):
>
> > *«Where deployers have reason to consider that the use of the high-risk AI system **in accordance
> > with the instructions** may result in that AI system presenting a risk within the meaning of
> > Article 79(1), they shall, **without undue delay**, inform the provider or distributor and the
> > relevant market surveillance authority, and **shall suspend the use of that system**.»*
>
> **La norma SÍ previó el fallo conforme. Lo que no previó fue que nadie respondiera de él:** el
> art. 26 (5) no reparte culpa, reparte **una tarea** —detectar, avisar, suspender—. ⇒ 🔑 **El hueco
> de la Puerta 41 no era de cobertura ni de categoría: la obligación de DETECTAR está escrita y la de
> RESPONDER no. Son dos planos distintos del mismo artículo.**
>
> ### El deber de mirar, partido por sujeto (los dos candidatos del sobre, leídos por bytes)
>
> | | **art. 26 — DESPLEGADOR** (10.209 B, `46323d6479cf`) | **art. 72 — PROVEEDOR** (3.839 B, `5021d188d1da`) |
> | --- | --- | --- |
> | `duty_bearers` (dato, no prosa) | `["Deployer"]` | `["Provider"]` |
> | ¿Nombra el caso conforme? | ✅ **sí, verbatim** (§ 5) | ❌ no |
> | Reloj | 🔵 **«without undue delay»**, «immediately» (incidente grave), logs **≥ 6 meses**, **48 h** (biométrica), informe **anual** | 🔴 **NINGUNO para el proveedor**: *«actively and systematically»*, sin cuantificar |
> | Remedio | 🥇 **SUSPENDER el uso** | ninguno en el artículo |
> | Sujeto obligado | **persona FÍSICA** con *«competence, training and authority»* (§ 2) | la entidad proveedora |
>
> 🥇🥇 **Y el eje TIEMPO sale INVERTIDO respecto a lo sellado (`P5` REFUTADA).** Predije que el reloj
> estaría en el art. 72 (vigilancia poscomercialización) y no en el 26. **Es exactamente al revés:
> todos los relojes operativos están en el DESPLEGADOR; el PROVEEDOR no tiene ninguno para sí.** La
> única fecha del art. 72 obligaba **a la Comisión**, no al proveedor — y ver más abajo lo que pasó
> con ella.
>
> 🥇 **`P9` ACERTADA, y es la asimetría que un encargo tiene que saber:** el art. 26 (2) deposita la
> supervisión en **personas físicas** nombradas, con competencia, formación **y autoridad**. No es un
> deber de la organización: es de un individuo, y el art. 26 (3) dice expresamente que el desplegador
> conserva *«freedom to organise its own resources»*. **Se puede subcontratar la herramienta; no se
> puede subcontratar al supervisor.**
>
> ### 🔴 Y la industria no construyó el remedio: `kill switch` y `circuit breaker`, 0 on-function en 7 de 7
>
> El art. 26 (5) ordena **SUSPENDER**. Medido por contenido sobre **el mismo cohorte de los pases
> 66-67** (sin muestra nueva), y leyendo **la ruta de cada acierto**, no sólo el recuento:
>
> | Marco | `suspend` | `kill switch` | `circuit breaker` | Dónde caen los aciertos | Primitiva de suspensión |
> | --- | ---: | ---: | ---: | --- | --- |
> | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | 7 | **0** | **0** | — | ❌ |
> | [`microsoft/agent-framework`](https://github.com/microsoft/agent-framework) | 33 | **0** | **0** | — | ❌ |
> | [`openai/openai-agents-python`](https://github.com/openai/openai-agents-python) | 37 | **0** | **0** | — | ❌ |
> | [`pydantic/pydantic-ai`](https://github.com/pydantic/pydantic-ai) | 321 | 2 | 3 | `.agents/skills/…/labels.tsv`, un test, y `docs/retries.md` + `model-fallback.md` | ❌ **es reintento de llamada al modelo** |
> | [`modelcontextprotocol/python-sdk`](https://github.com/modelcontextprotocol/python-sdk) | 15 | 3 | **0** | los **tres** en `.github/scripts/pr_intake_gate*` | ❌ **es CI del repo** |
> | [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | 6 | **0** | 1 | `checkpoint/serde/jsonplus.py` | ❌ homónimo de serialización |
> | [`microsoft/autogen`](https://github.com/microsoft/autogen) | 0 | 0 | 0 | **repo ARCHIVADO y DES-INDEXADO** | ⚪ no medible |
>
> 🥇 **Y el octavo, el que rompió todos los contadores de 2026, tampoco lo tiene:**
> [`openclaw/openclaw`](https://github.com/openclaw/openclaw) (**396.729 ★**, MIT por bytes) da
> `kill switch` 10 y `circuit breaker` 8, y **ninguno es una primitiva de runtime**: tests,
> `CHANGELOG`, `docs/releases/` y `.agents/skills/openclaw-ci-limits/`. Lo más cercano que existe es
> `src/gateway/node-command-policy` — **y eso es una CONCESIÓN (el eje del pase 67), no una
> suspensión.**
>
> 🥇🥇🥇 **TRES PASES, TRES CAPAS DE LA MISMA OBLIGACIÓN, Y LA PEOR ES LA DE MAYOR CONSECUENCIA
> JURÍDICA:** el pase 66 midió **trazas: 7 de 7**. El pase 67 midió **concesión: 1 de 7**. Este mide
> **suspensión: 0 de 8**. ⇒ **La industria construyó lo que se mira después, se saltó lo que se
> autoriza antes, y no construyó nada de lo que se detiene en el acto.** El art. 26 (5) es el único
> deber del Reglamento cuyo cumplimiento **exige apagar algo**, y es el único sin una sola línea de
> código en el censo.
>
> ### Agentes y marcos — metadatos verificados hoy por los dos canales (`meta68.tsv`, `puerta_slug.tsv`)
>
> | Agente / marco | Repo | Licencia (API ↔ bytes) | ★ | Rama | Para la Puerta 42 |
> | --- | --- | --- | ---: | --- | --- |
> | **OpenClaw** | [`openclaw/openclaw`](https://github.com/openclaw/openclaw) | **MIT** ✅ (`LICENSE` 1.076 B, `sha256_12 9efd316ecf1c`; L1 = `MIT License`) | 396.729 | `main` | SSO/RBAC/registro de auditoría; `gateway/node-command-policy` es **concesión**, no suspensión |
> | **Busbar** | [`GetBusbar/busbar`](https://github.com/GetBusbar/busbar) | **Apache-2.0** ✅ (`LICENSE` 11.358 B, `cfc7749b96f6`; L2 = `Apache License`) | 258 | `main` | *«controla lo que la IA puede hacer antes de actuar»* — el más on-function del plano del pase 67 |
> | **Bifrost** | [`maximhq/bifrost`](https://github.com/maximhq/bifrost) | **Apache-2.0** ✅ (`LICENSE` 11.308 B, `9108c6efb701`) | 10.655 | **`dev`** | pasarela: punto de estrangulamiento donde un `suspend` **podría** vivir; hoy no vive |
> | **CrewAI** | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | **MIT** | 62.222 | `main` | 2.408 `permission` / 2.090 `approval`, **0 suspensión** |
> | **Pydantic AI** | [`pydantic/pydantic-ai`](https://github.com/pydantic/pydantic-ai) | **MIT** | 21.910 | `main` | **único con módulo de permisos propio** (pase 67); su «circuit breaker» es reintento de modelo |
> | **MCP Python SDK** | [`modelcontextprotocol/python-sdk`](https://github.com/modelcontextprotocol/python-sdk) | **MIT** | 25.240 | `main` | el único modelo de concesión real, y **heredado de OAuth 2.1** |
> | **LangGraph** | [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | **MIT** | 46.746 | `main` | el de menor superficie de gobierno del cohorte |
> | **AutoGen** | [`microsoft/autogen`](https://github.com/microsoft/autogen) | 🔴 **`CC-BY-4.0`** (API) — **licencia de CONTENIDO sobre un repo de código** | 62.038 | `main` | **ARCHIVADO** (`pushed_at` 2026-11-12). ⛔ **No construir encima**: una CC-BY no concede lo que un proyecto de software necesita conceder |
>
> ⚠️ **`microsoft/agent-framework` devuelve 486 ★** en `search/repositories` con ese slug exacto. Se
> publica el número tal cual, **sin resolver** si es el repo que el nombre sugiere: la cifra no cuadra
> con su presencia en el cohorte y **no se ha investigado en este pase** (`2068-G6`).
>
> ## 🔄 Pase 67, 2026-12-23 — **la Puerta 41 tiene respuesta y está EN EL TEXTO PRIMARIO, leído por bytes 33 pases después de que `eur-lex` se apagara: el AI Act define al agente como ADAPTATIVO en el artículo 3 punto (1) y le fija el ámbito en un DOCUMENTO ESTÁTICO DEL PROVEEDOR en el punto (12). La tensión está DENTRO DEL MISMO ARTÍCULO**
>
> La Puerta 40 cerró con que la norma más precisa es la que el runtime derrota. La Puerta 41 pregunta
> por el caso contrario y más incómodo: **el agente actúa DENTRO del ámbito que se le dio y aun así
> causa el daño.** La IMDA lo parte en dos —conforme a instrucciones ⇒ hay titular; imprevisible ⇒
> la pérdida cae donde cae— y toda la puerta está en dónde se traza esa línea.
>
> 🥇🥇🥇 **EL HALLAZGO DEL PASE, Y ES DE TEXTO PRIMARIO (mirror leído por bytes, ver la reserva más
> abajo).** Las dos definiciones que gobiernan el caso están en el **mismo artículo 3** y se
> contradicen en su alcance temporal:
>
> | Punto | Término | Texto (byte-leído) | Qué fija |
> | --- | --- | --- | --- |
> | **Art. 3 (1)** | **`AI system`** | *«…designed to operate with **varying levels of autonomy** and that **may exhibit adaptiveness after deployment**…»* | 🔵 el OBJETO, y lo admite **mutable después del despliegue** |
> | **Art. 3 (12)** | **`intended purpose`** | *«the use for which an AI system is intended **by the provider**, including the specific context and conditions of use, **as specified in the information supplied by the provider in the instructions for use**, promotional or sales materials and statements, as well as in the technical documentation»* | 🔴 el ÁMBITO, y lo congela en **un documento del PROVEEDOR anterior al mercado** |
> | **Art. 3 (13)** | **`reasonably foreseeable misuse`** | *«the use of an AI system **in a way that is not in accordance with its intended purpose**, but which may result from reasonably foreseeable human behaviour **or interaction with other systems, including other AI systems**»* | ⚠️ sólo la DESVIACIÓN; y nombra ya el caso multi-agente |
>
> 🔑 **El AI Act define al agente como ADAPTATIVO y define su ÁMBITO como ESTÁTICO, en el mismo
> artículo.** El «ámbito» que conoce la norma vive en las **instrucciones de uso del proveedor**; el
> ámbito que de verdad gobierna a un agente —qué herramientas puede llamar, cuánto puede gastar, qué
> puede tocar— vive en la **configuración de runtime del DESPLEGADOR**. **Son dos objetos distintos,
> en manos de dos partes distintas, fijados en dos momentos distintos, y la norma sólo conoce el
> primero.**
>
> 🥇🥇🥇 **Y DE AHÍ SALE LA RESPUESTA A LA PUERTA 41, QUE ES UNA AUSENCIA DE CATEGORÍA, NO UN HUECO DE
> COBERTURA: el artículo 3 (13) excluye el caso POR SUS PROPIOS TÉRMINOS.** Si la conducta es
> *«not in accordance with its intended purpose»*, es mal uso previsible y la norma la alcanza. **Si
> el agente actúa CONFORME al propósito y el daño ocurre igual, no es mal uso de nada: es el producto
> funcionando como se especificó.** ⇒ **No existe en ninguna de las cuatro regiones una categoría
> jurídica para «hizo exactamente lo que se le dijo y el resultado fue el daño».**
>
> 🥇🥇 **LA CONVERGENCIA QUE LO CONFIRMA DESDE EL OTRO LADO DEL MUNDO, y es la primera vez en 41
> puertas que dos regiones coinciden en el MECANISMO y se oponen en el EFECTO:** North America no
> tiene norma de IA para esto, tiene **derecho de agencia**, y su línea es la misma —la DESVIACIÓN—
> pero corre al revés.
>
> | Región | Instrumento | Dónde traza la línea | A quién favorece la desviación |
> | --- | --- | --- | --- |
> | **EMEA** | **AI Act art. 3 (12)+(13)**, texto primario leído por bytes | salir del **intended purpose** | 🔵 **ENGANCHA al proveedor** (arts. 9, 13, 14) |
> | **North America** | **common law de agencia** (no hay norma federal) | salir del **scope of authority** | 🔴 **EXCULPA al principal** — *«this conduct would fall outside the scope of their agency, and so the principal would not be vicariously liable»* (extracto servido por el buscador, Just Security) |
> | **APAC** | **IMDA**, *discussion paper* 20-05-2026 | usa «imprevisible» **y no lo define** | ⚪ declara que no hay titular |
> | **LATAM** | ninguno en vigor | — | ⚪ doctrina civil general |
>
> 🔑 **Las dos regiones con doctrina keyean la responsabilidad a la DESVIACIÓN, en direcciones
> opuestas, y NINGUNA tiene nada que decir del agente QUE NUNCA SE DESVÍA.** Europa necesita la
> desviación para enganchar; Norteamérica la usa para soltar. **El caso intra-ámbito cae entre las
> dos.**
>
> 🔴🔴 **Y EL DEFECTO FATAL DE LA DOCTRINA MÁS AFILADA: el `Restatement (Third) of Agency` dice que
> *«a computer program is not capable of acting as a principal or an agent as defined by the common
> law»*.** ⇒ **La única región cuyo test de ámbito está realmente definido DECLARA AL SUJETO
> INELEGIBLE PARA EL TEST.** El instrumento es perfecto y la parte está fuera de su alcance. **Es la
> inversión del pase 66 girada un cuarto de vuelta: allí la precisión era inversa a la cobertura;
> aquí la precisión es MÁXIMA y el sujeto no califica.**
>
> ⚠️ **LA RESERVA, Y VA PRIMERO PORQUE DECIDE CUÁNTO VALE TODO LO ANTERIOR.** El texto del artículo 3
> **no se leyó en el Diario Oficial**: se leyó en un **MIRROR en GitHub** —
> [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph),
> ⚠️ **1 ★, SPDX `NOASSERTION`, último push 2026-07-24** — cuyos ficheros declaran en su propio
> frontmatter `source: "OJ L, 2024/1689, 12.7.2024"` y `status: "authoritative-text"`. **Bytes
> leídos:** `intended purpose` 1.492 B (`sha256_12 544d7b9c55eb`), `reasonably foreseeable misuse`
> 1.046 B (`36c999650856`), `AI system` 4.671 B (`e1e78dcb91a4`). **Es una TRANSCRIPCIÓN DE TERCERO
> leída por bytes, no es el DOUE**, y la URL de `eur-lex` que el propio mirror imprime **tampoco
> resuelve desde esta sesión**. ⇒ **Sube de categoría frente al comentario secundario y NO llega a
> primario.** Se marca así en cada uso. `2066-G1` queda **parcialmente pagado**, no cerrado.
>
> 🥇 **Y la transcripción ya pagó su precio de entrada: el comentario secundario situaba estas
> definiciones en los puntos (24) y (25). Están en el (12) y el (13).** Tercer dato de este pase en
> que el canal secundario republica algo incorrecto (los otros dos: NocoBase «AGPL-3.0», derogada el
> 16-11-2026; y Colorado «efectiva 2026-06-30», que el pase 66 ya registró en disputa).
>
> 🔧 **LO VENDIBLE, Y POR PRIMERA VEZ EL OBJETO EXISTE Y TIENE LICENCIA PERMISIVA.** El entregable es
> el objeto que reconcilia los dos ámbitos: **un REGISTRO DE CONCESIÓN de runtime que pueda
> contrastarse contra el `intended purpose` documental del proveedor.** La industria no lo envía —
> `P2` lo midió: **3 de 7 marcos tienen algo y sólo 1 de 7 tiene un módulo de permisos de primera
> clase** — pero **[`GetBusbar/busbar`](https://github.com/GetBusbar/busbar) (Apache-2.0)** sí, y es
> la pieza central de la `Receta 204`.

## ✅ Verificación fresca — 2026-12-23, pase 67 · **celda de licencia de DOS CAMPOS** (`spdx_code` de la API + `spdx_content` leído por bytes) + `git ls-remote --symref HEAD` + escalera de familia **ANCLADA A LA LÍNEA DE TÍTULO** (`67-L1`)

### La capa que contesta la Puerta 41 — clasificada por QUÉ MITAD DEL PROBLEMA RESUELVE

Un reclamo de responsabilidad necesita **dos** cosas: **qué se autorizó** y **qué se hizo**. La
industria construyó la segunda mitad en el pase 66 (trazas: 7 de 7) y este pase mide la primera.

| Artefacto | ★ | `spdx_code` (API) | Rama por defecto | ¿Concesión (qué se autorizó)? | ¿Registro (qué se hizo)? | Qué es |
| --- | --- | --- | --- | --- | --- | --- |
| [`GetBusbar/busbar`](https://github.com/GetBusbar/busbar) | 256 | **Apache-2.0** | `main` | 🥇 **SÍ** — *«approved destinations»*, presupuestos, política | 🥇 **SÍ** — *«audit evidence»* | **El único artefacto del plano con las DOS mitades.** *«The self-hosted execution boundary for AI systems»*; gobierna 6 protocolos LLM nativos y declara que **la gobernanza de herramientas MCP y la confianza A2A usan el mismo modelo de frontera de ejecución**. README **15.393 B**, `sha256_12 b141dd1d7433`, **474** ficheros/coincidencias indexados |
| [`maximhq/bifrost`](https://github.com/maximhq/bifrost) | 10.641 | **Apache-2.0** | 🔴 **`dev`** | ⚠️ parcial (gobierno/routing) | ⚠️ parcial | Gateway LLM + **gateway MCP** + gateway de agentes. 🔴 **Su rama por defecto NO es `main`: cualquier censo por bytes que asuma `main` lo declara ausente** (`P4`) |
| [`open-policy-agent/opa`](https://github.com/open-policy-agent/opa) | 12.627 | **Apache-2.0** | `main` | ✅ **SÍ**, genérica | ⚠️ vía *decision logs* | Motor de política de propósito general. **La concesión se escribe en Rego y es un artefacto DURABLE y versionable** — que es exactamente lo que el art. 3 (12) pide y el runtime no da |
| [`cedar-policy/cedar`](https://github.com/cedar-policy/cedar) | 1.980 | **Apache-2.0** | `main` | ✅ **SÍ**, y con semántica formal | ❌ no | Lenguaje de política con análisis formal: permite **demostrar** que una concesión no autoriza una acción, en vez de comprobarlo caso a caso |
| [`permitio/opal`](https://github.com/permitio/opal) | 5.532 | **Apache-2.0** | 🔴 **`master`** | ✅ sincroniza la concesión | ❌ no | Mantiene OPA y Cedar **al día en tiempo real**: es la pieza que impide que la concesión publicada y la vigente diverjan |
| [`oauth2-proxy/oauth2-proxy`](https://github.com/oauth2-proxy/oauth2-proxy) | 15.520 | **MIT** | 🔴 **`master`** | ✅ **SÍ** — *scopes* OAuth | ⚠️ logs de acceso | El modelo de concesión que el ecosistema agéntico acabó usando **sin haberlo diseñado** (ver `P2`) |
| [`modelcontextprotocol/python-sdk`](https://github.com/modelcontextprotocol/python-sdk) | 25.234 | **MIT** | `main` | ⚠️ **SÍ, PERO PRESTADO** — `tests/interaction/auth/test_scopes.py`: son *scopes* de **OAuth**, bajo `auth/` | ❌ no | 🥇 **El único de los 7 marcos cuyo `scope` significa AUTORIZACIÓN y no estructura de código — y lo significa porque lo heredó de OAuth 2.1, no porque la ingeniería de agentes lo inventara** |
| [`pydantic/pydantic-ai`](https://github.com/pydantic/pydantic-ai) | — | **MIT** | `main` | 🥇 **SÍ, de primera clase** — `docs/harness/permissions.md` y `src/pydantic_ai_harness/.../permissions/README.md` | ❌ no | **El único de los 7 con un MÓDULO de permisos propio, con README, dentro del paquete de harness.** Es el control positivo que salva a `P2` de ser «canal caído» |
| [`openclaw/openclaw`](https://github.com/openclaw/openclaw) | **396.682** | **MIT** | `main` | ❌ no medido | ❌ no medido | El artefacto más estrellado del corpus. **Se cataloga por existencia y licencia, NO como capa de gobierno**: no se midió ninguna de las dos mitades y decir otra cosa sería inventar |

**`P3` ACERTADA: 8 de 8 artefactos con licencia conocida son MIT o Apache-2.0 = 100 %** (sellado
≥ 60 %). **Los cinco de la capa de política son Apache-2.0 y los tres de la capa de interfaz son
MIT** — la frontera permisiva/copyleft de este plano **no toca la capa de gobierno en absoluto**, que
es la mejor noticia comercial del pase: **Globant puede construir y empaquetar el objeto de la Puerta
41 sin heredar una sola obligación de copyleft.**

### 🔴 `67-L3` — LA SONDA `in:path` FALLÓ EN LAS DOS DIRECCIONES EN EL MISMO PASE, Y ESO LA RETIRA

Medido sobre los 7 marcos del pase 66 más `busbar`:

- **FALSO POSITIVO:** `pydantic/pydantic-ai` devolvió **33** coincidencias de `scope in:path` y las
  encabeza **`.macroscope/`** — un directorio de una herramienta llamada *macroscope*. **`scope` es
  un SUBSTRING de `macroscope`, `periscope`, `telescope` y `scoped_handles`.**
- **FALSO NEGATIVO:** **`GetBusbar/busbar` dio `0` en `permission in:path` y `0` en `scope in:path`**
  — y es **el artefacto MÁS on-function del plano entero**, con 474 ficheros indexados y un README
  que dice *«execution boundary»* nueve veces.

🥇 **Una sonda que se equivoca en las dos direcciones en la misma medición no se corrige con un
umbral: se retira.** ⇒ **`in:path` queda RETIRADA como sonda de capacidad**, salvo anclada por
palabra. Es la lección `-w` de `energy` reproducida sobre **RUTAS** y no sobre contenido, y es un
mecanismo de ruido **distinto** del portador de fichero de convención (`66-L3`): aquí no hay fichero
portador, hay **SUBSTRING**.

> ## 🔄 Pase 66, 2026-12-23 — **la Puerta 40 tiene respuesta y la da un REGULADOR: «the loss currently falls where it lands». Y la inversión que gobierna el plano: la norma MÁS PRECISA de las cuatro es la que el runtime DERROTA, y la MÁS VAGA es la que lo sobrevive intacta**
>
> La Puerta 39 cerró con que la PLD imputa al integrador comercial del componente «bajo su control».
> La Puerta 40 lleva esa doctrina al único sitio donde se rompe: **un componente que ningún humano
> integró, porque lo eligió el agente en tiempo de ejecución.** No hay acto de integración que imputar.
>
> 🥇🥇🥇 **EL HALLAZGO DEL PASE, Y ES UNA INVERSIÓN DE PRECISIÓN CONTRA COBERTURA.** Las cuatro
> regiones se ordenan al revés de como se las supone:
>
> | Región | Instrumento | ¿Alcanza al componente elegido en runtime? |
> | --- | --- | --- |
> | **EMEA** | **PLD, Directiva (UE) 2024/2853** — nombra el software, nombra el componente y **define** «control» | ⚠️ **sólo por una puerta que nadie diseñó para esto**: el test es de **AUTORIZACIÓN**, no de integración |
> | **APAC** | **IMDA (Singapur), discussion paper de mayo de 2026** — el único regulador del mundo que mira el caso de frente | 🔴 **lo mira y publica que NO HAY RESPUESTA** |
> | **North America** | ninguno; el *safe harbor* sigue siendo propuesta y la OMB **rescindió M-22-18 en enero de 2026** | ❌ no |
> | **LATAM** | ninguno en vigor; **Brasil PL 2.688/2025** en trámite y **México por doctrina civil general** | ✅ **la única formulación que el runtime NO derrota** |
>
> 🔑 **La precisión de la redacción es INVERSAMENTE proporcional a la cobertura de este caso.** La
> norma que más dice —la PLD, que incluye el software en «producto», trata los servicios conexos como
> componentes (recital 17) y define «control»— **ancla el deber a un acto de integración**, y un
> componente resuelto en runtime no tiene ese acto. La regla que menos dice —**México: conducta,
> control y nexo causal, sin regla específica de agentes**— **aterriza el riesgo en QUIEN OPERA el
> agente**, y operar no se interrumpe nunca. ⇒ **El runtime no derrota a la regla vaga. Derrota a la
> regla precisa, y precisamente por donde es precisa.**
>
> 🥇🥇 **Y la frase más útil del pase es de un regulador, no de un despacho.** El *discussion paper*
> de la **IMDA de Singapur** sobre asignación de responsabilidad de agentes de IA dice que la doctrina
> existente puede *«look through»* al actor que hay detrás del agente, y que **cuando todos los
> actores han tomado precauciones razonables y el agente se comporta de forma imprevisible, *«the loss
> currently falls where it lands»*.** ⇒ **Es la Puerta 40 contestada por escrito y en negativo por la
> única autoridad que se la ha planteado.** Para Globant eso no es un vacío: es un **argumento de
> venta con firma oficial** — el cliente no puede trasladar esa pérdida por contrato a nadie, así que
> sólo le queda **reducir su probabilidad**, que es exactamente lo que se le factura.
> ⚠️ **Extracto servido por el buscador; el PDF de la IMDA no se abrió** (`2066-G2`).
>
> ### La capa agente de este plano, medida este pase — 10 filas, dos canales, 0 muertas
>
> | Agente / capa | Repo | Licencia (API) | ★ | Rama por defecto |
> | --- | --- | --- | --- | --- |
> | OpenHands | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | MIT | 96.175 | `main` |
> | MCP servers (referencia) | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 🔴 **NOASSERTION — y la API ACIERTA** | 93.113 | `main` |
> | CrewAI | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | MIT | 62.162 | `main` |
> | AutoGen | [microsoft/autogen](https://github.com/microsoft/autogen) | 🔴 **CC-BY-4.0 (API) · MIT (código)** | 62.042 | `main` |
> | LangGraph | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | MIT | 46.688 | `main` |
> | OpenAI Agents SDK | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | MIT | 31.501 | `main` |
> | MCP Python SDK | [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | MIT | 25.230 | `main` |
> | Pydantic AI | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | MIT | 21.887 | `main` |
> | Bifrost (gateway) | [maximhq/bifrost](https://github.com/maximhq/bifrost) | Apache-2.0 | 10.628 | ⚠️ **`dev`** |
> | Microsoft Agent Framework | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | MIT | 461 | `main` |
>
> **10 filas, no 10 ejemplos.** Las 10 verificadas por **DOS canales** (`search/repositories` por
> licencia y estrellas; `git ls-remote --symref` por existencia y rama). **20 de 20 vivas en ambos**,
> control negativo `gmilano/repo-inventado-control-p66` disparando en los dos (`422` en la API,
> `refs=0` en `ls-remote`). **`P4` ACERTADA: 8 de 10 = 80 % MIT/Apache-2.0** (sellado ≥ 60 %), **y las
> dos que no lo son, no lo son por SUCIEDAD sino por DOBLE CONCESIÓN y por TRANSICIÓN** — ver abajo.
>
> ### 🔴 El NOVENO estado de licencia, en un repo de 93.113 ★: la concesión no es del REPO ni del FICHERO, es de la CONTRIBUCIÓN
>
> `modelcontextprotocol/servers` sirve un `LICENSE` de **12.227 B** (`sha256_12 0382b0057770`) cuya
> primera línea no es una concesión sino un **aviso de mudanza**:
>
> > *«The MCP project is undergoing a licensing transition from the MIT License to the Apache License,
> > Version 2.0. […] Contributions made by authors who originally licensed their work under the MIT
> > License and who have not yet granted explicit permission to relicense **remain licensed under the
> > MIT License**. No rights beyond those granted by the applicable original license are conveyed.»*
>
> 🔑 **El discriminante es «¿este autor consintió el relicenciamiento?», y esa respuesta NO ESTÁ EN EL
> REPOSITORIO.** ⇒ **La licencia de una línea cualquiera de este repo es INDECIDIBLE desde el repo.**
> No es el séptimo estado de `education` (un `LICENSE` que es un verso), ni el octavo de `energy` (una
> RENUNCIA, CC0), ni el puntero IPR de `securitytxt`: es **AMBIGÜEDAD POR TRANSICIÓN**, y es el primer
> estado de los nueve en que **`NOASSERTION` es la respuesta CORRECTA y no un falso negativo.**
> 🔧 **Consecuencia para Globant, directa:** al tomar código de aquí, **la fecha de la copia es un dato
> jurídico**, y hay que registrarla. Un censo que resuelva este repo a un SPDX —el que sea— miente.
>
> 🔴 **`P8` REFUTADA, en el eje exacto que el pase 65 nombró y selló igual.** `microsoft/autogen`
> (★62.042) sirve **`LICENSE` = CC-BY-4.0** (18.650 B, `CC` ×18) y **`LICENSE-CODE` = MIT** (1.141 B,
> `MIT` con `-w` = 1). La API **asertó CC-BY-4.0**: para un repositorio de código, **eligió la licencia
> del CONTENIDO**. Eso **no es infra-reporte** (hay aserción) **ni sobre-reporte** (no concede de más):
> es **MAL-SELECCIÓN**, un TERCER valor que la unidad «dirección» no puede expresar. El pase 65 ya
> descubrió que su unidad era estrecha, **la volvió a sellar como dirección, y este pase la paga.**
> 📌 **`66-L1` para la flota: la celda de licencia necesita DOS campos —`spdx_code` y `spdx_content`—
> porque un solo campo obliga a la API a elegir, y elige mal en los repos que más se usan.**

> ## 🔄 Pase 64, 2026-12-22 — **la Puerta 38 no tiene capa de agente porque la familia de licencia sigue al VERBO, no a la capa: todo lo que MIDE criticidad es permisivo y las DOS únicas cosas que PAGAN son copyleft fuerte**
>
> La Puerta 37 cerró que el fabricante europeo debe avisar al mantenedor. La Puerta 38 pone el
> dinero encima: **¿quién paga el arreglo?** La respuesta medida es que **nadie**, y el hueco tiene
> forma: el art. 13(6) del CRA transfiere **un artefacto** (el parche) y **no transfiere la
> moneda**, y el destinatario no está obligado a aceptarlo, integrarlo ni a existir.
>
> 🥇 **El hallazgo de esta página: la licencia no sigue a la capa, sigue al VERBO.** Afina el
> hallazgo 4 del pase 64 de `energy` —*la familia de licencia es propiedad de la CAPA*— un piso más
> arriba. Medido hoy en este plano: **lo que MIDE es permisivo** (`ossf/criticality_score`
> Apache-2.0, `ossf/scorecard` Apache-2.0, `opensource-observer/oss-funding` Apache-2.0) y **lo que
> PAGA es copyleft fuerte, las dos únicas filas sin excepción** (`drips-network/app` **GPL-3.0**,
> `ecosyste-ms/funds` **AGPL-3.0**, 34.523 B leídos). ⇒ **Globant puede empaquetar la medición y no
> puede empaquetar el pago.** El agente que diga *«este componente es crítico»* es MIT/Apache; el
> que diga *«y aquí están los 40.000 €»* obliga a abrir el producto entero.
>
> 🔴 **`P4` REFUTADA, y por exactamente 2.** Se selló que **cero** repositorios on-function sabrían
> **EMITIR** una afirmación de coste. Son **dos**, y las dos son las de arriba. El test del verbo
> acertó en que la clase es escasa y falló en que fuera vacía: **la clase existe y está
> jurídicamente fuera de alcance, que es un resultado peor que la ausencia** — una ausencia se
> rellena escribiendo código, una incompatibilidad de licencia no.

> ## 🔄 Pase 63, 2026-12-22 — **la capa que contesta la Puerta 37 sabe VALIDAR el destinatario y no sabe ESCRIBIRLE: de 22 artefactos del pase 62, CINCO tocan el campo del contacto de seguridad y CERO emiten un informe hacia arriba**
>
> El pase 62 cerró que el `pedigree` de CycloneDX sabe decir *qué hay* y no *quién lo tocó*. La
> Puerta 37 pregunta por el **destinatario**: si el CRA obliga al fabricante a avisar al
> **mantenedor** del componente que vendorizó, ¿a quién se le escribe?
>
> 🥇🥇🥇 **El sobre (`P5`) se selló diciendo que ningún campo del `pedigree` nombra a un mantenedor.
> ACIERTA — y por eso mismo el pase 62 miró al sitio equivocado. El campo EXISTE, y está a un
> elemento de distancia:** `externalReferences[].type = "security-contact"`, **uno de 43 valores del
> enum de `bom-1.6.schema.json` (262.666 B leídos por bytes)**, cuya definición publicada dice
> literalmente: *«Specifies a way to contact the maintainer, supplier, or provider in the event of a
> security incident»*, con `mailto:` (RFC-2368), `tel:` (RFC-3966) y `dns:` (RFC-4501, Security TXT)
> como formas de URI.
>
> 🥇🥇 **Y el dato que lo vuelve estructural: `maintainer` NO EXISTE como tipo en los 43.** El
> mantenedor aparece en el esquema **exactamente una vez y en una sola capacidad: la de receptor de
> un aviso de seguridad.** ⇒ **`63-L1`: el formato sí sabe decir QUIÉN, pero sólo para este deber.
> La cadena de la Puerta 37 no se rompe en el FORMATO: se rompe en la ADOPCIÓN.**
>
> 🔴 **`P4` ACIERTA y por el margen máximo.** Sobre los 22 artefactos no-sustrato del pase 62:
> `anchore/grype` (1), `anchore/syft` (1), `guacsec/guac` (1), `cdxgen/cdxgen` (7) e
> `interlynk-io/sbomqs` (3) **tocan** el token `security-contact` — **y los cinco lo llevan como
> copia del enum, como fila de tabla o como control de calidad. CERO lo EMITEN hacia el mantenedor.**
> El más cercano es `sbomqs`, que **puntúa** si un SBOM nombra un contacto: un juez, no un remitente.

> ## 🔄 Pase 62, 2026-12-22 — **la clase de agente que contesta la Puerta 36 existe y está toda en Apache-2.0, pero sólo sabe decir QUÉ hay: de 17 herramientas verificadas, 2 saben decir QUIÉN modificó**
>
> El pase 61 cerró que **nadie es custodio de una bifurcación** y que la bifurcación interna
> convierte al cliente en **fabricante**. La Puerta 36 baja un piso y pregunta por el objeto que
> *no es un fork*: **la copia vendorizada dentro de un subdirectorio, parcheada a mano, sin remoto
> que la delate.** El sobre predijo (`P2`) que el sustrato sería Apache-2.0 y la capa de
> herramienta **MIT**, importando `64-L4` de `energy`.
>
> 🔴 **`P2` PARTIDA, y la mitad rota es la interesante: la capa de herramienta NO es MIT, es
> Apache-2.0 igual que el sustrato — 14 de 17, con MIT en 2 de 17 (11,8 %).** `64-L4` decía que la
> familia de licencia es propiedad de la CAPA. Aquí las dos capas coinciden, así que **la capa no
> era la causa: era un proxy del TIPO DE AUTOR.** Este plano lo escriben consorcios y fundaciones
> —OWASP, Linux Foundation, OpenSSF, CNCF— y **un consorcio firma Apache-2.0 en todas sus capas**
> (`62-L2`).
>
> 🥇 **Y el hallazgo de función: de los 17 artefactos, sólo `in-toto/attestation` y el `pedigree`
> de CycloneDX (vía `commits[]` y `patches[]`) nombran un ACTOR. Los 15 restantes inventarían
> COMPONENTES.** Es `64-L8` de `energy` reproducido en otro plano: **el hueco es de SUJETO, no de
> capacidad.** Un cliente puede saber en una tarde qué versión vendorizó; no puede saber quién la
> parcheó.

> ## 🔄 Pase 61, 2026-12-22 — **la clase de agente que contesta la Puerta 35 no existe, pero el ESQUEMA que necesitaría sí: es Apache-2.0, obliga a nombrar un mantenedor, y lo nombra con el TIPO JURÍDICO EQUIVOCADO**
>
> El pase 60 cerró que el rol de custodio **se constituye por conducta y nunca se transmite**. La
> Puerta 35 pregunta entonces **quién es custodio de una bifurcación**, y el sobre de este pase
> predijo **cero artefactos permisivos** con un campo legible por máquina de linaje (`C5`).
> **Refutado dos veces**, y la segunda la encontró **el censo de ruido**, que es la primera vez que
> una sonda de ruido de esta KB devuelve el artefacto más on-function del pase:
>
> | Artefacto | Repo | Licencia | ★ | Último push | Qué publica |
> | --- | --- | --- | --- | --- | --- |
> | **Fork Metadata Standard (FMS)** | [SAP/fork-metadata-standard](https://github.com/SAP/fork-metadata-standard) | **Apache-2.0** (insignia API) | **5** | **2026-06-17** | `FORK.yaml`: `upstream_project` (repo, rama, SPDX, autores, `purl`) + `details.maintainer` **obligatorio** + `upstream_sync.status` de 3 valores |
> | **CycloneDX `pedigree`** | [CycloneDX/specification](https://github.com/CycloneDX/specification) | **Apache-2.0** | 597 | 2026-12-17 | `ancestors` / `descendants` / `variants` / `commits` / `patches`, y la descripción normativa **dice la palabra «fork»** |
>
> 🥇🥇 **Y aquí está el hallazgo que decide una arquitectura: el único campo publicado que contesta
> la pregunta la contesta con el TIPO JURÍDICO EQUIVOCADO.** FMS obliga a
> `fork.details.maintainer`, y su propio ejemplo lo rellena con
> `"Max Mustermann <max.mustermann@example.com>"` — **una persona física con un correo**. La CRA
> exige que el custodio sea una **persona jurídica**, *«a legal person … company or foundation»*
> ([[CRA Article 3(14)]], leído en `orcwg/cra-hub`). ⇒ **Un `FORK.yaml` conforme al estándar
> produce un responsable que el reglamento no admite.** Es la misma forma que `energy` 64 midió con
> `AgentCredential.photo` (correcto en Pensilvania, inútil en México): **el suministro existe y está
> desplazado un nivel ontológico.**
>
> 🔴 **Lo que NO cambia: ninguno de los agentes de esta tabla contesta la Puerta 35.** Los once
> verificados hoy son andamiaje de orquestación. **El artefacto que decide quién sostiene una
> bifurcación es un ESQUEMA DE METADATOS, no un agente** — y su adopción medida es **CERO**
> (ver `repos/trending.md`, pase 61: las 20 «adopciones» aparentes son un defecto del tokenizador
> de `filename:`). **La capa agéntica se compone POR ENCIMA de un campo que nadie rellena todavía,
> y por eso el entregable de Globant aquí es RELLENARLO, no consumirlo.**

## ✅ Verificación fresca — 2026-12-22, pase 65 · `search/repositories` (SPDX de la API) + licencia **leída por bytes contra `raw.githubusercontent.com`, que SÍ responde 200** + `git ls-remote --symref HEAD` como primera sonda

> 🥇🥇🥇 **EL CANAL DE VERIFICACIÓN QUE ESTA KB LLEVABA CINCO PASES DANDO POR CIEGO ESTABA AL LADO.**
> `curl -sI https://github.com/<slug>` devuelve **403** (sexto pase consecutivo, `2064-G8`), y de ahí
> se concluyó cinco veces que el paso de verificación del prompt de flota era inejecutable. **Hoy se
> midió el host contiguo: `curl -s https://raw.githubusercontent.com/<slug>/<rama>/LICENSE` devuelve
> `200` y el fichero entero.** Lo que fallaba no era `curl` ni la red: era **el HOST** (`github.com`
> sirve HTML tras un WAF) **y el MÉTODO** (`-I`, es decir `HEAD`). ⇒ **`2064-G8` PAGADO** y la
> licencia de este pase se lee por bytes en el mismo movimiento que verifica la existencia.
>
> 🔴 **Y la sonda sigue necesitando DOS canales, porque sólo la CONJUNCIÓN es veredicto:**
> `All-Hands-AI/OpenHands` → API **`NOTFOUND`** + `ls-remote` **`refs=2`** ⇒ **RENOMBRADO**;
> `SAP/cla-assistant` → API **`NOTFOUND`** + `ls-remote` **`refs=0`** ⇒ **NO EXISTE**, la misma firma
> exacta que el control inventado `gmilano/repo-inventado-control-p65`. **`ls-remote` afirma «vivo» de
> un nombre muerto porque sigue el redirect en silencio; la API sola no distingue renombrado de
> inexistente.** Ver `E65-L1`.

### La capa agente de este plano — 13 artefactos, licencia por los dos canales

| Agente / framework | Repo | ★ | Licencia (API) | Licencia (bytes) | Rama | Estado |
| --- | --- | --- | --- | --- | --- | --- |
| **OpenHands** | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96.134 | MIT | **MIT, 1.076 B** | `main` | 🔴 **canónico NUEVO**; `All-Hands-AI/OpenHands` es el nombre que aún imprimen todas las listas |
| **OpenClaw** | [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396.622 | MIT | **MIT, 1.076 B** | `main` | vivo, `pushed 2026-12-22` |
| **Langflow** | [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | 157.437 | MIT | — | `main` | vivo |
| **CrewAI** | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 62.141 | MIT | — | `main` | vivo |
| **AutoGen** | [microsoft/autogen](https://github.com/microsoft/autogen) | 62.047 | **CC-BY-4.0** | 🔴 **DOBLE: `LICENSE` 18.650 B CC-BY-4.0 · `LICENSE-CODE` 1.141 B MIT** | `main` | `pushed 2026-11-12` |
| **LlamaIndex** | [run-llama/llama_index](https://github.com/run-llama/llama_index) | 53.363 | MIT | — | `main` | vivo |
| **LangGraph** | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46.653 | MIT | — | `main` | vivo |
| **OpenAI Agents SDK** | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31.487 | MIT | — | `main` | vivo |
| **Temporal** | [temporalio/temporal](https://github.com/temporalio/temporal) | 25.214 | MIT | — | `main` | durabilidad; el reloj de los agentes de larga duración |
| **Pydantic AI** | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | 21.871 | MIT | — | `main` | vivo |
| **Bifrost** (gateway) | [maximhq/bifrost](https://github.com/maximhq/bifrost) | 10.609 | Apache-2.0 | — | `main` | 🔴 **la lista semanal nombra el PRODUCTO, y `bifrost in:name` devuelve sólo forks de 0 ★** |
| **AG2** | [ag2ai/ag2](https://github.com/ag2ai/ag2) | 5.146 | Apache-2.0 | — | `main` | vivo |
| **Microsoft Agent Framework** | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | 455 | MIT | — | `main` | ★455: **la prensa lo coloca como «el de empresa» y el corpus aún no lo respalda** |

🥇 **`P4` ACERTADA y por goleada: 13 de 13 (100 %) en MIT o Apache-2.0**, contra un sellado de ≥ 50 %.
**9 MIT · 3 Apache-2.0 · 1 doble.** Para Globant: **esta capa entera es empaquetable**, y el único
artefacto que exige leer dos ficheros antes de decidir es `autogen`.

🔴 **`autogen` es el hallazgo de licencia del pase, y no es un falso negativo: es un OBJETO
EQUIVOCADO.** La API dice `CC-BY-4.0` **y tiene razón** —`LICENSE` son 18.650 B de *Attribution
4.0*— pero **el código es MIT, en `LICENSE-CODE`**. Un estudio que lea la insignia de la API
**descarta por no empaquetable un código MIT**; uno que asuma MIT **publica la documentación bajo
una licencia que no le corresponde**. **Los dos errores salen del mismo repositorio y de la misma
celda.** Ver `E65-L2` y la Receta 198.

## ✅ Verificación fresca — 2026-12-22, pase 64 · `search/repositories` (SPDX de la API) + licencia **leída por bytes** donde la insignia dice `NOASSERTION` o no hay objeto + **`git ls-remote --symref HEAD` como PRIMERA sonda** (`63-L2` adoptada)

> **Canal declarado:** `gh api repos/{owner}/{repo}` sigue **REFUSADO** para terceros en esta
> sesión, y `search/repositories` sirve el mismo `license.spdx_id` — reproducción nº 3 de `T382`.
> Toda «licencia API» de esta tabla viene de `search/*`. **Ninguna fila se publica por reputación.**

### La capa que contesta la Puerta 38 — clasificada POR VERBO

| Repo | ★ | Licencia (canal) | Verbo | Qué hace de verdad |
| --- | --- | --- | --- | --- |
| [ossf/criticality_score](https://github.com/ossf/criticality_score) | 1.503 | **Apache-2.0** (API) | **MIDE** | Puntúa la criticidad de un proyecto abierto. Es el insumo natural de cualquier reparto de coste, y **no reparte nada**. |
| [ossf/scorecard](https://github.com/ossf/scorecard) | 5.957 | **Apache-2.0** (API) | **MIDE** | Métricas de salud de seguridad. `push` de hoy mismo (2026-12-22T16:28Z). |
| [opensource-observer/oss-funding](https://github.com/opensource-observer/oss-funding) | 21 | **Apache-2.0** (API) | **REGISTRA** | Registro de subvenciones ya concedidas. Mira **hacia atrás**: no asigna, documenta. |
| [funding-manifest/go-funding-json](https://github.com/funding-manifest/go-funding-json) | 14 | **MIT** (API) | **VALIDA** | Parser/validador de manifiestos `funding.json`. **La única pieza permisiva del lado del dinero**, y sólo porque valida sintaxis. |
| [funding-manifest/dir](https://github.com/funding-manifest/dir) | 36 | **AGPL-3.0** (API) | **PUBLICA** | Portal que indexa y rastrea manifiestos `funding.json`. |
| [drips-network/app](https://github.com/drips-network/app) | 54 | **GPL-3.0** (API) | 🔴 **PAGA** | Reparte fondos en un ecosistema de dependencias. **Emite la afirmación de coste.** |
| [ecosyste-ms/funds](https://github.com/ecosyste-ms/funds) | 11 | 🔴 **AGPL-3.0** (**34.523 B leídos**) | 🔴 **PAGA** | Solución de financiación de ecosyste.ms + Open Source Collective. |

**Lectura de la tabla, que es el entregable:** las cinco primeras filas suman **1.574 ★** y son
empaquetables; las dos últimas suman **65 ★** y no lo son. **El mercado ha construido el termómetro
y no la caldera**, y la parte que sí construyó la dejó bajo la licencia que un cliente enterprise
no puede aceptar en su producto.

### Marcos de agentes enterprise — verificados hoy, por si la propuesta necesita la capa de arriba

| Repo | ★ | Licencia (canal) | Nota medida |
| --- | --- | --- | --- |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96.132 | **MIT** (API) | 🔴 **El nombre canónico del índice es `OpenHands/OpenHands`**; ver el censo de nombres abajo. |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 62.140 | **MIT** (API) | Crews por rol. Núcleo abierto; el nivel AMP es aparte. |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46.653 | **MIT** (API) | Grafos de estado explícitos. `push` 2026-12-22T18:16Z. |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31.487 | **MIT** (API) | Flujos multi-agente ligeros. |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | 21.870 | **MIT** (API) | Tipado extremo a extremo. `push` 2026-12-22T18:37Z. |
| [maximhq/bifrost](https://github.com/maximhq/bifrost) | 10.608 | **Apache-2.0** (API) | Pasarela LLM/MCP/agente, API compatible con OpenAI. |
| [ag2ai/ag2](https://github.com/ag2ai/ag2) | 5.146 | **Apache-2.0** (API) | Antes AutoGen. **Apache, no MIT** — los listicles lo dan mal. |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | 455 | **MIT** (API) | Python y .NET. **455 ★**, no el gigante que sugiere la marca. |
| [langgenius/dify](https://github.com/langgenius/dify) | 163.550 | 🔴 **`NOASSERTION`, y la API ACIERTA** (**1.801 B leídos**, primera línea `# Open Source License`) | **No es Apache-2.0.** Es la *Dify Open Source License*. Ver el hallazgo sobre `P7`. |

🔴 **`OpenHands` y el índice, tercer nombre del mismo repositorio:** `git ls-remote` sirve
**`refs=16773` idénticos** para `OpenHands/OpenHands`, `All-Hands-AI/OpenHands` y
`all-hands-ai/OpenHands`, pero `search/repositories` con `repo:All-Hands-AI/OpenHands` devuelve
**`422 Validation Failed`** y sólo `repo:OpenHands/OpenHands` sirve la fila. **El índice está keyed
sólo por el nombre canónico; `ls-remote` sigue los renombrados.** Y peor: la búsqueda por palabra
clave *«OpenHands coding agent»* devolvió `OpenHands/agent-canvas` (★236) y **no devolvió el
repositorio insignia de 96.132 ★ de esa misma organización.** ⇒ **el canal de palabra clave puede
perder la fila más grande del plano que él mismo está enseñando.**

## ✅ Verificación fresca — 2026-12-22, pase 63 · canal `search/repositories` (SPDX de la API) + licencia **leída por bytes** donde la insignia dice `NOASSERTION` + `git ls-remote` (`refs`) para existencia

**La capa de la Puerta 37: quién sabe hablar del destinatario de un aviso de vulnerabilidad.** Las
13 filas son artefactos reales, verificados hoy; **`refs ≥ 1` en las 13** y control negativo
inventado `gmilano/repo-inventado-control-p63` → **`refs = 0`**. La columna *función* dice si el
artefacto **ESCRIBE** el aviso, lo **VALIDA**, o sólo **LLEVA** el vocabulario.

| Proyecto | ★ | Licencia (canal) | Qué hace, y de qué lado de la Puerta 37 cae | Función |
| --- | --- | --- | --- | --- |
| [oasis-tcs/csaf](https://github.com/oasis-tcs/csaf) | 232 | **Términos de especificación en HTML** (bytes, 1.372 B; api=`NOASSERTION`, **y el `NOASSERTION` es CORRECTO**) | El comité OASIS del CSAF 2.0, aprobado por ISO/IEC en mayo de 2025. Es **el formato** del aviso. | sustrato |
| [gocsaf/csaf](https://github.com/gocsaf/csaf) | 75 | **Apache-2.0** (bytes, en `LICENSE-Apache-2.0.txt`; api=`NOASSERTION` ⇒ **la insignia miente**) | Implementación de referencia en Go del BSI alemán: *trusted provider*, agregador y validador de CSAF. **Lo más cercano a un emisor completo.** | ESCRIBE |
| [BSI-Bund/secvisogram](https://github.com/BSI-Bund/secvisogram) | 34 | Apache-2.0 (api) | Editor web de documentos CSAF, también del BSI. **Un humano redacta aquí el aviso que el fabricante manda arriba.** | ESCRIBE |
| [ossf/osv-schema](https://github.com/ossf/osv-schema) | 281 | Apache-2.0 (api) | El esquema OSV: la vulnerabilidad descrita **por paquete y por rango de versiones**, que es como la ve quien vendoriza. | sustrato |
| [openvex/spec](https://github.com/openvex/spec) | 207 | **CC0-1.0** (api) | OpenVEX: el formato mínimo para decir *«esta vulnerabilidad NO me afecta»*. **Es la respuesta, no el aviso.** | sustrato |
| [openvex/discovery](https://github.com/openvex/discovery) | 3 | Apache-2.0 (api) | Localiza documentos VEX asociados a un artefacto. **Resuelve el descubrimiento, no el destinatario.** | VALIDA |
| [vulnlog/vulnlog](https://github.com/vulnlog/vulnlog) | 22 | Apache-2.0 (api) | DSL para llevar el registro de decisiones sobre vulnerabilidades y generar VEX. | ESCRIBE |
| [interlynk-io/sbomqs](https://github.com/interlynk-io/sbomqs) | 96 `refs` | Apache-2.0 (api) | Puntúa la calidad de un SBOM. 🥇 **Toca `security-contact` 3 veces: es el único artefacto del corpus que JUZGA si un SBOM nombra a quién avisar.** | VALIDA |
| [guacsec/guac](https://github.com/guacsec/guac) | 1.594 | Apache-2.0 (api) | Grafo de la cadena de suministro. Lleva `security-contact` (1) y CSAF (15): **sabe leer el aviso, no emitirlo.** | VALIDA |
| [anchore/grype](https://github.com/anchore/grype) | 13.521 | Apache-2.0 (api) | Escáner de vulnerabilidades. CSAF/VEX ×46. **El artefacto más estrellado del plano y no escribe hacia arriba.** | LLEVA |
| [CycloneDX/cyclonedx-go](https://github.com/CycloneDX/cyclonedx-go) | 124 | Apache-2.0 (api) | Biblioteca Go del BOM: expone `security-contact` como tipo de `externalReference`. **El campo pasa por aquí y nadie lo rellena.** | LLEVA |
| [sbom-tool/sbom-tools](https://github.com/sbom-tool/sbom-tools) | 278 | **MIT** (api) | Parsers y comprobaciones de cumplimiento; trae un `docs/CRA_COMPLIANCE.md`. **Único MIT de la capa alta del plano.** | VALIDA |
| [l3montree-dev/devguard](https://github.com/l3montree-dev/devguard) | 251 | 🔴 **AGPL-3.0** (bytes, DEP5 de 34.947 B, `License:` en la línea 4; api=`NOASSERTION`) | Gestión de vulnerabilidades con enfoque CRA. **Medido y DESCARTADO para empaquetar: AGPL.** | ESCRIBE |

🔴 **El recuento que contesta la puerta: de 13, cuatro ESCRIBEN un aviso — y los cuatro lo escriben
para el REGULADOR o para el público, ninguno para el MANTENEDOR del componente.** El destinatario
que la norma inventa es el único para el que no hay emisor.

## ✅ Verificación fresca — 2026-12-22, pase 62 · canal `search/repositories` (SPDX de la API) + licencia **leída por bytes** donde la insignia dice `NOASSERTION` + `git ls-remote` para existencia

**27 de 27 slugs vivos por `refs ≥ 1`; control negativo `gmilano/repo-inventado-control-p62` → `refs = 0`.**
La vida se mide por `refs`, **nunca** por el código de salida de un *pipe* (`64-L2` de `energy`).

### La capa de herramienta — 17 artefactos, y la licencia que el sobre predijo mal

| Agente / herramienta | Repo | Licencia | ★ | Último push | Qué hace en la Puerta 36 |
| --- | --- | --- | --- | --- | --- |
| Trivy | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Apache-2.0 | 41.284 | 2026-12-22 | Escáner de todo: imagen, repo, IaC. Emite CycloneDX y SPDX. **No distingue vendorizado de dependencia.** |
| Renovate | [renovatebot/renovate](https://github.com/renovatebot/renovate) | 🔴 **AGPL-3.0** | 23.612 | 2026-12-22 | Actualiza dependencias declaradas. **No shippable para Globant**; la licencia decide la arquitectura. |
| Grype | [anchore/grype](https://github.com/anchore/grype) | Apache-2.0 | 13.520 | 2026-12-21 | Vulnerabilidades sobre el SBOM que emite Syft. |
| OSV-Scanner | [google/osv-scanner](https://github.com/google/osv-scanner) | Apache-2.0 | 11.856 | 2026-12-22 | Consulta OSV desde *lockfiles* y SBOM. |
| Syft | [anchore/syft](https://github.com/anchore/syft) | Apache-2.0 | 10.110 | 2026-12-20 | **Genera el SBOM.** Es la pieza de entrada de las tres recetas nuevas. |
| Cosign | [sigstore/cosign](https://github.com/sigstore/cosign) | Apache-2.0 | 6.561 | 2026-12-21 | Firma el artefacto y su SBOM. |
| Dependency-Track | [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | Apache-2.0 | 4.653 | 2026-12-22 | **Ingiere CycloneDX y conserva el `pedigree`.** El único con base de datos. |
| Copybara | [google/copybara](https://github.com/google/copybara) | Apache-2.0 | 3.985 | 2026-12-22 | Transforma y sincroniza entre repos: **el parcheo del vendorizado, hecho reproducible.** |
| git-subrepo | [ingydotnet/git-subrepo](https://github.com/ingydotnet/git-subrepo) | **MIT** | 3.627 | 2026-02-09 | Vendoriza un repo dentro de otro conservando historia. ⚠️ Último push hace 10 meses. |
| ORT | [oss-review-toolkit/ort](https://github.com/oss-review-toolkit/ort) | Apache-2.0 | 2.131 | 2026-12-18 | Revisión de licencias y cumplimiento sobre el árbol real. |
| sbom-tool | [microsoft/sbom-tool](https://github.com/microsoft/sbom-tool) | **MIT** | 2.106 | 2026-12-04 | SPDX desde el build. **Uno de los dos MIT del plano.** |
| GUAC | [guacsec/guac](https://github.com/guacsec/guac) | Apache-2.0 | 1.594 | 2026-12-22 | Grafo de procedencia: une SBOM, atestaciones y vulnerabilidades. |
| cdxgen | [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen) | Apache-2.0 | 1.164 | — | Genera CycloneDX **con `pedigree`**. 🔴 Ver abajo: tres nombres, un repo. |
| cyclonedx-cli | [CycloneDX/cyclonedx-cli](https://github.com/CycloneDX/cyclonedx-cli) | Apache-2.0 | 569 | 2026-10-19 | Convierte, fusiona y **valida** CycloneDX. |
| vendir | [carvel-dev/vendir](https://github.com/carvel-dev/vendir) | Apache-2.0 | 420 | 2026-12-19 | **Declara el contenido de un directorio vendorizado en un YAML versionado.** La pieza más on-function del plano. |
| sbomqs | [interlynk-io/sbomqs](https://github.com/interlynk-io/sbomqs) | Apache-2.0 | 336 | 2026-12-21 | **Puntúa la CALIDAD de un SBOM.** Mide si el `pedigree` está poblado o vacío. |
| sbom-action | [anchore/sbom-action](https://github.com/anchore/sbom-action) | Apache-2.0 | 271 | 2026-12-18 | Syft como GitHub Action. |

**Recuento de licencia de la capa de herramienta: Apache-2.0 14 · MIT 2 · AGPL-3.0 1 · sin fichero 0.**
⇒ `P2` **partida**: el sustrato acierta, la capa **refuta** (MIT 11,8 %, no mayoría).

### 🔴 `62-L3` — TRES NOMBRES, UN REPO, Y LOS DOS CANALES SE CONTRADICEN

`repo:CycloneDX/cdxgen` devuelve **`422`**. Pero `git ls-remote` sobre **`CycloneDX/cdxgen`** y sobre
**`AppThreat/cdxgen`** devuelve **`refs = 20` en los dos**, idéntico, y el índice de búsqueda sólo
sirve el tercero: **`cdxgen/cdxgen`**, Apache-2.0, 1.164 ★ (licencia leída por bytes: **11.357 B,
texto canónico**). El proyecto mudó de organización **dos veces**.

🥇🥇 **La ironía está medida, no escrita: la herramienta que registra el `pedigree` de un componente
no se puede direccionar por su propio pedigree de nombres.** Confirma `pase 60` (el índice de
`search/repositories` está *keyed* sólo por el nombre canónico) y lo extiende: **`ls-remote` SIGUE
las redirecciones y por eso dice «vivo» de dos nombres que el índice dice que no existen.** Ningún
canal basta solo.

## ✅ Verificación fresca — 2026-12-22, pase 61 · canal `search/repositories` (SPDX de la API) + licencia **leída por bytes** donde la insignia dice `NOASSERTION`

**Once de once con `pushed_at` de hoy o de ayer.** Donde la API dice `NOASSERTION` **se ha leído el
fichero por bytes en este pase** y se dice qué dice — pagando parte de `2060-G3`, que llevaba un
pase abierto.

| Agente / framework | Repo | SPDX (API) | ★ | Último push |
| --- | --- | --- | --- | --- |
| OpenHands | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | **MIT** | 96.117 | 2026-12-22 |
| CrewAI | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | **MIT** | 62.136 | 2026-12-22 |
| LlamaIndex | [run-llama/llama_index](https://github.com/run-llama/llama_index) | **MIT** | 53.359 | 2026-12-22 |
| LangGraph | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | **MIT** | 46.645 | 2026-12-21 |
| OpenAI Agents SDK | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | **MIT** | 31.482 | 2026-12-22 |
| Semantic Kernel | [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | **MIT** | 28.904 | 2026-12-21 |
| Pydantic AI | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | **MIT** | 21.868 | 2026-12-22 |
| Microsoft Agent Framework | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | **MIT** | 454 | 2026-12-22 |
| Bifrost (pasarela de IA) | [maximhq/bifrost](https://github.com/maximhq/bifrost) | **Apache-2.0** | 10.606 | 2026-12-22 |
| LiteLLM | [BerriAI/litellm](https://github.com/BerriAI/litellm) | 🔴 `NOASSERTION` → **por bytes: licencia PARTICIONADA** (`LICENSE`, **1.435 B**, abre con *«Portions of this software are licensed as follows:»*) | 65.520 | 2026-12-22 |
| `si-tooling` (validador de custodia) | [ossf/si-tooling](https://github.com/ossf/si-tooling) | **Apache-2.0** | 9 | 2026-12-21 |

🥇🥇 **LA TIPOLOGÍA DEL `NOASSERTION`, MEDIDA POR BYTES EN SIETE FILAS, Y SON TRES COSAS DISTINTAS
CON UNA SOLA ETIQUETA.** El pase 58 dejó la regla *«bytes, no insignia»*; este pase la convierte en
una clasificación, porque **la insignia falla por tres causas que exigen tres reacciones opuestas**:

| Causa | Qué pasa realmente | Filas medidas hoy | Reacción correcta |
| --- | --- | --- | --- |
| **1. Excedente alrededor del texto canónico** | el texto es estándar pero lleva prólogo propio, y el detector no lo reconoce | `odoo/odoo` (**43.529 B**, abre *«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3»*) · `orcwg/cra-hub` (**13.277 B**, CC-BY-4.0) | **corregir la fila**: la familia es la que dicen los bytes |
| **2. Partición declarada en prosa** | el repositorio tiene **más de una** licencia según el tipo de artefacto, y **ningún valor SPDX puede expresarlo** | `BerriAI/litellm` (**1.435 B**) · `ossf/security-insights` (**789 B**: *Community Specification License 1.0* para la especificación y **MIT** para el código, con la CSL prevaleciendo en conflicto) · `twentyhq/twenty` (**39.965 B**, *«mostly … AGPLv3»*) | **no corregir nada**: 🥇 **aquí el `NOASSERTION` es CORRECTO y honesto**, y es la primera vez que esta KB puede decirlo |
| **3. No es una licencia abierta** | el fichero es un **acuerdo privado** con nombre de producto | 🔴 `nocobase/nocobase` (**8.592 B**, *«NocoBase License Agreement»*) | **sacar la fila de «open source»**: es la causa peligrosa, porque un lector asume permisivo |

⇒ **`61-L1`: `NOASSERTION` no es un defecto, son tres hechos vestidos con una etiqueta, y sólo uno
de los tres es un error.** La dirección importa: `energy` 64 midió que el error *siempre
sub-reporta*; **la causa 3 va al revés y sobre-reporta apertura**, que es la que cuesta dinero.

## ✅ Verificación fresca — 2026-12-22, pase 60 · canal `search/repositories` (SPDX de la API) + `git ls-remote` para existencia

**Nueve de nueve con `pushed_at` de hoy o de ayer.** Licencia tal y como la publica la API; donde
dice `NOASSERTION` **no se ha leído el fichero por bytes en este pase y por eso no se escribe una
familia inventada**.

| Agente | Repo | Licencia (API) | ★ | Último push |
| --- | --- | --- | --- | --- |
| OpenHands | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | **MIT** | 96.114 | 2026-12-22 |
| CrewAI | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | **MIT** | 62.135 | 2026-12-22 |
| LlamaIndex | [run-llama/llama_index](https://github.com/run-llama/llama_index) | **MIT** | 53.359 | 2026-12-22 |
| LangGraph | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | **MIT** | 46.641 | 2026-12-21 |
| OpenAI Agents SDK | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | **MIT** | 31.480 | 2026-12-22 |
| Pydantic AI | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | **MIT** | 21.868 | 2026-12-22 |
| Microsoft Agent Framework | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | **MIT** | 452 | 2026-12-22 |
| Dify | [langgenius/dify](https://github.com/langgenius/dify) | 🔴 **`NOASSERTION`** | 163.539 | 2026-12-22 |
| LiteLLM | [BerriAI/litellm](https://github.com/BerriAI/litellm) | 🔴 **`NOASSERTION`** | 65.515 | 2026-12-22 |
| Mastra | [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | 🔴 **`NOASSERTION`** | 30.333 | 2026-12-22 |

🔴 **Dato de forma, no de mundo: el repo MÁS ESTRELLADO de la tabla (`dify`, 163.539 ★) es uno de
los tres que la API no sabe clasificar.** La correlación mandato→licencia legible **no existe**: el
`NOASSERTION` se concentra arriba, donde está el producto comercial con licencia propia o de núcleo
abierto. **Tres de diez, y los tres con negocio encima.**

🥇🥇 **DEFECTO DE CANAL MEDIDO HOY Y QUE AFECTA A TODA FILA DE ESTA PÁGINA: `search/repositories`
está indexado SÓLO por el nombre CANÓNICO.** `repo:All-Hands-AI/OpenHands` devuelve **cero** y
`repo:OpenHands/OpenHands` devuelve **MIT, 96.114 ★** — mientras `git ls-remote` devuelve **los
MISMOS 16.768 refs para los dos nombres**, porque git sigue la redirección. ⇒ **Las dos frases son
ciertas a la vez y dicen cosas distintas: el nombre viejo EXISTE como redirección y NO EXISTE como
repositorio.** Control negativo `qwzflarnek/jamas-existio-60-control` = **`refs=0`**, así que el
canal discrimina. **Ningún canal por sí solo verifica Y corrige una fila: `ls-remote` prueba que
algo vive pero NO da el nombre canónico; `search/repositories` da el canónico pero NIEGA el viejo.**

## ✅ Verificación fresca — 2026-12-18, pase 58 · canal `search/repositories` + **licencia leída por bytes**

> Estas filas son **medición de hoy**. La columna de licencia dice **lo que dicen los bytes**, y
> cuando la insignia de la API discrepa, **se escriben las dos**. Existencia comprobada con
> `git ls-remote` (el único de los cinco canales que discrimina): **41 de 41 vivas, 0 muertas.**

| Agente / framework | Repo | Licencia **por bytes** (insignia API) | ★ | Último push | Lectura para una propuesta |
| --- | --- | --- | --- | --- | --- |
| **OpenHands** — agente autónomo de ingeniería de software, autoalojable | [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | **MIT** (MIT) · `LICENSE` 1.096 B, nombra en línea 1 | 95.800 | 2026-12-18 | ✅ **la base más limpia del conjunto**: permisiva sin partición y con push de hoy |
| **CrewAI** — orquestación multiagente por roles y tareas | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | **MIT** (MIT) · 🥇 **ninguna línea nombra familia; decide la cláusula de concesión** | 62.006 | 2026-12-18 | ✅ permisiva, **pero el fichero no se puede clasificar por su título**: hay producto comercial encima del núcleo abierto |
| **LangGraph** — grafos de agentes con estado duradero | [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | **MIT** (MIT) | 46.475 | 2026-12-18 | ✅ el más usado cuando hace falta **control explícito del estado** y reanudación |
| **AutoGen** — conversación multiagente (Python y .NET) | [`microsoft/autogen`](https://github.com/microsoft/autogen) | 🥇 **MIT para el CÓDIGO** (`LICENSE-CODE`, 1.141 B) · **CC-BY-4.0 para los docs** (`LICENSE`, 18.650 B) · insignia: **`CC-BY-4.0`** | 62.007 | 2026-11-12 | 🥇 **NO descartar por la insignia: el código es MIT.** La insignia escogió la licencia documental |
| **Microsoft Agent Framework** — sucesor de producción de AutoGen/Semantic Kernel | [`microsoft/agent-framework`](https://github.com/microsoft/agent-framework) | **MIT** (MIT) | 409 | 2026-12-18 | ⚠️ **joven (409 ★)** pero es la vía declarada de Microsoft a producción; push diario |
| **AutoGPT** — el agente autónomo original + plataforma | [`Significant-Gravitas/AutoGPT`](https://github.com/Significant-Gravitas/AutoGPT) | 🔴 **DOS: `autogpt_platform/` = Polyform Shield · resto = MIT** (insignia `NOASSERTION`) | **188.591** | 2026-12-18 | 🔴 **el nº 1 por estrellas y su PLATAFORMA no es software libre.** Sólo el agente original es MIT |
| **Gemini CLI** — agente de terminal de Google | [`google-gemini/gemini-cli`](https://github.com/google-gemini/gemini-cli) | **Apache-2.0** (Apache-2.0) | 110.049 | 2026-12-18 | ✅ permisiva y con patente; atado al proveedor de modelo |
| **MetaGPT** — compañía de software simulada por roles | [`FoundationAgents/MetaGPT`](https://github.com/FoundationAgents/MetaGPT) | **MIT** (MIT) | 71.786 | 🔴 **2026-01-21** | 🔴 **331 días sin push Y mudado a una fundación.** Parece vivo en cualquier tabla; **no lo está** |
| **DeerFlow** — harness multiagente de investigación (ByteDance) | [`bytedance/deer-flow`](https://github.com/bytedance/deer-flow) | **MIT** (MIT) | 86.597 | 2026-12-18 | ✅ permisiva, APAC, muy activo |
| **OpenAI Agents SDK (Python)** | [`openai/openai-agents-python`](https://github.com/openai/openai-agents-python) | **MIT** (MIT) | 31.340 | 2026-12-18 | ✅ el más simple de auditar; atado al proveedor |
| **LlamaIndex** — ingesta y recuperación para agentes | [`run-llama/llama_index`](https://github.com/run-llama/llama_index) | **MIT** (MIT) | 53.289 | 2026-12-17 | ✅ la capa de datos por defecto del conjunto |
| **MCP servers** — implementaciones de referencia del protocolo | [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) | 🥇 **EN TRANSICIÓN: Apache-2.0 (nuevo y consentido) + MIT (sin consentir) + CC-BY-4.0 (docs)** (insignia `NOASSERTION`) | **92.982** | 2026-12-18 | 🥇 **no es un valor, es un mapa por contribución.** Para un cliente que exige SPDX único, **esto hay que declararlo** |
| **A2A** — protocolo agente-a-agente | [`a2aproject/A2A`](https://github.com/a2aproject/A2A) | **Apache-2.0** (Apache-2.0) | 26.995 | 2026-12-16 | ✅ gobernanza de fundación, permisiva |
| **NeMo Guardrails** — barandillas programables de diálogo | [`NVIDIA-NeMo/Guardrails`](https://github.com/NVIDIA-NeMo/Guardrails) | 🥇 **Apache-2.0 por bytes** (insignia **`NOASSERTION`**) · `LICENSE.md` 654 B, nombra en línea 4 | 7.717 | 2026-12-17 | 🥇 **la insignia la descarta por error: es permisiva y usable.** Nombre nuevo tras mudanza |
| **Guardrails AI** — validadores de entrada/salida | [`guardrails-ai/guardrails`](https://github.com/guardrails-ai/guardrails) | **Apache-2.0** (Apache-2.0) | 7.699 | 2026-12-15 | ✅ complementa a NeMo: valida esquema, no diálogo |
| **Langfuse** — trazas y evaluación de agentes | [`langfuse/langfuse`](https://github.com/langfuse/langfuse) | 🔴 **particionada: «Portions of this software…»** · copyright **ClickHouse, Inc.** (insignia `NOASSERTION`) | 38.779 | 2026-12-18 | 🔴 **leer qué porción antes de autoalojar**, y saber que el proyecto cambió de dueño corporativo |
| **Phoenix** — observabilidad de LLM y agentes (Arize) | [`Arize-ai/phoenix`](https://github.com/Arize-ai/phoenix) | 🔴 **Elastic License 2.0** (insignia `NOASSERTION`) | 12.709 | 2026-12-18 | 🔴 ***source-available*, NO abierta.** Fuera del conjunto MIT/Apache/BSD |
| **LLM Guard** — saneado de prompts y salidas | [`protectai/llm-guard`](https://github.com/protectai/llm-guard) | **MIT** (MIT) | 3.229 | 2026-07-08 | ⚠️ permisiva; **en el borde de la franja de 6 meses**, vigilar |

🔴 **Lo que esta tabla NO dice, y se escribe porque un hueco declarado es información:** ninguna de
estas 18 filas está **ubicada por geografía de dueño** — `gh api repos/{o}/{r}` sigue devolviendo
`403` fuera de `gmilano/*` (**12.ª vez consecutiva**) y **no se infiere país del sufijo del handle**.
Lo único ubicable con evidencia es la **procedencia declarada del patrocinador** (`bytedance` →
APAC, `microsoft`/`google-gemini`/`openai`/`NVIDIA-NeMo` → North America), y eso **no es la
geografía del repositorio**.

## ✅ Verificación fresca — 2026-12-18, canal `search/repositories` (estrellas, SPDX, último push)

> Estas filas son **medición de hoy**, no cita de pase anterior. Donde el SPDX dice `NOASSERTION` la
> licencia **no** es permisiva estándar y la columna lo dice en vez de esconderlo.

| Agente / framework | Repo | SPDX (API) | Estrellas | Último push | Lectura para una propuesta |
|---|---|---|---|---|---|
| OpenHands | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | **MIT** | 95.797 | 2026-12-18 | El agente de ingeniería de software más grande con licencia permisiva. **Dueño nuevo** (ver arriba). |
| Dify | [langgenius/dify](https://github.com/langgenius/dify) | 🔴 **NOASSERTION** | 163.262 | 2026-12-18 | El más estrellado de la categoría **y no es permisivo**: licencia propia basada en Apache-2.0 **con condiciones añadidas**. No prometer «open source» sin leerla. |
| LangChain | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | **MIT** | 150.927 | 2026-12-18 | El sustrato por defecto. Riesgo = acoplamiento a su ritmo de cambios, no la licencia. |
| browser-use | [browser-use/browser-use](https://github.com/browser-use/browser-use) | **MIT** | 123.798 | 2026-12-16 | Control de navegador. La vía cuando el sistema del cliente **no tiene API**. |
| DeerFlow | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | **MIT** | 86.595 | 2026-12-18 | Harness de investigación multiagente, **origen APAC (ByteDance)**. Patrocinio corporativo = riesgo de mudanza (ver tabla de arriba). |
| crewAI | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | **MIT** | 62.005 | 2026-12-18 | Orquestación por roles. El framework **AMP/Enterprise es una capa de pago separada**. |
| LangGraph | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | **MIT** | 46.473 | 2026-12-18 | Grafos de estado con durabilidad. Lo que hace que un proceso de 40 pasos sobreviva a una caída. |
| GraphRAG | [microsoft/graphrag](https://github.com/microsoft/graphrag) | **MIT** | 37.136 | 2026-12-14 | Capa de fundamentación sobre grafo. |
| openai-agents | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | **MIT** | 31.338 | 2026-12-18 | SDK ligero. Menor superficie, menor cierre. |
| Mastra | [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | 🔴 **NOASSERTION** | 30.259 | 2026-12-18 | **Open-core**: Apache-2.0 **más** licencia Enterprise. Misma advertencia que Dify. |
| Semantic Kernel | [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | **MIT** | 28.891 | 2026-12-17 | La vía .NET/Microsoft. El argumento no es técnico, es el estado del contrato del cliente. |
| Letta | [letta-ai/letta](https://github.com/letta-ai/letta) | **Apache-2.0** | 25.761 | **2026-10-18** | Agentes con estado persistente. ⚠️ **Dos meses sin push** — el único de esta tabla que no está caliente. |
| Google ADK | [google/adk-python](https://github.com/google/adk-python) | **Apache-2.0** | 22.704 | 2026-12-18 | Patrocinio corporativo, licencia permisiva. |
| Pydantic AI | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | **MIT** | 21.757 | 2026-12-18 | Salida **tipada y validada** — la pieza que impide que el texto del modelo llegue a un actuador. |
| Presidio | [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | **MIT** | 12.382 | 2026-12-17 | Desidentificación de PII. **Ya fuera de `microsoft/`** (mudanza registrada en un pase anterior, confirmada hoy). |

> **Lectura honesta de esta tabla, en una línea: de los 15, *dos* de los más grandes
> (`Dify` 163k y `Mastra` 30k) NO son permisivos**, y los dos se describen rutinariamente como «open
> source» en las listas de las que esta KB se nutre. **El filtro de licencia hay que correrlo
> siempre, y la insignia SPDX de la API lo resuelve en una llamada.**

> Agent frameworks and platforms Globant can build enterprise solutions on.
> **Focus: MIT / Apache-2.0 / BSD** — the licenses Globant can build on commercially.
> Every row below was verified against the GitHub API on 2026-11-20 (existence,
> SPDX license, stars, description). Licenses reported as `NOASSERTION` by GitHub
> were resolved by reading the repository's actual `LICENSE` file.
>
> **Second pass, 2026-11-20 (later same day):** Tier 0 added. Every Tier-0 row had its
> `LICENSE` file read directly from `raw.githubusercontent.com`, not taken from the badge.
> Tier 1 is unchanged except that OpenClaw moved up into Tier 0, where it belongs.
>
> **Fourth pass, 2026-11-20 (latest): no agent rows changed, and that is the finding.** This pass
> searched by *consequence* rather than by capability — what does an enterprise agent touch that
> has a blast radius? — and the sixteen repositories it found are **none of them agents**. They are
> the layers around the agent: an **agent payments** stack (three competing permissive protocols,
> the most-starred of which is five months idle), **PII de-identification**
> ([data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio), MIT, 11,989 ★ —
> **moved out of `microsoft/`**), **catalog and lineage** as the grounding layer, and
> **[microsoft/graphrag](https://github.com/microsoft/graphrag)** (MIT, 36,699 ★), which this KB had
> never once mentioned. Tables in `repos/foundations.md`; build in `compose/patterns.md` Receta 11.
> **Taken with the third pass, the message to an engagement lead is now unambiguous: the agent is
> the least consequential choice on the page.** Tier 0 and Tier 1 below are unchanged and still
> correct — they are just no longer where the risk or the billable work lives.
>
> **Third pass, 2026-11-20 (later still):** three large MIT repositories that belong in this
> file were found missing entirely — **deer-flow** (85,545 ★, APAC-origin harness),
> **browser-use** (121,597 ★) and **letta** (25,503 ★, stateful agents). Added below. The
> structural finding of this pass is in `repos/foundations.md`: the KB had no **control-plane**
> layer at all — no AI gateway, quotas, usage attribution, cost governance, red-teaming or
> OpenTelemetry instrumentation. Six sections were added there, and they change what this file
> means: picking an agent is now the *smallest* decision in an engagement.

> **Fifth pass, 2026-11-20 (latest): no agent rows changed again — and this time the news is a
> die-off one layer over.** This pass searched by *counterparty* (who is on the other side of the
> agent) and found the surface where the agent meets a human, which four prior passes never
> touched. Three of that layer's best-known repositories are **archived** —
> [Chainlit/chainlit](https://github.com/Chainlit/chainlit) (Apache-2.0, 12,498 ★),
> [langchain-ai/agent-chat-ui](https://github.com/langchain-ai/agent-chat-ui) (MIT, 3,253 ★) and
> [langchain-ai/deep-agents-ui](https://github.com/langchain-ai/deep-agents-ui) (MIT, 1,705 ★) —
> and **none of their READMEs says so.** They share one shape: a standalone chat window in front
> of an agent. Everything live in that layer has the other shape: the agent renders *into* the
> client's own application. See the new section below, `repos/foundations.md`, and
> `compose/patterns.md` Recetas 12–13.

> **Sixth pass, 2026-11-20 (latest): a whole agent *category* was missing, not a row.**
> This pass searched by **first client request** — the thing an enterprise asks for in meeting
> one — and found the **data agent** (text-to-SQL / "ask our data in English") absent from five
> passes of this file. Four live implementations added as **Tier 2** below, three of them
> APAC-origin, plus one 23.8k-star project that has been **archived since March 2026**. The
> category's real deliverable is the semantic layer underneath it, not the agent; see
> `repos/foundations.md` and `compose/patterns.md` **Recetas 14–15**.

> **Seventh pass, 2026-11-20 (latest): no agent rows changed — for the third pass running, and
> the reason is now a finding in its own right.** This pass searched by **the question a client's
> security team asks first**: *when an employee asks the agent something, does the agent only see
> what that employee may see?* The layer that answers it — relationship-based authorization and
> delegated identity — was **absent from all eight files**: `OpenFGA`, `Casbin`, `OAuth` and
> token exchange returned **zero matches** before this pass. It contains **no agents at all**,
> which is why six passes of this file missed it. Four verified engines added in
> `repos/foundations.md` ("The entitlement boundary"), the build is `compose/patterns.md`
> **Receta 16**, and the commercially sharpest result is in `verticals/solutions.md`: in Onyx,
> the most popular open-source enterprise search platform, **document permission sync exists
> only inside the enterprise-licensed `ee/` directory** — verified at file level. Also this
> pass: **`casbin/casbin` moved to the Apache Software Foundation** (rename ledger), and
> **three passes in a row have now found their headline one layer below the agent.** Taken
> together the message to an engagement lead is unchanged and stronger: *the agent is the least
> consequential choice on the page.*

> **Ninth pass, 2026-11-24 (latest): no agent rows changed — for the fourth pass running — and the
> headline is that the *best-known tool in this file's own security perimeter changed owner, name and
> business model, and every roundup still cites the old one.*** This pass searched by **provenance**:
> not *what may the agent read* (seventh pass) or *what may it change* (eighth), but **what is the
> agent made of, and who signs for it.** The layer was empty — `sigstore`, `cosign`, `in-toto`,
> `SLSA`, `syft`, `grype`, `trivy`, `attestation`, `dependency-track`, `guac` and `model card` all
> returned **zero matches across all nine files** before this pass, while `SBOM` appeared only as a
> compliance noun with no tool behind it. The KB could *produce* an inventory and *scan* a skill; it
> could not **prove where anything came from**. Full tables in `repos/foundations.md`; builds in
> `compose/patterns.md` **Recetas 18–19**.
>
> **Three findings that change what is already written in this file.** (1) The MCP scanner this KB's
> adjacent layer depends on, `invariantlabs-ai/mcp-scan`, **is now [`snyk/agent-scan`](https://github.com/snyk/agent-scan)**
> (Apache-2.0, 3,300 ★) — vendor-owned, **requires a `SNYK_TOKEN` before any scan**, and the free tier
> has a **daily usage limit**. The code is permissive; the analysis is a metered service. (2) The PyPI
> name `mcp-scan` is now a **redirect shim** (`requires_dist: ['snyk-agent-scan']`) while the **npm name
> `mcp-scan` is a different tool by a different owner** — so `uvx mcp-scan` and `npx mcp-scan` install
> *unrelated software from unrelated vendors*, and `snyk/agent-scan`'s own README states **there is no npm
> package**. (3) The scanner is itself an attack surface: to read tool descriptions it **executes the
> commands in your MCP config** and connects to remote servers **with your configured headers**, and its
> README declares a **residual DNS-rebinding window**. Table below.


## Tier 0 — The harness layer (new category this pass, all MIT)

The unit enterprises now adopt is not a framework but a **harness**: the agent plus the
permissions it runs under, the systems it can reach, and what it is explicitly forbidden
to do. Salesforce's 2026 framing is the cleanest client-facing definition — *"whose
permissions does it operate under? what systems can it reach, and what is it explicitly
prevented from doing? together, these configurations and integrations comprise the agent's
harness."* That is a procurement question, not a modelling one, which is why it matters here.

Three MIT harnesses are now at a scale no framework in Tier 1 approaches. This corrects
this KB's own earlier claim that OpenClaw led "by a wide margin" — it leads the harness
category, but it is not alone in its order of magnitude.

| Harness | Repo | License (read from `LICENSE`) | Stars | Pushed | What it is |
|---------|------|-------------------------------|-------|--------|------------|
| OpenClaw | [openclaw/openclaw](https://github.com/openclaw/openclaw) | MIT | 394,891 | 2026-11-20 | The AI that really does things. Any OS, any platform. Largest harness; the de facto skill-ecosystem centre of gravity. |
| DeepSeek Harness | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | MIT (c) 2026 DeepSeek | 284,581 | 2026-11-18 | "Everything is a Plugin." Plugin-first harness from DeepSeek. **Absent from this KB until now.** |
| Hermes Agent | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | MIT (c) 2025 Nous Research | 264,904 | 2026-11-20 | "The agent that grows with you." Persistent-memory harness from Nous Research. |
| DeerFlow | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | MIT | 85,545 | 2026-11-20 | "An open-source long-horizon SuperAgent harness that researches, codes, and creates." **APAC-origin (ByteDance)** and **absent from this KB until this pass** — a fourth MIT harness above every Tier-1 framework. Long-horizon framing matters for enterprise: it is built for tasks that run past one context window. |
| Deep Agents | [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | MIT (c) LangChain, Inc. | 31,472 | 2026-11-20 | "The batteries-included agent harness." The LangChain/LangGraph-native option — JS sibling: [langchain-ai/deepagentsjs](https://github.com/langchain-ai/deepagentsjs) (MIT, 1,650 ★). |
| NemoClaw | [NVIDIA/NemoClaw](https://github.com/NVIDIA/NemoClaw) | Apache-2.0 | 23,057 | 2026-11-20 | **The enterprise answer to the other four.** Runs Hermes, LangChain Deep Agents and OpenClaw *more securely* inside NVIDIA OpenShell with managed inference. The only governance-first entry in this tier. |

Also in this tier but a different shape: [anomalyco/opencode](https://github.com/anomalyco/opencode)
(MIT, 228,170 ★) — "the open source coding agent" — and
[morluto/rea](https://github.com/morluto/rea) (MIT, 470,997 ★), an agent-based reverse
engineering tool that is the single most-starred agent repository on GitHub. `rea` is an
application, not a platform; it is listed so nobody is surprised to find something above
OpenClaw in the rankings.

**Why Tier 0 matters commercially:** a client who has already picked a harness has already
made the decisions Globant used to make for them — identity, permission surface, tool
reach. The engagement then starts from *constraining* an adopted harness, not choosing a
framework. See `compose/patterns.md` Receta 7.

## Tier 1 — Permissive license, enterprise-ready (15 verified; OpenClaw moved to Tier 0)

| Agent | Repo | License | Stars | Description |
|-------|------|---------|-------|-------------|
| Langflow | [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | MIT | 156,801 | Building and deploying AI-powered agents and workflows (visual builder). |
| browser-use | [browser-use/browser-use](https://github.com/browser-use/browser-use) | MIT | 121,597 | Python library for AI browser agents. **New to this KB this pass**, and the second-most-starred entry in Tier 1. The practical answer when a client's "API" is a vendor web portal with no API at all — common in insurance, logistics and public-sector filing. Treat the browser as a tool that needs sandboxing and credential scoping like any other. |
| OpenHands | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | MIT | 93,898 | AI-driven software development agents. |
| Mem0 | [mem0ai/mem0](https://github.com/mem0ai/mem0) | Apache-2.0 | 69,277 | The memory layer for AI agents — drop-in memory infrastructure. |
| CrewAI | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | MIT | 61,126 | Orchestrating role-playing, autonomous AI agents in collaborative crews. |
| goose | [aaif-goose/goose](https://github.com/aaif-goose/goose) | Apache-2.0 | 56,815 | Extensible AI agent that installs, executes and edits — beyond suggestions. |
| LangGraph | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | MIT | 45,191 | Build resilient, stateful agent graphs with durable execution. |
| Agno | [agno-agi/agno](https://github.com/agno-agi/agno) | Apache-2.0 | 43,244 | The self-managing agent platform. |
| DSPy | [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | MIT | 39,152 | Programming — not prompting — language models; compiles/optimises pipelines. |
| AgentScope | [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) | Apache-2.0 | 36,363 | Build and run agents you can see, understand and trust. **APAC-origin.** |
| OpenAI Agents SDK | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | MIT | 30,784 | Lightweight framework for multi-agent workflows. |
| Sim | [simstudioai/sim](https://github.com/simstudioai/sim) | Apache-2.0 | 30,164 | Collaborative workspace to build, deploy and monitor agents (`apps/sim/ee` carve-out). |
| Semantic Kernel | [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | MIT | 28,790 | Integrate LLM technology into apps; strong .NET/Java enterprise story. |
| Letta | [letta-ai/letta](https://github.com/letta-ai/letta) | Apache-2.0 | 25,503 | Platform for **stateful** agents — advanced memory that learns and self-improves over time (the MemGPT lineage). New to this KB. **Caveat: last pushed 2026-10-18**, the only entry here over a month idle; verify activity before committing. |
| Pydantic AI | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | MIT | 21,312 | Typed Python agents, realtime voice, embeddings; every model/provider. |
| PraisonAI | [MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI) | MIT | 9,365 | **Private AI agents for highly regulated teams**, self-hosted. |
| AG2 | [ag2ai/ag2](https://github.com/ag2ai/ag2) | Apache-2.0 | 5,076 | AG2 (formerly AutoGen): the open-source AgentOS. |

Also permissive and worth knowing for JVM shops:
[agentscope-ai/agentscope-java](https://github.com/agentscope-ai/agentscope-java) — Apache-2.0, 6,435 ★ —
distributed, production-grade, long-running agents on the JVM.
And, new this pass, [Atmosphere/atmosphere](https://github.com/Atmosphere/atmosphere) —
Apache-2.0, 3,835 ★, pushed 2026-11-20 — a portable agent runtime where one `@Agent` class runs
over Spring AI, LangChain4j or a vendor SDK, which is how a JVM shop avoids re-writing agents
when it changes model provider.

## Tier 2 — Popular but license-restricted (use with care)

These are heavily used in the market, so the studio must be able to discuss them —
but they are **not** clean MIT/Apache, and that changes what Globant can ship.
Licenses below were read from each repo's `LICENSE` file, not from GitHub's badge.

| Agent | Repo | Real license | Stars | Commercial constraint |
|-------|------|--------------|-------|----------------------|
| n8n | [n8n-io/n8n](https://github.com/n8n-io/n8n) | Sustainable Use License ("fair-code") | 211,510 | Not OSI open source. Restricts hosting-as-a-service; non-`master` branches are explicitly unlicensed. |
| Dify | [langgenius/dify](https://github.com/langgenius/dify) | Modified Apache-2.0 + extra conditions | 161,564 | Multi-tenant-service and branding conditions added on top of Apache-2.0. |
| Onyx | [onyx-dot-app/onyx](https://github.com/onyx-dot-app/onyx) | MIT core + `ee/` enterprise carve-out | 33,488 | Core is MIT; everything under `ee/` is separately licensed. **Seventh pass, verified at file level: the carve-out contains document permission sync** — `backend/ee/onyx/external_permissions/` returns 200 and there is **no copy outside `ee/`** (404). The MIT build therefore retrieves over a flat index for every user. See `verticals/solutions.md`. |
| Mastra | [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | Apache-2.0 core + `ee/` carve-out | 29,691 | TypeScript framework; `ee/` directories separately licensed. |
| Activepieces | [activepieces/activepieces](https://github.com/activepieces/activepieces) | MIT core + `packages/ee/` carve-out | 25,638 | ~400 MCP servers bundled; enterprise packages carved out. |
| AutoGen | [microsoft/autogen](https://github.com/microsoft/autogen) | CC-BY-4.0 (per GitHub) | 61,955 | **Legacy.** Superseded — active work moved to AG2 and Microsoft Agent Framework. Do not start new work here. |

## The agent-to-user layer — not agents, but where the agent meets the employee (new this pass)

Everything above decides what the agent *is*. This decides whether anyone uses it. Four prior
passes of this KB went from framework → harness → control plane → blast radius without once
naming the surface the user actually sees, which is also where an engagement is judged.

Licences below were **read from each repository's `LICENSE` file**; stars and push dates are from
the GitHub API on 2026-11-20.

| Piece | Repo | Licence | ★ | Pushed | Role |
|-------|------|---------|---|--------|------|
| AG-UI protocol | [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) | MIT | 20,766 | 2026-11-20 | **The third protocol.** MCP = agent↔tool, A2A = agent↔agent, AG-UI = agent↔user. Open and free to implement without CopilotKit's framework. |
| Frontend stack | [CopilotKit/CopilotKit](https://github.com/CopilotKit/CopilotKit) | MIT | 38,842 | 2026-11-20 | React/Angular/mobile/Slack implementation; authors of AG-UI. $27M Series A May 2026 (Seattle). |
| A2UI | [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) | Apache-2.0 | 17,690 | 2026-11-20 | Google-origin, announced 15 Dec 2025, 1.0 shipped. Agent streams **layout data, not code**; client holds a catalog of pre-approved components. The strongest *security* story in the layer. |
| json-render | [vercel-labs/json-render](https://github.com/vercel-labs/json-render) | Apache-2.0 | 19,791 | 2026-11-19 | Vercel's generative-UI framework. |
| openui | [thesysdev/openui](https://github.com/thesysdev/openui) | MIT | 15,375 | 2026-11-20 | A third self-declared "open standard" for the same slot. |
| Chat surface | [assistant-ui/assistant-ui](https://github.com/assistant-ui/assistant-ui) | MIT | 13,351 | 2026-11-20 | The live React chat library — the replacement for the archived LangChain UIs. |
| React SDK | [tambo-ai/tambo](https://github.com/tambo-ai/tambo) | MIT | 11,221 | 2026-11-18 | Generative UI SDK for React. |
| Mobile | [flyerhq/flutter_chat_ui](https://github.com/flyerhq/flutter_chat_ui) | Apache-2.0 | 2,381 | 2026-11-19 | Flutter; for a phone-first workforce (field service, retail floor, logistics). |
| Human approval | [humanlayer/humanlayer](https://github.com/humanlayer/humanlayer) | Apache-2.0 | 12,919 | 2026-11-16 | The agent requests a human decision as a typed call, not a politely-worded prompt. |
| Agent management | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | MIT (`LICENSE` on `master`) | 115,408 | 2026-11-20 | "The open-source app everyone uses to manage agents at work." More starred than all of Tier 1 combined. |

**Four permissive standards, no foundation steward, within one order of magnitude of each other.**
That is the opposite of the tool layer, where MCP won and then moved to the Linux Foundation
(`intel/trends.md` §5). **So what:** at the presentation layer a 2026 engagement is placing a
bet, not following a standard. Have the agent emit **structured UI intent** and keep the renderer
behind an adapter, so the bet is reversible. Google states A2UI was built with partners including
the AG-UI/CopilotKit team, so these are overlapping camps rather than clean rivals — do not sell
them to a client as a two-horse race.

**Archived — check whether the client already standardised on one:** `Chainlit/chainlit`
(Apache-2.0, 12,498 ★, Paris-origin, last push 2026-09-18), `langchain-ai/agent-chat-ui` (MIT,
3,253 ★), `langchain-ai/deep-agents-ui` (MIT, 1,705 ★). Also stale, not archived:
[agno-agi/agent-ui](https://github.com/agno-agi/agent-ui) (MIT, 1,879 ★, last push 2026-05-08).
A client on Chainlit has an archived dependency carrying their whole agent front end, and their
README will not have told them. **That is a migration engagement with a deadline the client has
not noticed yet.**

**Also new in this tier's neighbourhood:** [Atmosphere/atmosphere](https://github.com/Atmosphere/atmosphere)
(Apache-2.0, 3,835 ★, pushed 2026-11-20) — "portable AI agent runtime for the JVM: one `@Agent`
class runs on Spring AI, LangChain4j and others." It is the JVM answer this KB had only one entry
for, and it matters for Japan/Korea cores (`compose/patterns.md` Receta 6).

## Gaps found this pass — read before planning an engagement

- **Microsoft Agent Framework (MAF) could not be verified.** Vendor blogs and this
  KB's own earlier passes record "MAF, MIT, ~45k ★, v1.0 on 3 Apr 2026" at
  `github.com/microsoft/agent-framework`. On 2026-11-20 that path returns **404**
  (checked twice, two independent channels: HTTP fetch and GitHub search API),
  and `agent-framework in:name stars:>2000` returns **zero** results. What does
  exist and is verified: [microsoft/agent-framework-go](https://github.com/microsoft/agent-framework-go)
  (MIT, 686 ★), whose README still links to the missing upstream repo, plus
  [microsoft/Agent-Framework-Samples](https://github.com/microsoft/Agent-Framework-Samples) (MIT, 395 ★).
  **Do not promise MAF to a client until the canonical repo is located.** Semantic
  Kernel (MIT, 28,790 ★) is the verified Microsoft-stack fallback.
- **MAF still missing — now confirmed on a third channel.** The earlier pass recorded
  `github.com/microsoft/agent-framework` as 404 via HTTP fetch and the GitHub search API.
  Re-checked this pass through a fourth and fifth probe:
  `raw.githubusercontent.com/microsoft/agent-framework/{main,master}/{README.md,LICENSE}`
  returns **404 on all four**, and `agent-framework in:name user:microsoft` returns 14
  repositories, **none of which is the canonical one** — only
  [microsoft/agent-framework-go](https://github.com/microsoft/agent-framework-go) (MIT, 686 ★),
  [microsoft/agent-framework-durable-extension](https://github.com/microsoft/agent-framework-durable-extension)
  (MIT, 25 ★) and [microsoft/Agent-Framework-Samples](https://github.com/microsoft/Agent-Framework-Samples)
  (MIT, 395 ★), plus workshop and conference repos. A global `agent-framework in:name stars:>500`
  search returns no Microsoft canonical repo either. **Treat MAF as unavailable, not
  unverified.** Verified fallbacks: Semantic Kernel (MIT, 28,790 ★) for the Microsoft stack —
  noting that vendor material describes Semantic Kernel as *folding into* MAF, so the
  Microsoft agent story has no verifiable canonical repository at all right now. For a
  client who needs a Microsoft-shaped answer today, `agent-framework-go` is real and MIT
  but is 686 stars and language-specific.
- **No LATAM-origin agent framework of any scale exists** — re-measured this pass, and the
  number moved slightly. The largest LATAM-origin agent repository found is
  [whitebeardit/agents-team-crafter](https://github.com/whitebeardit/agents-team-crafter)
  (38 ★, **NOASSERTION — no usable license**, last pushed 2026-06-23, Portuguese: *"Cria
  time de agentes de IA por empresas e permite execução e isolamento entre os workspaces"*).
  Last pass measured "one repo, 0 stars"; it is now one repo, 38 stars, still unlicensed and
  five months stale. Also located this pass: the **`latam-gpt` GitHub organisation** (8 public
  repos, Chile/CENIA-led Latam-GPT initiative) — see `intel/market.md` LATAM. Both are
  recorded because an unlicensed repo is a *measured* dead end, not an unexplored one.
- **Star count has decoupled from enterprise suitability — a caveat on this file's own
  rankings.** The GitHub top-40 by stars now contains single-author skill collections:
  [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, 328,581 ★),
  [obra/superpowers](https://github.com/obra/superpowers) (MIT, 322,580 ★) and
  [affaan-m/ECC](https://github.com/affaan-m/ECC) (MIT, 307,599 ★) are each more starred
  than every framework in Tier 1 combined, and each is one person's repository — no CLA,
  no organisational security response, no release governance. Worse for procurement, the
  two largest *unlicensed* repos in the category are enormous:
  [anthropics/skills](https://github.com/anthropics/skills) (**197,931 ★, no `LICENSE`
  file — checked `main` and `master` against five filenames**) and
  [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)
  (**234,677 ★, no `LICENSE` file**, last pushed 2026-04-20). **Implication: stars tell you
  what engineers install, not what Globant may ship.** Rank Tier 1 by license and
  governance; use stars only to know what a client's developers have already pulled in.

---

## Tier 2 — Data agents: the one agent category every enterprise asks for first

**Added sixth pass, 2026-11-20.** Five passes of this file catalogued harnesses, frameworks,
UI surfaces and governance, and never once catalogued the agent an enterprise actually asks for
in the first meeting: *"let us ask our data a question in English."* That agent has its own
category, its own failure mode and its own licence trap, and none of the three were in this KB.

Every row's licence below was established by **reading the repository's own licence file or
package manifest** over `raw.githubusercontent.com`, not from a badge — and in two of the six
cases the badge or the vendor's own marketing page was wrong. Star counts read from the
repository page on 2026-11-20.

| Agent | Repo | Licence (how established) | ★ | Origin | What it is |
|-------|------|---------------------------|---|--------|------------|
| **WrenAI** | [Canner/WrenAI](https://github.com/Canner/WrenAI) | **Apache-2.0 for every code path** — read the `LICENSE` path map; `docs/**` is CC-BY-4.0 | 18.4k | APAC (Canner, Taiwan) | Text-to-SQL agent with its own semantic/modelling layer and an MCP interface. The most complete open implementation of the pattern in this table. |
| **MindsDB** | [mindsdb/mindshub](https://github.com/mindsdb/mindshub) | **MIT** — sidebar and README agree | 39.9k | North America | "The unified workspace where open-source models get things done for you": federates many data sources behind one query surface an agent can use. Most-starred repo in this category by a wide margin. |
| **DB-GPT** | [eosphoros-ai/DB-GPT](https://github.com/eosphoros-ai/DB-GPT) | **MIT** | 20.3k | APAC (China) | "Open-source agentic AI data assistant" — agent framework specialised to the database/BI task rather than a general harness pointed at a warehouse. |
| **XiYan-SQL** | [XGenerationLab/XiYan-SQL](https://github.com/XGenerationLab/XiYan-SQL) | **Apache-2.0** | 1.0k | APAC (China) | Multi-generator ensemble for NL-to-SQL. Self-reported **75.63% EX on BIRD test** and 89.65% on Spider test. Small star count, serious benchmark work — use it as the *technique* reference, not the platform. |

**And one archived repository, recorded because its MIT code is still being copied:**

| Repo | Licence | ★ | Status |
|------|---------|---|--------|
| [vanna-ai/vanna](https://github.com/vanna-ai/vanna) | MIT | 23.8k | **ARCHIVED by the owner on 29 March 2026 — read-only.** |

**Four live agents and one corpse, and that is the honest count.** Vanna is the second
most-starred project in this category and it has been read-only for nearly eight months. This
is the *same shape* as the fifth pass's finding one layer over (three archived chat-UI
repositories whose READMEs did not say so): **in the agent ecosystem, star count survives
death.** A client who searched "open source text to SQL" and sorted by stars has a one-in-two
chance of landing on an archived project. Checking `archived` status is now a standing item
in this KB's method, not an incidental observation.

### The failure mode this category has, stated before the recipe

Text-to-SQL does not fail gradually at enterprise scale — it falls off a cliff, and the cliff
is **schema width**:

- A 2025 study, cited through vendor secondary sources, measures **GPT-4o at 86% execution
  accuracy on academic benchmarks and 6% on enterprise databases with more than 1,000
  columns.** Not degraded — collapsed.
- A **dbt Labs benchmark (April 2026)** measures the repair: routing the question through a
  semantic layer moved Claude Sonnet 4.6 from **90.0% to 98.2%** and GPT-5.3-Codex from
  **84.1% to 100%**. **Read the sample before quoting it: 11 questions against one modelled
  project, run by a semantic-layer vendor.** Directionally consistent with the schema-width
  finding; not a general-purpose accuracy claim, and this KB will not present it as one.
- **Gartner (February 2026), cited secondhand:** by 2028, **60% of agentic analytics projects
  relying solely on MCP will fail** without a consistent semantic layer.

**The engineering conclusion, which is the whole point of this tier:** the agent in this
category is not the deliverable. The **semantic layer underneath it** is the deliverable, and
the agent is the interface onto it. That inverts the usual sales conversation and it is
defensible with the three numbers above. Components in `repos/foundations.md`; the build is
`compose/patterns.md` **Receta 14**.

> **Relationship to what this KB already had.** `compose/patterns.md` Receta 8 step 3 already
> said *"fix the semantics before the reasoning"* and pointed at
> [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology). That advice was right and is
> unchanged. What was missing was everything needed to *act* on it — and, separately, a
> non-NVIDIA option, since `intel/market.md` flags vendor concentration as a live risk in the
> governance layer. Cube, MetricFlow and Malloy are that option.

---

## Tier 1 addition — Google ADK, the framework this KB had missed for eight passes (added eighth pass, 2026-11-21)

A knowledge base holding 234 distinct repository addresses held **three of the four**
hyperscaler agent frameworks. Microsoft's, OpenAI's and the Anthropic-adjacent harness
layer were all present and tiered; Google's was absent entirely. Not excluded on
licence, not rejected on maturity — never found, because this KB's discovery queries
are shaped like *problems* and a general-purpose framework answers no single problem.

All four rows verified live on 2026-11-21 (`git ls-remote`), licence byte-read from
each repository's own `LICENSE`.

| Agente | Repo | Licencia | Stars | Último push | Qué aporta |
|---|---|---|---|---|---|
| Google ADK (Python) | [google/adk-python](https://github.com/google/adk-python) | Apache-2.0 (11,357 B) | 22,295 ★ | 2026-11-21 | The reference implementation of **A2A**, the protocol this KB already tracked through [a2aproject/a2a](https://github.com/a2aproject/a2a) without holding its primary consumer. Pushed on the day of this pass. |
| Google ADK (Go) | [google/adk-go](https://github.com/google/adk-go) | Apache-2.0 (11,340 B) | 8,992 ★ | 2026-11-20 | Single static binary. The option when the agent must be deployed into an estate that will not host a Python runtime. |
| Google ADK (Java) | [google/adk-java](https://github.com/google/adk-java) | Apache-2.0 (11,357 B) | 1,778 ★ | 2026-11-20 | The JVM-native choice beside `agentscope-java` and `camel-langchain4j-agent`. Directly relevant to **Receta 6** (APAC enterprise core). |
| ADK community extensions | [google/adk-python-community](https://github.com/google/adk-python-community) | Apache-2.0 | 188 ★ | 2026-11-20 | Held separately from the supported core — the same supported/community split Microsoft uses with `agent-framework-samples`. Read the boundary before quoting support. |

**How to position it.** The honest line to a client is that the three permissive
hyperscaler frameworks are now close enough in capability that **the choice is a
runtime and an ecosystem decision, not a capability one**: Python/Go/Java coverage,
which protocol the client has already committed to (A2A vs MCP-only), and whose
support contract they can buy. This KB's trend 9 holds — the unit of adoption is the
harness, not the framework — so none of these four should be sold as the centrepiece
of an engagement.

## Tier 1 addition — the durable agent (added eighth pass, 2026-11-21)

Relevant specifically because this pass's theme is **writes**. An agent that only reads
can be restarted at will. An agent that was halfway through posting a journal entry
cannot.

| Agente | Repo | Licencia | Stars | Último push | Qué aporta |
|---|---|---|---|---|---|
| Dapr Agents | [dapr/dapr-agents](https://github.com/dapr/dapr-agents) | Apache-2.0 (11,356 B) | 778 ★ | 2026-11-12 | `DurableAgent` runs as a Dapr Workflow instance and each agent is an actor; every LLM and tool interaction is persisted to a durable state store, so an interrupted write resumes instead of restarting. Child-workflow composition for fixed multi-agent patterns, runtime discovery for dynamic ones. |

**The detail that matters more than the framework**: Dapr Workflow gained **versioning
in v1.17 (February 2026)** — running instances keep replaying against the code they
started on, while new instances use the updated code. Deploying mid-transaction is a
routine event in an enterprise, and without versioning a replay against changed code
is how a durable workflow corrupts the thing it was protecting.

**Attribution note:** the v1.0-GA date (March 2026) and the claim that Diagrid ships
durable-workflow integrations for LangGraph, Microsoft Agent Framework, OpenAI Agents
SDK and Pydantic AI come from **vendor sources** (Diagrid's own blog). The repository,
its licence and its last push are verified; the GA date is attributed, not verified.

## Rename — every roundup still cites the old owner (added eighth pass, 2026-11-21)

| Cited as | Canonical today | Evidence |
|---|---|---|
| `princeton-nlp/SWE-agent` | [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | 20,845 ★, MIT (1,146 B, byte-read), pushed 2026-11-16. The old path still redirects, which is why the roundups never notice. Sibling: [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), 9,925 ★, MIT — the stripped-down version, genuinely useful as a *readable* answer when a client asks what an agent loop is. |

## Gap re-measured this pass — LATAM-origin enterprise agents, with the short instrument

**Still zero, and now measured properly.** The fleet's standing concern (recorded in
`rotation.json` as open item 15-R2) is that prior LATAM zeros were measured with
long English queries, which do not discriminate. This pass ran the **short Spanish**
instrument — `agentes IA empresa código abierto github 2026`.

What came back: Spanish-language *articles about global repositories* — Peruvian,
Italian and Spanish blogs ranking OpenCode, Codex, Gemini CLI, OpenHands, Dify and
Langflow. **Not one LATAM-origin enterprise agent repository.** The Spanish-language
layer of this ecosystem is commentary and translation, not supply.

So the zero is now a **measured zero rather than an unmeasured silence**, and it is the
second independent measurement. The LATAM-origin repositories this KB *does* hold
remain the localisation and data-quality layers — `oca/l10n-argentina`,
`oca/l10n-brazil`, `oca/l10n-chile`, `oca/l10n-mexico`, `resilient-tech/india-compliance`
(APAC, for contrast) and the `latam-gpt/*` data-preparation tools. **That is the shape
of LATAM supply: regulatory and linguistic fitness, not agent runtimes.** Sell it that
way — it is a real and defensible differentiator, and it is not a framework.

## Rename, re-owner and namespace collision — the agent security scanner (added ninth pass, 2026-11-24)

The eighth pass opened a rename ledger because roundups keep citing dead owners. This pass found a
worse case in the same shape: not just a move, but **a change of owner, licence posture and business
model at once**, on the tool that the "agent skill supply chain" section above tells a client to run.

| Cited as | Canonical today | Evidence (verified 2026-11-24) |
|---|---|---|
| `invariantlabs-ai/mcp-scan` | [snyk/agent-scan](https://github.com/snyk/agent-scan) | Both paths return the **identical HEAD sha `a8561271`** via `git ls-remote`, so GitHub serves the old address as an alias of the moved repo — the old URL is not broken, it is just no longer the name. 3,300 ★, Apache-2.0, last commit 2026-11-23. Description is now "Security scanner for AI agents, MCP servers **and agent skills**". |
| `mcp-scan` on PyPI | [`snyk-agent-scan`](https://pypi.org/project/snyk-agent-scan/) | PyPI `mcp-scan` 0.4.3 summary: *"This package has been renamed to snyk-agent-scan. This is a redirect package…"*, `requires_dist: ['snyk-agent-scan']`. `snyk-agent-scan` is at 0.7.0, Apache-2.0, 46 releases. |
| `mcp-scan` on npm | **A different project entirely** | npm `mcp-scan` 2.3.0 is MIT, maintainer `rodolfboctor`, repo [Abanoub-Rodolf/mcp-scan](https://github.com/Abanoub-Rodolf/mcp-scan) — unrelated to Snyk/Invariant. `snyk/agent-scan`'s README states **"there is no npm package."** |

### Why this belongs in the agents file and not only in the repos file

**The same five-character command name resolves to two unrelated vendors' software depending on which
package manager a developer types it into.** `uvx mcp-scan` lands on Snyk's Apache-2.0 tool through a
redirect; `npx mcp-scan` lands on an individual's MIT tool. Neither is malicious on the evidence here,
and the npm project is a real project — but a KB that recommends "run mcp-scan" without naming the
ecosystem is **specifying an install by a string that two registries disagree about.** Name the
registry and pin the version in every deliverable: `uvx snyk-agent-scan@<version>`.

### Two properties to quote before a client adopts it

1. **It is permissively licensed and still metered.** `SNYK_TOKEN` must be exported *before* either
   install path will scan; v0.5.x drives a dated analysis API (`2025-09-02`) and is **planned for
   deprecation**. Free-tier scans stop at a daily limit. For an air-gapped or egress-restricted
   estate — which is the EMEA sovereignty case in `intel/market.md` — assume this tool **does not run**
   until proven otherwise, because the analysis is not local.
2. **Scanning untrusted MCP config is itself a privileged act.** From the README: to retrieve tool
   descriptions it **starts stdio MCP servers by executing the commands in the config** and connects to
   remote MCP URLs **with their configured headers** (i.e. the client's own credentials). It refuses
   link-local and cloud-metadata destinations (`169.254.0.0/16`, `fe80::/10`, `fd00:ec2::254`,
   `100.100.100.200`), does not follow redirects, validates DNS before each request — and then says
   plainly that **re-resolution at connection time leaves a DNS-rebinding window.** Run it in a
   disposable sandbox, and never pass `--dangerously-run-mcp-servers` outside one.

**The credit belongs to the project**: a security tool that documents its own residual
vulnerability is behaving better than one that does not. Quote the mitigation *and* the gap.

---

## The containment layer — no agents in it, and one component *inside* the agent (added tenth pass, 2026-11-24)

**For the fifth consecutive pass, no agent row above changed, and that remains the finding.** This
pass searched by the question a client's platform team asks after the security team is satisfied —
*what can this thing reach, and what stops it?* — and the sixteen repositories it verified are
**fifteen infrastructure components and one agent-resident guardrail.** Tables are in
`repos/foundations.md`; the build is Receta 20; the trend is 23.

### The one row that belongs in this file

| Agent-resident component | Licence | ★ | Last push | What it does at the agent's decision point |
|---|---|---|---|---|
| [falcosecurity/prempti](https://github.com/falcosecurity/prempti) | Apache-2.0 | 234 | 2026-09-21 | Registers on the agent's **hook API**; a hook fires **before** each tool call, the event crosses a Unix socket to a broker embedded in a **Falco plugin**, and the rule engine returns **allow / deny / ask** to the agent. `guardrails` mode enforces, `monitor` mode logs. **Claude Code** (Linux/macOS/Windows), **Codex** (experimental, Linux only). **"Experimental Preview" per its own README, and ~2 months idle — a pattern to implement, not a dependency to ship** |

Everything else this KB holds enforces policy on a request the agent has **already formed** — at a
gateway, an admission controller, an authz engine or a network boundary. This is the first verified
component that sees the **intent**, and it is the reason the layer earns a row here at all.

### Why the other fifteen are not agents, stated so nobody looks for them here

The containment layer is kernels, proxies, policy engines and CRDs: `kubernetes-sigs/agent-sandbox`
(the SIG Apps **orchestrator**, Apache-2.0, 4,703 ★, past `v1.0.2`), `gvisor/gvisor`,
`firecracker-microvm/firecracker`, `kata-containers/kata-containers`, `dagger/container-use`,
`cilium/cilium`, `cilium/tetragon`, `istio/istio`, `linkerd/linkerd2`, `envoyproxy/gateway`,
`mitmproxy/mitmproxy`, `falcosecurity/falco`, `kyverno/kyverno`,
`open-policy-agent/gatekeeper`, `aquasecurity/tracee` — plus three reference architectures
(`microsoft/agent-governance-toolkit`, `agentgateway/agentgateway`, `Azure/kars`).

### External confirmation of this file's inventory — the first of its kind

[Azure/kars](https://github.com/Azure/kars) (MIT, 46 ★) lists **eight supported agent runtimes**:
**OpenClaw**, **Hermes** (Nous Research), OpenAI Agents SDK, Microsoft Agent Framework, LangGraph,
Claude Agent SDK and Pydantic-AI. **All eight are already in the tiers above.** Nine passes have
added to this inventory; this is the first time an independent architecture has *reproduced* it and
added nothing. Read that as a maturity signal for Tier 0/Tier 1 — and as a reason to spend the next
pass's effort anywhere but here.

### What to tell an engagement lead

The agent choice above is settled enough that an outside team reaches the same shortlist. **The
unsettled, billable, client-specific decision is which four containment controls wrap it** — and
the one repo that implements all four has 46 stars and `v1alpha1` CRDs. Quote the architecture, not
the repository.

## The agent layer on the forge this KB had never searched (added eleventh pass, 2026-11-24)

**Why these rows are here and were not here yesterday.** Every one of the 314 repository addresses
this KB held before this pass was on `github.com`. That was never a decision — it was an unmeasured
habit, and this pass measured it. The rows below are the **agent-layer** projects found on the one
alternative forge reachable from this session. They are smaller than the GitHub rows above and they
are listed separately for that reason: this is a **completeness** correction, not a change to the
shortlist. Nothing here displaces OpenClaw, LangGraph, CrewAI or the Microsoft/Google/OpenAI
frameworks.

All verified 2026-11-24 via the GitLab projects API with `?license=true`, which returns licence,
default branch, stars and last activity in one call.

| Agent / component | Repo | Licence | Stars | Last activity | What it does |
|---|---|---|---|---|---|
| gitlab-mcp | [fforster/gitlab-mcp](https://gitlab.com/fforster/gitlab-mcp) | **MIT** | **85** | 2026-11-24 | An MCP server for GitLab. The most-starred permissive agent component found off GitHub, and pushed the day it was found. |
| gitlab-opencode | [nagyv/gitlab-opencode](https://gitlab.com/nagyv/gitlab-opencode) | **MIT** | 59 | 2026-09-17 | Runs any LLM in GitLab CI *"with a controlled environment"* — a single call with explicit **tool permissions**. Containment applied to the pipeline instead of the pod. |
| rmcp-openapi | [lx-industries/rmcp-openapi](https://gitlab.com/lx-industries/rmcp-openapi) | **MIT** | 13 | 2026-11-24 | Turns **OpenAPI endpoints into MCP tools** on the official Rust MCP SDK. The client's existing API surface becomes the agent's tool surface with no new service to write. |
| rmcp-actix-web | [lx-industries/rmcp-actix-web](https://gitlab.com/lx-industries/rmcp-actix-web) | **MIT** | 6 | 2026-11-23 | An `actix-web` transport backend for the same official Rust SDK. Pairs with the row above. |
| openblob | [lx-industries/openblob](https://gitlab.com/lx-industries/openblob) | **MIT** | 4 | 2026-11-24 | *"Distributed agentic workloads, no one in charge, everything under control."* Early-stage; recorded because it is genuinely agentic **and** permissive. |
| agentic-productivity | [gitlab-org/ai-engineering/agent-foundations/agentic-productivity](https://gitlab.com/gitlab-org/ai-engineering/agent-foundations/agentic-productivity) | **MIT** | 6 | 2026-10-01 | GitLab's own AI engineering org publishing *"agentic configs, skills, agents and workflows"*. Value is the **configuration**, not the code. |

**Six real rows. Six is what was found, and it is the whole of what was found** — there is no
seventh row because a seventh permissive agent project was not there to list.

### The two that look like rows and are not

- **[gitlab-org/ai/lazy-mcp](https://gitlab.com/gitlab-org/ai/lazy-mcp)** — 20★, pushed
  2026-11-08, **no licence file in the repository root**, confirmed by listing the tree rather than
  trusting an empty API field. GitLab Inc.'s own MCP project cannot be proposed to a client.
  **No licence is not permissive**, and this is the second time in the fleet that a well-starred,
  institution-owned project failed on this exact point.
- **[gitlab-org/orbit/knowledge-graph](https://gitlab.com/gitlab-org/orbit/knowledge-graph)** —
  *"Software lifecycle context graph for AI agents"*, 58★, active 2026-11-24, **GitLab Enterprise
  Edition licence**, byte-read from `LICENSE.md`. Production use requires paid seats. It is the most
  capable agent-context product found this pass and it is the one that cannot be built on. Full
  detail in `repos/foundations.md`.

### What to tell an engagement lead

**The shortlist did not move; the map did.** For the sixth consecutive pass no agent row in the
tables above changed, and that stability is now a finding in its own right rather than an absence of
news. What changed is that the KB can now say *why* it believes its own shortlist is complete, and
can name the boundary of that belief: **one forge measured, one forge reachable, seven forges
refused at the network layer and therefore unmeasured.**

The two rows worth a client conversation this week are **`rmcp-openapi`** — because every enterprise
client already owns an OpenAPI catalogue and this converts it into agent tools without writing a
service — and **`gitlab-opencode`**, because CI is the one place in the estate where an agent already
has credentials, and almost nobody has scoped its tool permissions.

---

## Twelfth pass, 2026-11-24 — the licence posture of every row above is incomplete, and here is the missing half

**No agent row changed this pass, for the seventh consecutive pass.** What changed is a column that
was never there. Every licence in the tables above describes **the agent's code**. None of them
describes **the weights the agent loads at runtime** — and those are a separate artefact under a
separate licence, which this KB had never measured.

> **The one-sentence version for a client conversation:** *"CrewAI is MIT. That tells you nothing
> about whether you may use the model it calls."*

### The rule, measured this pass on four model families

`repo_license` and `weights_license` are **independent facts**, and they diverged in **two of the
four** families probed — in **opposite** directions:

| Family | The code repo's `LICENSE` | The weights | Error if you trust the badge |
|---|---|---|---|
| Gemma | **Apache-2.0** (11,358 B) | Gemma Terms of Use (**and currently unresolved** — see below) | **False positive** |
| Qwen3 | **absent** — 404 at `main` and `master` | **Apache-2.0** per `README.md:397` | **False negative** |
| Llama | root `LICENSE` = **78 bytes, a bare URL** | Llama Community License, per model | Scanner reports `NOASSERTION` |
| OLMo | **Apache-2.0** (11,359 B) | **Apache-2.0** | none |

### The clause that decides an EMEA engagement is not in the licence

`meta-llama/llama-models` → `models/llama4/USE_POLICY.md:71`, read 2026-11-24, withdraws the
**Section 1(a)** rights for **multimodal Llama 4** from *"an individual domiciled in, or a company
with a principal place of business in, the European Union"* — while expressly **not** reaching the
**end users** of a product incorporating such a model. `grep -c 'European Union'` over the licence
files of Llama 4, 3.3, 3.2 and 3.1 returns **zero** every time.

**So the question that gates a multimodal Llama 4 pilot for a European client is not technical and
not even really a licence question — it is "which entity is the licensee?"** Ask it in week one.

### The weights to pair with the agents above, licence verified

| Model | Weights licence | Pair it when |
|---|---|---|
| **Qwen3** (`QwenLM/Qwen3`) | **Apache-2.0** (vendor README) | You want frontier-class capability under a permissive licence and can accept a Chinese-origin base model |
| **OLMo** (`allenai/OLMo`) | **Apache-2.0** | The client needs openness that survives scrutiny of the *training data*, not just the weights |
| **Salamandra** (`langtech-bsc/salamandra`) | **Apache-2.0** | EMEA, sovereignty-constrained, and legal wants a licence they can read once and sign |
| **NVIDIA Cosmos** (`NVIDIA/Cosmos`) | **OpenMDW-1.1** | Fine — but warn the client their SPDX tooling will emit `NOASSERTION`, because the licence has no SPDX ID yet |
| **Llama 4 multimodal** | Llama 4 Community License **+ AUP** | Only after the EU-domicile question above has a written answer |
| **Gemma** | **Unresolved this pass** | Not this week. `ai.google.dev` does not resolve from this session; have legal read the terms page |

### What to tell an engagement lead

The agent shortlist is stable and the stability is real. **The new work is one gate, not one tool:**
before any pilot, resolve the weights licence as its own artefact — base model, then fine-tune, then
the acceptable-use policy — and record it next to the agent's licence. That gate is **Receta 23** in
`compose/patterns.md`, it is four permissive components, and it closes the gap that an MIT badge on
the orchestrator has been hiding for eleven passes.

---

## The erasure boundary — the fifth layer, and the one with almost nothing agent-shaped in it (added thirteenth pass, 2026-11-24)

**Why this section exists in the agents file.** Four of the five boundaries this KB now tracks
produced at least one agent. This one produced, measured rather than asserted, **almost nothing** —
and an engagement lead needs to know that *before* promising a client "an agent that handles
deletion requests."

### The measurement, reproducible in four lines

```
gh api search/repositories  q='DSAR agent stars:>50'                      → total_count 0
gh api search/repositories  q='GDPR erasure agent stars:>50'              → total_count 0
gh api search/repositories  q='data subject request automation stars:>50' → total_count 0
gh api search/repositories  q='privacy request agent LLM stars:>50'       → total_count 1
```

Three hard zeros and one hit. For comparison, the same instrument returns hundreds of rows for the
agent-framework queries at the top of this file. **The erasure boundary is a layer of components,
policy and application code — not a layer you can buy an agent for.**

### The one row, and it is a proxy rather than an agent

| Repo | Licence (byte-read 2026-11-24) | Stars | Last push | Why it belongs here |
|---|---|---|---|---|
| [crp4222/PrivAiTe](https://github.com/crp4222/PrivAiTe) | **BSD-3-Clause** (`LICENSE` at `main`, *"Copyright (c) 2025, CRP4222"*) | 70 | 2026-11-22 | Self-hosted **PII redaction proxy for LLM APIs and agent CLIs**. Scrubs names, emails and secrets from OpenAI-compatible traffic **including tool-call arguments**, then restores them in the reply. Local detection, no telemetry |

**Why this small repository is worth a row when this KB's rule is to prefer fewer real rows.** It
sits exactly where Tier 0 of this file has no control. The harness layer — the agent CLIs this KB
records as the unit of enterprise adoption — sends **tool-call arguments** to a model provider, and
every guardrail this KB holds inspects prompts and responses rather than tool arguments. A
redaction proxy at that boundary is the cheapest thing that keeps personal data out of a third
party's logs, which is the one copy you can never cascade a delete into.

**Quote it honestly:** created 2026-05-07, 70 stars, single-maintainer. This is a **pattern to
adopt or reimplement**, not a vendor to depend on. The permissive licence is what makes
reimplementation cheap.

### What is *not* an agent in this layer, stated so nobody looks for one here

- **Privacy-request orchestration** (`ethyca/fides`) is a workflow engine — **and it is archived**.
- **De-identification** (`data-privacy-stack/presidio`, already held since the fourth pass) is a
  library of recognisers.
- **Differential privacy** (`opendp/opendp`, `google/differential-privacy`) is a set of
  mathematical primitives.
- **Unlearning** (`OPTML-Group/Unlearn-Sparse`, `locuslab/tofu`) is research code, two-digit stars,
  and the TOFU benchmark has been **idle 21 months**.

Full tables, licences and the deletion-cascade model in `repos/foundations.md` → *The erasure
boundary*. The build is Receta 25; the log-retention conflict that constrains it is Receta 26.

### What to tell an engagement lead

> There is no agent to install for this, and the best-known open-source platform for it was
> archived in August 2026. What we sell here is **the cascade and the evidence**: a measured map of
> the seven places a fact comes to rest, the code that removes it from each, and a report that
> proves it is gone. The three regions that just acquired dated obligations — California's 45-day
> deletion poll, India's registered consent managers, Chile's law in force on 1 December 2026 —
> make this a compliance deadline rather than a hygiene project.

## The accessibility boundary — three real agent rows, and a licence that is not the one on the badge (added fourteenth pass, 2026-11-24)

> Theme: **can the people the client is legally required to serve actually use the agent, and can
> an agent test that.** Measured before searching, across all nine files of this KB:
> `wcag` = 0, `accessib` = 0, `a11y` = 0, `EN 301 549` = 0, `VPAT` = 0, `axe-core` = 0.
> A clean zero in every file — the fourth layer this rotation has found with no coverage at all.
>
> This pass could **not** use the GitHub API (`api.github.com` → 403, as in every pass since the
> ninth). Licences below are **byte-reads** of each repository's `LICENSE` file over
> `raw.githubusercontent.com`, which is stronger evidence than a badge; star counts are from
> github.com HTML read through WebFetch (curl gets 403 there, WebFetch does not); versions and
> publish dates are from `registry.npmjs.org`. All three channels were new or re-proved this pass.

### The rows that are agents (3 verified — not 5, and the reason is stated)

An accessibility *scanner* is not an agent. What belongs in this file is the MCP server that hands
an agent the ability to audit, read the findings, edit the code and re-audit. There are exactly
three credible community ones, and the ranking by stars is the **inverse** of the ranking by
maintenance:

| Agent / MCP server | Repo | Licence (byte-read) | ★ | npm latest | Engine pinned | Verdict |
|---|---|---|---|---|---|---|
| mcp-accessibility-scanner | https://github.com/JustasMonkev/mcp-accessibility-scanner | MIT | 59 | `mcp-accessibility-scanner` 5.0.1, **2026-11-16** | `axe-core` 4.14.0 (2026-10-05), `playwright` 1.65.1 | **Use this one.** WCAG 2.0/2.1/2.2 at A/AA/AAA, Playwright crawl, keyboard-nav checks, JSON reports |
| a11y-mcp (priyankark) | https://github.com/priyankark/a11y-mcp | **MPL-2.0** | 53 | `a11y-mcp` 1.1.1, 2026-10-26 | `axe-core` ^4.14.0, `puppeteer` ^25.16.0 | Audit → fix → re-audit loop. **Only one of the three that publishes to npm with provenance** and runs weekly Dependabot |
| a11y-mcp-server (a11ymcp) | https://github.com/ronantakizawa/a11ymcp | MIT | 97 | `a11y-mcp-server` 1.1.0, **2026-03-01** | `axe-core` ^4.6.0, **`puppeteer` 13.5.0 — published 2022-03-07** | **Do not put in client CI.** Most-starred, stalest, and pins a browser four and a half years old (current puppeteer is 25.18.1, 2026-11-17) |

None of the three is archived. All three state, or are, unofficial: `a11ymcp`'s own README says it
"is not an official Deque Labs server".

### The licence finding, and it is the headline of this pass

**The permissive badge on this layer belongs to the wrapper, not to the engine.** Proved by reading
`package.json` in each repository, not by reading marketing:

| Tool | Its own licence | `axe-core` in its dependencies? |
|---|---|---|
| `microsoft/accessibility-insights-web` | MIT | **yes** — `axe-core` 4.11.3 |
| `GoogleChrome/lighthouse` | Apache-2.0 | **yes** — `axe-core` 4.14.1 |
| `JustasMonkev/mcp-accessibility-scanner` | MIT | **yes** — `axe-core` 4.14.0 |
| `ronantakizawa/a11ymcp` | MIT | **yes** — `axe-core` ^4.6.0 |
| `priyankark/a11y-mcp` | MPL-2.0 | **yes** — `axe-core` ^4.14.0 |
| `IBMa/equal-access` | **Apache-2.0** | **no — zero axe dependencies, own engine** |

`dequelabs/axe-core` is **MPL-2.0** (byte-read of `LICENSE`, and `MPL-2.0` as the SPDX field of
4.14.1 on npm, published 2026-11-16). MPL-2.0 is **file-level** copyleft: it ships beside
proprietary code without infecting it, so this is not a blocker — but it is **not** in the
MIT/Apache/BSD bucket this file is built on, modifications to axe's own files must be published,
and it must appear in the client's open-source review. **"MIT" on the tool does not mean MIT in the
artifact.** The only way to stay inside the permissive bucket end-to-end is IBM's engine.

### What to tell an engagement lead

- Ask which bucket the client's OSS review allows **before** choosing the scanner. If weak copyleft
  in the shipped artifact is barred, the answer is `IBMa/equal-access` (Apache-2.0, 788★, own
  engine) and nothing else in this layer.
- An automated scan is **not** a conformance claim. Automated rules cover part of WCAG; keyboard
  and screen-reader flows have to be tested by a person or by a driven screen reader
  (`repos/foundations.md`, this pass).
- Do not sell the US deadline that was in every 2026 roundup: **it moved** (see `intel/market.md`,
  North America, this pass).

## La capa del consumo — tres filas reales y un cero medido (added fifteenth pass, 2026-11-24)

> **Tema del pase: el límite del consumo** — lo que el agente **gasta** y lo que hay que
> **declarar** sobre ese gasto. Medido antes de buscar, en los nueve archivos y en los dos idiomas:
> `carbon` 0, `kWh` 0, `emisión` 0, `CSRD` 0, `codecarbon` 0, `consumo` 0. Cero limpio.

**Este es el cuarto pase consecutivo que encuentra una capa sin agentes dentro.** Lo que existe son
**sondas y librerías** (Kepler, Scaphandre, CodeCarbon, Zeus — todas en `repos/foundations.md`), no
agentes. Lo específicamente *agéntico* es minúsculo y hay que presentarlo como lo que es: tres repos
de **una cifra de estrellas**, verificados hoy, que se citan porque **existen y están activos**, no
porque estén maduros.

| Repo | Licencia | ★ | Último push | Qué hace de verdad |
|---|---|---|---|---|
| [mlco2/agentic-footprint](https://github.com/mlco2/agentic-footprint) | MIT | 8 | 2026-11-23 | Rust. De la organización que mantiene CodeCarbon (1951★): huella específica de flujos agénticos. El único con una organización seria detrás |
| [VeiledTee/agent-energy-profiler](https://github.com/VeiledTee/agent-energy-profiler) | MIT | 0 | 2026-10-24 | Python. Perfila energía **por operación** en un flujo multi-paso y —lo valioso— **separa lo medido de lo estimado** |
| [Enterprise-DNA-OS/carbon-accounting-for-claude-code](https://github.com/Enterprise-DNA-OS/carbon-accounting-for-claude-code) | MIT | 0 | 2026-10-18 | Contabilidad de carbono de sesiones de agente de código sobre Postgres. Interesante como *forma*, no como dependencia 🔴 **DIRECCIÓN MUERTA, medida 2026-12-17 (pase 56): `git ls-remote` `rc=128` y `raw` `404`. La fila se conserva por honestidad del historial; NO la uses en una propuesta.** |

### Por qué estas filas llevan 0★ y se publican igual

Porque la alternativa honesta era dejar la sección vacía, y el hueco **es** el hallazgo: la
atribución de consumo **por tarea de agente** no tiene producto. Un agente no es un proceso: un
*prompt* se expande en N llamadas al modelo, M invocaciones de herramienta y los reintentos, y
ninguna de las sondas maduras sabe sumar eso a una unidad de negocio. Lo que sí hay, y es lo que se
le propone a un cliente hoy, es **composición**: Kepler atribuye por *pod*, el *gateway* del plano de
control (ya en esta KB, `Receta 9`) atribuye *tokens* por clave virtual, y el puente entre ambos se
construye. Está en `compose/patterns.md`, **Receta 28**.

### El dato que convierte esto en un problema de agentes y no de infraestructura

Una fuente de analistas (nivel snippet, sin acceso al primario desde esta sesión) sostiene que la IA
agéntica consume **entre 5 y 30 veces más *tokens* por tarea** que un intercambio único de chatbot.
No se adopta la cifra; se registra con su atribución. Pero fija la dirección: **el agente es el
multiplicador del consumo**, y por eso este límite aparece *ahora* y no cuando la unidad era el
chatbot.

### El proyecto de referencia de la capa está **archivado** — décimo primer caso de esta KB

`Breakend/experiment-impact-tracker` — **MIT, 293★, último push 2024-01-30, `archived=true`**. Sigue
apareciendo en listados de herramientas de huella de ML. Es el **undécimo** proyecto
archivado-pero-recomendado que registra esta KB, y confirma otra vez el patrón del pase ocho: **los
once llegaron por documentación adyacente al proyecto, no por el repo**. Comprobar `archived` antes
de citar sigue siendo barato y sigue pagando.

### Y uno sin licencia, que es distinto de archivado

`ml-energy/leaderboard` — **sin archivo de licencia** (la API devuelve `NONE`), 14★, push
2026-09-23. Es el *leaderboard* de energía de la gente de `ml-energy/zeus` (Apache-2.0, 390★): el
**motor es permisivo y el *leaderboard* no declara nada**. Misma lección que el pase catorce dejó con
el *wrapper* y el motor, en el sentido contrario: **la licencia no se hereda dentro de una
organización, ni hacia arriba ni hacia abajo.** Use Zeus; no reempaquete el *leaderboard*.

---

## The language boundary — three real agent rows, and the metric that would reject the best of them (added sixteenth pass, 2026-11-24)

> **Theme: what the agent *says*, in which language, and who approved that wording.** Measured
> before searching across all nine files: 28 of 30 terms for this layer at a clean zero
> (`weblate` 0 · `tolgee` 0 · `messageformat` 0 · `glossary` 0 · `terminolog` 0 · `XLIFF` 0 ·
> `sacrebleu` 0 · `COMET` 0 …). The full measurement and the whole component substrate are in
> `repos/foundations.md` → *The language boundary*. This file carries only what is **agent-shaped**.

### The rows that are agents (3 verified — not 5, and the reason is stated)

| Agent | Licence (verified) | Stars | Last push | What it does | Verdict |
|---|---|---|---|---|---|
| [lingodotdev/lingo.dev](https://github.com/lingodotdev/lingo.dev) | **Apache-2.0** — byte-read from **`LICENSE.md`** | 5,397★ | **2026-11-20** | Localisation-engineering agent: extracts strings, translates, opens a PR with the result. Config takes **your own model** (`model: "anthropic/claude-sonnet-4.5"`), so the translating step is BYO-key and self-hostable | ✅ **The one adoptable row.** Permissive, active, and the only agent here that fits a CI pipeline |
| [andrewyng/translation-agent](https://github.com/andrewyng/translation-agent) | **MIT** | 5,817★ | **2024-08-04** | The reflection workflow in three steps: translate → have the model critique its own translation → apply the critique | ⚠️ **A pattern, not a dependency.** Two years without a push. Copy the three-step loop; do not `pip install` it |
| [SakuraLLM/SakuraLLM](https://github.com/SakuraLLM/SakuraLLM) | **GPL-3.0** | 4,865★ | 2026-07-23 | JP→ZH translation LLM, APAC-origin | ❌ **Recorded, not recommended.** GPL-3.0, and its domain is light novels and Galgame, not enterprise prose. Listed so an APAC star-count search does not surface it as a finding |

### Why this is three rows and not five, stated so nobody looks for the other two

The language boundary is **overwhelmingly a component layer, not an agent layer** — the fourth time
in this KB a boundary has turned out that way (containment, erasure and consumption were the
others). The things that do the work here are a **TMS** where a human approves wording
(`mozilla/pontoon`, BSD-3-Clause), a **message format** (`unicode-org/message-format-wg`), an
**engine** (`CTranslate2`, MIT), an **evaluator** (`Unbabel/COMET`, Apache-2.0) and a
**language detector** (`pemistahl/lingua-py`, Apache-2.0). None of those is an agent, and padding
this table with them would have produced five rows that no engagement lead could act on. They are
all in `repos/foundations.md` under their own layer headings.

### The strongest agentic result in this layer is a paper, not a repo — recorded as such

**AIDAterm** (ACL 2026, Industry Track) is a **four-agent pipeline** — Analysis → Translation →
Post-editing → Review — for terminology-constrained translation. Its reported result is
**99.4% average terminology accuracy on the WMT25 Terminology Translation benchmark**, which its
authors state **outperformed all 20 systems submitted** to that shared task. The design choices
that matter for anyone rebuilding it: terminology-aware **pre-analysis**, **explicit glossary
injection at every stage** rather than once at the start, and a **reasoning-enabled Review agent**
as the last hop.

⚠️ **No repository was found for it in this pass**, so it is recorded as a **reproducible design**,
not an inventory row. It is the architecture behind Receta 30 in `compose/patterns.md`.

### The finding that should change the acceptance criteria, from the row's own README

`andrewyng/translation-agent` reports, about itself:

> *"even on documents where our agentic workflow captures **context and terminology better**,
> resulting in translations that **our human raters prefer** over current commercial offerings,
> evaluation at the sentence level (using the FLORES dataset) resulted in the agentic system
> **scoring lower on BLEU**."*

**BLEU can move opposite to human preference on exactly the agentic pipelines this KB recommends.**
A statement of work with "BLEU ≥ X" as its acceptance test can therefore **reject the better
pipeline and accept the worse one**. Rank with **COMET** or a reference-free QE model, keep
**sacreBLEU** only as a reproducible regression tripwire, and put **document-level human review on
the terms that carry legal weight**. Note also that **FLORES**, the benchmark in that sentence,
is `facebookresearch/flores` — **770★ and archived since 2023-11-20**.

### The licence trap an engagement lead must know before quoting this layer

**Tolgee** — the developer-friendly TMS an aggregator in this pass described as *"self-hosting is
fully open-source"* — fences its enterprise features into `ee/` under the **Tolgee EE License
version 1**: *"non-commercial purposes only"*, plus no hosted/managed service and no circumventing
the licence key. Its root `LICENSE` is a multi-licence declaration that says so in its third line.
This is the **onyx pattern from the seventh pass repeated exactly**. Byte-level evidence and four
further traps are in `repos/foundations.md`.

### What to tell an engagement lead

1. **There is one adoptable agent here: `lingo.dev`** (Apache-2.0, BYO model). Everything else in
   this layer is a component or a pattern.
2. **The architecture to propose is AIDAterm's**, not a single translation call: glossary injected
   at every stage, with a review agent last. 99.4% terminology accuracy is the published bar.
3. **Do not accept a BLEU threshold as the acceptance criterion.** It is the one metric this
   layer's own evidence says can invert.
4. **The language duty is regional and legally binding, not a nice-to-have** — Quebec's French UI
   rule, the EU AI Act's Art. 50 disclosure, India's 22-language notice duty and Brazil's new
   human-service decree are in `intel/market.md` under their own regions.
5. **This layer is where "the agent works" and "the agent is lawful here" diverge.** A pipeline that
   passes every test in English can be unshippable in Quebec and non-compliant in India.

---

## Decimoséptimo pase — 2026-11-24 — el límite del documento fiscal: 4 filas, y un cero que vale más que las cuatro

> **Tema: lo que el agente puede *emitir en nombre del Estado*.** El pase buscó agentes en la capa
> de factura electrónica / documento fiscal y el resultado tiene dos mitades, las dos útiles.

**El cero, medido y explícito.** No existe —al menos no apareció en la búsqueda de este pase— **un
agente open source específico de cuentas por pagar o de facturación electrónica**. Lo que existe en
esa casilla es **comercial**: Basware InvoiceAI y su *Supplier Agent* (feb-2026), la compra de
Rossum por Coupa (may-2026), Tipalti, Stampli, Vic.ai, AppZen, Ramp.
⚠️ *Secundario: listados de proveedores a nivel de snippet de búsqueda.*
**La lectura correcta no es «falta producto», es «la frontera está en otro sitio»:** en este plano lo
abierto son **las primitivas de cumplimiento** (formato, validador, transporte, firma) y el agente
es la parte que se construye. Para Globant eso es mejor noticia que lo contrario.

**La regla de diseño que impone este plano, y es dura:** *el agente no puede ser el emisor.* La
*guideline* v4.8 de MyInvois (ago-2026) exige la **firma digital del emisor o de su proveedor de
servicios**; en India la ventana de reporte al IRP es de **30 días** desde la fecha del documento
para AATO ≥ ₹10 crore, de modo que **un agente que encola y reintenta puede invalidar el documento
de forma permanente**; y en los regímenes de autorización previa de LATAM un reintento no es
idempotente: **puede crear un segundo documento fiscal.** El agente propone, valida y arma el
expediente; **la emisión la firma un humano o un servicio acreditado.**
⚠️ *Las tres obligaciones son de fuente secundaria (snippet), señaladas también en `intel/market.md`.*

### Filas nuevas (4, verificadas 2026-11-24)

| Agente / herramienta | Repo | Licencia (verificada) | ★ | Push | Por qué está en la capa de agentes |
|---|---|---|---|---|---|
| **mcp-myinvois** | [techtemplemy/mcp-myinvois](https://github.com/techtemplemy/mcp-myinvois) | **WTFPL** — ⚠️ **clase nº 15 en esta KB, y es un problema de política corporativa** | 3 | 2026-09-05 | **Servidor MCP + ficheros `SKILL.md`** para el régimen e-Invoice de Malasia: alta de credenciales, alta de empresa/cliente, envío y entrega. *Sandbox por defecto*; se declara **no oficial** y deja la responsabilidad fiscal en el usuario |
| **Lycet** | [giansalex/lycet](https://github.com/giansalex/lycet) | **MIT** | 106 | 2026-11-10 | Convierte Greenter (PHP, SUNAT 🇵🇪) en **API REST**: es la forma de dar a un agente una herramienta fiscal **determinista y acotada** en lugar de acceso a la librería |
| **einvoice-validate** | [einvoice-validator/einvoice-validator](https://github.com/einvoice-validator/einvoice-validator) | **código MIT**; binario distribuido `MIT AND EUPL-1.2 AND LicenseRef-OASIS… AND LicenseRef-UN-CEFACT… AND W3C-19980720` | 1 | 2026-11-23 | **La puerta de validación que el agente llama, no juzga.** CLI de salida determinista (`einvoice-validate factura.xml`), 5 005 casos de corpus, `rules fetch` para reglas nacionales. **No tiene superficie MCP** (comprobado: 0 coincidencias) — se invoca como proceso |
| **invoice2data** | [invoice-x/invoice2data](https://github.com/invoice-x/invoice2data) | **MIT** | 2 254 | **2026-11-24** | La capa de **extracción** previa al documento estructurado: plantillas sobre PDF/texto/imagen. Es la parte que el modelo mejora, no la que decide validez |

**Nota de licencia sobre la fila 1.** WTFPL es permisiva en intención pero **no trae renuncia de
garantía ni concesión de patentes**, no está certificada por OSI y **varias políticas corporativas
de ingesta la rechazan de plano**. Con 3★ y un régimen fiscal detrás, la recomendación honesta es:
**leerlo como documentación ejecutable del flujo MyInvois** (sus `SKILL.md` describen el camino
completo del portal `hasil.gov.my`) y **no** importarlo como dependencia.

### Qué no cambió, y por qué es la respuesta correcta

Ninguna fila de los *tiers* anteriores se movió. El patrón que el cuarto pase registró —buscar por
**consecuencia** devuelve capas, no agentes— se repite aquí por sexta vez: de las **46 direcciones**
verificadas en este pase (**42 nuevas** para la KB), **4** entran en este archivo y las demás en `repos/foundations.md` y
`verticals/solutions.md`. En un plano donde la validez la decide un tercero, **lo escaso no es la
inteligencia: es la prueba.**

## El límite del calendario — una fila real, un cero medido y la cadena de cinco eslabones (added eighteenth pass, 2026-11-24)

> Tema: **cuándo vence algo, en la hora de quién y en los días laborables de quién.** El pase
> diecisiete encontró **plazos** —India, **30 días** al IRP; las fechas de KSeF; los catálogos CFDI
> 2026— y este pase preguntó si la KB podía **contarlos**. Medido antes de buscar, sobre los nueve
> archivos: `tzdata` **0** · `IANA` **0** · `ISO 8601` **0** · `calendario` **0** · `día hábil` **0** ·
> `business day` **0** · `business hours` **0** · `festivo` **0** · `cron` **0** · `RFC 5545` **0** ·
> `rrule` **0** · `CalDAV` **0** · `day count` **0** · `30/360` **0** · `holiday` **1** · `DST` **1**.
> **La KB tenía los vencimientos y no tenía el calendario.**

### La única fila con forma de agente en toda la capa

| Nombre | Repo | Licencia | Versión | Qué hace |
|---|---|---|---|---|
| mcp-server-time | [modelcontextprotocol/servers → `src/time`](https://github.com/modelcontextprotocol/servers/tree/main/src/time) | **MIT** — `pyproject.toml`: `license = { text = "MIT" }`, leído por bytes | **`2026.11.18`** (seis días), `mcp>=2.3,<3` | Servidor **MCP** de referencia: `get_current_time`, `convert_time` y `get_time_ago`, con nombres de zona **IANA** y detección de la zona del sistema. |

**Una sola fila, y se publica así a propósito.** Es la séptima vez que esta KB registra el mismo
patrón —buscar por **consecuencia** devuelve **capas**, no agentes—: de las **34 direcciones**
verificadas este pase (**29 nuevas**), **1** entra en este archivo y las otras **33** en
`repos/foundations.md` y `verticals/solutions.md`.

### Las dos frases de su README que deciden una integración, citadas

1. «*The offset is elapsed time, counted back from the current instant, so across a daylight-saving
   change "a day ago" is exactly 24 hours ago and its wall-clock reading can differ from now by an
   hour.*» → **«hace un día» son 24 horas, no «ayer a esta hora».** El servidor de referencia
   **documenta la elección** porque son dos respuestas distintas, y un agente que resume «lo que pasó
   en las últimas 24 horas» cruzando un cambio de horario devuelve una ventana desplazada una hora.
2. «*A timezone name … must be an exact IANA key, case included: `Europe/Warsaw` is accepted and
   `europe/warsaw` is rejected on every platform, including macOS, whose case-insensitive filesystem
   would otherwise resolve it.*» → **un LLM que normaliza a minúsculas recibe un error**, y el
   rechazo es deliberadamente **igual en los tres sistemas operativos** para que no haya un bug que
   solo aparece en producción. `get_time_ago` además **rechaza** fracciones, cadenas numéricas y
   booleanos, que es exactamente lo que un modelo emite cuando le piden «dos horas y media».

### Lo que NO es un agente en esta capa, dicho para que nadie lo busque aquí

Las **33 direcciones** restantes son **datos y bibliotecas**: la base horaria (`eggert/tz`,
`python/tzdata`), los datos de locale (`unicode-org/cldr`, `unicode-org/icu`), los datos de festivos
(`vacanza/holidays`, `commenthol/date-holidays`, `nager/Nager.Date`, los dos `jollyday`,
`workalendar`), la aritmética (`date-fns`, `luxon`, `moment-timezone`, `pendulum`, `arrow`,
`dateutil`, `nodatime`, `joda-time`, `HowardHinnant/date`), la norma y la recurrencia
(`tc39/proposal-temporal`, `temporal-polyfill`, `jkbrzt/rrule`, `ical4j`, `sabre-io/vobject`), la
convención de día hábil (`QuantLib`) y las aplicaciones de calendario (`rallly`, `Radicale`,
`easyappointments`, `nextcloud/calendar`). **No hay ningún agente de agenda open source con licencia
permisiva en esta capa**, y conviene decirlo antes de que un *engagement* lo presuponga.

### El dato que convierte esto en un problema de agentes y no de infraestructura

**Un agente no calcula el tiempo: lo hereda de una cadena de cinco eslabones**, y cada uno tiene su
propia versión y su propio calendario de releases:

```
ley o decreto  →  tzdb (eggert/tz)  →  CLDR / ICU  →  runtime del lenguaje  →  el agente
```

En 2026 el segundo eslabón **envió a propósito datos que contradicen el primero** para acomodar al
tercero. Está escrito en el `NEWS` de `eggert/tz`: cuatro jurisdicciones canadienses —Columbia
Británica (legal **2026-03-09**), Alberta (**2026-06-18**), Territorios del Noroeste
(**2026-08-21**) y Manitoba (**2026-10-31**)— se modelaron **todas el 2026-11-01 a las 02:00**,
porque «*This temporary hack works around limitations in Unicode CLDR and ICU*». El detalle completo,
con releases y números de versión, está en `repos/foundations.md` y en `intel/trends.md` (tendencia
37). **Lo que importa para este archivo: ninguno de los agentes de los *tiers* anteriores sabe en qué
versión de tzdata, CLDR o ICU se está ejecutando, y ninguno lo declara.**

### Qué decirle a un lead de engagement

1. **La capa de agenda no se compra, se compone.** Hay **una** fila agéntica (MIT, de referencia) y
   treinta y tres bibliotecas. Quien prometa «un agente que gestiona el calendario» está prometiendo
   integración, no adopción.
2. **Pregunte por versiones, no por features.** `tzdata`, CLDR e ICU de la imagen de contenedor, y el
   `zic` con que se compiló. Si la respuesta es «la del sistema», no hay respuesta.
3. **Un agente que solo compara instantes está a salvo.** Los mantenedores de tzdb lo delimitan:
   «*It does not affect UT offsets, and affects abbreviations and tm_isdst flags only*». Los que
   muestran la abreviatura de zona o ramifican sobre `isdst` **no** lo están.
4. **El festivo no es un dato técnico, es un acto legislativo.** `workalendar` (**MIT**, 946★) lleva
   **inactivo desde 2024-04-12** sin estar archivado: una biblioteca de festivos sin mantenimiento no
   es código viejo, es **código incorrecto**.

## El límite del sistema heredado — seven real agent rows, and the asymmetry that decides which estate an agent can reach at all (added nineteenth pass, 2026-11-24)

**Why this layer was invisible for eighteen passes.** This KB holds 524 distinct
repositories. Before this pass, these probes over all eight files returned **zero
files**: `cobol`, `jcl`, `abap`, `as400`, `iseries`, `odata`, `idoc`, `openrewrite`,
`zowe`, `galasa`, `joern`, `ast-grep`, `tree-sitter`, `abaplint`, `abapgit`,
`mainframe` (1 incidental mention). Every previous pass searched with a vocabulary of
*new* things — frameworks, gateways, guardrails, authz, OSCAL, observability. None
searched with the vocabulary of the thing the client actually runs. An enterprise
engagement does not start at an agent framework; it starts at a system of record that
predates every repository in this file.

**The finding that organises the rest of this section.** Agent reachability of a legacy
estate is decided by **whether that estate already exposes a remote API** — not by its
age, not by its language, not by how much money it moves. Measured on 2026-11-24 with
`gh api -X GET search/repositories`:

| Legacy estate | Pre-existing remote API | Agent-access repos found | Top star count |
|---|---|---|---|
| SAP ABAP (ECC / S/4HANA) | ADT (ABAP Development Tools) over HTTP | 4 independent MCP servers, all MIT/Apache-2.0 | 215★ |
| IBM i / Db2 for i | Mapepire (socket server) | 1 MCP server, MIT | 30★ |
| IBM Z / z/OS | Zowe REST (z/OSMF) | 1 MCP server, EPL-2.0 | 25★ |

SAP's estate is the *oldest* and the *most closed* commercially, and it has the richest
open agent layer, because ADT gave it an HTTP surface years before anyone wanted an
agent. z/OS has the deepest estate and the thinnest agent layer. **Do not price a
mainframe engagement and a SAP engagement off the same assumption about open tooling.**

### The rows — all verified 2026-11-24

Existence by `git ls-remote`, stars/licence/activity by `gh api search/repositories`,
every NOASSERTION resolved by byte-reading the licence file.

| Agente | Repo | Licencia | ★ | Último push | Qué hace, y el detalle que decide si sirve |
|---|---|---|---|---|---|
| Project Starforge (ex Legacy-Modernization-Agents) | https://github.com/Azure-Samples/Legacy-Modernization-Agents | MIT | 234 | 2026-11-22 | COBOL + copybooks + BMS + JCL → Java Quarkus/Spring **o** C# .NET, sobre Microsoft Agent Framework. **El detalle arquitectónico que importa más que el agente:** construye el grafo del estate (programas, transacciones CICS, tablas DB2) **determinísticamente desde el fuente, sin llamadas al modelo**, en Neo4j; el modelo solo interviene en la conversión. Su AST Explorer expone los *parse gaps*, y su propio README los califica de **riesgo de verificación**, no de prueba de que el modelo no vio la línea |
| mcp-abap-abap-adt-api | https://github.com/mario-andreschak/mcp-abap-abap-adt-api | MIT | 215 | 2026-09-16 | Servidor MCP que envuelve `abap-adt-api`: da al agente el estate ABAP del cliente por el mismo canal que usa Eclipse ADT. El repo más estrellado de toda esta capa — y lleva ~2 meses sin push |
| mcp-abap-adt | https://github.com/fr0ster/mcp-abap-adt | Apache-2.0 | 111 | 2026-11-24 | ABAP Cloud (BTP) **y** on-premise ECC/S/4HANA, **CRUD completo**, auth JWT/XSUAA y service-key. Activo hoy. **CRUD completo significa que esta fila cruza el límite de escritura del octavo pase: no la despliegues sin la puerta que allí se describe** |
| abap-mcp-server | https://github.com/marianfoo/abap-mcp-server | Apache-2.0 | 99 | 2026-11-20 | Servidor MCP para ABAP, mantenido activamente; sin descripción en el repo, leer el README antes de comprometerlo |
| ABAP MCP Server SDK | https://github.com/abap-ai/mcp | MIT | 88 | 2026-07-19 | No es un servidor: es el **SDK para escribir el servidor MCP dentro de ABAP**. Es la única fila de esta tabla que no requiere un proceso fuera del sistema SAP — relevante donde el cliente no autoriza un sidecar |
| mcp-server-db2i | https://github.com/Strom-Capital/mcp-server-db2i | MIT | 30 | 2026-11-23 | Db2 for i (IBM i, AS/400) **solo lectura**, cada persona entra **con su propio usuario IBM i**, con allowlist de bibliotecas y enmascarado de columnas. Es la realización más limpia que esta KB ha encontrado del límite de titularidad del séptimo pase: la autorización la resuelve el sistema heredado, no el agente |
| Zowe MCP Server | https://github.com/zowe/zowe-mcp | EPL-2.0 | 25 | 2026-11-24 | El **único** servidor MCP del lado z/OS encontrado en esta búsqueda. Activo hoy, y **EPL-2.0, no MIT ni Apache** — reciprocidad a nivel de archivo, ver la nota de licencias abajo |

Seven rows, all real, all with a verified licence and a measured activity date. Nothing
was padded to reach a round number.

### Lo que se midió y salió cero o casi cero

An informed gap is information; silence looks like coverage.

- **Agentes de migración COBOL:** la consulta `cobol modernization AI agent` ordenada por
  estrellas devuelve **un** proyecto con tracción (Starforge, 234★) y luego una cola de
  POCs de 8★ para abajo (`ltoscano/legacybridge-oss-cobol` 8★ y sin licencia declarada,
  último push 2025-08-08; y una decena de repos de hackathon de 0–1★). **No existe una
  segunda base agéntica de migración COBOL que se pueda componer.** La capa
  determinística (parsers, OpenRewrite, Zowe) está madura; la capa agéntica sobre ella
  está vacía salvo un sample de Microsoft.
- **JCL:** `jcl parser mainframe` → `natan-sysview/tree-sitter-jcl` (1★, MIT) y
  `msradam/fromjcl` (1★, Apache-2.0). Fuera del soporte de editor (che4z, vscode_cobol)
  **no hay cadena de herramientas JCL utilizable**. El JCL es donde vive el orden de
  ejecución del batch; es el agujero más caro de esta lista.
- **RPGLE:** `rpgle language server` → **0 resultados**. La respuesta en IBM i no es un
  LSP independiente sino `codefori/vscode-rpgle` (59★, MIT).
- **Natural / Adabas (Software AG):** `natural adabas software ag parser` → **0
  resultados**. Un estate Natural/Adabas no tiene capa abierta: es trabajo a medida.
- **`smojol`** (herramienta de análisis COBOL citada en documentación de IBM): **0
  resultados** en GitHub search con ese nombre. No se afirma que no exista; se afirma que
  **no se encontró con este instrumento**, y por tanto no entra en la tabla.
- **Repos de origen iberoamericano en esta capa:** `cobol modernizacion legado` → 0;
  `cobol analisis banco espanol` → 0; `mainframe modernizacao cobol` → 3 repos, **todos
  de 0★ y sin licencia declarada**. Es el mismo cero medido que el sexto pase registró en
  la capa de agentes, confirmado con un instrumento distinto y en el dominio donde LATAM
  tiene más estate heredado en producción (banca).

### Trampas de esta capa (todas verificadas, no inferidas)

1. **El cluster de forks que vence al upstream en el buscador.** Buscar en la web
   "COBOL to Java AI agent" devuelve **seis** repos con el mismo README por encima del
   original: `gkaleta/`, `shinya-ambient/`, `aplusdepseudo/`, `vjrithwik/`,
   `josh202310/`, `renehonig/Legacy-Modernization-Agents`. El upstream es
   `Azure-Samples/`. **Regla:** antes de componer cualquier repo encontrado por búsqueda
   web, correrlo por `gh api search/repositories -f q='repo:owner/name'` — ese endpoint
   **excluye forks por defecto**, así que un repo que resuelve con `git ls-remote` pero
   no aparece en la consulta `repo:` **es un fork**. Así se detectó el caso
   `clean-core/abap-cleaner` (ver `repos/foundations.md`).
2. **EPL-2.0 es la licencia de la capa abierta del mainframe, y no es permisiva.**
   `zowe/zowe-mcp`, `zowe/zowe-cli`, `galasa-dev/galasa` y el LSP COBOL de che4z son
   todos EPL-2.0: reciprocidad a nivel de **archivo** y cláusula de licencia secundaria
   compatible con GPL-2.0. Se puede construir alrededor; no se puede tratar como MIT en
   una propuesta. **El criterio "MIT / Apache / BSD" de esta KB no se puede cumplir en
   z/OS: hay que declarar EPL-2.0 explícitamente al cliente.**
3. **Un servidor MCP con CRUD completo es un agente de escritura disfrazado de
   integración.** `fr0ster/mcp-abap-adt` expone CRUD sobre objetos ABAP. El octavo pase
   ya estableció por qué los `ToolAnnotations` de MCP no sirven como control (son hints,
   y los defaults son destructive/non-idempotent). Aplica aquí sin descuento.

## El límite del ciclo de vida — cero filas de agente nuevas, y la primera clase `Agent` que esta KB encuentra dentro de un IdP (added twentieth pass, 2026-11-24)

> **Ninguna fila de Tier 0 ni Tier 1 cambió en este pase, y por quinta vez eso *es* el
> hallazgo.** Este pase buscó con el vocabulario del **alta y la baja** — SCIM, IGA,
> aprovisionamiento, identidades no humanas, huérfanas, RPO — y de los 24 repos verificados
> hoy **ninguno es un agente**. Son la capa que decide si el agente puede ser dado de baja.
> Tablas completas en `repos/foundations.md`; el build en `compose/patterns.md` Receta 38.
>
> Pero este pase sí trae algo que pertenece a *este* archivo y no a `foundations.md`: **la
> primera definición de "agente" que esta KB encuentra escrita dentro de un proveedor de
> identidad**, en código, con semántica de herencia de permisos. No es un framework de
> agentes. Es el modelo de datos con el que un IdP decide qué *es* un agente — y eso cambia
> lo que se puede prometer en un SOW.

### La clase `Agent` de authentik: qué dice el código (leído hoy de `main`)

`authentik/enterprise/agents/models.py`, licencia **EE** (no MIT):

```python
class Agent(Actor):
    @classmethod
    def create_for_user(cls, user, name="", expiring=False, expires=None,
                        policy_behavior=ActorPolicyInheritance.MIRROR) -> Agent:
        # An agent is a machine identity, not a login user: mark it as a service account
        # and disable password auth. It authenticates through its issued API token. By default
        # it MIRRORs its parent, so it can never exceed the access of the user it acts for.
```

Cuatro decisiones de diseño que conviene copiar, con licencia o sin ella:

1. **El agente es una cuenta de servicio, no un usuario que inicia sesión** —
   `type=UserTypes.SERVICE_ACCOUNT`, autenticación por token de API, contraseña deshabilitada.
2. **Todo agente tiene un humano padre** (`parent`), es decir un responsable nombrado. Es
   exactamente lo que piden tanto OWASP NHI1 como los tenets del NIST.
3. **Tiene caducidad de origen**: `expiring` / `expires` heredados de `ExpiringModel`.
4. **Hay un permiso de autoservicio** (`add_agent_self_service`): la organización puede dejar
   que cada persona cree sus propios agentes — que es precisamente cómo aparecen los agentes
   en la sombra, y por eso el inventario del punto A de `foundations.md` no es opcional.

### El triángulo de la herencia: MIRROR, COPY y NONE — y ninguno es gratis

`ActorPolicyInheritance` vive en `authentik/core/models.py`, que **sí es MIT**, con tres valores:

| Valor | Qué hace | Qué falla |
|---|---|---|
| `MIRROR` | Defiere al padre **en vivo**: el agente nunca excede el acceso del humano | Acopla los ciclos de vida. Si se revoca al humano, el agente se queda sin nada en el mismo instante — correcto para contención, **contrario** al tenet del NIST que pide ciclos de vida *separados* |
| `COPY` | **Instantánea** de las asignaciones directas del padre en el momento de la creación | Es el mecanismo de la huérfana. Y falla en **dos direcciones opuestas** (ver abajo) |
| `NONE` | No hereda nada | Hay que construir la autorización a mano; nada es implícito |

El docstring de `copy_parent_policy_bindings()` — también en la parte MIT — dice literalmente
por qué `COPY` falla dos veces:

> *"Unlike MIRROR (which defers to the parent live), COPY takes an independent snapshot at
> creation: the actor holds its own PolicyBindings, so later changes to the parent don't affect
> it. Only bindings that reference the parent as a \*user\* are copied — access the parent derives
> from group membership is not."*

- **Día 1, infra-aprovisionamiento silencioso:** el acceso que el humano tiene *por pertenencia a
  grupos* **no se copia**. El agente arranca sin permisos que su dueño sí tiene y nadie sabe por qué.
- **Día 100, sobre-aprovisionamiento silencioso:** las asignaciones directas quedan **congeladas**.
  Al humano se le revoca un acceso y **el agente lo conserva**.

**Y la línea que lo cierra, en `authentik/core/models.py` (MIT):**

```python
parent = models.ForeignKey(User, on_delete=models.SET_DEFAULT, default=None, null=True, ...)
```

`on_delete=SET_DEFAULT, default=None`: **al borrar al humano, el vínculo se pone a NULL y la fila
del agente sobrevive.** La identidad huérfana no es un descuido operativo — está en el esquema.
Borrar al que se va del IdP **no** borra sus agentes. Eso es OWASP **NHI1** demostrado en una
línea de un archivo con licencia MIT.

### Las dos herramientas de este pase que sí son "de agentes" (y no son agentes)

| Herramienta | Repo | Licencia | ★ | pushed | Qué hace |
|---|---|---|---|---|---|
| **Agent Discovery** | [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit) → `agent-governance-python/agent-discovery/` | MIT | 6,603 | 2026-11-24 | Descubre agentes en la sombra por procesos, config y organización de GitHub; los inventaría con deduplicación y los **reconcilia contra el registro de gobierno**. CLI `agent-discovery scan -o json` |
| **Agent Discover Scanner** | [Defend-AI-Tech-Inc/agent-discover-scanner](https://github.com/Defend-AI-Tech-Inc/agent-discover-scanner) | MIT | 23 | 2026-07-28 | Detección en 5 capas (estático, red, eBPF/Kubernetes). **Dormido 4 meses y se autodescribe "industry-standard" con 23 estrellas**: tomar la técnica, no la dependencia |

> **Lo que esto le dice a un lead de engagement:** el agente sigue siendo la decisión más
> pequeña de la página (pases 3, 4, 5, 8). Lo nuevo es que ahora hay **una decisión de
> arquitectura con nombre** que hay que tomar en la semana 1 y escribir en un ADR:
> `MIRROR`, `COPY` o `NONE`. No es un detalle de configuración: decide si la baja del
> empleado da de baja al agente. Y la función que lo gestiona en authentik está detrás de una
> licencia cuyos términos **asignan al proveedor las modificaciones que escribas**.

## El límite de la voz — la primera capa de esta KB en la que el agente *habla*, y la licencia que ningún listado menciona (added twenty-first pass, 2026-11-24)

> Tema: **cuando el agente atiende el teléfono.** Veintiocho términos se midieron en cero antes
> de empezar — `livekit`, `pipecat`, `asterisk`, `freeswitch`, `jambonz`, `vocode`, `whisper`,
> `piper`, `coqui`, `kokoro`, `silero`, `speech`, `telephony`, `call centre`, `contact centre`,
> `TTS`, `SIP`, `WebRTC`, `diarization`, `barge-in`, `robocall`, `TCPA` — **ninguno aparecía en
> los ocho ficheros tras veinte pases.** Los únicos aciertos de `voice` eran subcadenas de
> **`invoice`**, heredadas del pase decimoséptimo. Veinte pases de frontera (lectura, escritura,
> procedencia, contención, forja, pesos, borrado, accesibilidad, huella, idioma, documento fiscal,
> calendario, heredado, ciclo de vida) y el canal por el que la mayoría de los clientes
> empresariales atiende a sus propios clientes **no estaba**.
>
> **Instrumento de este pase (y su límite, que es la mitad del hallazgo).** `api.github.com`,
> `gh api` y `curl` contra `github.com` están **denegados por el alcance de sesión** (HTTP 403 del
> proxy). Lo que **sí** funciona: `raw.githubusercontent.com` (200) para **leer el fichero
> `LICENSE` byte a byte**, `git ls-remote` para probar existencia y rama por defecto, y `WebFetch`
> sobre la página HTML de GitHub para estrellas / banner de archivado. `huggingface.co` está
> **rechazado por el proxy de egreso** (`connect_rejected`, 403), y eso importa más aquí que en
> cualquier pase anterior: **en voz, el entregable es el peso, no el código.** La licencia del
> código de las 47 filas de este pase es de primera mano; **la licencia de los pesos no lo es, y
> está marcada como tal en cada fila donde aplica.** Un peso que no se pudo leer no se afirma.

### Las filas reales de agente de voz (5 verificadas, licencia leída byte a byte el 2026-11-24)

| Framework | Repo | Licencia (leída de `LICENSE`) | ★ | Qué es |
|---|---|---|---|---|
| **Pipecat** | [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | **BSD-2-Clause** | 17,400 | "Open Source framework for voice agents, multimodal apps, and realtime AI. Maintained by Daily and the community." El pipeline por composición: no asume transporte, se elige. v1.0 en abril de 2026 según fuente secundaria. La licencia **BSD-2-Clause es la primera de esta clase en la KB** — permisiva, sin cláusula de patentes (a diferencia de Apache-2.0) |
| **LiveKit Agents** | [livekit/agents](https://github.com/livekit/agents) | **Apache-2.0** | 15,300 | "A framework for building realtime voice AI agents." La opción con batería incluida: sabe sobre qué corre, porque el transporte es de la misma casa ([livekit/livekit](https://github.com/livekit/livekit), Apache-2.0, 22,400 ★, "End-to-end realtime stack for connecting humans and AI") |
| **Unmute** | [kyutai-labs/unmute](https://github.com/kyutai-labs/unmute) | **MIT** | n/m | El front-end full-duplex de Kyutai sobre Moshi: pone voz a un LLM de texto sin pasar por una API de voz propietaria |
| **Vocode** | [vocodedev/vocode-core](https://github.com/vocodedev/vocode-core) | **MIT** | 3,800 | "🤖 Build voice-based LLM agents. Modular + open source." **Sin banner de archivado el 2026-11-24.** Una fuente secundaria afirma que no tiene mantenedor activo; **esta KB no lo afirma, porque no se midió** — la regla del pase decimonoveno sobre espejos obsoletos aplica igual aquí |
| **OpenAI Realtime Agents** | [openai/openai-realtime-agents](https://github.com/openai/openai-realtime-agents) | **MIT** | n/m | Patrones de referencia de agentes de voz en tiempo real (handoff, supervisor). Útil como *forma*, no como dependencia: el runtime al que llama es de pago |

`n/m` = no medido. Las estrellas sólo se obtienen de la página HTML de una en una en esta sesión
(la API está denegada), así que se midieron donde deciden algo y se declaran sin medir donde no.

### Tier 2 — la trampa de licencia de este pase, y es la peor que esta KB ha encontrado para un estudio

| Framework | Repo | Lo que dicen los listados | Lo que dice el fichero `LICENSE` |
|---|---|---|---|
| **TEN Framework** | [TEN-framework/ten-framework](https://github.com/TEN-framework/ten-framework) (11,200 ★) | "Apache-2.0", "open-source framework for conversational voice AI agents" — en al menos tres comparativas de 2026, sin salvedad | **Apache-2.0 "with the following additional conditions"** (© 2025 Agora) |

Las condiciones, citadas textualmente del fichero:

> «You may not (i) host the TEN Framework or the Derivative Works on any **End User devices**,
> including but not limited to any **mobile terminal devices** or (ii) Deploy the TEN Framework in
> a way that competes with Agora's offerings and/or that allows others to compete with Agora's
> offerings, **including without limitation enabling any third party to develop or deploy
> Applications**.»
>
> «You may Deploy the TEN Framework **solely** to create and enable deployment of **your**
> Application(s) **solely for your benefit** and the benefit of your **direct** End Users.»

**Por qué esto es categóricamente distinto de las trampas anteriores de esta KB.** Dify, Camunda y
Mattermost restringen *revender el producto*. Esta cláusula restringe **el modelo de negocio de un
integrador**: un estudio que construye un agente de voz *para un cliente* está, en la letra de la
cláusula 1(ii), «enabling a third party to develop or deploy Applications», y la cláusula 2 limita
el despliegue a *tu propio* beneficio y a tus End Users **directos**. Y la cláusula 1(i) **prohíbe
el despliegue en dispositivos de usuario final, móviles incluidos** — es decir, prohíbe el caso de
uso de voz en el móvil, que es la mitad del mercado. **No es un marco sobre el que Globant pueda
construir trabajo de cliente.** Debe quedar en Tier 2 y debe decirse en la semana 0, no en la
revisión legal.

### El instrumento reutilizable que sale de aquí (vale para toda la flota, no sólo para voz)

**Cuando la barra lateral de GitHub muestra el enlace «License» *sin* nombre SPDX, eso es el
delator de una licencia modificada.** Medido en el mismo pase, con el mismo instrumento:

- `livekit/agents` → «Apache-2.0 license» (nombrada) → Apache-2.0 real, 11,356 B
- `pipecat-ai/pipecat` → «BSD-2-Clause» (nombrada) → BSD-2-Clause real, 1,300 B
- `TEN-framework/ten-framework` → **«License»**, sin tipo → Apache + restricciones, **2,234 B**

El tamaño en bytes es el segundo delator y es más rápido que leer: **Apache-2.0 íntegra pesa
~11,3 kB.** Un fichero que dice «Apache License» y pesa 2,2 kB no es Apache-2.0; es un preámbulo
propio seguido del aviso corto. Esta regla es **la inversa complementaria** de la regla de
`NOASSERTION` del sexto pase (allí la ausencia de veredicto escondía cuatro licencias
*permisivas*; aquí la ausencia de veredicto esconde una *restrictiva*). Juntas: **la ausencia de un
nombre SPDX no es información sobre la permisividad en ninguna dirección — obliga a leer, y hay que
leer en ambos sentidos.**

> **Vigesimosegundo pase, 2026-11-24 — ninguna fila de agente cambia, y esta vez el motivo es
> estructural, no una casualidad.** Este pase buscó por **de quién es el dato** (el agente
> multi-inquilino: el cliente de Globant no es el usuario final, sino un ISV, un banco con
> filiales o un grupo con operaciones por país) y encontró **una capa entera sin un solo agente
> dentro**: Kafka, Pulsar, NATS, AutoMQ, las claves de partición de Qdrant/Milvus, las
> Organizations de Keycloak y la RLS de Postgres. Diez repos verificados, cero agentes.
> **El aislamiento por inquilino no es una propiedad del agente: es una propiedad de todo lo que
> hay debajo de él** — y por eso ningún listado de «mejores agentes 2026» lo menciona.
> Un dato nuevo sí toca este fichero de lado: **LiteLLM** (MIT, ya en Tier 1) tiene una
> **jerarquía de cliente** explícita (`litellm/proxy/auth/customer_hierarchy_auth.py` y dos
> módulos más, 95 coincidencias de código) y un **gateway en Rust**, es decir, el presupuesto y la
> autenticación **por inquilino** ya están construidos en una pieza que esta KB tenía catalogada
> sólo como *control plane*.
> Tablas en `repos/foundations.md`; construcción en `compose/patterns.md` **Receta 44**.
> **Dos trampas de licencia de este pase que afectan a quien elija por marketing:**
> `p2-inc/keycloak-orgs` (la extensión de multi-tenencia de Keycloak más recomendada) es
> **Elastic License 2.0** — vino de AGPL-3.0, nunca pasó por permisiva — cuando el core
> Apache-2.0 de Keycloak **ya trae `OrganizationModel.java`**; y `redpanda-data/redpanda`
> (12,7k ★, API de Kafka) ship-ea **BSL 1.1 + Redpanda Community License** y su README nombra una
> **tercera** licencia cuyo texto no está en el repo. El sustituto permisivo verificado es
> **AutoMQ** (Apache-2.0 leído byte a byte, API de Kafka).

## El límite del remitente — en nombre de quién manda el agente, y qué lo prueba (added twenty-third pass, 2026-11-24)

> **Tema: el canal hermano del pase veintiuno.** El pase veintiuno dio a esta KB el agente que
> **habla**. Este pase pregunta por el agente que **escribe**, que es el canal por el que una
> empresa alcanza de verdad a un cliente o a un proveedor. **Medido en los nueve ficheros antes de
> buscar, sobre 19.436 líneas y 22 pases previos:** `DMARC` **0** · `DKIM` **0** · `SPF` **0** ·
> `ARC` **0** · `BIMI` **0** · `MTA-STS` **0** · `SMTP` **0** · `IMAP` **0** · `phishing` **0** ·
> `suplantación` **0** · `rebote`/`bounce` **0** · `unsubscribe` **0** · `buzón` **0** ·
> `correo electrónico` **0** · `remitente` **1** (y es de **voz**: la pre-declaración de CLI de
> TRAI) · `Gmail` **1** (un nombre de conector en una lista). **La KB sabía quién puede leer, quién
> puede escribir, quién puede hablar — y no sabía con qué dominio firma.**

### Las filas reales (4 verificadas el 2026-11-24, y el porqué de que no haya una quinta)

| Agente | Licencia **resuelta** · ★ · último push | Qué hace, y la advertencia |
|---|---|---|
| [Mail-0/Zero](https://github.com/Mail-0/Zero) | **MIT** (API) · 10.900 ★ · 2026-11-15 · `main` | Cliente de correo con IA, orientado a privacidad. **La única pieza agéntica permisiva de esta capa.** Es un cliente de buzón, no un emisor empresarial: sirve de base de producto, no de MTA. |
| [elie222/inbox-zero](https://github.com/elie222/inbox-zero) | `NOASSERTION` → **AGPL-3.0** (`LICENSE` **36.236 B**, texto íntegro de la AGPLv3 leído byte a byte) · 13.112 ★ · 2026-11-24 · `main` | El asistente de correo con IA más estrellado del ecosistema. **No es base proponible para un estudio**: la AGPL alcanza al servicio en red, que es exactamente la forma en que se entregaría. Catalogado para saber qué es y para poder decir *por qué no*. |
| [GongRzhe/Gmail-MCP-Server](https://github.com/GongRzhe/Gmail-MCP-Server) | **MIT** · 1.173 ★ · **último push 2025-08-06** · `main` | **ARCHIVADO** (`archived: true` en la API). Es el servidor MCP de Gmail **más recomendado de los listados de MCP**, y es la forma habitual de dar manos de buzón a un agente. **Decimosexto proyecto archivado-pero-recomendado de esta KB**, y el delator es el de siempre: lo recomienda la documentación adyacente al propio ecosistema. |
| [MarkusPfundstein/mcp-gsuite](https://github.com/MarkusPfundstein/mcp-gsuite) | **MIT** · 492 ★ · **último push 2025-04-14** · `main` | MCP sobre productos de Google Workspace. **No está archivado**, así que la forja lo muestra vivo: **19 meses sin un commit**. La alternativa al archivado anterior está, ella misma, parada. |

**No hay quinta fila y esto es el hallazgo, no una carencia del pase.** Se buscó agente de correo
empresarial permisivo —emisor, no cliente de buzón— y **no existe**: lo que hay es (a) dos
aplicaciones de buzón con IA, una MIT y una AGPL, (b) dos servidores MCP que son las *manos* del
agente, **uno archivado y el otro parado 19 meses**, y (c) una capa de **infraestructura de correo
sin un solo LLM dentro**, con 28 direcciones verificadas en `repos/foundations.md`.
**Es la misma forma que el pase veintidós encontró en la tenencia: una capa entera sin agentes.**
La consecuencia comercial es directa: **el remitente no se compra, se construye**, y se construye
sobre piezas permisivas que sí existen (Receta 46).

> **La trampa de licencia de este pase, y es la más usada del mundo.**
> [nodemailer/nodemailer](https://github.com/nodemailer/nodemailer) (**17.717 ★**), la biblioteca con
> la que envía correo medio ecosistema Node —y por tanto medio agente empresarial—, trae un `LICENSE`
> de **935 B** que es un **MIT truncado**: dice *«subject to the following conditions:»* y **no
> enumera ninguna condición**, salta directo al descargo de garantía. Por eso la API de GitHub
> responde `NOASSERTION`: el texto **no coincide ni con MIT ni con MIT-0**. La autoridad es el
> registro: `registry.npmjs.org/nodemailer/latest` → **v10.6.1, `license: "MIT-0"`**.
> **La diferencia práctica entre lo que dice el fichero y lo que declara el registro es si hay que
> atribuir o no**, y el fichero no puede contestarlo. **Clase de licencia nº 19 para esta KB
> (`MIT-0`, 0 apariciones en 22 pases).** Cuarta confirmación de la regla del pase dieciocho
> —el registro gana a la insignia— y **la extiende**: en `date-fns` el fichero *faltaba*; aquí el
> fichero **está y está roto**, que es el caso peor, porque invita a leerlo y confiar.

---

## El límite de la firma — qué hace que lo que el agente produjo se sostenga, y por qué un agente no puede firmar (added twenty-fourth pass, 2026-11-24)

> **Medido antes de buscar**, sobre **20.141 líneas** y los nueve ficheros de 23 pases previos:
> `eIDAS` **0** · `PAdES` **0** · `CAdES` **0** · `e-signature` **0** · `firma electrónica` **0** ·
> `qualified signature` **0** · `RFC 3161` **0** · `sello de tiempo` **0** · `no repudio` **0** ·
> `non-repudiation` **0** · `trust list`/`trusted list` **0** · `TSP` **0** ·
> `certificate authority` **0** · `C2PA` **0** · `RFC 9421` **0** · `Web Bot Auth` **0** ·
> `verifiable credential` **0** · `SD-JWT` **0** · `EUDI` **0** · `mDL` **0** · `pyHanko` **0** ·
> `EJBCA` **0** — y `XAdES` **2**, `DocuSign` **4**, `PKCS#11` **4**.
>
> El **pase noveno** dio a esta KB la firma de un **artefacto de build** (sigstore, SLSA, in-toto:
> 46, 54 y 44 apariciones). **Firmar un build no es sellar un documento**, y nada en 23 pases
> preguntó qué prueba que el contrato, la factura o el informe que el agente acaba de redactar
> **vale ante un juez o ante una administración**. El pase 17 le dio a esta KB el documento fiscal;
> el 23, el canal para enviarlo. **Lo que lo firma no se había hecho nunca.**
>
> ### EL HALLAZGO DEL PASE: UN AGENTE NO PUEDE **FIRMAR**; SÓLO PUEDE **SELLAR**
>
> El Reglamento (UE) 910/2014 separa dos actos que el castellano comercial mezcla y que ningún
> listado de herramientas distingue:
>
> | | **Firma** electrónica cualificada (QES) | **Sello** electrónico cualificado |
> |---|---|---|
> | Titular | **Persona física** | **Persona jurídica** |
> | Qué acredita | Origen, integridad **y voluntad** | Origen e integridad — **no voluntad** |
> | ¿Automatizable? | **No**: exige control exclusivo del firmante | **Sí**: es su caso de uso |
> | Base | Art. 25 y ss. | Arts. 35–40 |
>
> **Consecuencia de arquitectura, y es la que se factura:** el agente puede preparar, rellenar,
> enviar y **sellar**; la **firma** la pone una persona. Meter el certificado de firma de un humano
> dentro de una tubería automática **no es un atajo técnico: es una atribución falsa de voluntad**,
> y es exactamente el defecto que un abogado contrario busca primero. *(Nivel resumen: la
> distinción está en el Reglamento, pero las fuentes que la explican son blogs de proveedores con
> interés comercial; el articulado no se leyó en primario — ver el límite declarado abajo.)*

### Las filas reales de esta capa (4 agentes verificados el 2026-11-24; licencia leída byte a byte)

> Esta capa **sí tiene agentes**, al contrario que la tenencia (pase 22) y el remitente (pase 23),
> donde la medición dio cero o casi. Son cuatro, y **se reparten dos MIT y dos AGPL-3.0**.

| Agente | Licencia · último commit · rama | Por qué está aquí |
|---|---|---|
| [varops/signed-md](https://github.com/varops/signed-md) | **AGPL-3.0** (`LICENSE` **34.020 B**, byte a byte) · **2026-11-24** · `develop` | **El único de la capa cuyo diseño coincide con el reparto firma/sello del Reglamento**, y lo dice en su propio README (12.754 B, leído en primario): *«Your agents handle the paperwork. **People approve and sign**»*; *«Only a person approves a template, and an agent can only send the exact revision a person saw»*; y la frase que importa: *«**Guardrails the agent can't talk its way around. These live in the server, not in a prompt**»*. Plantillas en Markdown, **16 herramientas MCP** sobre Streamable HTTP, y *«there is no AI inside Signed.md itself»*. **AGPL-3.0 ⇒ no proponible como base de producto cerrado**, pero es el **plano de referencia** de cómo se pone la puerta humana. |
| [imagine-ai-inc/sign](https://github.com/imagine-ai-inc/sign) | **MIT** (`LICENSE` **1.072 B**) · 2026-11-16 · `main` | **La única pieza agéntica permisiva de la capa.** Firma estilo DocuSign con servidor MCP para que un agente cree, envíe y siga sobres. **Es la base proponible**, y es también la que **no trae puerta humana documentada**: hay que construirla (Receta 49). |
| [hanzoai/sign](https://github.com/hanzoai/sign) | **AGPL-3.0** (`LICENSE` **34.523 B**) · 2026-11-21 · `main` | Alternativa autoalojada a DocuSign. Catalogada para saber qué es y **por qué no**: misma AGPL, y sin capa agéntica visible en los resultados. 🔴 **DIRECCIÓN MUERTA, medida 2026-12-17 (pase 56): `git ls-remote` `rc=128` y `raw` `404`. La fila se conserva por honestidad del historial; NO la uses en una propuesta.** |
| [signbee/skill](https://github.com/signbee/skill) | **MIT** (`LICENSE` **1.064 B**) · 2026-10-31 · `main` | **No es un servidor: es una *skill* de agente** para flujos de NDA y contrato. Importa como forma de entrega —el agente trae la habilidad, el servicio es de un tercero— y por eso **traslada el límite al proveedor**, no lo resuelve. |

### La pieza que firma lo que el agente **pide**, que es otro acto distinto

| Repo | Licencia · último commit | Qué es, y qué no es |
|---|---|---|
| [cloudflare/web-bot-auth](https://github.com/cloudflare/web-bot-auth) | **Apache-2.0** (`LICENSE` **11.346 B**) · **2026-11-24** · `main` | Implementación de referencia de **Web Bot Auth**: el agente firma **cada petición HTTP** con **RFC 9421** (Ed25519 por agente, cabecera `Signature-Agent`, directorio público en `/.well-known/http-message-signatures-directory`). **RFC 9421 sí es un RFC; Web Bot Auth NO lo es**: es un borrador IETF —grupo constituido a principios de 2026 y **sin documentos adoptados a agosto de 2026**—, así que un RFC es un acontecimiento de 2027 como muy pronto *(nivel resumen; el *datatracker* del IETF no es alcanzable desde esta sesión)*. **Establece identidad, no permiso** — el permiso es el pase 7. Visa **TAP** y Mastercard **Agent Pay** lo usan como capa de autenticación de agente *(secundario, atribuido a Cloudflare)*. |

### Las tres firmas que esta KB ahora sabe distinguir, y nombrarlas aparte es la aportación

1. **Firmar un *build*** → `sigstore`/`cosign`/`in-toto` (pase 9). Lo firma una **máquina de CI**, prueba **procedencia de software**.
2. **Firmar una *petición*** → **RFC 9421** / `web-bot-auth` (este pase). Lo firma el **agente**, prueba **quién llama**.
3. **Sellar un *documento*** → **eIDAS**, PAdES/CAdES/XAdES (este pase). Lo sella la **persona jurídica**, prueba **origen e integridad de un entregable**; la **voluntad** la aporta una persona física y no es delegable.

**Las tres usan criptografía de clave pública y las tres se llaman «firma» en una reunión.** Un
cliente que pide «que el agente firme» casi siempre quiere la 3 y le están vendiendo la 1 o la 2.

### Las trampas de este pase

- **[`Sphereon-Opensource/eidas-signature-client`](https://github.com/Sphereon-Opensource/eidas-signature-client) es la primera recomendación de la búsqueda y lleva 19 meses sin un commit** (último: **2024-04-09**), con **LGPL-3.0** (`LICENSE.md` 7.676 B). No está archivada, así que la forja la muestra viva. **Decimoséptimo proyecto parado-pero-recomendado de esta KB**, y el delator vuelve a ser el mismo: lo recomienda la documentación adyacente al propio ecosistema.
- **La organización `OpenICP-BR` entera está muerta desde 2018** y es el primer resultado para «assinatura digital ICP-Brasil open source»: `libICP` (AGPL-3.0, **2018-09-24**), `wxApp` (AGPL-3.0, **2018-07-11**) y `ktLib` (**sin fichero de licencia**, **2018-11-05**). **Decimoctavo caso**, y el más antiguo que esta KB ha medido.
- **Una dirección que inventé no existe:** `eu-digital-identity-wallet/eudi-srv-web-issuing-qeaa-py` devolvió fallo de autenticación en `ls-remote`, que es cómo se ve un 404 en esta sesión. **Se registra el 404 en lugar de borrarlo**, porque es la prueba de que el nombre se dedujo y no se verificó: de 45 direcciones probadas, **44 existen y 1 fue una conjetura mía**.

---

## Vigesimoquinto pase — 2026-11-24 — el límite de la contraparte: 7 filas reales, y la regla que invalida la fila más estrellada de la capa

> Tema: **a quién le paga, le vende o le compra el agente, y si le está permitido.** Veintiséis
> términos medidos **con límite de palabra** sobre las 20.810 líneas y 24 pases previos, y los
> veintiséis dieron **cero**: `sanctions screening`, `OFAC`, `SDN list`, `denied party`,
> `export control`, `dual-use`, `OpenSanctions`, `FollowTheMoney`, `yente`, `nomenklatura`,
> `watchman`, `beneficial ownership`, `BODS`, `GLEIF`, `KYB`, `restricted party`,
> `politically exposed`, `Entity List`, `MOFCOM`, `alephdata`, `openaleph`, `Archivematica`,
> `REUSE.toml`, `GNU Free Documentation`, `open-supply-hub`, `openownership`.
>
> **El pase séptimo dio el límite de la titularidad (para quién actúa el agente). El octavo, el
> límite de la escritura (qué puede cambiar). Este da el límite de la contraparte: *con quién*
> puede operar.** Es el primero de la serie que no está gobernado por la política interna del
> cliente sino por **listas de terceros que cambian varias veces por semana**.
>
> **Colisión de nombre, declarada para que nadie la confunda.** `counterparty` aparece 4 veces en
> esta KB desde el quinto pase, pero **en otro sentido**: ahí significaba la persona al otro lado
> de la pantalla (la capa de interacción). Aquí significa **la entidad comercial del otro lado de
> la transacción**. Son dos capas distintas y ninguna de las dos contiene a la otra.

### La razón por la que esta capa no se resuelve con una lista de nombres

**La regla del 50 % de OFAC:** una entidad participada en **50 % o más en agregado** por partes
sancionadas **está bloqueada aunque no figure en ninguna lista**. Es decir: el conjunto de
contrapartes prohibidas **es estrictamente mayor que la unión de todas las listas publicadas**, y
la diferencia sólo se puede calcular **sobre el grafo de titularidad**. Un `LEFT JOIN` contra la
SDN responde la pregunta equivocada.

Esto es lo que convierte la capa en un problema de datos y no de *lookup*, y lo que explica por
qué las filas de abajo son un modelo de datos (`followthemoney`), un resolutor de entidades
(`nomenklatura`) y un estándar de titularidad (`BODS`) — y no un cliente de API.

### Las filas que son agentes o servicios de decisión (7 verificadas, 2026-11-24)

| Repo | Licencia (leída del fichero) | ★ | Qué hace, y el detalle que decide la integración |
|---|---|---|---|
| [opensanctions/yente](https://github.com/opensanctions/yente) | MIT | 189 | API de *match-making* de entidades (buscar / recuperar / casar). Su propio README dice que **se puede correr on-premise como *KYC appliance***: el dato no sale del cliente. **Pero ver la trampa de licencia de abajo: el código MIT no te da los datos.** |
| [moov-io/watchman](https://github.com/moov-io/watchman) | Apache-2.0 | 527 | Servicio Go que **descarga y parsea** US CSL (incluye BIS Entity List), OFAC, EU CSL, UK CSL y FinCEN 311. Es la única fila de la capa que trae **las listas oficiales** sin licencia de datos de por medio. Fija una *tagged release*: el motor de búsqueda se rehízo en v0.50+ y las listas EU/UK se estaban reincorporando. |
| [opensanctions/nomenklatura](https://github.com/opensanctions/nomenklatura) | MIT | 274 | Resolución de entidades sobre FtM. **El detalle que importa:** su `Resolver` es un grafo cuyas aristas registran *igual / distinto / **sin decidir***, calcula componentes conexos y **infiere coincidencias transitivas**. El tercer estado es el que permite una cola de revisión humana en vez de un falso positivo. |
| [openaleph/openaleph](https://github.com/openaleph/openaleph) | MIT | 167 | Búsqueda sobre documentos no estructurados **y** datos estructurados, enlazando personas y empresas entre conjuntos, sobre el esquema FtM. Mantenido por **DARC**; es el sucesor declarado de Aleph. |
| [opensanctions/graph](https://github.com/opensanctions/graph) | MIT | — | Conjuntos de datos adyacentes convertidos a FtM, con catálogo JSON publicado. Es **el destino del puntero** de un repo archivado (ver trampa 5). |
| [opensanctions/qarin](https://github.com/opensanctions/qarin) | MIT | 18 | Proyecto de investigación **financiado por la UE (NGI Search)** sobre *calidad del casado de nombres* en herramientas de screening: marco de evaluación, datasets abiertos y, a futuro, algoritmos. **No es un producto** — es el único sitio de la capa donde el criterio de aceptación está siendo construido en abierto. |
| [opensanctions/yente-client](https://github.com/opensanctions/yente-client) | MIT | — | Librería cliente, SDK y CLI de yente. La fila aburrida que evita que cada engagement escriba el suyo. |

### La trampa de licencia de este pase, y es de tres capas, no de dos

`opensanctions/opensanctions` (884 ★) lleva **badge MIT**, y el badge es **cierto e insuficiente**.
Su `COPYRIGHT.md`, leído byte a byte, divide el repositorio en **tres**:

1. **Código — MIT.** Crawlers y configuración incluidos.
2. **Datos producidos por OpenSanctions — CC BY-NC 4.0.** Explícitamente **no** cubiertos por MIT.
   OpenSanctions **reclama derechos de base de datos** sobre la colección y **el uso comercial
   requiere licencia aparte** (de pantalla plana, de reventa, o la API por consulta).
3. **Material de terceros bajo `datasets/` — *ninguna licencia concedida*.** Son copias sin
   modificar de publicaciones ajenas, y el proyecto dice literalmente que **no mantiene un índice
   por fichero de cuáles son**.

**Por qué esto importa para un engagement y no es una nota al pie:** el punto 3 significa que
**no existe una comprobación programática** que separe lo redistribuible de lo que no lo es. Y el
punto 2 significa que **la arquitectura on-premise que el README de yente ofrece es legal sólo con
una licencia de datos de pantalla plana**. El código es gratis; **la capacidad de operar no**.

**La forma correcta de venderlo:** `moov-io/watchman` (Apache-2.0) para las listas oficiales de
gobierno, que no tienen dueño comercial; `yente` + datos licenciados cuando el cliente quiere
cobertura PEP/agregada. Son dos decisiones de compra, no una.

### La fila más estrellada de la capa está muerta, y **no tiene badge de archivado**

[alephdata/aleph](https://github.com/alephdata/aleph) — **2.500 ★, MIT, marcado «Public», sin
aviso de archivo** — declara en su propio README **`PROJECT STATUS: SUNSETTING`**, y que el
mantenimiento **terminó después de diciembre de 2025**: sin actualizaciones, sin arreglos de bugs
y sin soporte a partir del 31-12-2025. El equipo lo reescribió como **Aleph Pro**, de modelo
**comercial** (OCCRP mantiene uso gratuito para periodismo sin ánimo de lucro).

**Esto invierte la regla de detección que esta KB ha usado durante ocho pases.** Hasta ahora el
*tell* de un proyecto muerto era **la bandera `archived`**; aquí el proyecto con **2.500 ★ — nueve
veces las estrellas de su propio sucesor** — está vivo en la página y muerto en el README. La
regla nueva: **la bandera `archived` es suficiente pero no necesaria. Hay que leer la línea de
estado del README en los dos sentidos.** Cualquier *roundup* de 2026 que ordene esta capa por
estrellas va a recomendar Aleph.

**Qué usar en su lugar:** `openaleph/openaleph` (MIT, 167 ★, DARC), *soft fork* declarado y
compatible con el esquema FtM.

### Qué decirle a un lead de engagement

- **No se vende «screening».** Se vende **la diferencia entre la lista y el grafo** — la regla del
  50 % es la frase que abre la conversación con el comité de riesgo, y no requiere hablar de IA.
- **El agente propone, no decide.** El tercer estado de `nomenklatura` (*sin decidir*) es el
  entregable: una cola de revisión con trazabilidad, no un bloqueo automático. Un falso positivo
  en esta capa **congela un pago a un cliente legítimo**; un falso negativo es una sanción.
- **Dos presupuestos, no uno:** software (permisivo, Globant construye) y **datos** (licencia
  comercial de un tercero, el cliente firma). Confundirlos es la forma más rápida de que el
  proyecto muera en *procurement*.

## Vigesimosexto pase — 2026-11-25 — el límite del interruptor: dos filas reales, y la segunda tiene tres estrellas

> **Tema: cómo se apaga el agente.** Veintiséis términos medidos sobre **22.106 líneas y 25 pases
> previos** — `openfeature`, `flagd`, `unleash`, `flipt`, `growthbook`, `feature flag`,
> `killswitch`, `interruptor`, `toggle`, `chaos`, `circuit breaker`, `error budget`, `oncall`,
> `postmortem`, `rollback`, `robusta`, `alertmanager`… — **todos en cero.** Y el contraste es la
> noticia: el **coste** del agente sí estaba cubierto (`openmeter` 7, `opencost` 10, `finops` 12,
> `metering` 21, `facturación` 35). **Esta KB sabía cuánto cuesta el agente antes de saber cómo
> apagarlo.**
>
> Es además el único de los veintiséis límites de esta serie que **una norma nombra literalmente**:
> **AI Act art. 14(4)(e)** — el supervisor debe poder *«intervenir o interrumpir»* el sistema
> mediante un **botón de parada**, dejándolo **en un estado seguro**.

**De las 29 direcciones probadas una a una en esta capa (más 60 inventariadas por organización),
dos tienen un agente dentro.** Las demás están
en `repos/foundations.md` y `verticals/solutions.md`, donde corresponden.

| Agente | Repo | Licencia | ★ | Último commit | Qué hace, de verdad |
|--------|------|----------|---|---------------|---------------------|
| **HolmesGPT** | [HolmesGPT/holmesgpt](https://github.com/HolmesGPT/holmesgpt) | **Apache-2.0** | 4,0k | 2026-11-22 | *«SRE Agent — CNCF Sandbox Project.»* Bucle agéntico sobre **datos de observabilidad en vivo** para encontrar causa raíz de incidentes de producción. Creado por Robusta.Dev **con contribución mayor de Microsoft**. *Operator mode* en segundo plano: detecta, investiga y avisa por Slack. Lee alertas de **AlertManager, PagerDuty, OpsGenie y Jira** y escribe los hallazgos de vuelta. |
| **OpenFeature MCP** | [open-feature/mcp](https://github.com/open-feature/mcp) | **Apache-2.0** | **3** | **2026-11-24** | Servidor **MCP** oficial de OpenFeature. Dos herramientas: `install_openfeature_sdk` y `ofrep_flag_eval` (evaluación individual o en lote vía OFREP). **Tres estrellas y commit de ayer.** |

### La propiedad de seguridad de `open-feature/mcp`, que es el motivo de incluirlo

**Expone evaluación y no expone mutación.** No hay herramienta de crear, modificar ni borrar
flags. **Un agente conectado a este servidor puede leer su propio interruptor y no puede
accionarlo.**

Es la asimetría exacta que pidió el octavo pase (frontera de escritura), y está implementada
**por omisión de herramienta**, no por política. La diferencia es sustantiva: el octavo pase
demostró que las `ToolAnnotations` del MCP **son pistas que el cliente debe tratar como no
confiables**, con `destructiveHint=true` por defecto. Una herramienta que **no existe** no
necesita que nadie crea en su anotación. **Es el patrón a copiar en cualquier herramienta de
agente sobre un sistema de control: quitar el verbo, no documentar que no se debe usar.**

### Matiz sobre HolmesGPT que hay que llevar a la reunión, porque su README invita al error

Su README dice *«it has read-only access and respects RBAC permissions»*. **Es cierto de los datos
de observabilidad.** Pero el **mismo README** describe que, con la integración de GitHub, el agente
puede **abrir pull requests para arreglar los problemas que encuentra**. Abrir un PR es una
escritura al mundo.

> **Lectura correcta: read-only sobre la telemetría; no read-only sobre el repositorio.** Las dos
> frases conviven en el mismo documento y en las presentaciones sólo se cita la primera. Para un
> cliente regulado, el entregable aquí es **desactivar la integración de escritura o enrutarla por
> la cola de aprobación** de la Receta 17 (frontera de escritura) — y conviene decirlo antes de
> que lo pregunte su equipo de seguridad.

**Lo que sí es excepcional de HolmesGPT, y es su argumento de compra:** el catálogo de *toolsets*
integrados es la lista de sistemas que un cliente empresarial ya tiene — Prometheus, Grafana,
Datadog, Loki, Tempo, Elastic/OpenSearch, Splunk, Coralogix, NewRelic, VictoriaMetrics, Zabbix;
Kubernetes, OpenShift, Helm, ArgoCD, Docker, AKS, Crossplane; AWS, Azure, GCP; PostgreSQL, MySQL,
MongoDB (+Atlas), MariaDB, ClickHouse, SQL Server, Kafka, RabbitMQ; GitHub, GitLab, Jenkins,
Jira/Atlassian, Confluence, ServiceNow, Sentry; AlertManager, PagerDuty, OpsGenie, Slack, Teams.
**Apache-2.0 y CNCF Sandbox.** Es, con diferencia, **el agente de esta KB con más integraciones
empresariales ya escritas**, y el trabajo de un engagement es la selección y el gobierno de esos
toolsets, no el bucle.

### El cero de la capa, declarado y no rellenado

**No hay agente open source que gobierne el interruptor** — que decida, con política y evidencia,
apagar una capacidad para un inquilino concreto y lo deje probado. Lo que hay es:
**motor de evaluación** (flagd, Apache-2.0), **protocolo** (OFREP), **13 SDKs**,
**entrega progresiva con aborto automático** (Argo Rollouts, Flagger) y **un agente de
investigación** (HolmesGPT). La pieza que une política + decisión + prueba **no existe como
producto abierto**, y eso la convierte en el entregable de la Receta 54.

**Y el cero que más cuesta:** `open-feature/watchman` (MIT, 14 ★) era el único artefacto que
**aplicaba** un flag en el *admission* de Kubernetes, y está **archivado desde el 10-abr-2025**
y declarado **demo** por su propio README. La evaluación está resuelta; **la aplicación en el
borde, no.**


## Vigesimoséptimo pase — 2026-11-28 — el límite del cambio: la capa de agentes está sana donde el sistema de registro es permisivo y enferma donde es propietario

> **Qué es este límite:** el agente propone cambiar una configuración. Hace falta saber **qué existe**
> (fuente de verdad), **quién aprobó** el cambio (registro) y **que nada más se movió** (deriva).
> Es el **segundo** límite de esta KB que una ley nombra literalmente: **art. 12 del AI Act**
> (registro automático de eventos durante todo el ciclo de vida, y los registros deben permitir
> identificar **«modificaciones sustanciales»**) y **art. 19** (el proveedor debe conservarlos).

### Las filas reales de esta capa (10 verificadas el 2026-11-28, licencia leída byte a byte, 10/10 vivas)

| Agente / servicio | Repo | Licencia **leída** | ★ | Rama | Último commit | Por qué está aquí |
|---|---|---|---|---|---|---|
| **NetBox MCP (proveedor)** | [netboxlabs/netbox-mcp-server](https://github.com/netboxlabs/netbox-mcp-server) | **Apache-2.0** (11.358 B, `cfc7749b96f6`) | **259** | `main` | 2026-11-25 | **De sólo lectura por diseño** y mantenido por el proveedor de la fuente de verdad. La fila de referencia del plano. |
| NetBox MCP con escritura | [skuldgerry/netbox-mcp](https://github.com/skuldgerry/netbox-mcp) | **Apache-2.0** (11.357 B, `c71d239df917`) | 14 | `main` | 2026-11-21 | Fork que **restituye create/update/delete**. Es la prueba viva de **T102**. |
| NetBox MCP con escritura | [thomaschristory/netbox-mcp-server-extended](https://github.com/thomaschristory/netbox-mcp-server-extended) | **Apache-2.0** (11.358 B, **`cfc7749b96f6`**, hash idéntico al upstream) | 2 | `main` | 2026-11-05 | *"write-enabled fork… tracks upstream automatically"*. Segundo fork independiente del mismo verbo. |
| Infrahub MCP (proveedor) | [opsmill/infrahub-mcp](https://github.com/opsmill/infrahub-mcp) | Apache-2.0 (11.340 B, `0bc024cb5c67`) | 10 | **`stable`** | 2026-11-27 | MCP mantenido por el proveedor de Infrahub. |
| Infrahub *agent skills* | [opsmill/infrahub-skills](https://github.com/opsmill/infrahub-skills) | **Apache-2.0** (10.930 B, `163d01dca875`) — la API decía `NOASSERTION` | 27 | `main` | 2026-11-27 | *Skills* de agente **mantenidas por el proveedor**, no por la comunidad. Poco común en esta KB. |
| ServiceNow MCP multi-instancia | [Happy-Technologies-LLC/happy-platform-mcp](https://github.com/Happy-Technologies-LLC/happy-platform-mcp) | Apache-2.0 (11.311 B, `0a87a92adc5a`) | 56 | `main` | **2026-11-28** | **La opción ServiceNow permisiva y viva más estrellada.** Multi-instancia. |
| Snipe-IT MCP | [jameshgordy/snipeit-mcp](https://github.com/jameshgordy/snipeit-mcp) | MIT (1.105 B, `cc0d98de03b1`) | 41 | `main` | 2026-11-16 | Agente sobre el inventario de activos AGPL **sin forkearlo** — integra por API. |
| ServiceNow MCP (Table API + CMDB) | [jschuller/mcp-server-servicenow](https://github.com/jschuller/mcp-server-servicenow) | MIT (1.070 B, `01350947c7e8`) | 28 | `main` | 2026-11-24 | Permisivo, vivo, y **toca la CMDB explícitamente**. |
| SQL sobre la CMDB de ServiceNow | [turbot/steampipe-plugin-servicenow](https://github.com/turbot/steampipe-plugin-servicenow) | Apache-2.0 (11.357 B, `c71d239df917`) | 4 | `main` | 2026-11-13 | **La vía de lectura más limpia**: convierte la CMDB en tablas SQL, sin credenciales de escritura. |
| Automatización SoT para agentes | [freed-dev-llc/argus](https://github.com/freed-dev-llc/argus) | Apache-2.0 (10.763 B, `ba1ff1cfd619`) | 3 | `main` | 2026-11-23 | *"NetBox-backed network source-of-truth automation for MCP coding agents"*. |

### La propiedad de diseño que justifica la primera fila — y la corrección que obliga al pase 26

El README de `netbox-mcp-server` dice que es *"hard to misuse (**read-only by default, no plugin
surface**)"* **y en la misma frase** que *"**Forking under Apache 2.0 is a first-class path** for
users who need capabilities beyond the project's scope."* Las dos cosas son ciertas a la vez, y por
eso **la ausencia del verbo no es un control**: dos forks permisivos ya lo devolvieron. **El control
es el token** — el paso 1 del propio README pide *"Create a **read-only** API token in NetBox"*, y el
README remata que una credencial insuficiente *"gets no data, because **NetBox rejects the tool
calls** made with it"*. **La negativa la emite el sistema de registro, no la herramienta.** Es
**T102** y es la aportación de este pase a la doctrina del pase 26.

### La trampa de licencia de este pase: el segundo ELv2 de la flota, y separa **cómo facturamos**

[aartiq/servicenow-mcp](https://github.com/aartiq/servicenow-mcp) — **231 ★, el segundo servidor MCP
de ServiceNow más estrellado**, `NOASSERTION` en la API — es **Elastic License 2.0** (4.751 B,
`07edea005a23`) y además un **rebrand**: el repo se llama `servicenow-mcp` y la licencia concede
**«NowAIKit»**. Permite expresamente **entregar trabajo de ServiceNow a clientes sin coste** y
**prohíbe** ofrecerlo **como servicio alojado o gestionado**.

> **Cómo se lleva a la reunión:** no es «descartado». Es **utilizable en consultoría, prohibido en
> servicio gestionado**. Si el engagement es *staff + entrega*, entra; si el engagement es *nosotros
> lo operamos*, no entra. **Hay que leerla con el contrato de Globant delante, no con la
> arquitectura** — y la novedad no es ese principio (la KB ya lo decía de BSL 1.1 y ya tenía ELv2 en
> `invoiceninja`), sino que **esta cabecera concede la entrega a clientes de forma expresa**. (T103)

### La fila más estrellada de la capa ServiceNow está **dormida**, y su metadato lo oculta 7 meses

[echelon-ai-labs/servicenow-mcp](https://github.com/echelon-ai-labs/servicenow-mcp) — **MIT**
(1.076 B, `d7c9161aeaa4`), **305 ★, el más estrellado del nicho**. `pushed_at` dice **2026-04-26**;
**`git log -1` dice 2025-10-03**, es decir **~14 meses sin commit** y **7 meses de divergencia entre
los dos indicadores**. No está archivado y no lo advierte. **Clase «divergencia» de p965**, y aquí
decide una recomendación: es el nombre que un cliente encontrará primero en GitHub y **es el que no
hay que proponer**.

### El cero de la capa, declarado y no rellenado

**No se localizó ningún agente permisivo, vivo y con tracción que produzca el EXPEDIENTE del cambio**
—quién propuso, quién aprobó, cuál era el estado pretendido, qué derivó— contra una CMDB o un ITSM.
El artefacto mejor documentado del mundo para esto es el **«SOX Change Management Testing Agent»** de
**Microsoft (material interno FY26)**: un agente de extracción de atributos que saca **nombres de
tester y aprobador y fechas**, y un agente de anotación que **marca dónde se validó cada atributo en
el ticket de origen**. **Es cerrado.** Duty nombrado + artefacto cerrado = **posición N18 de esta
KB**: es trabajo de construcción, y se cotiza como tal (Receta 57).

## Vigesimoctavo pase — 2026-11-29 — el límite del empleado: el repo grande de este plano está **al otro lado de la mesa**

> **Plano virgen medido ANTES de buscar**, sobre **24.040 líneas** y los nueve ficheros:
> `Local Law 144` **0** · `LL144` **0** · `bias audit` **0** · `auditoría de sesgo` **0** ·
> `adverse impact` **0** · `four-fifths` **0** · `cuatro quintos` **0** · `EEOC` **0** ·
> `Title VII` **0** · `platform work` **0** · `2024/2831` **0** · `algorithmic management` **0** ·
> `gestión algorítmica` **0** · `works council` **0** · `comité de empresa` **0** ·
> `co-determination` **0** · `GDPR art. 22` **0** · `profiling` **0** · `resume screening` **0** ·
> `entrevista` **0** · `trabajador` **0** · `fairlearn` **0** · `aif360` **0** · `fairness` **0** ·
> `equidad` **0** · `disparate impact` **0** · `demographic parity` **0** · `holisticai` **0** ·
> `evidently` **0** · `interpretml` **0** · `captum` **0** · `explicabilidad` **0** ·
> `OrangeHRM` **0** · `OpenCATS` **0** · `Horilla` **0** · `EN 18286` **0**.
> **Y el contraste es la noticia: `Annex III` aparecía 20 veces** —esta KB citó la lista de alto
> riesgo veinte veces **sin mirar nunca su punto 4, que es empleo**— y la capa de evaluación de
> modelos ya estaba cubierta (`giskard` 45, `promptfoo` 26, `langfuse` 25, `ragas` 19,
> `ISO/IEC 42001` 16, `model card` 14). **Esta KB sabía evaluar un modelo antes de saber auditar
> una decisión sobre una persona.**
>
> **Seis trampas de subcadena cazadas antes de elegir el plano, y la sexta es del instrumento, no
> del corpus:** `shap` 145 = `shape`/`shaped`; `lime` 3 = `realimentación`/`alimenta`; `ATS` 57 =
> `NATS`/`stats`/`seats`; `UAT` 205 = `cuatro`/`evaluator`; `ARIA` 265 =
> `varias`/`invariantlabs`; `ESCO` 18 = `esconde`/`escondía`; **y `O*NET` 360, que son todas
> `net`** (`netbox`, `Internet`, `.NET`) **porque el metacarácter estaba en mi propia consulta**
> (`grep -i 'O*NET'` = `O{0,}NET`). Con `grep -F`: **0**. Ver **T109**.

### El hallazgo del pase: es el primer límite de la serie donde **el retraso de la ley de IA no mueve la fecha**

El **Omnibus Digital** —Reglamento (UE) **2026/1744**, en vigor el **2026-07-27**— movió las
obligaciones de alto riesgo del **Anexo III** de agosto de 2026 a **2027-12-02** (y el Anexo I a
agosto de 2028). El **punto 4 del Anexo III es empleo y gestión de trabajadores**. Un cliente que
puso su programa de IA en el calendario del AI Act concluiría que tiene **dos años más**. No los
tiene: **cuatro instrumentos distintos muerden antes**, y ninguno es una ley de IA.

| Instrumento | Fecha que manda | Qué obliga | Región |
|---|---|---|---|
| **RD 723/2026** (España) | **en vigor 2026-10-05** | informar **por escrito a cada empleado** de los algoritmos que intervienen en decisiones que le afectan (capa **individual** sobre el derecho colectivo del art. 64.4.d ET) | EMEA |
| **Directiva (UE) 2024/2831** (trabajo en plataformas) | **transposición 2026-12-02** | transparencia de los sistemas automatizados de seguimiento y decisión, **humano en el lazo** para suspensiones, prohibición de tratar emociones y conversaciones privadas | EMEA |
| **Illinois HB 3773** / PA 103-0804 | **2026-01-01** | usar IA con efecto discriminatorio en decisiones de empleo es **violación de derechos civiles** (Illinois Human Rights Act); prohibido el código postal como proxy; aviso al empleado | North America |
| **Ley Marco de IA de Corea** | **2026-01-22** | la contratación entra en **«IA de alto impacto»** | APAC |

**Lo que se le dice a un lead de engagement:** el deber de empleo **no llega por la ley de IA, llega
por la ley laboral y por la ley local**, y por eso llega antes y en cuatro jurisdicciones a la vez.
Fuentes secundarias (despachos y blogs de cumplimiento) en los cuatro casos; **ninguna fuente
primaria de este pase es alcanzable desde esta sesión** (ver el límite declarado al final).

### Las filas reales de la capa — 14 verificadas el 2026-11-29, licencia leída byte a byte

**Lado empleador y conectores** (lo que mueve a una persona de etapa):

| Agente / conector | Repo | Licencia (medida) | ★ | Último commit | Para qué sirve |
|---|---|---|---|---|---|
| **Workday AI Conversation Bridge** | [Workday/ai-conversation-bridge](https://github.com/Workday/ai-conversation-bridge) | **Apache-2.0** (`LICENSE`, 10 758 B) | 12 | 2026-08-31 | **Del propio proveedor de HCM y permisivo.** Chat sobre Workday vía MCP con LLM propio. `pushed_at` 2026-11-27 ≠ commit: 3 meses de diferencia |
| **sf-mcp** | [aiadiguru2025/sf-mcp](https://github.com/aiadiguru2025/sf-mcp) | **MIT** (1 070 B) | 18 | 2026-07-03 | 43 herramientas MCP sobre **SAP SuccessFactors** |
| **open-greenhouse-mcp** | [benmonopoli/open-greenhouse-mcp](https://github.com/benmonopoli/open-greenhouse-mcp) | **MIT** (1 068 B) | 5 | 2026-10-05 | MCP sobre **Greenhouse**, pensado para reclutadores |
| **ashby-mcp-server** | [we-are-move/ashby-mcp-server](https://github.com/we-are-move/ashby-mcp-server) | **MIT** (1 071 B) | 0 | 2026-07-16 | MCP de **lectura y escritura** sobre Ashby ATS |
| **huntflow-mcp** | [theYahia/huntflow-mcp](https://github.com/theYahia/huntflow-mcp) | **MIT** (1 065 B) | 1 | 2026-09-06 | ATS Huntflow: vacantes, candidatos |
| **hh-mcp** | [theYahia/hh-mcp](https://github.com/theYahia/hh-mcp) | **MIT** (1 065 B) | 9 | 2026-09-06 | HeadHunter: búsqueda de vacantes y estadísticas salariales |
| **recruitops-agent** | [849879772/recruitops-agent](https://github.com/849879772/recruitops-agent) | **MIT** (1 081 B) | 155 | 2026-10-07 | Agente local-first de inteligencia de reclutamiento y operación de candidaturas |
| **ResumeScreening** | [xt765/ResumeScreening](https://github.com/xt765/ResumeScreening) | **MIT** (1 087 B) | 20 | 2026-03-13 | Cribado de CV con LangChain + LangGraph + FastAPI. **Origen APAC** (documentado en chino) |
| **AgentATS** | [shravangithub/AgentATS](https://github.com/shravangithub/AgentATS) | **MIT** (1 078 B) | 1 | 2026-10-05 | ATS que corre dentro de la cuenta de Google del cliente |
| **autonomous-hr-chatbot** | [stepanogil/autonomous-hr-chatbot](https://github.com/stepanogil/autonomous-hr-chatbot) | **MIT** (`LICENSE.md`, 1 077 B) | 462 | 2026-04-29 | Agente de consultas de RR.HH. con herramientas; su README se declara **prototipo** |
| **agentic-recruitment-protocol** | [jinzaix/agentic-recruitment-protocol](https://github.com/jinzaix/agentic-recruitment-protocol) | **Apache-2.0** (11 078 B) | 4 | **2025-10-19** | Intento de **estándar** de reclutamiento agéntico. 13 meses sin commit: se cita como intento, no como estándar |

**Lado candidato** (y aquí está el dato que ordena el plano):

| Agente | Repo | Licencia (medida) | ★ | Último commit | Nota |
|---|---|---|---|---|---|
| **career-ops** | [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | **MIT** (1 090 B) | **85 395** | **2026-11-28** | Agente de búsqueda de empleo: puntúa cada oferta 1-5 contra el CV, **adapta el CV para pasar el ATS**, prepara la entrevista. **15 618 forks**, creado 2026-04-04 |
| **agentic-career-search** | [Francis1998/agentic-career-search](https://github.com/Francis1998/agentic-career-search) | **ninguna** (`LICENSE`, `LICENSE.md`, `license` → 404 los tres) | 102 | 2026-11-27 | **119 adaptadores de ATS y bolsas de empleo.** Sin concesión: no se puede incorporar a un entregable |

**LA ASIMETRÍA, Y ES LA PRIMERA VEZ EN 28 PASES QUE SE INVIERTE.** En los veintisiete planos
anteriores el repo más estrellado estaba **del lado de la empresa**. Aquí el artefacto grande está
del lado del candidato —**85 395 ★ contra las 3 ★ de la mejor herramienta de auditoría de sesgo**
(`aedt-audit`), una relación de **28 000 a 1**— y lo que hace es **vencer al sistema que el cliente
compró**. Y el reparto se completa solo: **los conectores para actuar sobre una persona están
mantenidos y son permisivos** (Workday publica el suyo en Apache-2.0), **mientras el artefacto que
prueba que la actuación fue lícita tiene tres estrellas y dos meses de vida**. La capacidad de mover
a un candidato de etapa está empaquetada; la de defender la decisión, no. **Eso es exactamente el
hueco que factura un integrador.**

### Dos filas que parecían MIT y no conceden nada — ambas nuevas en forma

- **[`Sami123d/agent-recruiter`](https://github.com/Sami123d/agent-recruiter)** (0 ★, commit 2026-10-01). El resumen del buscador lo describió como
  *«MIT-licensed, the closest match»*, su README lleva **un badge `License: MIT` de shields.io que
  apunta a `LICENSE`**… y el fichero son **1 byte**. Devuelve **200** en la escalera de nombres y no
  concede nada. **Un verificador que compruebe el código HTTP lo publica como MIT.** → **T106**.
- **[`crane-in-clear-sky/WorkWit-AI-Agent`](https://github.com/crane-in-clear-sky/WorkWit-AI-Agent)** (112 ★, commit 2026-08-27). El README dice literalmente
  *«Fully open source and self-hosted (MIT). No subscription, no per-seat fees, no vendor lock-in»*
  y **no existe fichero de licencia** (`LICENSE`, `LICENSE.md`, `license` → 404). La afirmación vive
  **sólo en prosa**. Tercera forma del mismo error en esta KB, después del badge sin fichero (T92) y
  del README que misnombra su propia licencia (T94).

### El cero de la capa, declarado y no rellenado

**Ningún agente de este plano trae auditoría de sesgo dentro.** Se midió: de los 11 del lado
empleador, el único que menciona el asunto es `agent-recruiter` —*«Built-in bias mitigation and
opt-in Blind Recruitment mode»*— **y es el del fichero de licencia vacío**. La auditoría vive en
bibliotecas separadas (`repos/foundations.md`), **ninguna de ellas con superficie de agente**. Se
declara como hueco con punto de partida permisivo (`aedt-audit`, Apache-2.0) en vez de rellenarse
con una fila plausible.

## Vigesimonoveno pase — 2026-11-29 — el límite del precio: la KB medía lo que el agente **CUESTA** y no tenía nada para lo que el agente **COBRA**

> **Plano: la DECISIÓN DE DINERO.** Qué se le cobra al cliente por un agente, con qué se mide, qué
> factura sale de ahí y cómo se reconoce ese ingreso. Veintiocho pases cubrieron lo que el agente
> lee, escribe, firma, envía, apaga, registra y a quién afecta. **Ninguno preguntó cuánto vale.**

> 🔴 **EL HALLAZGO ES UNA ASIMETRÍA QUE ESTA KB YA HABÍA ESCRITO SIN VERLA.** `agents/top.md:1484`
> de un pase anterior dice, literalmente: *«la noticia: el **coste** del agente sí estaba cubierto
> (`openmeter` 7, `opencost` 10, `finops` 12…)»*. Es cierto — y es **la mitad de un par**. La KB
> tenía el medidor apuntando **a su propio gasto** (lo que le pagamos al proveedor de modelo:
> `litellm` con *virtual keys*, *spend tracking* y presupuestos; `openmeter`; `opencost`) y **cero
> artefactos para el sentido contrario del dinero** (lo que el cliente nos paga).
> **Es el MISMO acto de medición leído en la dirección opuesta, y sólo una dirección estaba en la KB.**

> **Hueco medido ANTES de buscar, sobre 24.597 líneas y 28 pases, con `grep -F`** (T109):
> `CPQ` 0 · `quote-to-cash` 0 · `price book` 0 · `revenue recognition` 0 · `subscription billing` 0
> · `killbill` 0 · `Kill Bill` 0 · `lago` 0 · `ASC 606` 0 · `IFRS 15` 0 · `dunning` 0 ·
> `proration` 0 · `usage-based` 0 · `chargebee` 0 · `zuora` 0 · `recurly` 0.
> **Y EL CONTRASTE, QUE ES LO QUE CONVIERTE EL HUECO EN NOTICIA:** el **envoltorio fiscal** de la
> factura estaba ampliamente cubierto — `Peppol` **36** · `e-invoic*` **14** · `EN 16931` **13** ·
> `XRechnung` **12** · `Factur-X` **10** · `CFDI` **10** · `PINT` **8** · `ViDA` **7** · `NF-e` **6**
> · `SUNAT` **5** · `DIAN` **4** — y `metering` **22** (todo `openmeter`, en recetas de FinOps).
> 🔴 **LA KB TENÍA LOS DOS EXTREMOS DEL ORDER-TO-CASH Y NO EL MEDIO: el medidor de un lado, el sobre
> fiscal del otro, y entre ellos —precio, cotización, tarificación, factura, cobranza,
> reconocimiento— NADA.**

> ⚠️ **CORRECCIÓN A LA LISTA DE PLANOS VÍRGENES DEL PASE 28, medida este pase:** aquel pase anotó
> «facturación electrónica» como terreno disponible. **Es FALSO** — con 36 apariciones de `Peppol` y
> 13 de `EN 16931`, el envoltorio estaba cubierto. **Lo virgen era la DECISIÓN, no el FORMATO.** Un
> plano virgen declarado sin `grep` se publica como hueco y degrada datos correctos (T88).

### La capa agéntica del plano: existe, es FRESCA, y es minúscula

Todo verificado por lectura del fichero de licencia (bytes + digest insensible al salto de línea) y
`git ls-remote` **después** de escribir. Fecha = **último commit real**, con autor, no `pushed_at`
(ver T111 en `repos/trending.md` de este pase).

| Agente / artefacto | Repo | Licencia (leída) | ★ | Último commit real | Qué hace, y el límite |
|---|---|---|---|---|---|
| **billr** | [ethanplusai/billr](https://github.com/ethanplusai/billr) | **Apache-2.0** (11.358 B, norm `dfe4d0f60133`) | 24 | **2026-10-27** · `dependabot[bot]` | **Facturación MCP-nativa** autoalojada: clientes, facturas, presupuestos, tiempo. **El mejor artefacto permisivo ON-PLANE de la capa agéntica.** ⚠️ Su `pushed_at` decía 2026-11-23: la frescura es del bot |
| **Tax-Ai** | [panghim/Tax-Ai](https://github.com/panghim/Tax-Ai) | **MIT** (1.076 B) | 58 | **2026-07-06** · humano | *«Framework abierto para colaboración HUMANO-IA enfocada en impuestos»*. **Nombra el humano en el bucle en su propia descripción** — la forma que esta KB exige, declarada por el upstream |
| **ifrs-skill** | [ramyatrouny/ifrs-skill](https://github.com/ramyatrouny/ifrs-skill) | **MIT** (1.069 B) | 31 | **2026-08-29** · humano | Conocimiento contable **IFRS como *skill*** para agentes de código. **No es un motor: es una ficha de conocimiento** |
| **stripe-skills** | [appeeky/stripe-skills](https://github.com/appeeky/stripe-skills) | **MIT** (1.064 B) | 5 | 2026-07-19 | *Skills* que hacen al asistente experto en Stripe, incluida facturación recurrente |
| **go-taas** | [go-taas/go-taas](https://github.com/go-taas/go-taas) | **Apache-2.0** (11.357 B, norm `dfe4d0f60133`) | 108 | **2026-11-27** · `semantic-release` | *Token as a Service* sobre Kubernetes: **el token como unidad facturable**. ⚠️ Frescura de bot de release |
| **vella-ops** | [Atnabon/vella-ops](https://github.com/Atnabon/vella-ops) | **Apache-2.0** | 1 | 2026-05-13 | Agentes de finanzas autónomos: procesan facturas y reconcilian. **Una FORMA, no una dependencia** |

**Lo que NO entra, y el motivo, para que nadie lo vuelva a proponer:**
`Miny-Labs/manthan` (**NOASSERTION** — investigador multi-agente autónomo de **disputas de
facturación B2B**, el caso de uso más on-plane que encontré y **no proponible**) ·
`code-1705/ResolveAI` (**sin fichero de licencia** — cobranza y *accounts receivable* autónomos) ·
`BryanTheLai/billing-ai` (**sin licencia** — agente de AR por WhatsApp, un canal que importa en
LATAM) · `lzdravkov/rlm-skills` (**sin licencia** — *skills* de quote-to-cash para Salesforce
Revenue Cloud) · `inite-ai/inite-billing-service` (**AGPL-3.0**).

### La observación que ordena la capa: **en este plano lo permisivo llega como CONOCIMIENTO, no como MOTOR**

De los artefactos permisivos on-plane, **tres de los más útiles son ficheros de conocimiento o
*skills*** (`ifrs-skill` MIT, `stripe-skills` MIT, y del lado no proponible `rlm-skills`), no
software ejecutable. **El tier contable es el caso extremo: su ÚNICO artefacto permisivo es una
*skill* de IFRS de 31 ★.** Un motor de reconocimiento de ingresos abierto y permisivo **no existe**
(medido: `revenue recognition` tope en `ifrs-skill` 31 ★ MIT, luego
[`tanin47/book-of-revenue`](https://github.com/tanin47/book-of-revenue) **AGPL-3.0** 19 ★, y por
debajo **todo 0–4 ★ y sin licencia**).

🔴 **CONSECUENCIA DIRECTA PARA GLOBANT, Y ES LA FRASE QUE SE LLEVA A UNA REUNIÓN:** cuando el
cliente cobra su agente **por resultado**, el entregable que le desbloquea el lanzamiento **no es un
motor de facturación** —hay cuatro, y el único permisivo y vivo es Kill Bill— **es la TRAZA POR
CONTRATO que permite a un auditor rehacer los cinco pasos de ASC 606 / IFRS 15.** Y eso coincide
exactamente con lo que un proveedor del propio sector (Zuora) dice que el modelo exige:
**una infraestructura de medición en la que el comprador confíe y que el vendedor pueda auditar.**

## Trigésimo pase — 2026-11-30 — el límite del acuerdo: la KB nombra la *obligación* 102 veces y **ninguna la debe a un cliente**

> **Plano:** el **acuerdo firmado como sistema operativo** — la obligación, la fecha de aviso, la
> renovación, el crédito por SLA y la titularidad que **nace de un contrato entre dos empresas**, y
> si un agente puede crearla o extinguirla. **No es el plano de la firma** (pase 24, que cubrió
> ICP-Brasil, CAdES/XAdES/PAdES y la validez del *sobre criptográfico*): aquí empieza **después** de
> la firma, en el **contenido del documento como dato ejecutable**.

> 🔴 **EL CONTRASTE QUE DEFINE EL PASE, medido con `grep -oiwF` sobre los 9 ficheros vivos ANTES de
> buscar en la web:** `obligation` **58** + `obligations` **44** = **102 apariciones**, y al leer el
> contexto **ninguna es contractual**: son obligaciones **de licencia** (la AUP de Llama, la cláusula
> de denominación, los 700 M de MAU, «Apache-2.0 obligations») y **regulatorias** (el deber de borrar,
> y el que *prohíbe* borrar). Igual `entitlement` **37** + `entitlements` **15** = **52**, y todas son
> de **autorización** (SpiceDB como grafo de relaciones) o de **facturación** (el medidor del pase 29);
> ninguna la **concede un contrato**. Igual `SLA` **16**, y todas describen la **disponibilidad
> operativa de un repo o sistema** («sin SLA», «un sistema con SLA»), **nunca un SLA contractual con
> créditos** — `SLA credit` **0**.
>
> **Y la capa de herramienta está en cero limpio:** `contract lifecycle` 0 · `CLM` 0 ·
> `contract management` 0 · `clause library` 0 · `redline` 0 · `docassemble` 0 · `accordproject` 0 ·
> `CUAD` 0 · `cicero` 0 · `concerto` 0 · `opencontracts` 0 · `contraxsuite` 0 · `renewals` 0 ·
> `purchase order` 0 · `tender` 0.
>
> **Dicho de una vez: esta KB sabe qué le debe a un *licenciante* y qué le debe a un *regulador*, y
> no tiene una sola pieza para lo que le debe a un *cliente*.**

### 🟥 La corrección que invalida la recomendación del pase 28

El pase 28 dejó escrito que el próximo pase de enterprise tomara **CPQ / quote-to-cash** por estar en
«cero limpio». **Volví a medir antes de elegir y ya no lo está:** `CPQ` **19** · `killbill` **23** ·
`openmeter` **31** · `metering` **27** · `lago` **15** · `quote-to-cash` **11** · `dunning` **9**.
El **pase 29 consumió exactamente ese plano**. La lección es de método y es la razón por la que la
sonda se repite: **una lista de planos vírgenes caduca en un pase**, porque el pase siguiente la usa.
La nota de rotación la escribe quien no sabe qué hará el pase intermedio.

### Las filas reales de este plano — **6 filas, todas con repo y licencia leída byte a byte**

> ⚠️ **Honestidad sobre la madurez, declarada antes de la tabla:** de estas 6, **una sola es
> adoptable** (OpenContracts). Las otras cinco son **prototipos de 1 a 67 commits creados en las
> últimas 8 semanas**. Se listan porque **la forma de la curva es el hallazgo** (ver
> `agents/trending.md`), no porque se puedan instalar.

| Agente / repo | Licencia (leída del fichero) | ★ | Creado | Último commit | Commits | Qué hace, y el veredicto |
|---|---|---|---|---|---|---|
| [JSv4/OpenContracts](https://github.com/JSv4/OpenContracts) | **MIT** | **1.6 k** | — | — | 13.180 | Plataforma documental autoalojada que construye **grafos de citación**, con anotación humana, extracción estructurada, agentes y **servidor MCP**. **La única pieza adoptable del plano, y es permisiva.** |
| [devilmango/contract_renewal_radar](https://github.com/devilmango/contract_renewal_radar) | **MIT** | 0 | 2026-10-04 | 2026-11-11 | 28 | Servicio Python autoalojado para compras y legal: extrae plazos de PDF, **exige confirmación humana**, y crea recordatorios con responsable, escalado, export de calendario y traza. **El más sustancial del tier embrionario.** |
| [S-Ananth7/cuad-contract-intelligence](https://github.com/S-Ananth7/cuad-contract-intelligence) | **MIT** | 0 | 2026-10-22 | 2026-11-26 | 67 | Localiza cláusulas, **cita la frase exacta y verifica que la cita existe literalmente** en el contrato; se puntúa contra la clave anotada por abogados de **CUAD**. **El más activo, y el que trae el patrón de verificación.** |
| [pg2342-hub/contract-obligation-tracker](https://github.com/pg2342-hub/contract-obligation-tracker) | **MIT** en el fichero · **la API dice `NOASSERTION`** | 0 | 2026-11-19 | 2026-11-24 | 5 | Extrae obligaciones y fechas de aviso/renovación a un tracker; **una persona verifica cada campo contra la cláusula de origen antes de que pueda disparar un aviso.** Ver T-NOASSERTION abajo. |
| [0xyz-exe/contractflow](https://github.com/0xyz-exe/contractflow) | **MIT** | 1 | 2026-10-28 | 2026-11-01 | 5 | Máquina de estados de CLM (borrador→activo→aprobación→renovación→archivo) con aprobación multinivel, FastAPI + React 19. **Datos de demostración** (6 contratos, 1.090.000 USD): es una vitrina, no un producto. |
| [amirator/contract-vendor-tracker](https://github.com/amirator/contract-vendor-tracker) | **MIT** | 0 | 2026-11-21 | 2026-11-21 | **1** | Avisos de renovación a 90/60/30 días, antigüedad de facturas de proveedor, registro de auditoría. **Un único commit y datos ficticios declarados por el propio autor.** Se cita por la curva, no para usar. |

### 🟧 T-NOASSERTION — `license.spdx_id` **no es un estado de licencia, es un estado del detector**, y este pase lo prueba con tres causas distintas

Tres repos de este plano devuelven **`NOASSERTION`** en `gh api search/repositories`, y al leer el
fichero resultan ser **tres cosas diferentes**:

| Repo | La API dice | El fichero dice | La causa real |
|---|---|---|---|
| `pg2342-hub/contract-obligation-tracker` | `NOASSERTION` | **MIT estándar, verbatim** («MIT License / Copyright (c) 2026 Pranav Gudise / Permission is hereby granted, free of charge…») | **Retardo del detector** en un repo creado el 2026-11-19. Es MIT. |
| `mayan-edms/Mayan-EDMS` | `NOASSERTION` | **Apache-2.0 íntegro** | El fichero **empieza con `Copyright 2011 Roberto Rosario` ANTES del texto Apache**, y eso rompe el hash del detector. Es Apache-2.0. |
| `OpenSignLabs/OpenSign` | `NOASSERTION` | **AGPL-3.0 con excepción** | Causa **real y material**: el fichero es **compuesto** — un directorio (`apps/OpenSignServer/cloud/customRoute`) bajo otra licencia, los componentes de terceros bajo la suya, y **el resto AGPL-3.0**. |

**La regla operativa, y es nueva respecto de la lista saturada de trampas de licencia:** un pase que
**filtre** por `license.spdx_id` permisivo habría **descartado una plataforma documental Apache-2.0
perfectamente usable y un tracker MIT llano**, y **no habría descartado nada que debiera descartar**.
`NOASSERTION` obliga a **leer el fichero**; no permite ni aceptar ni rechazar.

### 🟧 T-RENAME — `git ls-remote` **sigue el redirect de renombrado de GitHub**, así que el portal de existencia de esta KB no ve un repo superseded

`git ls-remote https://github.com/accordproject/cicero HEAD` devuelve **exit 0** y el SHA
**`93de74ee`**. `accordproject/template-archive` devuelve **el mismo SHA `93de74ee`**: es el **mismo
repo renombrado**. Las 46/46 direcciones que el pase 28 declaró «re-verificadas por `ls-remote`» se
verificaron con un instrumento que **no distingue un nombre vivo de un nombre histórico**.

**El guardia concreto:** cuando se escriba una dirección, **comparar su SHA con el del nombre
canónico sospechado**; si coinciden, el nombre que se escribe es el **nuevo**. Y el matiz que evita
el error inverso: `template-archive` **no está archivado** (`archived=false`, commit 2026-10-20,
382 ★) — el nombre alude al **formato `.cta` (Cicero Template Archive)**, no a una baja. **Lo que
está realmente archivado es otra pieza: `accordproject/ergo`** (`archived=true`, último commit
**2023-04-09**, 171 ★), el DSL de lógica — **3 años y 7 meses muerto**.

---

## 🏭 Trigesimoprimer pase (2026-11-30) — el límite del activo físico: **el agente ya puede escribir en el actuador, y la capa que prueba que la máquina quedó segura no tiene ni licencia**

> **Plano:** qué puede decidir un agente sobre **una máquina** y qué expediente prueba que la máquina
> quedó segura. Es el primer plano de esta KB que termina en **materia**: los treinta anteriores
> acaban en un registro, un documento o una persona.

Medido **antes de buscar**, con `grep -oFi` para frases y `grep -oEw` sensible a mayúsculas para
siglas, sobre **26.378 líneas**: **cuarenta términos en cero** — `EAM` **0 real**, `CMMS` **0**,
`work order` **0**, `orden de trabajo` **0**, `preventive maintenance` **0**, `MTBF` **0**,
`MTTR` **0**, `OPC UA` **0**, `FMEA` **0**, `condition monitoring` **0**, `openmaint` **0**,
`maximo` **0**, `Infor` **0 real**, `machinery regulation` **0**, `2023/1230` **0**, `tagout` **0**,
`LOTO` **0 real**, `ISO 13849` **0**, `IEC 61508` **0**, `permit to work` **0**,
`NR-12` **0**, `NOM-004-STPS` **0**, `serious accident` **0** — con `predictive maintenance` **1** y
`lockout` **1**, ambos prosa suelta.

**EL CONTRASTE ES LA NOTICIA.** El pase 27 construyó el límite del cambio sobre el inventario de
activos **de TI**, y su artefacto más estrellado fue **NetBox, Apache-2.0, 21.963 ★**. Treinta pases
saben que existe un router, quién lo aprobó y qué prueba que nada más se movió. **Ninguno preguntó
nunca por una bomba, un motor o una prensa.** Y hay una pista de que la ausencia es **del objeto y no
de la palabra**: `failure mode` aparecía **23 veces** y las 23 son modos de fallo **de un agente o de
una licencia**, ninguna de un equipo. **Esta KB sabía inventariar un router antes de saber
inventariar una bomba.**

### La capa agéntica del plano — verificada una a una

Licencia **leída byte a byte** del fichero en la **rama por defecto real**; `Commit` es
`git log -1 --format=%cI` sobre clon *bare* sin blobs (**no** `pushed_at`); estrellas por
`search/repositories`.

| Agente | Repo | Licencia (leída del fichero) | ★ | Commit real | Qué hace y por qué importa |
|--------|------|------------------------------|---|-------------|-----------------------------|
| AssetOpsBench | [IBM/AssetOpsBench](https://github.com/IBM/AssetOpsBench) | Apache-2.0 (11.357 B) | 2.539 | 2026-11-24 | **La pieza del pase.** Banco de pruebas y entorno para agentes de operación de activos industriales: **cuatro agentes de dominio** (IoT, FSMR, TSFM y **generación de órdenes de trabajo**), **140+ consultas en lenguaje natural escritas por humanos**, entorno IoT simulado sobre CouchDB, y comparación **Tool-As-Agent frente a Plan-Executor**. arXiv 2506.03828 (Patel et al., IBM Research). |
| opcua-mcp (kukapay) | [kukapay/opcua-mcp](https://github.com/kukapay/opcua-mcp) | MIT (1.064 B) | 31 | 2025-10-30 | El MCP de OPC UA **más estrellado** del registro — y **trece meses sin commit**. Expone lectura **y escritura** de nodos. |
| opcua-mcp (mwieczorkiewicz) | [mwieczorkiewicz/opcua-mcp](https://github.com/mwieczorkiewicz/opcua-mcp) | MIT (1.080 B) | 7 | 2026-10-28 | Cuarta parte de las estrellas del anterior y **un mes de antigüedad en lugar de trece**: en plano vacío el orden por estrellas es **inverso** al orden por mantenimiento. Huso **+01:00** (EMEA). |
| node-opcua modeler MCP | [node-opcua/node-opcua-modeler-mcp-server](https://github.com/node-opcua/node-opcua-modeler-mcp-server) | Apache-2.0 (11.358 B) | 2 | 2026-11-21 | **Publicado por la propia organización `node-opcua`**, es decir el mantenedor de la pila OPC UA abriendo su propio MCP — misma forma que el conector Apache-2.0 de Workday del pase 28. |
| mcp-maintenance-log | [zovo-one/mcp-maintenance-log](https://github.com/zovo-one/mcp-maintenance-log) | MIT (1.071 B) | 0 | 2026-10-25 | El **único** MCP del registro cuyo objeto es el **registro de mantenimiento** y no el protocolo. Huso **+07:00** (APAC). 🔴 **DIRECCIÓN MUERTA, medida 2026-12-17 (pase 56): `git ls-remote` `rc=128` y `raw` `404`. La fila se conserva por honestidad del historial; NO la uses en una propuesta.** |
| mcp-scada | [zavora-ai/mcp-scada](https://github.com/zavora-ai/mcp-scada) | ⚠️ Apache-2.0 **por referencia** (738 B, **no es el texto**) | 3 | 2026-08-13 | Ver **T115**: sirve el *boilerplate* de «cómo aplicar la licencia», no la licencia. |
| predictive-maintenance | [kokikwbt/predictive-maintenance](https://github.com/kokikwbt/predictive-maintenance) | MIT (1.070 B) | 177 | 2026-11-10 | Conjuntos de datos y modelos de mantenimiento predictivo mantenidos al día; la capa de ML del plano es la única con historia. |

### La asimetría del plano, y es la tercera confirmación de la misma estructura

**IBM publica el BANCO DE PRUEBAS en Apache-2.0 con 2.539 ★ mientras Maximo, su producto de EAM,
sigue cerrado.** Es exactamente la forma del pase 28 —Workday publica su conector en Apache-2.0 y el
artefacto que prueba la licitud tiene 3 ★— y del pase 26 —la capacidad es gratis y el gobierno de la
capacidad es el producto—. **EL PROVEEDOR ABRE LA MEDIDA Y SE QUEDA EL SISTEMA DE REGISTRO.**

Y para un integrador **eso es buena noticia y hay que decirlo así en la reunión**: la **vara de medir
es gratuita, pública y comparable** (hay competición abierta en Codabench con **881+ trayectorias** y
el propio repo declara **250+ usuarios y 500+ agentes enviados**), así que la discusión sobre si el
agente sirve **se puede zanjar con un número que no es del proveedor**. Lo que el cliente sigue
teniendo que comprar es **el registro**, y lo que no puede comprar hecho es **el expediente**.

### El modo de fallo de esta categoría, dicho antes de la receta

**OPC UA es un protocolo de ESCRITURA.** Los cinco MCP de arriba ponen una planta al alcance de un
agente y **ninguno define un estado seguro**: ninguno dice qué pasa si el agente escribe un *setpoint*
y pierde la sesión a mitad. Es la palabra cara del **art. 14(4)(e)** del AI Act —«seguro», no
«parada», que el pase 26 dejó resuelta en unidades de orquestación y **explícitamente sin resolver
para planta física**— aterrizando por primera vez en **un actuador**. La Receta 71 la cierra en
unidades de este plano.

## 🧾 Trigesimosegundo pase (2026-11-30) — el límite del siniestro: **la capa de agente de este plano tiene TRES servidores MCP en todo GitHub, y el más grande trata de otra cosa**

> **Plano:** *quién paga cuando el agente falla, y qué expediente lo prueba.* Trigésimo segundo
> límite. Los 31 anteriores terminaban en un registro, un documento, una persona o una máquina;
> **éste termina en un pagador.**
>
> **Declaración de alcance, por delante de la tabla, porque el mínimo de cinco filas de este encargo
> no se cumple con agentes de verdad en este plano.** Lo buscado y lo encontrado:
> `mcp server insurance in:name,description` → **161 resultados y la cabeza tiene 67 ★**;
> `insurance LLM agent in:name,description stars:>30` → **0**;
> `ai risk register compliance evidence in:name,description stars:>30` → **0**;
> `insurance claims management in:name,description stars:>50` → **1, y es un informe del W3C
> mal etiquetado**. **Hay tres servidores MCP reales y dos fuentes de datos reales: cinco filas, y se
> declaran como lo que son.** No se rellena con frameworks genéricos que esta KB ya tiene en otras
> 950 direcciones.

| Agente / componente | Repo | Licencia **leída del fichero** | ★ | Última escritura | Qué hace en este plano, y su límite |
|---|---|---|---|---|---|
| **AI Incident Database (AIID)** | [responsible-ai-collaborative/aiid](https://github.com/responsible-ai-collaborative/aiid) | **Apache-2.0 por referencia** (668 B) | 282 | 2026-11-30 | Identifica, define y cataloga incidentes de IA. **Es lo más parecido que existe a un historial de siniestros de IA, y es permisiva** — dato que la búsqueda negaba y el fichero confirmó (T120). Límite: es un catálogo público de incidentes **de terceros**; no es el expediente de los tuyos |
| **AIID por MCP** | [pipeworx-io/mcp-ai-incident-db](https://github.com/pipeworx-io/mcp-ai-incident-db) | **MIT** (1.069 B) | **0** | 2026-11-09 | Expone la AIID como herramienta MCP: deja que el agente **consulte precedentes de siniestro** durante el diseño o la suscripción. **0 ★ y escrito este mes** — tercera vez (pases 28, 30, 32) que la capa que el plano necesita se está escribiendo en público a cero estrellas |
| **AI Vulnerability Database** | [avidml/avid-db](https://github.com/avidml/avid-db) | **MIT** (1.109 B) | 17 | 2026-03-26 | Taxonomía de fallos y vulnerabilidades de IA: la rejilla con la que se clasifica **qué** falló. Límite: **17 ★ y ocho meses sin escritura** — es vocabulario, no producto |
| **MCP de derecho laboral y seguro social (Japón)** | [kentaroajisaka/labor-law-mcp](https://github.com/kentaroajisaka/labor-law-mcp) | **MIT** (1.071 B) | **67** | 2026-09-14 | Consulta la normativa japonesa de trabajo y **seguro social** sobre e-Gov. **Es el servidor MCP de seguros más estrellado que existe —67 ★— y no trata de siniestros: trata de derecho laboral.** Esa frase es, por sí sola, la medida de madurez del plano |
| **Asistente de tramitación de reclamaciones (MCP)** | [chbhargavareddy/ClaimsProcessingAssistant-MCP](https://github.com/chbhargavareddy/ClaimsProcessingAssistant-MCP) | **MIT** (1.071 B) | **5** | 2026-08-22 | Tramitación de reclamaciones expuesta por MCP: validación y seguimiento de una *claim*. **5 ★, y es medida la cabeza de su categoría en todo GitHub** |

**Lo que esta tabla dice de verdad:** el plano del siniestro **no tiene capa de agente**. Tiene dos
diccionarios (AIID, AVID), un adaptador recién nacido (el MCP de la AIID) y **un único intento real
de agente de reclamaciones, a 5 ★**. Compárese con la capa de matemática actuarial del mismo plano
—14 repos por encima de 50 ★, mantenidos— y con las **951 direcciones** que esta KB ya tiene en otros
planos. **No es que falte el agente: falta el sistema sobre el que el agente actuaría**, y eso es
exactamente lo que `repos/foundations.md` mide en este mismo pase.

## 🗣️ Trigesimotercer pase (2026-12-01) — el límite del canal: **la KB nombra el AI Act 120 veces y nunca nombró la Directiva por la que se denuncia su incumplimiento**

Censo de ancla **antes** de buscar, sobre 27.343 líneas: `whistleblow` 0, `2019/1937` 0, `Article 87` 0, `Art. 87` 0, `GlobaLeaks` 0, `SecureDrop` 0, `retaliation` 0, `reprisal` 0, `reporting channel` 0, `internal report` 0, `anonymous report` 0, `hotline` 0, `ombuds` 0, `speak.up` 0, `公益通報` 0, `vigil mechanism` 0, `Dodd-Frank` 0, `12.846` 0, `11.129` 0, `integrity program` 0, `onion service` 0, `\bTor\b` 0 — **22 de 22 vírgenes**.

Y en el mismo censo, lo que **sí** estaba (declarado para no revenderlo): `AI Act` **120**, `GDPR` 22, `SOX` 13, `NIS2` 6, `entitlement` 53, `SCIM` 30, `WCAG` 18, `IGA` 14.

**Ese contraste ES el hallazgo.** La KB tenía el deber sustantivo del AI Act 120 veces y no tenía el **canal por el que se denuncia su incumplimiento**. El art. 87 del AI Act no crea un canal propio: **incorpora por referencia** la Directiva (UE) 2019/1937 y añade las infracciones del AI Act a su ámbito material. Es decir, el AI Act delega su propia maquinaria de denuncia en un instrumento que esta KB nunca había nombrado.

### La capa agéntica del plano: **UN artefacto MIT, 0 ★, y es la pieza mejor diseñada del pase**

| Agente / componente | Repo | Licencia **leída del fichero** | ★ | Última escritura | Qué hace en este plano, y su límite |
|---|---|---|---|---|---|
| EthicsPortal plugin | https://github.com/ethicsportal/plugins | MIT — 1.069 B `786eac551cd9` | 0 | 2026-11-30 | Servidor MCP + 3 skills: el asistente crea la organización, **configura el canal**, invita gestores de caso y lee estado y plazos. Su README declara la frontera por escrito: «Report content is never available through the server: no descriptions, messages, notes, attachments or reporter identities». **Es el precedente embarcado de la frontera correcta de este plano.** Límite: cliente MIT, **servidor SaaS propietario** (ethicsportal.eu) — espejo del patrón habitual (sustrato permisivo + capa de dominio sin licencia): aquí **el cliente es permisivo y el servidor es cerrado** |
| LangGraph | https://github.com/langchain-ai/langgraph | MIT — 1.072 B `d9bb52f2e354` | 45.646 | 2026-12-01 | Máquina de estados durable. En este plano su uso es **el reloj**: acuse ≤ 7 días y respuesta ≤ 3 meses como grafo reanudable que opera sobre **metadatos y fechas, nunca sobre el cuerpo** de la denuncia |
| CrewAI | https://github.com/crewAIInc/crewAI | MIT — 1.055 B `28868731966f` (**sin línea de título**, ver nota de método) | 61.401 | 2026-12-01 | Orquestación por roles. Sirve para separar el rol «reloj de plazos» del rol «redactor de acuse», **ambos sin lectura del cuerpo** |
| docassemble | https://github.com/jhpyle/docassemble | MIT — 1.085 B `3bbc8701dbf9`, `The MIT License (MIT)`, Jonathan Pyle 2015-2026 | 1.020 | 2026-11-25 | Entrevistas guiadas. Es la vía para una **admisión estructurada** que produzca metadatos clasificables sin obligar al denunciante a prosa libre — menos cuerpo que proteger, misma información de encaminamiento |
| age | https://github.com/FiloSottile/age | BSD-3-Clause — 1.516 B `c5d65279d029`, **tres titulares** (The age Authors, Google LLC, Filippo Valsorda) | 24.582 | 2026-12-01 | Cifrado de sobre. Es el mecanismo por el que el cuerpo viaja y se archiva **sin que la capa agéntica pueda abrirlo** |
| yente | https://github.com/opensanctions/yente | MIT — 1.092 B `880bac983029` | 189 | 2026-11-30 | Cotejo de entidades contra listas. Pertinente en la **cara de contraparte** del expediente (la persona jurídica señalada), no en la del denunciante; cruzar identidad de denunciante contra cualquier lista externa es exactamente lo que la Directiva prohíbe |

**Seis filas, seis repos reales, seis licencias leídas por bytes.** No se rellenó a diez: lo que no existe se declara abajo.

### Lo que NO existe, dicho como cero medido y no como silencio

**No se localizó ningún agente open source de admisión o triaje de denuncias.** Se buscó, con `sort=stars` y `sort=updated` por separado (la lección del pase 19 de automotive: `sort=stars` entierra el trabajo vivo): `whistleblowing`, `whistleblower platform`, `anonymous reporting whistleblower`, `ethics hotline compliance`, `ISO 37002`, `compliance case management open source`, `grievance redressal system`, `hinweisgebersystem`, `whistleblower MCP agent`. `ethics hotline compliance` y `whistleblower MCP agent` devolvieron **cero resultados**. El resto devolvió plataformas (abajo, en `repos/foundations.md`), proyectos de estudiante y juguetes de blockchain de 0-4 ★.

### Nota de método 1 — **una licencia que el matcheo por línea de título NO encuentra**

El pase 19 de automotive dejó la regla «matchear por **línea de título** y **línea de titular**, más sha256, porque `grep -i mit` matchea PERMIT y TRANSMIT». **Esa regla devuelve vacío en `crewAIInc/crewAI`**: su fichero no tiene línea de título. Abre directamente con `Copyright (c) 2025 crewAI, Inc.` y pasa a `Permission is hereby granted, free of charge...`. La concesión solo es identificable por el **cuerpo de la cláusula de permiso**.

→ **Regla refinada: línea de título, línea de titular, O cláusula de permiso.** Y `grep -i mit` sigue sin ser un test.

### Nota de método 2 — **la etiqueta de la API falló en las DOS direcciones, y esta vez sobre un eje nuevo**

El pase 19 de automotive encontró el fallo bidireccional sobre **«¿es open source?»**. Aquí el eje es distinto y peor: **«¿qué exige la concesión?»**.

| Repo | La API dice | El fichero dice | La causa real |
|---|---|---|---|
| `freedomofpress/securedrop` | `NOASSERTION` | **AGPL-3.0 corriente y usable** — 34.629 B `f89cc87755a0` | Un encabezado de copyright de dos líneas (`Copyright (C) 2013- Aaron Swartz, James Dolan, Freedom of the Press Foundation, and SecureDrop contributors`) está **ANTEPUESTO sobre la línea de título**, que cae en la línea 4. El detector no matchea. **Falso negativo: el repo es entregable** |
| `onionshare/onionshare` | `NOASSERTION` | **GPL-3.0** — 35.285 B `00209f6e6b6e` | **Mismo mecanismo, segunda instancia independiente en la misma ventana**: nota de terceros + `OnionShare` + `Copyright (C) 2014-2026 Micah Lee, et al.` antepuestos; el título cae en la línea 6 |
| `globaleaks/globaleaks-whistleblowing-software` | `AGPL-3.0` **(limpia)** | AGPL-3.0 **+ 117 líneas de TÉRMINOS ADICIONALES** bajo §7(b) y §7(c) — 41.172 B `0492c2f65ef0`, **778 líneas frente a 661 canónicas** | La etiqueta es **verdadera pero incompleta**: SPDX no puede expresar términos del §7. Ver `verticals/solutions.md` para lo que exigen |

→ **El repo de etiqueta alarmante es el seguro; el de etiqueta limpia es el que carga la obligación.** Un chequeo por etiqueta se equivoca en ambos, y **la dirección peligrosa es la que parece limpia**: nadie audita una etiqueta que dice `AGPL-3.0`.

→ Y el mecanismo del `NOASSERTION` queda **explicado, no solo registrado**, por primera vez en esta flota: **basta antepone un encabezado de copyright sobre la línea de título canónica**. Dos instancias independientes aquí. En automotive el mismo `NOASSERTION` significó BSL-1.1, «all rights reserved» y propietaria de Quectel; en education, MIT y LGPL. La etiqueta sigue sin ser dato — pero ahora se sabe **por qué** falla cuando falla por esta vía.

## Trigesimocuarto pase, 2026-12-01 — **el límite de la auditoría del fabricante: DOS agentes reales, y se escriben DOS filas**

> **Honestidad de conteo primero.** Este plano tiene **exactamente dos** repos agénticos reales. Se escriben **dos filas**, no cinco. El mínimo de 5 de la guía aplica **cuando existen**; aquí no existen, y rellenar con proyectos de estudiante de 0 ★ sin licencia convertiría un hueco medido en cobertura falsa. El resto del fichero ya supera el mínimo con creces.

| Agente | Repo | Licencia (leída por bytes) | ★ | Escrito | Qué hace, y el límite |
|---|---|---|---|---|---|
| Snipe-IT MCP (first-party) | [WYRE-AI/snipe-it-mcp](https://github.com/WYRE-AI/snipe-it-mcp) | Apache-2.0 — 11.345 B `c6c8e5d2dc8a` | 0 | 2026-11-09 | Servidor MCP sobre Snipe-IT, «scoped for the EOSL lifecycle». Expone **inventario y ciclo de vida**, no posición de licencia. |
| Snipe-IT Copilot MCP | [karlattard23/snipeit-copilot-mcp](https://github.com/karlattard23/snipeit-copilot-mcp) | MIT — 1.090 B `4ef4e3e1b301`, `Copyright (c) 2026 Snipe-IT Copilot MCP contributors` | 0 | 2026-10-05 | **29 herramientas** para activos, inventario y licencias, vía Microsoft Copilot Studio. La pieza más concreta del plano. |

**EL DATO ESTRUCTURAL:** los dos envuelven **el mismo sustrato**, y ese sustrato es **AGPL-3.0** (`grokability/snipe-it`, 15.305 ★). La capa agéntica es permisiva colgada de un núcleo copyleft fuerte → **la frontera de licencia no está en el agente, está un piso por debajo**: se integra por RPC contra un servicio separado y **no se vendoriza**.

**CEROS MEDIDOS (buscado y vacío, con dos ordenaciones):** `software license optimization agent LLM` → **0**. `snipe-it MCP agent` → **0**. `SWID CoSWID software identification` por `updated` → **0**. **No existe agente open source que traduzca inventario a la métrica del contrato**, que es justamente el trabajo facturable de este plano.

**LA FRONTERA DEL AGENTE, heredada y reafirmada.** El pase 33 de esta KB embarcó el precedente escrito (`ethicsportal/plugins`: el agente administra el canal y **no puede leer el expediente**) y el pase 19 de automotive/education lo enunció como *el agente calcula, arma y recomienda; el humano responsable emite*. Aquí la frontera es más dura todavía, y por un motivo **contractual, no ético**: una posición de licencia es **una afirmación frente a un fabricante que puede litigarla**. El agente puede normalizar inventario, proponer el mapeo a la métrica y **marcar lo que no sabe**; **la cifra que se le declara a Oracle o a SAP la firma una persona con mandato**, porque el documento que decide no es el inventario sino **el contrato del cliente**, y ese contrato no es público ni uniforme ni legible por esquema.

## Trigesimoquinto pase, 2026-12-02 — **el límite de la salida: SEIS filas reales, y la propiedad que decide si un agente sirve a la salida NO ESTÁ EN NINGÚN CAMPO DE METADATOS**

> **Honestidad de conteo primero.** Este plano tiene **seis** repos agénticos reales y se escriben **seis filas**. Pero el hallazgo no es el conteo: es que **las seis están orientadas, y cinco de las seis apuntan HACIA DENTRO de un destino concreto.** La dirección del viaje no es la licencia, no son las estrellas y no es un campo de la API. Hay que leer el README.

### Las filas (6 verificadas — licencia leída por bytes, liveness por `git ls-remote`)

| Agente | Repo | Licencia (leída por bytes) | ★ | Escrito | Dirección del viaje | Qué hace, y el límite |
|---|---|---|---|---|---|---|
| Qovery Migration AI Agent | [Qovery/qovery-migration-ai-agent](https://github.com/Qovery/qovery-migration-ai-agent) | MIT — 1.063 B `ad337ba4174d` | 25 | 2026-10-26 | **HACIA Qovery** | Genera Terraform + Dockerfiles para migrar apps de Heroku a AWS/GCP/Scaleway **vía Qovery**. La pieza más completa del plano y **la escribió el destino**. |
| Supabase Self-Host Ops | [ankaboot-source/supabase-selfhost-ops](https://github.com/ankaboot-source/supabase-selfhost-ops) | MIT — 1.082 B `062f19831c9f`, primera línea `The MIT License (MIT)` | 25 | 2026-11-02 | **HACIA fuera (self-host)** | **La única excepción del plano.** Distribución de Supabase para auto-hospedaje en producción, con SSO, PITR y cifrado de disco. Es la salida *de* un SaaS, no la entrada *a* uno. |
| ORM Lens | [FROWNINGdev/orm-lens](https://github.com/FROWNINGdev/orm-lens) | MIT — 1.068 B `6a0c572c4ae7` | 114 | 2026-12-02 | Neutral | Grafo de modelos, detección N+1 y **chequeo de riesgo de migración** para Django y SQLAlchemy por parsing estático, servido al agente por MCP. **No necesita base de datos ni venv.** |
| DryRun PostgreSQL MCP | [boringSQL/dryrun](https://github.com/boringSQL/dryrun) | BSD-2-Clause — 1.305 B `9530aa5683e9` | 37 | 2026-11-28 | Neutral | Conciencia de esquema para agentes **desde un snapshot offline, sin conexión a producción**. Valida seguridad de migraciones sin que las credenciales salgan de la máquina del DBA. |
| DBine | [addlayer-io/dbine](https://github.com/addlayer-io/dbine) | Apache-2.0 — 11.358 B `cfc7749b96f6` | 53 | 2026-12-01 | Neutral | Cliente/MCP de base de datos multi-motor con migraciones. 5.009 ficheros, vivo. |
| Container Migration Solution Accelerator | [microsoft/Container-Migration-Solution-Accelerator](https://github.com/microsoft/Container-Migration-Solution-Accelerator) | MIT — 1.141 B `c2cfccb812fe` | 3 | 2026-09-15 | **HACIA AKS** | Orquestación multi-agente que migra configuraciones de Kubernetes **de otros proveedores a Azure AKS**. ⚠️ **Su propio README encabeza con «This repository is no longer maintained».** |

### El hallazgo central del plano, y es una propiedad invisible

**Cinco de seis agentes de migración open source tienen un destino propietario en el nombre del dueño del repo.** Qovery migra a Qovery. Microsoft migra a AKS — y abandonó el repo. Esto no es una coincidencia comercial: **el que paga un agente de migración es el que gana un cliente, no el que lo pierde.** La asimetría económica del plano está escrita en el campo `owner` de GitHub.

Y la consecuencia operativa es dura: **«licencia permisiva» no implica «sirve para salir».** `microsoft/Container-Migration-Solution-Accelerator` es MIT, legible y reutilizable — y su lógica entera está especializada en que el destino sea Azure. Un filtro por licencia lo aprueba. Un filtro por estrellas lo descarta por ruido. **Solo leer el README revela que el artefacto empuja en la dirección contraria a la del encargo.** Esta KB no tiene ningún campo para esto; se propone registrarlo como **dirección del viaje** y se escribe arriba por primera vez.

### El agente que haría el trabajo de la obligación: CUATRO CEROS MEDIDOS

| Consulta (`search/repositories`, por estrellas) | Total | Qué devuelve de verdad |
|---|---|---|
| `exit strategy cloud provider` | **0** | — |
| `functional equivalence cloud` | **0** | — |
| `cloud exit strategy vendor lock-in` | **0** | — |
| `vector database migration export embeddings` | **0** | — |
| `termination assistance` | 2 | Una plataforma de marketing BSL-1.0 de 2021 y **un script de voltaje de batería para Raspberry Pi**. Cero del plano. |
| `exit plan vendor` | 6 | Las dos primeras por estrellas son basura de 2021 sin licencia (284 ★ y 20 ★). `ReiSei0824/ai-vendor-exit-planner` tiene **0 ★**. |

→ **No existe agente open source que produzca el artefacto que la norma exige** (un plan de salida probado, un registro de conmutación, una aserción de equivalencia funcional). Lo que existe es sustrato para *mover bytes* — ver `repos/foundations.md`, donde el plano está **bien licenciado y maduro**. **La capa que mueve existe; la capa que acredita no.**

### La frontera del agente en este plano, y es de las más limpias de la serie

Un plan de salida es **una aserción frente a un regulador** (APRA pide que esté *probado*; MAS pide *múltiples escenarios de terminación*; DORA pide *estrategia de salida probada* para funciones críticas). El agente puede inventariar dependencias, generar el runbook, **ejecutar el ensayo** y medir cuánto tardó y qué falló — eso es exactamente lo que `dryrun` y `orm-lens` hacen bien, y sin credenciales de producción. Pero **«probado» es una afirmación con firmante**: quien declara ante APRA que la salida se ensayó y funciona es una persona con mandato, porque si no funcionó el día que importe, respondió esa persona y no el repo. **El agente produce la evidencia del ensayo; el humano firma el ensayo.**

## Trigesimosexto pase, 2026-12-03 — **el límite del impuesto mínimo global: DIEZ filas reales, y el único motor MIT completo del plano tiene CERO estrellas**

**Plano:** el impuesto mínimo global del Pilar Dos de la OCDE (GloBE) — quién calcula el *top-up tax* y quién presenta la **GloBE Information Return (GIR)**. Elegido tras un censo anclado sobre esta KB: `pillar two` 0, `GloBE` 0, `BEPS` 0, `minimum tax` 0, `QDMTT`/`UTPR`/`IIR` 0, `transfer pricing` 0, `effective tax rate` 0, `country-by-country` 1. **No se confundió con el pase 17** (`el documento de registro fiscal`), que cubrió el documento *transaccional* — CFDI, NF-e, Peppol, localizaciones fiscales de Odoo. Aquí el objeto es la **declaración anual consolidada del grupo**, no la factura.

**Por qué importa ahora:** el primer plazo de la GIR —**30 de junio de 2026**— YA PASÓ, y el primer **intercambio** de información entre administraciones está fijado para el **31 de diciembre de 2026**, a cuatro semanas de este pase.

### Las diez filas, todas verificadas con `git ls-remote` y licencia leída POR BYTES

| Agente / herramienta | Repo | Licencia (bytes + sha256[0:12]) | ★ | Último commit (rama por defecto) | Qué hace, medido en el árbol |
|---|---|---|---|---|---|
| pillar-two-tool | https://github.com/GAN-jun-jpg/pillar-two-tool | **MIT** (1.068 B · `032712e69f86`) | 0 | 2026-11-20 | **El único motor GloBE completo y permisivo del plano.** `calculator.py` define `calc_etr`, `calc_topup_tax`, `substance_cap`, `check_safe_harbour`, `allocate_iir` (con `_allocate_iir_multi_parent`), `allocate_utpr` y `apply_qdmtt` — la cascada entera. Exporta GIR. Documentación en chino 🔴 **DIRECCIÓN MUERTA, medida 2026-12-17 (pase 56): `git ls-remote` `rc=128` y `raw` `404`. La fila se conserva por honestidad del historial; NO la uses en una propuesta.** |
| openaccountants | https://github.com/openaccountants/openaccountants | **AGPL-3.0** (34.523 B · `0d96a4ff68ad`) | 532 | 2026-12-03 | Capa de *agent-skills*: 231 skills, con `agent-skills/pillar-two-globe-minimum-tax/SKILL.md` y `agent-skills/je-pillar-two/SKILL.md` (Jersey). **Es conocimiento, no cálculo** — Markdown, no motor. AGPL contamina: no empotrable en entregable propietario |
| globe (constructor de GIR) | https://github.com/baxsm/globe | **SIN FICHERO DE LICENCIA EN LA RAÍZ** (matcher tolerante a sufijos) | 0 | 2026-08-14 | TypeScript. Tiene un módulo real `engine/src/errata/` con `rules.test.ts`; 104 apariciones de `errata`, tipos `ErrataApplication`/`errataApplied`. Construye la GIR **aplicando las erratas publicadas del esquema de la OCDE** |
| gir.tax | https://github.com/marchof/gir.tax | **GPL-3.0** (`LICENSE.md` 34.893 B · `cc5470feed66`) | 1 | 2026-10-27 | Visor y validador de ficheros GIR XML contra el esquema y las reglas semánticas de la OCDE; muestra ETR y top-up por jurisdicción. **El único validador GIR vivo, y es copyleft fuerte** |
| dmttcheckae | https://github.com/manea/dmttcheckae | **MIT** (1.072 B · `558cd2f2034c`) | 0 | 2026-11-25 | Comprobador de DMTT para Emiratos Árabes Unidos. Único repo del plano con licencia permisiva y foco de una sola jurisdicción |
| oecd_p2 (Open Pillar Two Framework) | https://github.com/amarallr/oecd_p2 | **Apache-2.0** (11.357 B · `c71d239df917`) **+ `NOTICE` con EXCLUSIÓN** | 0 | 2026-10-23 | JavaScript, en portugués. **El único repo del plano de origen LATAM.** Ver el defecto de licencia nº 13 más abajo: el `NOTICE` saca `prompts/P*.txt` de la concesión |
| bank_tax_2026_public | https://github.com/DanNeidle/bank_tax_2026_public | **MIT** | 0 | 2026-10-21 | Python. `country_taxes/netherlands.py` modela QDMTT dentro de un cálculo de impuesto bancario por país. Uso del QDMTT como *dato de entrada*, no como obligación a presentar |
| ai-pillar-two-global-minimum-tax | https://github.com/eakarsu/ai-pillar-two-global-minimum-tax | **SIN FICHERO DE LICENCIA EN LA RAÍZ** | 0 | 2026-10-23 | React/Node/PostgreSQL. ETR, top-up y flujos de safe harbour. Aplicación, no motor reutilizable |
| GMT24 | https://github.com/classichot/GMT24 | **SIN FICHERO DE LICENCIA EN LA RAÍZ** | 0 | 2026-09-22 | TypeScript, 300 ficheros. Se describe como plataforma de cumplimiento; **su propio README dice que no es una calculadora** |
| beps2-pillar-two | https://github.com/keithwongcpahk-glitch/beps2-pillar-two | **SIN FICHERO DE LICENCIA EN LA RAÍZ** | 0 | 2026-12-01 | TypeScript. Proyección HKMTT + OCDE 15% con cascada por jurisdicción, orientada a Hong Kong, Singapur y Japón |

**SON DIEZ PORQUE HAY DIEZ.** No se rellenó a una cifra redonda y no se recortó a cinco. Nueve de las diez están en **0 o 1 estrella**; la única con tracción (532★) es la que **no calcula nada**.

### El hallazgo central, y corrige una regla de la flota en vez de confirmarla

El pase 23 de `retail` dejó escrita esta predicción: *una prohibición no produce artefacto, pero **un deber que exige un artefacto escrito sí se automatiza***. Este plano es el caso máximo posible de esa predicción —un artefacto **legible por máquina** (el esquema XML de la GIR), un plazo duro ya vencido, y todo grupo multinacional por encima de 750 M EUR en el ámbito— y el resultado la **parte a medias y la corrige en la mitad que importa**:

- **La mitad que se confirma:** el artefacto SÍ produjo código. Hay diez implementaciones independientes donde el censo esperaba cero.
- **La mitad que se refuta:** el artefacto **no produjo adopción**. Nueve de diez repos en ≤1★. El artefacto **recluta AUTORES, no USUARIOS**.
- **La corrección, que es la parte vendible:** el código con calidad de producción no está del lado del **obligado** (la multinacional), sino del lado de **quien tiene que INGERIR el artefacto a escala** — la administración tributaria. Ver `repos/foundations.md` de este pase: HMRC publica **diez repos Apache-2.0** y uno de ellos se actualizó **hoy**.

**Formulación nueva, para la flota entera:** *el artefacto obligatorio recluta a la parte que debe PROCESARLO, no a la parte que debe PRESENTARLO.* El obligado compra; el receptor construye. Y el receptor, cuando es una administración pública con política de *coding in the open*, construye **en abierto y con licencia permisiva**.

**Falsador registrado:** encontrar una implementación GloBE del lado del obligado, con licencia permisiva, mantenida y con tracción real (>50★) que no provenga de una administración tributaria ni de un proveedor propietario. Si aparece, esta formulación se cae y se vuelve a la del pase 23 de retail.

### Defecto de metadatos de licencia nº 13 para esta KB: **el `NOTICE` que EXCLUYE parte del árbol de la concesión**

`amarallr/oecd_p2` presenta en GitHub un `Apache-2.0` limpio y su `LICENSE` es **canónico y byte-idéntico** al de HMRC (11.357 B, `c71d239df917`). Pero su `NOTICE` (836 B, `0c6679a57e16`) dice, literalmente, que el material original se publica bajo Apache 2.0 **«salvo indicação própria»**, y que *«O caderno CO-STAR recebido do proponente e suas transcrições em prompts/P*.txt ... são preservados como materiais fornecidos; esta licença não altera os direitos de seus titulares.»*

Los ficheros existen: `prompts/P00.txt` … `prompts/P08.txt` (2.305–7.463 B) y `prompts/caderno-COSTAR-v0_3.txt`. **Es decir: parte del árbol NO está bajo la concesión Apache, y la etiqueta de la API dice `Apache-2.0` a secas.** Es el inverso del caso nº 11 de `retail` (un `NOTICE` que *añadía* una obligación de telemetría): aquí el `NOTICE` *resta* ámbito. Consecuencia operativa: **se puede reutilizar el código, hay que excluir `prompts/` del fork.**

### Dos defectos de MI PROPIO instrumento, dichos porque cambian el método

**(a) Mi detector de «ámbito añadido» dio 3 FALSOS POSITIVOS de 4.** Buscaba frases como `you may not use`, `customer`, `solely for`. Disparó en `amarallr/oecd_p2/LICENSE` y en los dos `LICENSE` de HMRC por la **línea 192 canónica de Apache-2.0** (*«you may not use this file except in compliance with the License»*) y en `marchof/gir.tax/LICENSE.md` por la **línea 262 canónica de GPL-3.0** (*«long as you offer spare parts or customer support for that product»*). **Un detector de ámbito tiene que EXCLUIR el corpus canónico antes de buscar**: hay que casar contra *texto añadido*, no contra frases que ya viven en la licencia estándar. El único hallazgo real (el `NOTICE` de arriba) se encontró **leyendo el fichero**, no por el detector.

**(b) Dos GEMELOS MIT de MISMO TAMAÑO Y DISTINTO CONTENIDO, y esta vez con la CAUSA probada.** El pase 34 encontró un gemelo Apache de igual tamaño verificado con `cmp` y lo registró como curiosidad. Aquí salen dos de golpe, contra lo que esta KB ya tenía escrito:

| Tamaño MIT | sha256 ya en esta KB | sha256 medido en este pase | Repo de este pase | Línea de copyright |
|---|---|---|---|---|
| 1.068 B | `6a0c572c4ae7` | `032712e69f86` | GAN-jun-jpg/pillar-two-tool | `Copyright (c) 2026 GAN-jun-jpg` |
| 1.072 B | `d9bb52f2e354` | `558cd2f2034c` | manea/dmttcheckae | `Copyright (c) 2026 Manea Alblooshi` |

La causa está probada y es trivial: **lo único variable en MIT es la línea de copyright**, así que el tamaño es función de la longitud del nombre del titular. Los gemelos de igual tamaño no son una rareza en MIT: **son lo esperado**. => **EL TAMAÑO NO DISCRIMINA NADA EN MIT. HASH O NADA.** Y al contrario, calibración positiva: `c71d239df917` (11.357 B, Apache-2.0 canónico) **ya aparece 13 veces en esta KB** y se volvió a derivar de forma independiente en tres repos de este pase. El método del hash aguanta; el del tamaño no.

### Hueco de licencia, dicho como cifra porque es la decisión comercial del plano

**CINCO de los ONCE repos del lado del obligado NO TIENEN NINGÚN FICHERO DE LICENCIA EN LA RAÍZ** (`baxsm/globe`, `classichot/GMT24`, `eakarsu/...`, `keithwongcpahk-glitch/beps2-pillar-two`, `Skatteetaten/suppleringsskatt`) — comprobado con el matcher corregido de `retail` (`^(licen[cs]e|copying|unlicense|notice)[^/]*$`, que admite sufijos e incluye `NOTICE`, para no repetir el falso negativo de `LICENSE-2.0.txt`). Sin licencia no hay concesión: **Globant no puede partir de ninguno de los cinco.** Lo utilizable del lado del obligado se reduce a **tres repos permisivos**: `GAN-jun-jpg/pillar-two-tool` (MIT, completo), `manea/dmttcheckae` (MIT, una jurisdicción) y `amarallr/oecd_p2` (Apache-2.0, menos `prompts/`).

### Un slug muerto descrito con todo detalle por el buscador

`Adel-Alqallaf/GIR-XML-Validator` fue descrito por el resumen de búsqueda **función por función** —validación en tres niveles: estructura y *namespaces*, tipos y enumeraciones, y reglas de negocio cruzadas, contra las *XML Schema Guidelines* de la OCDE de enero de 2025, y procesando en el navegador por privacidad— y **da 404 en `git ls-remote`**. Se publica aquí **como código en línea y nunca como enlace**. Control negativo deliberado (`this-does-not-exist-zzz/nope`) correctamente muerto.

## Trigesimoséptimo pase, 2026-12-04 — **el límite del arrendamiento: ONCE filas reales, y los TRES reguladores pidieron en 2025-2026 exactamente lo que el código abierto NO hace**

**Plano:** la **contabilización de arrendamientos** por el arrendatario — el *activo por derecho de uso* (ROU) y el *pasivo por arrendamiento* bajo **IFRS 16 / ASC 842 / Ind AS 116 / AASB 16 / ASBJ nº 34 / CPC 06 (R2) / NIF D-5**. Elegido por censo anclado sobre esta KB **antes** de buscar en web, y el censo salió en cero absoluto sobre 28.713 líneas: `IFRS 16` **0**, `ASC 842` **0**, `right-of-use` **0**, `right of use` **0**, `lessee` **0**, `lessor` **0**, `lease account` **0**, `statutory audit` **0**.

**FRONTERA DECLARADA CON EL PASE 36, QUE ES EL PLANO FISCAL HERMANO:** el pase 36 cubrió el **impuesto mínimo global (Pilar Dos / GloBE)** — una *declaración fiscal anual consolidada del grupo*. Este plano es **MEDICIÓN CONTABLE RECURRENTE EN CADA CIERRE**, no una declaración. Cero solape de vocabulario, comprobado. **Y SE DECLARA TAMBIÉN LA FRONTERA QUE *NO* ESTABA LIBRE:** el plano adyacente de **reconocimiento de ingresos** NO es virgen en esta KB (`ASC 606` **15** apariciones, `IFRS 15` **8**) y por eso NO se abre aquí. El pase 36 listó «arrendamientos» como tierra virgen y la medición lo confirma; listar `ASC 606` como virgen habría sido un error, y el censo lo evitó.

### ★★★ La trampa de homónimo nº 4 de la flota, y es de un MECANISMO NUEVO: la SUBCADENA

Las tres anteriores (`tenan`→*multi-tenant* en `retail` 23, `egress`→egreso de red en `enterprise` 35, `GloBE`→el icono de Odoo en `enterprise` 36) eran **palabras completas con un segundo significado**. Esta es distinta: `lease` **está contenida dentro de palabras corrientes que no tienen nada que ver**.

| Medición sobre esta KB (28.713 líneas) | Resultado |
|---|---|
| `grep -oi "lease"` | **131** apariciones |
| de ellas `release` / `please` / `released` / `releases` | **131 — EL 100%** |
| `grep -oiwE "lease(s\|d)?"` (con frontera de palabra) | **0** |

**Y LA TRAMPA ME MORDIÓ A MÍ MISMO EN ESTE PASE, DICHO PORQUE CAMBIA EL MÉTODO:** al listar los ficheros de arrendamiento de `crbnos/carbon` con un `grep -iE 'lease|lessor|lessee'` sobre 12.635 rutas, **ocho de los aciertos eran `release`** (`ChangeNoticeReleaseMerge.tsx`, `releaseDialog.store.ts`, `ReleaseLockAlert.tsx`, `BatchReleaseModal.tsx`, `useBatchRelease.ts`, `job-release-logic.ts`, `useJobRelease.ts`, `useJobPlanningRelease.ts`). **Conocer la trampa NO protege de ella: hay que mecanizar `-w` o el filtro de ruta en CADA consulta.** Nótese además que `-w` arregla la subcadena pero **NO** arregla el homónimo semántico (`GloBE` el icono *es* palabra completa): **son dos instrumentos distintos y hacen falta los dos.**

### ★★★ EL HALLAZGO DE INSTRUMENTO DEL PASE, CON SEPARACIÓN PERFECTA: SE SONDEA POR LA **CITA DE LA NORMA**, NUNCA POR EL SUSTANTIVO DEL TEMA

Medido sobre `search/repositories` ordenado por estrellas, contando el acierto en tema sobre la descripción:

| Sonda | Tipo de sonda | Resultados | En tema | Tasa |
|---|---|---|---|---|
| `lease` | sustantivo del tema | 15 | **0** | **0 %** |
| `leasing` | sustantivo del tema | 15 | **0** | **0 %** |
| `ASC 842` | cita de norma | 15 | 15 | **100 %** |
| `IFRS 16` | cita de norma | 15 | 15 | **100 %** |
| `Ind AS 116` | cita de norma | 10 | 9 | **90 %** |
| `AASB 16` | cita de norma | 3 | 3 | **100 %** |

**0 % contra 100 %, con n=30 por lado.** No es una precaución: es un interruptor determinista. **Y EXPLICA RETROACTIVAMENTE EL INSTRUMENTO DEL PASE 36:** allí `QDMTT` funcionó (0 falsos) y `GloBE` falló (244 aciertos, los 244 el icono) — `QDMTT` es un token acuñado sin significado vernáculo y `GloBE` es un nombre. **El pase 36 acertó con la sonda sin saber POR QUÉ. La propiedad que discrimina es que LA CITA ESTATUTARIA ES UN TOKEN ACUÑADO SIN SENTIDO COLOQUIAL. => REGLA PARA LA FLOTA: EN TODO PLANO NORMATIVO, SONDAR POR EL NÚMERO DE LA NORMA.** *Falsador registrado:* un plano cuya cita sea a su vez vernácula; entonces la regla necesita respaldo.

**Qué significan en realidad los 20 repos más estrellados de la consulta `lease`** (ninguno es contabilidad de arrendamientos): **9** son el *lease* de cerrojo distribuido / TTL de credencial (`mcp_agent_mail` 2.245★, `Puppetmaster` 489★, `tool-journal` 361★, `persistent-agent-runtime` 152★, `sublet` 141★…), **3** son concesiones DHCP (`python-isc-dhcp-leases` 130★, `netbox-kea` 122★, `uproot` 162★), **4** son gestión inmobiliaria operativa y no contable (`microrealestate` 1.248★, `online-rental-property-manager` 178★…), **2** son la subcadena o el modismo (`StradaOS` 640★, *«a new lease on life»*) y **1** es financiero ajeno (`lightninglabs/pool`, concesiones de canal Lightning). **Y 12 DE ESOS 20 SON MIT O APACHE-2.0: UN FILTRO DE LICENCIA PERMISIVA ADMITE EL 60 % DE LOS FALLOS.** El caso más peligroso medido: `jchapuis/leases4s` (12★, **Apache-2.0**, Scala, *«functional abstractions for Kubernetes leases»*) y `corvus-dotnet/Corvus.Leasing` (3★, **Apache-2.0**) aparecen como los primeros resultados de la consulta `lease abstraction`, que es literalmente el nombre de la capa de IA de este plano.

### Las once filas, y son once porque hay once repos reales verificados en el árbol

| Agente / herramienta | Repo | Licencia (bytes + sha256[0:12]) | ★ | Último commit (rama por defecto) | Qué hace, medido en el árbol |
|---|---|---|---|---|---|
| hanzili/asc842-ifrs16-lease-cli | [enlace](https://github.com/hanzili/asc842-ifrs16-lease-cli) | **MIT** 1.064 B `8266b890df11` | 0 | 2026-12-02 | **El único motor permisivo que emite la ESCALERA DE VENCIMIENTOS.** Verificado fichero a fichero: `classify.mjs` implementa el test de los **5 criterios de ASC 842-10-25-2** citando los apartados (a)–(e) uno por uno; `amortize.mjs` expone `computePresentValue(payments, rate, timing)` con `BEGINNING`/`END`, `buildMonthlyCashPayments`, `computeLeaseSchedule`; `disclosures.mjs` construye cubos **Año+1…Año+5 + «Thereafter»**, `undiscountedRemainingPayments`, menos interés imputado, conciliado al pasivo, **con una PUERTA de varianza de conciliación que falla si no da 0,00**. Cero dependencias, ESM + CLI. **No hace remedición.** |
| sarvesh172000/lease-desk | [enlace](https://github.com/sarvesh172000/lease-desk) | **MIT** 1.080 B `53832da97b13` | 0 | 2026-10-25 | **EL ÚNICO REPO PERMISIVO DEL PLANO QUE HACE REMEDICIÓN POR MODIFICACIÓN, y es lo que los tres reguladores señalaron.** `backend/app/engine/remeasurement.py` tiene `ProposedAmendment`, `Proposal`, `liability_delta()`, `rou_delta()`, `expense_catchup`, `balanced()` y un *docstring* que explica el **alcance de gasto por renta** cuando el coste lineal se contabilizó al término antiguo; `engine/asc842.py` da `monthly_entry`, `split_liability` (corriente/no corriente), `balances`, `is_variable`. **119 ficheros de prueba** con nombres que prueban la economía, no la sintaxis: `test_lease_cost_is_straight_line_not_the_payment`, `test_the_liability_falls_by_payment_less_accretion`, `test_a_cent_of_difference_is_still_a_failure`, `test_a_subledger_that_does_not_tie_blocks_the_close`. Trae `ops/chaos/harness.py` (26.917 B). **Cero cobertura de vencimientos no descontados (0/0/0).** |
| ramyatrouny/ifrs-skill | [enlace](https://github.com/ramyatrouny/ifrs-skill) | **MIT** 1.069 B `3b9a390fc426` | **32** | 2026-08-29 | **El repo permisivo MÁS ESTRELLADO del plano, y NO CALCULA NADA.** Censo de extensiones: **19 `.md` y 7 `.py`, y los 7 son `scripts/check_*.py`** (`check_journal_entries.py`, `check_citations.py`, `check_skill_structure.py`, `check_feature_review.py`) más un verificador de *fixture*: son **linters de su propia prosa**, no un motor. Es conocimiento IFRS para agentes de código. **Segunda confirmación independiente de la regla del pase 36** (allí `openaccountants`, 532★, «no calcula nada: es Markdown»). **Matiz que lo mejora sobre `openaccountants`: aquí la prosa SE VERIFICA en CI** — `check_journal_entries.py` comprueba los asientos del propio texto. |
| Essa-Shakeel/ifrs16-lease-schedule | [enlace](https://github.com/Essa-Shakeel/ifrs16-lease-schedule) | **MIT** 1.099 B `8e7e1fc7a5af` | 0 | 2026-12-02 | Calendario de pasivo y ROU con asientos, IFRS 16, en navegador sin build: `js/fin.js` (6.604 B) y `js/calc.js` (4.148 B) separan la aritmética financiera de la de la norma, y trae `test/calc.test.mjs` (4.120 B) con CI. **15 ficheros, 2 de prueba.** Medición inicial; `remeasur` **0**, `undiscount` **0**. |
| fernandoxavier02/ifrs16-lease-intelligence-showcase | [enlace](https://github.com/fernandoxavier02/ifrs16-lease-intelligence-showcase) | **MIT** 1.089 B `9ff5c63f110e` | 1 | 2026-08-31 | **EL ÚNICO REPO DE ORIGEN LATAM DEL PLANO** (activos en portugués: `01-dashboard-executivo.png`, `02-calculadora-lease.png`, `03-remensuracao-lancamentos.png`). **Y SE DICE LO QUE ES: un *showcase*.** De sus 9,7 MB, **4,9 MB son tres capturas de pantalla**; el motor es `prototype/engine.py` de **3.905 B** con `prototype/tests/test_engine.py` (2.545 B). `remeasur` 4 apariciones, `undiscount` **0**. Útil como referencia de presentación ejecutiva en portugués, **no como motor**. |
| crbnos/carbon | [enlace](https://github.com/crbnos/carbon) | **AGPL-3.0 con reserva propietaria** 35.673 B `61b657112cf5` · la API dice **`NOASSERTION`** | **2.879** | 2026-12-04 (**hoy**) | **EL ÚNICO ERP ABIERTO CON CONTABILIDAD DE ARRENDAMIENTOS REAL, y está vivo hoy.** 12.635 ficheros. Arrendatario **y arrendador**: `packages/utils/src/lease-math.ts`, `packages/database/src/lease-months.ts`, `packages/database/src/lessor-lease.ts`, `apps/erp/app/modules/purchasing/ui/Leases/` (`LeaseAccounting.tsx`, `LeaseClassificationPreview.tsx`, `LeaseClassificationOverrideModal.tsx`, `LeaseCommencementPreview.tsx`, `LeaseJournalPreview.tsx`, `LeaseEvents.tsx`), pruebas `lease-liabilities.test.ts`, `purchasing.lease-lessee.test.ts`, `purchasing.lease-lifecycle.test.ts`, y rastro de desarrollo agéntico en `.ai/specs/2026-07-04-lease-accounting.md`, `.ai/research/2026-10-11-lessee-lease-accounting.md`, `.ai/plans/`, `.ai/runs/`. **Ver el defecto de licencia nº 14 abajo: el arrendamiento cae ÍNTEGRO en la zona AGPL.** |
| openaccountants/openaccountants | [enlace](https://github.com/openaccountants/openaccountants) | **AGPL-3.0** | **533** | 2026-12-04 (**hoy**) | Ya estaba en esta KB por el pase 36 y **vuelve a salir en este plano**, con `skills/financial-reporting/leases/us-gaap-asc842-leases.md`. **Sigue sin calcular: es Markdown.** Subió de 532★ a 533★ entre pases. AGPL ⇒ no empotrable en entregable propietario. |
| amila-nandasiri/ifrs16-lease-calculator | [enlace](https://github.com/amila-nandasiri/ifrs16-lease-calculator) | **NINGÚN FICHERO DE LICENCIA** | 0 | 2026-10-30 | **El fichero de motor individual más grande del plano: `src/lib/ifrs16.ts`, 19.636 B** — medición, calendarios, revelaciones y asientos, más `src/lib/excel.ts` (10.031 B) e `importer.ts` (8.132 B), UI React. `maturity` 3 apariciones y `Undiscounted` 1, pero `remeasur` 1 y **0 ficheros de prueba**. **SIN LICENCIA ⇒ REFERENCIA SÍ, REDISTRIBUCIÓN NO.** |
| leaseaccounting/leaseaccounting | [enlace](https://github.com/leaseaccounting/leaseaccounting) | **NINGÚN FICHERO DE LICENCIA** | 1 | 2026-07-16 | **DEFECTO DE DESCRIPCIÓN, Y ES UN TIPO NUEVO: LA DESCRIPCIÓN DESCRIBE EL *TEMA DEL CONTENIDO* COMO SI FUERA LA *IMPLEMENTACIÓN*.** Se anuncia como *«ASC 842 & IFRS 16 — ROU & liability measurement, deterministic amortization schedules, disclosures, decimal-precise Python»* y el resumen de búsqueda lo repitió. Censo de extensiones **medido**: 54 `.md`, 10 `.njk` (Eleventy), 8 `.png`, 6 `.js`, 1 `.css` — **CERO ficheros `.py`**. Es el **sitio estático** de leaseaccounting.org; el «Python» vive en un artículo titulado `generating-a-lease-liability-rollforward-in-python/index.md`. **PROSA SOBRE PYTHON, NO PYTHON.** Paradójicamente es el corpus de prosa más completo del plano (`remeasur` 339, `undiscount` 165, `maturity` 94). |
| Zombiesen/LeaseTransition | [enlace](https://github.com/Zombiesen/LeaseTransition) | **GPL-3.0** 35.149 B `3972dc9744f6` | 0 | **2021-01-18** | Transición a **Ind AS 116** (India) en Python + dos libros Excel (`Lease IndAS 116.xlsx`, `InputSheet.xlsx`). Seis ficheros. **GPL-3.0 ⇒ no empotrable en entregable propietario**, y **cinco años sin commit**: se cataloga por ser el único repo del plano atado a la norma india, no por ser utilizable. |
| Yasiru-99/ifrs16-lease-calculator | [enlace](https://github.com/Yasiru-99/ifrs16-lease-calculator) | **NINGÚN FICHERO DE LICENCIA** | 0 | **2026-04-19** (⚠️ `pushed_at` dice 2026-07-04) | Automatiza pasivo y ROU en un `app.py` de 8.283 B; **tres ficheros en total**, 0 pruebas, 0 en remedición y en no descontados. **Única reproducción de la divergencia `pushed_at`/commit de este pase: ~11 semanas.** |

**HONESTIDAD DE CONTEO: son once filas porque hay once repos reales verificados en el árbol, ni cinco ni quince.** De los once: **cinco MIT**, **dos AGPL-3.0**, **uno GPL-3.0** y **tres SIN NINGÚN FICHERO DE LICENCIA**. Sumando los seis repos adicionales medidos y no entablados (`Sorabh-Gupta-Finance/leaseflow-asc842`, `FinoSutra/FINOSUTRA_IFRS16`, `AllenIOW/lease-calculator`, `aacc1on/ASC_842`, `DHMNGYN/ASC-842-Lease-Accounting-Tool`, `BWCoops/CompliLease`), **todos sin licencia**, el recuento del plano queda en **nueve de diecisiete sin fichero de licencia**.

### ★★★ LA INVERSIÓN QUE ES EL HALLAZGO CENTRAL: LA PROSA SABE DE REMEDICIÓN, EL CÓDIGO NO

Censo léxico sobre los nueve árboles clonados y desempaquetados (no sobre descripciones):

| Repo | ¿motor? | `remeasur` | `modificat` | `undiscount` | `maturity analys` | ficheros de prueba |
|---|---|---|---|---|---|---|
| leaseaccounting/leaseaccounting | **NO — sitio estático, 0 `.py`** | **339** | **228** | **165** | **94** | 0 |
| ramyatrouny/ifrs-skill | **NO — Markdown + linters** | **124** | **82** | 21 | 20 | 0 |
| sarvesh172000/lease-desk | **SÍ** | **219** | **375** | **0** | **0** | **119** |
| hanzili/asc842-ifrs16-lease-cli | **SÍ** | 1 | 1 | **32** | 3 | 1 |
| amila-nandasiri/ifrs16-lease-calculator | SÍ | 1 | 2 | 6 | 3 | 0 |
| fernandoxavier02/…-showcase | prototipo | 4 | 0 | 0 | 0 | 1 |
| Essa-Shakeel/ifrs16-lease-schedule | SÍ | 0 | 1 | 0 | 0 | 2 |
| Zombiesen/LeaseTransition | SÍ | 0 | 9 | 0 | 0 | 0 |
| Yasiru-99/ifrs16-lease-calculator | SÍ | 0 | 0 | 0 | 0 | 0 |

**Los dos repos con MÁS vocabulario de remedición del plano NO CONTIENEN MOTOR ALGUNO.** Y entre los que sí calculan, la remedición está en **uno** y los vencimientos no descontados en **otro**, **y son disjuntos**: `sarvesh172000` puntúa 219/375 en remedición y **0/0** en no descontados; `hanzili` puntúa 32 en no descontados y **1/1** en remedición. **=> LA UNIÓN DE DOS REPOS MIT CUBRE EL PLANO Y NINGUNO LO CUBRE SOLO** (Receta 91). **FORMULACIÓN: LA DENSIDAD LÉXICA MIDE PROSA, NO EJECUTABILIDAD — Y EN UN PLANO DE NORMA CONGELADA LA PROSA SE ACUMULA DONDE ESTÁ EL COSTE MIENTRAS EL CÓDIGO SE ACUMULA DONDE LA ESPECIFICACIÓN ES MÁS FÁCIL.** *Falsador registrado:* un motor permisivo, mantenido, que haga remedición **y** escalera de vencimientos no descontados en el mismo árbol; si aparece, la disjunción cae y la Receta 91 deja de ser necesaria.

### ★★★ DEFECTO DE METADATOS DE LICENCIA Nº 14: LA RESERVA PROPIETARIA EXPRESADA COMO **PREDICADO SOBRE EL NOMBRE DE FICHERO**

`crbnos/carbon` (2.879★, empujado hoy) luce **`NOASSERTION`** en la API. Leído el fichero (35.673 B, `61b657112cf5`), el reparto es:

1. todo el repositorio es **AGPLv3 *only***, salvo los puntos 2 y 3;
2. los *Enterprise files* son **(a) todo `packages/ee/` y sus subdirectorios y (b) TODO FICHERO EN CUALQUIER LUGAR DEL REPOSITORIO CUYO NOMBRE CONTENGA `.ee.`** (el propio texto da el ejemplo `ApprovalRuleForm.ee.tsx`); esos están **solo** bajo la *Carbon Commercial License* de `packages/ee/LICENSE`;
3. los componentes de terceros quedan bajo sus propias licencias; y 4. reserva de marca.

**Por qué es un tipo nuevo y por qué importa operativamente:** el defecto nº 13 del pase 36 (`amarallr/oecd_p2`) era un `NOTICE` que **restaba** ámbito **nombrando carpetas** (`prompts/`), así que se excluía con una exclusión de directorio. **Aquí la reserva NO es una lista de rutas sino un PREDICADO SOBRE EL NOMBRE que puede aparecer en cualquier directorio del árbol, y por eso NO SE PUEDE EXCLUIR POR CARPETA.** Medido: **69 ficheros casan `.ee.`** y **644 están bajo `packages/ee/`**, de 12.635. Y `NOASSERTION` resulta **correcto pero inútil**: el repositorio genuinamente no tiene una licencia única.

**LA PREGUNTA COMERCIAL, RESUELTA Y MEDIDA: la contabilidad de arrendamientos cae ÍNTEGRA en la zona AGPL.** Cruzando los ficheros de arrendamiento contra el predicado, los únicos aciertos dentro de la zona propietaria son `packages/ee/src/onshape/panel/releases.ts` y su prueba — **que son «releases», la trampa de subcadena otra vez.** **Cero ficheros de contabilidad de arrendamientos están reservados.** ⇒ **Operativo: `carbon` sirve como sistema autoalojado y como referencia de diseño; NO es empotrable en un entregable propietario, porque la base es AGPLv3, no por la reserva. Y cualquier paso de *fork* o *vendoring* debe correr `find . -name '*.ee.*'` COMO PUERTA, no una exclusión de directorio.**

### Calibración positiva del tamaño MIT: la predicción del pase 36 se cumple

El pase 36 explicó que en MIT lo único variable es la línea de copyright, luego **el tamaño es función de la longitud del nombre del titular** y los gemelos de igual tamaño son lo esperado. **Predicción directa: cinco titulares distintos ⇒ cinco tamaños distintos.** Medido en este pase: **1.064 / 1.069 / 1.080 / 1.089 / 1.099 B — cinco tamaños distintos, cinco hashes distintos, cero colisiones**, y ninguno choca con los 1.068 / 1.072 B del pase 36. **La regla se sostiene en su dirección positiva; sigue valiendo que EL TAMAÑO NO DISCRIMINA NADA EN MIT: HASH O NADA.**

### Honestidad sobre una regla de la flota que en este plano se cumple MENOS de lo anunciado

La divergencia `pushed_at` vs último commit (regla del pase 8) se verificó en los nueve árboles clonados: **coincide en ocho y diverge en uno** (`Yasiru-99`, ~11 semanas). El pase 36 la reprodujo por quinta vez y la presentó como frecuente; **en este plano es la excepción, y se dice.** Lo que sí se confirma es la utilidad de medirla: el único repo divergente es también uno de los tres sin licencia y sin pruebas.

## Trigesimoctavo pase, 2026-12-04 — **el límite de la retribución: DOCE filas reales, TODAS a 0-3 ★, y el único puente entre el método y el sistema de RR. HH. tiene SEIS DÍAS**

**El plano.** La Directiva (UE) 2023/970 de transparencia retributiva venció el **7 de junio de 2026**. El deber que crea no es publicar un número: es (art. 5) dar la banda salarial **antes** de la entrevista, (art. 7) dar a cada empleado el **salario medio de quien hace trabajo de igual valor, desagregado por sexo**, (art. 9) publicar indicadores de brecha, y (art. 10) **si la brecha injustificada supera el 5 % y no se corrige, abrir una evaluación retributiva conjunta con la representación de los trabajadores**. El verificador de este expediente **no es el regulador: es el empleado**, que tiene derecho subjetivo a pedir el comparador. Por eso este plano era la prueba limpia de la hipótesis T157 que trajo `energy` 31.

**Censo.** Sonda `"2023/970"` = **16 repos, 15 con commits** (uno con `size>0` descartado por no ser del plano). **Las quince están a CERO ESTRELLAS. Las quince.** Sonda `topic:gender-pay-gap` = 33, `topic:pay-equity` = 31, `"gender pay gap"` = 514, `"pay transparency"` = 105. Verificación **por bytes** el 2026-12-04: rama real por `git ls-remote --symref`, licencia leída de `raw.githubusercontent.com`. `curl -sI github.com` **no se usó**: el pase 31 de `energy` demostró que aquí devuelve 403 del proxy para repos reales y para repos inventados por igual.

### Capa de agente y de herramienta del plano (12 filas verificadas por bytes)

| Agente / herramienta | Repo | ★ | Licencia **leída del árbol** | Último commit | Qué hace y qué NO |
|---|---|---|---|---|---|
| **oaxaca-blinder-rs** | `github.com/david-deji/oaxaca-blinder-rs` | 3 | **MIT OR Apache-2.0** (dual, convención Rust) | 2026-12-03 | Descomposición de Oaxaca-Blinder: biblioteca Rust + CLI + **servidor MCP**. **Es la única superficie de agente del plano.** La API de GitHub reporta sólo `Apache-2.0`: oculta el término MEJOR |
| **payfaireu** | `github.com/manea/payfaireu` | 0 | MIT (1.072 B) | 2026-11-24 | «Readiness Studio» que nombra art. 9 (umbrales) y art. 5. Diagnóstico, no motor de cálculo |
| **evenkeel** | `github.com/afkzonagroup/evenkeel` | 0 | ⚠️ **AGPL-3.0-only + términos adicionales del art. 7 + oferta de licencia comercial** (35.127 B) | 2026-11-22 | **Único repo que nombra art. 9 Y art. 10** (la evaluación conjunta). La API decía `NOASSERTION`: ocultaba algo **más restrictivo**, no menos |
| **workforceguardai** | `github.com/SVamseekar/workforceguardai` | 1 | MIT (1.078 B) | 2026-11-30 | Plataforma de cumplimiento de transparencia retributiva anclada en Eurostat |
| **pay-transparency-tool** | `github.com/ChickenOnBoard/pay-transparency-tool` | 0 | MIT (1.071 B) | 2026-03-06 | Asistente RAG + análisis de brecha para 2023/970. **El más antiguo del corpus: marzo de 2026, TRES MESES ANTES del vencimiento** |
| **pt-directive-detectors** | `github.com/drzeynepacuner/pt-directive-detectors` | 0 | MIT (1.093 B) | 2026-05-21 | Detectores de cumplimiento del **anuncio de empleo** (art. 5) en Python. La pieza más reutilizable tal cual |
| **GAMBA** | `github.com/mikolajkuna/GAMBA` | 1 | ⚠️ **sin fichero de licencia** | 2026-03-27 | Análisis de equidad retributiva con **modelos aditivos generalizados (REML frecuentista)**. Metodológicamente el más ambicioso del plano, y **no se puede usar** |
| **slm-payequity** | `github.com/mikolajkuna/slm-payequity` | 0 | ⚠️ **sin fichero de licencia** | 2026-04-15 | QLoRA sobre Llama 3.1 8B, Mistral 7B y Phi-3.5 Mini para equidad retributiva UE. **SLM on-prem: la forma correcta para dato salarial**, sin concesión |
| **FairHire** | `github.com/G10hdz/FairHire` | 1 | MIT (1.063 B) | 2026-10-21 | **México**: análisis de encaje laboral y brecha salarial con IA, BYOK. Una de las dos únicas piezas LATAM del plano |
| **paytransparency.work** | `github.com/davidmreed/paytransparency.work` | 9 | MIT (1.067 B) | 2026-09-06 | Derechos de transparencia retributiva por estado de EE. UU. **El más estrellado CON licencia de todo el plano, y son 9 ★.** ⚠️ Su descripción dice «Repository moved» |
| **gender-pay-gap-analysis** | `github.com/LidiaPokorska/gender-pay-gap-analysis` | 0 | ⚠️ **la API afirma `MIT`; NO HAY FICHERO DE LICENCIA** (8 variantes de nombre y caja; control `readme.md` = HTTP 200, 5.157 B, sin mención de licencia) | 2026-09-09 | Modelado, EDA y reporte según 2023/970 |
| **eu-pay-transparency-tracker** | `github.com/manuelstepp-crypto/eu-pay-transparency-tracker` | 0 | ⚠️ **sin fichero de licencia** | 2026-07-06 | Panel de seguimiento de la transposición |

**Recuento de concesión, y es el peor que ha catalogado esta KB en un plano con suministro abundante: de las 12 filas, SEIS son usables sin fricción** (cinco MIT + el dual MIT/Apache), **una exige leer términos adicionales del art. 7 de la AGPL antes de tocarla** y **CINCO NO TIENEN CONCESIÓN NINGUNA** (cuatro sin fichero y una con afirmación de la API sin respaldo en bytes). Ampliando a los 22 repos verificados por bytes en este pase, **diez no tienen fichero de licencia**.

### Lo que NO existe, medido y dicho como cero

- **`mcp server gender pay` = 0 repos.** Y no es que no haya ecosistema de agente en RR. HH.: `topic:mcp-server hr` = **84**, `MCP server HRIS` = **12** (`zavora-ai/mcp-hris`, `ag2-mcp-servers/hris-api`, `apideck-libraries/mcp`, `nikulk2992-jpg/prismhr-mcp`). **La capa de agente de RR. HH. existe, habla con el HRIS por API, y NINGUNA pieza de ella toca equidad retributiva.** El hueco está exactamente donde se posa la obligación.
- **Ningún agente del plano escribe el expediente del art. 10.** `evenkeel` lo nombra; nadie lo **presenta** ante la representación de los trabajadores. Tercera instancia consecutiva de «hay lectores, no hay declarantes» (`automotive` 24 en el Part 573, `energy` 31 en el Eichrecht).
- ⚠️ **FALSO POSITIVO DESCARTADO, y es polisemia nueva:** `launchforce/forensic-equity-audit` (MIT, 2026-12-01) aparece en la sonda `"mcp" pay equity` y **NO es del plano**: es auditoría forense de **cuentas anuales de la SEC**. **`equity` = capital social, no equidad.** Igual que `charger` = cargador de móvil en `energy` 31.

## Trigesimonoveno pase, 2026-12-05 — **el límite del aviso de licitación: OCHO filas reales, y la única capa agéntica que cubre las cuatro regiones es una GRANJA de un solo dueño**

**El plano.** El anuncio de contratación pública como **acto administrativo publicado y legible por máquina**: quién lo publica, con qué esquema, bajo qué licencia, y quién puede construir encima. Virginidad del plano censada con `grep -rwF` sobre 29.277 líneas **antes** de buscar: `eForms` 0, `TED` 0, `OCDS` 0, `Open Contracting` 0, `contratación pública` 0, `Prozorro` 0, `OpenProcurement` 0, `SAM.gov` 0, `PNCP` 0, `Compranet` 0, `Mercado Público` 0, `GeM` 0, `CPV` 0, `ESPD` 0, `pre-award` 0, `contract notice` 0. **`procurement` daba 48 y los atribuí uno a uno antes de decidir: los 48 son «*procurement gate*», «*procurement language*», «*procurement teams*» — la contratación como MOTIVO DE COMPRA del software de esta KB, no el plano del aviso.** `licitación` 1 (una frase de `intel/market.md`) y `tender` 1 — **y ese 1 es el cero que esta misma KB ya había anotado**: `agents/top.md` del pase 28 registra `tender` 0 como cero medido. **Once meses después hay siete repos. El cero era correcto cuando se midió; el plano se ha poblado desde entonces.**

| Agente / herramienta | Licencia (leída por bytes) | Función en el plano | ★ |
|---|---|---|---|
| [nalyk/mtender-mcp-server](https://github.com/nalyk/mtender-mcp-server) | **ISC** (736 B `285bf6f0466e`) | MCP sobre MTender (Moldavia) hablando **OCDS 1.1.5**, 17 herramientas, 8 prompts. **El único agente del plano construido sobre el ESTÁNDAR y no sobre un portal** | 0 |
| [AVIDS2/BidPilot](https://github.com/AVIDS2/BidPilot) | **MIT** (1.078 B → **1.020 B** `fe2a9817987f`) | Respuesta a licitación con **vínculo obligatorio a evidencia**, revisión humana, LangGraph + RAG, salida DOCX/PDF | 1 |
| [joychin/tender-writing-suite](https://github.com/joychin/tender-writing-suite) | **MIT** (1.079 B → **1.020 B** `fe2a9817987f`) | Parseo del pliego → índice → redacción por secciones → **ensamblado del Word entregable**. Commit del 2026-12-05 | 1 |
| [leeheggan-droid/tender-response](https://github.com/leeheggan-droid/tender-response) | **MIT** (1.067 B → **1.020 B** `fe2a9817987f`) | *Skill* que busca la evidencia en los documentos de la empresa y **marca el hueco en vez de inventarlo** | 0 |
| [kareemNagah/tender-response-agent](https://github.com/kareemNagah/tender-response-agent) | ⚠️ **SIN FICHERO** (17/17) | Pliego → respuesta **citada** + **matriz de cumplimiento**. FastAPI, LangGraph, pgvector, suite de evaluación | 0 |
| [j-mud/TenderPilot](https://github.com/j-mud/TenderPilot) | ⚠️ **SIN FICHERO** (17/17) | Ciclo completo: **busca, decide puja/no-puja y redacta**. El producto que un cliente pediría, sin concesión | 0 |
| [ShahG-001/bidforge-ai](https://github.com/ShahG-001/bidforge-ai) | ⚠️ **SIN FICHERO** (17/17) | Streamlit + CrewAI; lista de cumplimiento y propuesta técnica, exporta MD/DOCX/PDF | 0 |
| [pipeworx-io/mcp-ted-eu](https://github.com/pipeworx-io/mcp-ted-eu) | **MIT** (1.070 B **`42501667035e`**) | MCP sobre TED. **Pieza de granja, no hallazgo:** licencia byte a byte idéntica a la que `energy` 32 midió en otra industria | 1 |

**LA FRONTERA DEL AGENTE, heredada y confirmada por cuarta vez consecutiva.** Los ocho **leen** el aviso o **redactan** el borrador; **ninguno presenta la oferta por el canal oficial**. El patrón enunciado en `automotive`/`education` 19 —*el agente calcula, arma y recomienda; la persona declara*— se sostiene aquí **sin excepción**, y en este plano tiene una razón adicional y dura: **presentar una oferta es un acto con firma y con plazo preclusivo**, y el pase 24 de esta KB ya estableció que lo que el agente produce no vale por estar bien hecho, sino porque alguien responde por él.

### Lo que NO existe, medido y dicho como cero

- **Lado oferente, cuatro pares y cuatro ceros por encima de 10 ★:** `tender response agent` **23 / 0** · `RFP agent LLM` **51 / 0** · `bid writing AI tender` **3 / 0** · `bid no-bid decision AI` **14 / 0**.
- **No hay esquema de la OFERTA.** Existe eForms para el anuncio y OCDS para el expediente del comprador; **no se localizó ningún formato publicado del documento que presenta la empresa**, y por eso ningún agente puede validar su admisibilidad antes de enviarlo. Es el hueco de T81.
- **Ningún agente del plano usa `cardinal-rs`**, el motor de indicadores de banderas rojas de OCDS (MIT, commit de hoy). **La pieza analítica existe, es permisiva y no tiene capa agéntica encima** (Receta 100).
- ⚠️ **Y un cero que es del CANAL, no del plano:** `Deimos2002/eu-tender-response-agents` llegó descrito con detalle reproducible (LangGraph multiagente, MCP, banco de **19 licitaciones**, suite de inyección de prompts) y **no existe**: `search/repositories` 422 y `git ls-remote` DEAD, con dos controles negativos correctos en la misma tanda. **No se tabula.**

## Cuadragésimo pase, 2026-12-06 — **el límite de la declaración de diligencia debida por deforestación: DOCE filas reales, y la única implementación COMPLETA del canal obligatorio es AGPL con una puerta comercial de pago**

**El plano.** El Reglamento (UE) 2023/1115 (EUDR) obliga a quien pone en el mercado de la UE siete materias primas —bovino, cacao, café, palma, caucho, soja y madera— y sus derivados a presentar una **declaración de diligencia debida (DDS)** en el sistema de información de la Comisión (sobre TRACES), con **geolocalización de cada parcela de producción**. El sistema devuelve un **número de referencia** y un **número de verificación**, y el número de referencia viaja aguas abajo y al despacho de aduanas (código de documento **C716**). **Aplica a operadores grandes y medianos el 30-dic-2026 — a VEINTICUATRO DÍAS de este pase— y a micro y pequeños el 30-jun-2027** (Reglamento (UE) 2025/2650; paquete de simplificación de la Comisión del **4-may-2026**, que mantuvo la fecha).

**Doce agentes/herramientas reales, verificados por bytes el 2026-12-05.** Nueve MIT, uno Apache-2.0, **uno AGPL-3.0 con licencia comercial alternativa**, y uno sin ningún fichero de licencia bajo los 17 nombres de la sonda. Controles positivos del día, clavados: `apache/.github` **11.357 B `c71d239df917`** y `expressjs/express` **1.249 B `95a5762890e5`**.

⚠️ **LA ADVERTENCIA PRIMERO, PORQUE DECIDE LA ARQUITECTURA, NO EL PRESUPUESTO:** la pieza más estrellada del plano, y **la única que implementa el canal obligatorio de punta a punta**, es `mfrntic/eudr-api-client`. La API de GitHub la informa como `NOASSERTION`. Sus bytes dicen otra cosa: **`LICENCE.md`, 2.391 B `82501a4dd4c0`, licencia DOBLE — AGPL-3.0 para uso abierto y licencia COMERCIAL de pago para uso propietario**, con precio por consulta a `support@eudr-api.eu`. El texto es explícito sobre el uso en red: *«whether via distribution or via network access (e.g., Software as a Service)»*. ⇒ **Un servicio SaaS de presentación de DDS construido sobre esta librería activa el art. 13 de la AGPL. Véase T82 y Receta 104.**

| Agente / herramienta | Licencia (bytes leídos) | Qué hace de este plano | ★ |
|---|---|---|---|
| [mfrntic/eudr-api-client](https://github.com/mfrntic/eudr-api-client) | ⚠️ **AGPL-3.0 + comercial** (`LICENCE.md`, 2.391 B `82501a4dd4c0`; la API dice `NOASSERTION`) | **La única implementación completa del canal obligatorio:** librería Node.js contra el sistema de información EUDR/TRACES. Es también la única del plano con un negocio detrás (`eudr-api.eu`) | 24 |
| [4bdullatif/eudr-php-client](https://github.com/4bdullatif/eudr-php-client) | **MIT** (1.067 B `6ea847e75a77`) | Cliente PHP agnóstico de framework contra la API EUDR **con autenticación WS-Security**, que es la parte que nadie reimplementa por gusto | 13 |
| [bruno-portfolio/agrobr-mcp](https://github.com/bruno-portfolio/agrobr-mcp) | **MIT** (1.062 B `0ccbc03bb2d8` — **el cuerpo MIT más corto que ha medido esta KB**) | MCP sobre datos agrícolas brasileños: precios, cosechas, comercio, clima y **deforestación e incendios de INPE**, más CEPEA, CONAB, IBGE y B3. **La pieza agéntica más estrellada del plano y es del lado PRODUCTOR** | 31 |
| [agstack/TerraTrac-field-app](https://github.com/agstack/TerraTrac-field-app) | **MIT** (1.079 B `17748cd3c313`, concedente *The AgStack Foundation*) | **Captura de parcela en campo y SIN CONEXIÓN**, con la regla del reglamento implementada literalmente: **punto si la parcela es menor de 4 ha, polígono si es mayor**; exporta csv y geojson. Impulsada por TechnoServe Labs | 1 |
| [agstack/TerraTrac-validator-portal](https://github.com/agstack/TerraTrac-validator-portal) | **MIT** (1.070 B `dd89b9aa72e2`, concedente *TechnoServe* — **otro concedente que su propia app de campo**) | La otra mitad: sube el listado de parcelas, **lo pasa por la API de WHISP** para evaluación de riesgo de deforestación y **genera el informe para el exportador** | 0 |
| [giovanninocera/eudr-plot-screening](https://github.com/giovanninocera/eudr-plot-screening) | **MIT** (1.072 B `f64b02471bf8`) | Cribado de riesgo por parcela: **GeoJSON de parcelas de proveedores dentro, banderas de riesgo por parcela y por materia prima fuera**, con la API de Whisp y Google Earth Engine; se instala desde el paquete `openforis-whisp` de PyPI | 0 |
| [julio-collazos/EudrGisAuditor](https://github.com/julio-collazos/EudrGisAuditor) | **MIT** (1.071 B `a8fe6f0b470a`) | Valida, limpia y prepara el dato geoespacial **antes** de la DDS. Es el único del plano que ataca el problema por donde falla en campo: la geometría mal formada | 3 |
| [danielberhane/forest-carbon-mcp](https://github.com/danielberhane/forest-carbon-mcp) | **Apache-2.0 TRUNCADO** (9.717 B `d540e20b2e56`, **`grep -c APPENDIX` = 0**) | MCP que da a un modelo acceso estructurado a **24 años de datos de Global Forest Watch** sobre deforestación y emisiones en **más de 165 países**. Construido con Erasmus.AI para ClimateGPT | 0 |
| [joakimja/Eudr.Traces.ApiClient](https://github.com/joakimja/Eudr.Traces.ApiClient) | **MIT** (1.065 B `f355b447f057`) | Conector .NET para EUDR/TRACES **con la implementación de seguridad**, que es el tercer lenguaje del canal tras Node y PHP | 2 |
| [albertolozada/deforestation-hotspots-colombia](https://github.com/albertolozada/deforestation-hotspots-colombia) | **MIT** (1.077 B `354ff1fc4c2a`) | Dónde se agrupa la deforestación en la Amazonía y el Chocó colombianos: **I de Moran y Gi\* de Getis-Ord vía `gis-mcp`**, y un mapa de riesgo estilo VT0007/VM0048 | 0 |
| [Keremozdemirra/eudr-scope-mcp](https://github.com/Keremozdemirra/eudr-scope-mcp) | **MIT** (1.071 B `ef2479910217`) | ⚠️ **TABULADO CON MARCA.** El ámbito y las fechas del EUDR como servidor MCP y CLI: **Anexo I por código CN, fechas de aplicación, riesgo de país, con fuentes legales**. Es exactamente la pieza que el plano necesita — **y su dueño da 37 repos con 13 creados el mismo 2026-09-28, 12 el 2026-08-19 y 6 el 2026-08-11, en banda de tamaño 23-33 KB**: el detector de granjas dispara en las tres propiedades de método. **Úsese como referencia, no como dependencia, hasta inspeccionar el código** | 0 |
| [CaioEstrella/desmatamento-amazonia](https://github.com/CaioEstrella/desmatamento-amazonia) | ⚠️ **SIN LICENCIA** en los 17 nombres | Predictor de riesgo de deforestación para la Amazonía Legal brasileña: LightGBM + Optuna, autocorrelación espacial (I de Moran), *clustering* HDBSCAN, explicabilidad SHAP, sobre INPE/PRODES, IBGE, ICMBio e IBAMA vía `mcp-brasil`. **Metodológicamente el más completo del lado productor y no se puede usar** | 1 |

### Lo que NO existe, medido y dicho como cero

- **La capa agéntica del plano está prácticamente vacía, y los pares lo dicen:** `EUDR agent LLM` **1 / 0** · `mcp EUDR` **6 / 0** · `EUDR MCP server` **4 / 0** · `supply chain traceability agent LLM` **1 / 0** · `deforestation AI agent` **11 / 0** · `forest monitoring AI agent` **26 / 0**. **Seis pares, seis ceros por encima de 10 ★.**
- ⛔ **DOS FILAS NO TABULADAS, Y EL MOTIVO ES EL HALLAZGO DEL PASE:** `Beckybams/Illegal-Logging-Detection-with-Drones` (**33 ★**) y `Beckybams/Deforestation-Detection-with-Satellite-Data` (**25 ★**) son **las dos ÚNICAS respuestas por encima de 10 ★ del par `deforestation monitoring machine learning` (34 / 2) — y las dos son celdas de granja**: el dueño tiene **57 repos**, **50 creados exactamente el 2025-05-26**, tamaños de **3 a 29 KB**, **ninguno con fichero de licencia**, y **todos entre 35 y 54 ★**. Véase **T83**: aquí el filtro `stars:>=10` **selecciona a favor de la granja y en contra del trabajo real**.
- **Ningún agente del plano toca el `asset-registry` de AgStack** (10 ★, **sin licencia**), que es el registro que acuña el identificador persistente de un polígono y por tanto la única defensa posible contra la doble declaración de la misma parcela (Receta 105). **La pieza existe, es la correcta, y no tiene concesión.**

## Cuadragesimoprimer pase, 2026-12-06 — **el límite del ajuste en frontera por carbono: OCHO filas reales con concesión acreditada, y el acrónimo del reglamento es un módulo canónico de visión por computador que se come 1.968 resultados**

**El plano:** el **Mecanismo de Ajuste en Frontera por Carbono** (CBAM, Reglamento (UE) 2023/956) — quién está obligado, qué artefacto tiene que presentar, en qué sistema, con qué credencial, y qué se puede programar de todo eso. **Régimen definitivo en vigor desde el 1-01-2026.** Distinto del pase 40 (declaración de deforestación: deber DOCUMENTAL sin precio) y del 36 (impuesto mínimo global: deber FISCAL sobre el beneficio): **CBAM es el primer plano de esta KB en que el artefacto regulado lleva un PRECIO POR TONELADA pegado.**

### El censo de virginidad, hecho ANTES de buscar nada en la web

**`grep -rwF` (nunca `-i`) sobre los 30.003 líneas de los 8 ficheros seguidos. CERO ABSOLUTO en quince anclas:** `CBAM` **0** · `2023/956` **0** · `carbon border` **0** · `embedded emissions` **0** · `emisiones implícitas` **0** · `ajuste en frontera` **0** · `CBAM Registry` **0** · `declarante autorizado` **0** · `authorised declarant` **0** · `2025/486` **0** · `default values` **0** · `valores por defecto` **0** · `CBAM certificate` **0** · `certificados CBAM` **0** · `frontera por carbono` **0**. Y el vocabulario adyacente también: `ETS` **0** · `EU ETS` **0** · `emissions` **0** · `Scope 3` **0** · `GHG Protocol` **0** · `tCO2e` **0** · `free allocation` **0** · `asignación gratuita` **0** · `HS code` **0** · `CN code` **0** · `código NC` **0** · `TARIC` **0** · `AEO` **0**.

**Y lo que NO era virgen, atribuido leyendo la línea en vez de revenderlo:** `carbon` **KB:42** — y los 42 son (a) software verde de la nube (`cloud-carbon-footprint`, `carbon-aware-sdk`, pases ~16), (b) **una colisión de NOMBRE: `crbnos/carbon`, que es un ERP** (pase 37, arrendamientos), y (c) `forest-carbon-mcp` del pase 40. **Ninguno es carbono regulatorio de frontera.** `EORI` **3**, `customs` **2**, `aduana` **1** son del pase 40 (EUDR, código C716) — **la adyacencia aduanera es real y la declaro en vez de disimularla: CBAM y EUDR comparten el despacho y no comparten el artefacto.**

🆕 ***!!! Y UN DEFECTO DEL PROPIO INSTRUMENTO DE CENSO, NUEVO, QUE AFECTA A TODAS LAS INDUSTRIAS DE ESTA FLOTA: EL COMPUESTO CON GUION ES INVISIBLE A UNA CONSULTA DE FRASE CON ESPACIO.*** `grep -rwF 'carbon accounting'` devuelve **0** en esta KB mientras `carbon-accounting` devuelve **3**; `grep -rwF 'carbon aware'` devuelve **0** mientras `carbon-aware` devuelve **11**. **Catorce apariciones reales declaradas inexistentes por el instrumento, en dos compuestos, y los dos habrían sido «cero limpio» en un censo de virginidad.** ⇒ **REGLA: toda ancla de dos palabras se censa como `grep -rEi '<a>[ -]<b>'`, o se censan las DOS grafías. El plural ya estaba en la lista desde `T182` de `energy`; el GUION no estaba.** Véase **T93**.

### Las ocho filas reales

| Agente / herramienta | Licencia (leída por bytes el 2026-12-06) | ★ | Lado del deber | Qué hace |
|---|---|---|---|---|
| [kaimeter/kaimeter](https://github.com/kaimeter/kaimeter) | **Apache-2.0** 11.343 B `5f8fde5f1552` (`APPENDIX=1`, **−14 B = 1 edición**) | **6** | **OBLIGADO** | Registro por envío, vigilancia de masa contra los **50 t**, emisiones implícitas real-o-defecto con recargos. Rust, 1.192 KB, push 2026-09-29 |
| [greencalculus/greencalculus-calculator-demo](https://github.com/greencalculus/greencalculus-calculator-demo) | **MIT** 1.070 B `187aa8962b05` | **13** | obligado (demo) | Calculadoras sin dependencias en navegador; emisiones implícitas y pasivo de certificados sobre las 6 mercancías. **Demo comercial de un proveedor** |
| [jndunlap/cbam-api](https://github.com/jndunlap/cbam-api) | **MIT** 1.071 B `b8b907273523` | 2 | obligado | **38.212 KB de Go sobre el modelo de datos CBAM — y SIN README** (5 variantes a 404, `LICENSE` a 200: la ruta resuelve). Push 2025-11-24 |
| [maxjvjohansson/carbon-border-tool](https://github.com/maxjvjohansson/carbon-border-tool) | **MIT** 1.070 B `021c81c49e33` | 0 | obligado | Panel de exposición CBAM, prototipo |
| [DanceNitra/cbam-agent](https://github.com/DanceNitra/cbam-agent) | **MIT** 1.067 B `f2c001dc594a` | 0 | obligado | CLI del informe **trimestral** (artefacto superado) |
| [heyramzi/cbam-data-plugin](https://github.com/heyramzi/cbam-data-plugin) | **MIT** 1.071 B `28de605ac175` | 0 | obligado | Alcance CBAM y códigos de importación como **plugin de Claude Code** |
| [StanzaAPI/cbam-test-data](https://github.com/StanzaAPI/cbam-test-data) | **CC0-1.0** 7.088 B `897defc5cb80` | 0 | neutro | Filas sintéticas (id de declaración, código NC, cantidad, emisiones implícitas, país). **Dato, no software** |
| [ilhanselahattin/stochastic-cbam-engine](https://github.com/ilhanselahattin/stochastic-cbam-engine) | **AGPL-3.0** 34.523 B `8486a10c4393` | 0 | **analista** | MRIO estocástico: estima el impacto. Push 2026-11-29 |

**Para construir comercialmente sobre ellas quedan SEIS** (las cinco MIT enteras + la Apache-2.0). La AGPL-3.0 no entra; la CC0 es dato.

### El límite, y es el hallazgo del pase

- **DOCE de los 35 repositorios del plano son papers de economía, tesis o paquetes de replicación** — `CBAM-Trade-Costs` (el **mismo** paper en DOS cuentas: `yash-k21` 17.934 KB y `shagun-khetan` 17.903 KB), `lucasardo/cbam-thesis`, `Leauniversity/cbam-trade-effects`, `crmrphilipp/Bachelor-Thesis-ECB-Upload`, `PhMRichter/BCA-Shifting`, `lorenzo-vlima/cbam-trade-impact-model`, `nightraven4545/cbam-india`, `jask89738/Just-Carbon-Path-India-CBAM-Vulnerability-ETS-Revenue-Recycling-Simulator`, `bongekalushaba27-maker/South-Africa-EU-CBAM-Research`, `sweetselina-commits/…-appendix` y el motor MRIO. **Y por BYTES dominan: 54.428 KB de los 35 repos.** ⇒ **El código abierto de este plano mide el DAÑO del deber, no lo cumple. Véase T87.**
- ⚠️ **Mi clasificador por palabras clave se equivocó en 3 de 35 y lo corregí leyendo las descripciones una a una** (`cbam-api` entró por «Data Model», `carbon-border-tax-calc` por «impact calculator»). **No se clasifique un plano con un `grep` sobre descripciones.**
- **Los dos repositorios NO académicos más grandes del plano tampoco sirven:** `jndunlap/cbam-api` (38.212 KB) no tiene documentación alguna, y `KC2016/esg_barcelona` (13.040 KB) es un canal de ACV de edificios, **no es CBAM**.
- **La capa agéntica del canal obligatorio es CERO en seis pares** (`mcp CBAM` 17/0, `CBAM MCP server` 11/0, `CBAM agent LLM` 2/0, `CBAM declaration` 4/0, `CBAM registry` 3/0, `authorised CBAM declarant` 0/0) y la razón es técnica: **no hay API sistema-a-sistema publicada y la autenticación es UUM&DS.**
- ⛔ **`stars:>=10` falla aquí por una vía NUEVA respecto de `T83`.** En el pase 40 el filtro seleccionaba **a favor de la granja**; aquí selecciona **a favor de la colisión**: devuelve **64 repositorios y cero del plano**. ⇒ **Dos pases consecutivos, dos mecanismos distintos, misma conclusión: el segundo número del par no se interpreta sin LEER LOS NOMBRES.**

## Cuadragesimosegundo pase, 2026-12-07 — **la capa agéntica del pasaporte digital de producto: NUEVE filas reales, el techo del plano es 2★, y la fila mejor puntuada está bajo una licencia de CONTENIDO sobre código**

**Plano:** el **pasaporte digital de producto (DPP)** del **Reglamento (UE) 2024/1781 (ESPR)** y del **Reglamento de baterías (UE) 2023/1542**. Elegido tras censo ancla sobre esta KB, y **el censo rechazó antes dos planos**: `Peppol` **47** (con límite de palabra) ⇒ la facturación electrónica ya está trabajada; `eIDAS` **11** / `EUDI` **8** / `SD-JWT` **10** ⇒ la cartera de identidad ya está trabajada. El plano elegido salió **virgen en todas sus anclas sustantivas**: `digital product passport` **0** · `ESPR` **0** · `2024/1781` **0** · `Tractus-X` **0** · `Catena-X` **0** · `battery passport` **0** · `2023/1542` **0** · `Asset Administration Shell` **0** · `GS1 Digital Link` **0** · `UNTP` **0** · `CIRPASS` **0** · `data carrier` **0** · `ecodesign` **0**.

⚠️ **Y la única ancla que NO dio cero era un homónimo: `DPP` daba 4, y las cuatro son `DPP/AMWA` = *Digital Production Partnership*, el organismo de estándares de BROADCAST que esta KB citó en el plano de medios.** Atribuidas una por una antes de declarar el plano virgen. **Séptima confirmación de `1075-R4`: nunca por subcadena, y nunca sin atribuir.**

**Las NUEVE filas son todo lo que existe, no una selección.** `digital product passport agent LLM` → **0 repositorios en el mundo**. `product passport MCP` → **6**. `"digital product passport" agent` → **12**. De esas 18 celdas, nueve son artefactos reales del plano y las demás son ruido (un MCP de *N-able Passportal*, un generador de documentos GOST ruso, un ledger de auditoría de agentes). **Techo del plano: 2★.** Todas las direcciones verificadas por `repo:owner/name` (**9/9**) y todos los cuerpos de licencia leídos byte a byte con `sha256`.

| Agente / artefacto | Licencia (cuerpo leído) | ★ | Último push | Qué hace, y qué capa del deber toca |
|---|---|---|---|---|
| [`malinoto/tracepass-mcp-server`](https://github.com/malinoto/tracepass-mcp-server) | **MIT** (`LICENSE` **1.070 B** / `caaca38ddee6`) | **1** | 2026-12-01 | **El único servidor MCP del deber que existe.** Expone TracePass, un DPP comercial de la UE, a un agente. Es la pieza más cercana a «agente del pasaporte» del mundo y tiene **una** estrella. |
| [`halleluiaman-ux/reecopedia-mcp`](https://github.com/halleluiaman-ux/reecopedia-mcp) | **MIT** (`LICENSE` **1.080 B** / `4bc09f1134d7`) | 0 | 2026-12-06 | MCP remoto sobre normativa textil de sostenibilidad de la UE (ESPR y adyacentes). **Capa de NORMA, no de pasaporte**: responde sobre el deber, no lo cumple. |
| [`family-labs/agent-dpp-verification-study`](https://github.com/family-labs/agent-dpp-verification-study) | **Apache-2.0** (`LICENSE` **11.048 B** / `7cfd738c53d6`) | 0 | 2026-11-16 | Estudios **pre-registrados** de cómo los modelos leen, usan y **comprueban** un DPP. No es un agente: es la evaluación del agente, y es lo único con método declarado del plano. |
| [`genkidesu7/agentic-star-manufacturing-digital-product-passport-evidence-reconciliation-agent`](https://github.com/genkidesu7/agentic-star-manufacturing-digital-product-passport-evidence-reconciliation-agent) | **MIT** (`LICENSE` **1.071 B** / `e74683d915ae`) | 0 | 2026-09-23 | Reconcilia la evidencia del fabricante (BOM, declaraciones de material de proveedor) contra el pasaporte. **Es exactamente el hueco de Globant descrito en la Receta 113**, escrito por una cuenta de un repositorio. |
| [`veribl-inc/skills`](https://github.com/veribl-inc/skills) | **MIT** (`LICENSE` **1.063 B** / `bab0e4725c83`) | 0 | 2026-11-07 | *Agent skills* que convierten manuales de producto en páginas QR de producto. **Capa de PORTADOR (QR), no de dato regulado.** |
| [`quantitychars/passportAI`](https://github.com/quantitychars/passportAI) | 🔴 **CC-BY-4.0** (`LICENSE` **18.656 B** / `9e5f1b3c610b`) | **2** | 2026-06-06 | Generador automático de DPP bajo el marco ESPR. **Es la fila MEJOR PUNTUADA del plano y lleva una licencia de CONTENIDO sobre CÓDIGO** ⇒ `1075-R1`, cuarta aparición en esta flota. Un escáner la registra como «con licencia» y la build pasa. |
| [`ostheimer/qr3-skills`](https://github.com/ostheimer/qr3-skills) | 🔴 **SIN FICHERO DE LICENCIA** (0/10 sondas) | 0 | 2026-11-17 | *Agent skills* portables de `qr3.app` para códigos QR e integración con el DPP de la UE. Capa de portador. |
| [`EcoCitizenz-Ltd/eczid-child-passport-examples`](https://github.com/EcoCitizenz-Ltd/eczid-child-passport-examples) | 🔴 **SIN FICHERO DE LICENCIA** (0/10 sondas) | 0 | 2026-11-07 | Ejemplos de enlazado de APIs, agentes, dispositivos y productos a un «pasaporte hijo». **Es el único artefacto del plano que modela la JERARQUÍA de pasaportes** (producto → componente). |
| [`sentiviuminfo-png/ImmutableLedger`](https://github.com/sentiviuminfo-png/ImmutableLedger) | ⚠️ **NOASSERTION** — identificar la familia NO basta, hay que leer el cuerpo | **2** | 2026-12-06 | Rastros de auditoría a prueba de manipulación para agentes. Creado **2026-12-04**: tres días de vida. Adyacente, no del plano. |

⇒ ***!!! LO QUE DICEN LAS NUEVE FILAS JUNTAS, Y ES LA LECTURA QUE HAY QUE LLEVAR A UNA REUNIÓN: NO EXISTE NI UN SOLO AGENTE QUE PRODUZCA EL ARTEFACTO QUE LA LEY PIDE. Hay un MCP que CONSULTA un DPP comercial (1★), un MCP que CONSULTA la norma (0★), un estudio de cómo los modelos LEEN pasaportes (0★), dos capas de QR y un generador con licencia de contenido. El deber se aplica a baterías el 18-02-2027 —en catorce meses— y la oferta agéntica del mundo entero suma CINCO ESTRELLAS !!!***

🟢 **Y la fila que vale una propuesta es la cuarta.** `...evidence-reconciliation-agent` hace lo único que un cliente no puede comprar: **cotejar la evidencia del proveedor contra el pasaporte antes de publicarlo.** Está MIT, tiene 0★ y una cuenta de un repositorio. **Es un punto de partida, no un proveedor** — y la Receta 113 lo cablea.

## Puerta 17 — la capa agéntica de la REVOCACIÓN (pase 43, 2026-12-07) — **la KB tenía 1.161 repos y CERO menciones de `session-revoked`: el plano que REVOCA el acceso estaba entero sin censar, y el único agente del mundo que expone `revokeAccess` tiene 0★**

**El censo que abre el plano, término a término sobre esta propia KB (`grep -ri -o`, 2026-12-07).** La KB había agotado el lado que **CONCEDE** el acceso y no había tocado nunca el lado que lo **QUITA**:

| Lado | Término | Menciones previas |
|---|---|---|
| Concede (saturado) | `SCIM` | **106** |
| Concede (saturado) | `entitlement` | **68** |
| Concede | `lifecycle` · `offboard` · `workload identity` | 17 · 11 · 8 |
| **Revoca** | `deprovision` · `access review` · `recertification` | **0 · 0 · 0** |
| **Revoca** | `CAEP` · `shared signals` · `continuous access` | **0 · 0 · 0** |
| **Revoca** | `token revocation` · `RFC 7009` · `RFC 7644` | **0 · 0 · 0** |
| **Revoca** | `session termination` · `back-channel logout` · `orphan account` | **0 · 0 · 0** |
| **Revoca** | `identity governance` · `joiner mover leaver` | **0 · 0** |

⚠️ **Y los tres únicos no-nulos son ARTEFACTOS DE SUBCADENA, verificados uno por uno antes de declararlos** (`T112`, nueva): `IGA` **709** es `obligación`/`obligado`/`obligation`/`obligatorio`/`investigación` · `SSF` **31** es `ossf` (15), `successfully` (6), `openssf` (6), `successfactors` (3) · `RISC` **4** es `asteriscos`. **Cero significado de identity-governance, cero de Shared Signals, cero del perfil RISC.** ⇒ **El plano es virgen al 100 %: las 20 sondas dan cero tras corregir artefactos.**

### La Puerta 17, dicha en una línea

> **¿El artefacto cambia el ESTADO en el directorio, o PROPAGA la revocación a credenciales YA EMITIDAS?**
> SCIM (RFC 7644) es **estado**: un `PATCH active:false` le dice al IdP que el humano se fue. **No mata un token vivo ni una sesión de agente en vuelo.** CAEP 1.0 es **señal**: `session-revoked` es la única forma estándar y legible por máquina de decirle «para ya» a cada *relying party*.

**Y de ahí sale el argumento comercial del plano, que es lo que ninguna de las 1.161 filas anteriores cubría:** un agente corre con credenciales que le concedió su dueño. Cuando el dueño se va, la capa saturada de aprovisionamiento desactiva al **humano**. **Nada de esa capa desactiva al AGENTE.**

### Los 8 tipos de evento CAEP 1.0, leídos del texto primario

Leídos de `openid/sharedsignals` → `CAEP_1.0/openid-caep-1_0.md` (metadato `date: 2025-08-29`), con URI exacta:

`session-revoked` · `token-claims-change` · `credential-change` · `assurance-level-change` · `device-compliance-change` · `session-established` · `session-presented` · `risk-level-change`
— todas bajo `https://schemas.openid.net/secevent/caep/event-type/`.

⚠️ **El documento NO lleva línea explícita de estado final.** Su sección *Notices* cubre a la vez «this Implementers Draft, Final Specification, or Final Specification Incorporating Errata Corrections» **sin decir cuál es**. La aprobación como *OpenID Final Specification* el **2025-09-02** que se repite por toda la web es **fuente secundaria, no verificada contra el primario en este pase.**

### Las filas reales de la capa agéntica (verificadas por `WebFetch` el 2026-12-07)

| Agente / pieza | Repo | Licencia (leída del sidebar) | ★ | Último push | Qué hace en la Puerta 17 |
|---|---|---|---|---|---|
| **caep.dev** | [`SGNL-ai/caep.dev`](https://github.com/SGNL-ai/caep.dev) | **MIT** | 19 | 2026-07-27 | Receptor SSF en Go. **El techo de estrellas de todo el plano, y son 19.** |
| **easyssf-java** | [`easyssf/easyssf-java`](https://github.com/easyssf/easyssf-java) | **Apache-2.0** | 14 | **2026-12-07** | Receptor JVM: verifica SETs, de-duplica por `jti`, PUSH y POLL, y trae **reacciones hechas de revocación de token y terminación de sesión** |
| **secevent-js** | [`SGNL-ai/secevent-js`](https://github.com/SGNL-ai/secevent-js) | **MIT** | 0 | **2026-12-07** | SET (RFC 8417) con soporte CAEP/SSF en TS |
| **set-transmitter-js** | [`SGNL-ai/set-transmitter-js`](https://github.com/SGNL-ai/set-transmitter-js) | **MIT** | 1 | 2026-08-17 | Lado **emisor**: transporte HTTP de SETs, **cero dependencias** |
| **sharedsignals (ref. impl.)** | [`nevzatcirak/sharedsignals`](https://github.com/nevzatcirak/sharedsignals) | **Apache-2.0** | 4 | — | **Implementación de referencia de TRANSMISOR**, CAEP 1.0 + RISC 1.0 |
| **iam-mcp-server** | [`bernacamargo/iam-mcp-server`](https://github.com/bernacamargo/iam-mcp-server) | **MIT** | **0** | — | **El único MCP del mundo que expone `revokeAccess`**: «Remove an access profile the user currently holds» |
| **granted** | [`fwdcloudsec/granted`](https://github.com/fwdcloudsec/granted) | **MIT** | 1.8k | — | Revocación **por caducidad**: credenciales AWS de vida corta en vez de permanentes |

**Siete filas reales. Lo digo sin rellenar: son siete, no diez.** El techo del plano nativo (SSF/CAEP) es **19★**; `granted` sólo llega a 1.8k porque resuelve el problema **por el otro lado** (no revoca, caduca).

🔴 **La fila que vale la propuesta y que da vergüenza enseñar:** `bernacamargo/iam-mcp-server` tiene **0★, 0 forks, 0 watchers**. Su nota de diseño dice que «revocations require existing grants» y lanza error ante un «revoke of unheld profile» — es decir, **modela la invariante correcta** — pero su propio README pone las escrituras (`request/revoke` con validación de política y *audit log*) en el **hito M2, todavía no hecho**. ⇒ **En el mundo no existe hoy un agente de revocación en producción. Es hueco de mercado, no hueco de búsqueda.**

🔴 **Trampas de licencia del plano, las cuatro verificadas por sidebar:**
- [`openid/sharedsignals`](https://github.com/openid/sharedsignals) (82★) y [`openid/authzen`](https://github.com/openid/authzen) (176★) **NO TIENEN FICHERO DE LICENCIA** — el listado de raíz de `sharedsignals` no trae `LICENSE`, `NOTICE` ni `COPYING`. Son repos de **especificación** bajo IPR de la OpenID Foundation: **se implementan, no se copian**. Un escáner de SBOM los marcará «sin licencia» y con razón.
- [`gravitational/teleport`](https://github.com/gravitational/teleport) (21.2k★) es **AGPL-3.0**; sólo el módulo `/api` es Apache-2.0. **Fuera del conjunto MIT/Apache/BSD sobre el que Globant construye.**
- [`nccgroup/PMapper`](https://github.com/nccgroup/PMapper) (1.6k★) es **AGPL-3.0**. Misma puerta, mismo veredicto.
- [`pomerium/pomerium`](https://github.com/pomerium/pomerium) (5.1k★): el **código** es Apache-2.0, pero las **builds oficiales** (binarios, paquetes, imágenes) van bajo una **«modified Apache 2.0 license»**. ⇒ **Compila desde fuente o estás en otra licencia que la que creías.**

⚠️ **Lo que NO pude verificar en este pase, dicho para que el siguiente no lo dé por bueno:** `mjovanc/sigshare` (Rust) aparece en la búsqueda como «under active development, not production-ready» — **no leí su sidebar ni su licencia**. Y el texto de **RFC 9967 (SCIM Events)**, que el README de `easyssf-java` nombra como la base de sus eventos `activate`/`deactivate`/`delete`, **no se pudo leer: `rfc-editor.org` está fuera de los dominios de red permitidos de esta sesión** (igual que `openid.net`). Ambas cosas quedan como puertas abiertas del pase 44.

## Puerta 18 — la capa agéntica del DEBER QUE OBLIGA AL PRODUCTOR DEL SOFTWARE (pase 44, 2026-12-07) — **la capa abierta cubre TODA FUNCIÓN que la norma especifique y NINGÚN ESTADO que la norma confiera: 2.859 repos en la capa del FORMATO contra 3 en la capa de la ACREDITACIÓN, y los tres se limitan a REGISTRAR, CONSUMIR o SIMULAR un estatuto que no son**

**Plano:** el deber de facturación **cuyo destinatario es el PRODUCTOR DEL SOFTWARE, no el contribuyente** — VERI\*FACTU (ES), TicketBAI (ES/PV), KassenSichV·TSE (DE), RKSV (AT), Plateforme Agréée ex-PDP (FR), PAC (MX), NT 2025.002·cClassTrib (BR), SST Certified Service Provider (US). **No es facturación electrónica**, que esta KB ya trabajó y rechazó por censo en el pase 42 (`Peppol` 47): aquí el objeto regulado es **el programa**, y en varias jurisdicciones **el sujeto obligado es quien lo escribe**.

Virgen por censo **atribuido uno a uno** sobre esta KB: `1007/2023` **0** · `HAC/1177/2024` **0** · `TicketBAI` **0** · `GoBD` **0** · `NF525` **0** · `NF203` **0** · `declaración responsable` **0** · `KassenSichV` **0** · `fiscalización` **0** · `cash register` **0** · `registro de facturación` **0** · `ECCN` **0**. ⚠️ **Y los tres no-nulos eran todos artefactos, atribuidos antes de declarar el plano virgen:** `Verifactu` **3** = DOS de ellos son *declaraciones de censo cero de pases anteriores* (`agents/trending.md:1234`, `repos/foundations.md:2205`, ambas listándolo como hueco) y **la tercera es UNA fila de tabla en `intel/market.md:2247` con fechas `2027-01-01`/`2027-07-01` y la marca «⚠️ unsettled»** — es decir, la KB sabía que no lo sabía; `SII` **2** = **el Servicio de Impuestos Internos de CHILE**, no el Suministro Inmediato de Información español; `TSE` **1** = **el Tribunal Superior Eleitoral de BRASIL**, no la Technische Sicherheitseinrichtung alemana. **Octava confirmación de `1075-R4`, y la primera con DOS homónimos en el mismo censo.**

### El hallazgo que estructura el plano, y se midió antes de escribirlo

**La capa del FORMATO está llena en las cuatro regiones. La capa de la ACREDITACIÓN está vacía en todas, y vacía por la MISMA razón.**

| Capa | Censo medido (GitHub, 2026-12-07) |
|---|---|
| **FORMATO** — lo que la norma *especifica* | `CFDI` **1.552** · `Factur-X` **780** · `verifactu` **390** · `CFDI 4.0` **202** · `sped fiscal` **155** · `NFe nota fiscal eletronica` **137** · `IBS CBS reforma tributaria` **115** · `chorus pro` **101** · `timbrado CFDI` **67** · `ticketbai` **61** · `RKSV` **54** · `NFSe emissor nacional` **51** · `cClassTrib` **45** · `kassensichv` **22** · `fiskaltrust` **19** · `ATCUD` **11** · `NF525` **9** · `TR-03153` **3** |
| **ACREDITACIÓN** — lo que la norma *confiere* | `declaracion responsable software` **1** · `proveedor autorizado certificacion` **1** · `plateforme dematerialisation partenaire` **1** · `homologacion controlador fiscal` **0** · `software facturacion autorizado SII` **0** · `immatriculation DGFiP` **0** · `TSE Zertifizierung Kasse` **0** |

**Siete términos, cinco jurisdicciones, cinco mecanismos legales distintos — y TRES repositorios en el mundo.** El cociente contra los cuatro censos de formato mayores (1.552 + 780 + 390 + 137 = 2.859) es **953×**.

★★★ **Y lo decisivo no es el número, es la ATRIBUCIÓN de los tres: ninguno ES una acreditación.**

- [`xkproject/HistoricoDeclaracionesResponsables`](https://github.com/xkproject/HistoricoDeclaracionesResponsables) — 0★, **SIN FICHERO DE LICENCIA** (probado `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE` en `main`; GitHub informa `NONE`). Es el **histórico** de las declaraciones responsables de UN fabricante (PCCOM). ⇒ **REGISTRA** el estatuto.
- [`Kinedu/cfdi-pac`](https://github.com/Kinedu/cfdi-pac) — 13★, **MIT** (`master/LICENSE` **1.068 B** / `64935205162f`). Librería para timbrar un CFDI **a través de** un PAC. ⇒ **CONSUME** el estatuto de un tercero.
- [`Tevasoft/pa-connect`](https://github.com/Tevasoft/pa-connect) — 1★, **MIT** (`main/LICENSE` **1.065 B** / `4d6b722e31fa`). **Mock local** de una Plateforme de Dématérialisation Partenaire para pruebas. ⇒ **SIMULA** el estatuto.

🟢 **PUERTA 18, Y ES LA FORMULACIÓN QUE HAY QUE HEREDAR: el código abierto implementa cualquier FUNCIÓN que la norma especifique y no puede sostener ningún ESTADO que la norma confiera. La frontera de la capa abierta no es la licencia (Puerta 14), ni el consentimiento (Puerta 15), ni la revocación (Puerta 17): es si lo que la ley exige es algo que un repositorio puede SER.** Un estatuto no se bifurca. Sólo se registra, se invoca o se finge — y el censo devuelve exactamente esas tres cosas, una por jurisdicción, sin que nadie las coordinara.

### Las filas — QUINCE reales, y son todo lo que hay en la capa agéntica del plano

`verifactu agent LLM` → **0 repositorios en el mundo**. `kassensichv MCP` → **0**. `verifactu MCP` → 18 (de los que **4 son colisiones**: `GeiserX/awesome-spain` 375★ es una lista, `dentalpin/dentalpin` 146★ es software dental, y dos son catálogos genéricos de MCP español). `ticketbai MCP` → 3. `fiscalization MCP server` → 24. Existencia de las 15 verificada con `repo:owner/name` (**15/15**); cuerpos de licencia leídos byte a byte por `raw.githubusercontent.com` con `sha256`.

| Agente / artefacto | Licencia (cuerpo leído) | ★ | Último push | Región | Qué hace, y qué capa del deber toca |
|---|---|---|---|---|---|
| [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) | **MIT** (`LICENSE` **1.065 B** / `dc026e9fafdb`) | **278** | 2026-11-13 | LATAM | ★★★ **El artefacto agéntico MÁS GRANDE del plano, y es LATAM.** Servidores MCP de comercio latinoamericano: Pix, NF-e, banca, fiscal. **18,5× el techo de EMEA.** |
| [`Frihet-io/frihet-mcp`](https://github.com/Frihet-io/frihet-mcp) | **MIT** (`LICENSE` **1.063 B** / `4114205a864b`) | 15 | **2026-12-07** | EMEA | **Techo de EMEA, y empujado EL DÍA DE ESTE PASE.** MCP oficial de Frihet ERP: 156 operaciones de facturación, impuestos y factura electrónica. |
| [`Kinedu/cfdi-pac`](https://github.com/Kinedu/cfdi-pac) | **MIT** (`LICENSE` **1.068 B** / `64935205162f`) | 13 | — | LATAM | Timbra un CFDI **a través de** un PAC. **CONSUME el estatuto**: uno de los tres repos de la capa de acreditación. |
| [`cmendezs/mcp-facturacion-electronica-es`](https://github.com/cmendezs/mcp-facturacion-electronica-es) | **Apache-2.0** (`LICENSE` **11.338 B** / `61830d422a1d`) ⚠️ **NO canónico: 19 B por debajo de los 11.357** | 3 | 2026-11-21 | EMEA | MCP de facturación electrónica española. El único Apache de la capa agéntica y su cuerpo **no** es el canónico. |
| [`B2Brouter/b2brouter-mcp`](https://github.com/B2Brouter/b2brouter-mcp) | **SIN LICENCIA** (GitHub `NONE`) | 2 | 2026-12-03 | EMEA | MCP remoto oficial de B2Brouter, **OAuth de sólo lectura** sobre la cuenta de factura electrónica. Un producto comercial abriendo una ventana de lectura, no una implementación del deber. |
| [`ldiazcuadrado/verifactu-python`](https://github.com/ldiazcuadrado/verifactu-python) | **MIT** (`LICENSE` **1.076 B** / `9cf34a4f1dea`) | 1 | 2026-10-16 | EMEA | Huella (encadenado), XML validado contra el XSD oficial de la AEAT, código QR. **Exactamente la capa FUNCIÓN, y es permisiva.** |
| [`rodrigo-do-carmo/mcp-nota-fiscal`](https://github.com/rodrigo-do-carmo/mcp-nota-fiscal) | **SIN FICHERO DE LICENCIA** (GitHub `NONE`) | 1 | 2026-03-26 | LATAM | MCP de NF-e/NFC-e/NFS-e brasileñas **vía la API comercial Nuvem Fiscal**. Depende de un tercero de pago para tocar el deber. |
| [`Gerar12/mcp-el-salvador-dte`](https://github.com/Gerar12/mcp-el-salvador-dte) | **MIT** (`LICENSE` **1.071 B** / `bd1835111700`) | 1 | 2026-07-08 | LATAM | DTE de El Salvador (IVA, tipos de DTE, DUI, NIT). **La única pieza de un país centroamericano en todo el plano.** |
| [`jinny-han/mcp-korea-fiscal`](https://github.com/jinny-han/mcp-korea-fiscal) | **MIT** (`LICENSE` **1.067 B** / `27b62f6336a7`) | 1 | 2026-05-06 | **APAC** | ⚠️ **LA ÚNICA FILA DE APAC DEL PLANO, y es de datos fiscales públicos coreanos — NO toca la acreditación de software.** Se escribe para que el hueco de APAC quede medido, no supuesto. |
| [`Tevasoft/pa-connect`](https://github.com/Tevasoft/pa-connect) | **MIT** (`LICENSE` **1.065 B** / `4d6b722e31fa`) | 1 | — | EMEA | Mock local de una PDP francesa. **SIMULA el estatuto**: el segundo de los tres repos de acreditación. |
| [`macward/arca-mcp`](https://github.com/macward/arca-mcp) | **MIT** (`LICENSE` **1.065 B** / `47693f3282ce`) | 0 | 2026-11-08 | LATAM | Operaciones fiscales ARCA/AFIP (Argentina), declarado «determinista, seguro, *agent-friendly*». |
| [`francodesystems/odoo-verifactu-mcp`](https://github.com/francodesystems/odoo-verifactu-mcp) | **MIT** (`LICENSE` **1.098 B** / `8ac95886a0b5`) | 0 | 2026-11-14 | EMEA | MCP de cumplimiento fiscal español **dentro de Odoo**: estado Veri\*Factu y SII. **El único puente agente↔ERP del plano** (ver `verticals/solutions.md`). |
| [`KmOnBeIbI31/verifactu-mcp`](https://github.com/KmOnBeIbI31/verifactu-mcp) | **MIT** (`LICENSE` **1.081 B** / `09f3ae519b85`) | 0 | 2026-05-20 | EMEA | MCP para integrar VeriFactu con Claude Code y Cursor. |
| [`ArceeDev/verifactu-mcp`](https://github.com/ArceeDev/verifactu-mcp) | 🔴 **Business Source License 1.1** (`LICENSE` **3.557 B** / `1be303723107`) — **NO es Apache, aunque su cuerpo diga «Apache License»** | 0 | 2026-11-15 | EMEA | Encadenado de facturas y SHA. **Uso en producción sólo con licencia KeyFlint de pago Y las llamadas MEDIDAS por la pasarela del licenciante.** Ver la **octava forma** abajo. |
| [`xkproject/HistoricoDeclaracionesResponsables`](https://github.com/xkproject/HistoricoDeclaracionesResponsables) | **SIN FICHERO DE LICENCIA** (GitHub `NONE`) | 0 | — | EMEA | Histórico de declaraciones responsables de un fabricante. **REGISTRA el estatuto**: el tercero de los tres. |

### 🔴 OCTAVA FORMA DE LA TAXONOMÍA DE LICENCIAS: **MIDE** (*METERS*) — y es indetectable por dos vías a la vez

`ArceeDev/verifactu-mcp` se publica bajo la **Business Source License 1.1** de MariaDB. Su *Additional Use Grant* permite uso en producción **(a) con una licencia KeyFlint válida obtenida del licenciante, con las llamadas a herramientas MEDIDAS A TRAVÉS DE LA PASARELA DEL LICENCIANTE; o (b) para uso personal, educativo, de investigación o evaluación.**

No prohíbe una actividad (**PROHÍBE**), no excluye una clase de usuario (**DESENCAJA**) y no fija un entero (**TOPA**): **condiciona el permiso a una DEPENDENCIA DE EJECUCIÓN de la infraestructura del licenciante.** La taxonomía queda en **OCHO formas: CONCEDE · APUNTA · COMPLEMENTA · PROHÍBE · NOMBRA · DESENCAJA · TOPA · MIDE.**

⛔ **Y aquí está el fallo nuevo, que es de método y no de este repo:** GitHub informa `NOASSERTION`, **y mi propio `grep` del cuerpo por familia de licencia devolvió «Apache License»** — porque **la BSL NOMBRA DENTRO DE SÍ MISMA la licencia permisiva en la que se convertirá en su *Change Date*.** 🟢 **`1078-R2`: NUNCA se identifica una licencia haciendo `grep` de una familia sobre el cuerpo. La BSL contiene «Apache», la MPL contiene «GPL» y un escáner por palabra clave clasifica al revés. Hay que leer los PARÁMETROS, no las menciones.** Novena forma de confirmar la regla de esta KB de que `NOASSERTION` obliga a leer, pero la primera en que **leer mal era peor que no leer**.

### Las otras lecturas de licencia de este pase, todas por `sha256`

- ★★★ **PRIMERA IDENTIDAD DE CUERPO DE LICENCIA ENTRE INDUSTRIAS DE TODA LA FLOTA.** [`emiliopm/verifactu`](https://github.com/emiliopm/verifactu) (15★) lleva Apache-2.0 de **11.357 B / `c71d239df917`** — **el MISMO hash que `GreenButtonAlliance/OpenESPI-GreenButton-Java` registrado en el pase 36 de `energy-kb`.** ⇒ El Apache canónico queda fijado con dos testigos en dos industrias: **11.357 B / `c71d239df917`**. Úsese como patrón de referencia.
- ★★ **TRES cuerpos MIT DISTINTOS de exactamente 1.065 B con TRES hashes distintos**: `codespar/mcp-dev-latam` `dc026e9fafdb` · `macward/arca-mcp` `47693f3282ce` · `Tevasoft/pa-connect` `4d6b722e31fa`. **La clase de colisión por longitud más poblada que ha registrado esta flota** (energy pase 36 llegó a dos en 1.081). ⇒ **Quinta confirmación de que la longitud en bytes es una CLASE y sólo `sha256` es una IDENTIDAD.** MIT leídos este pase, **18 longitudes distintas**: 1.047 `33c0793af8b5` · 1.056 `a5e6ddb3af78` · 1.063 `4114205a864b` · 1.064 `c72b11e254d9` · **1.065 (×3)** · 1.066 `abae7cb87036` · 1.067 `27b62f6336a7` · 1.068 `64935205162f` · 1.071 `bd1835111700` · 1.075 `fcf2d9ea9fc5` · 1.076 `9cf34a4f1dea` · 1.081 `09f3ae519b85` · 1.083 `b4b214b7cca8` · 1.098 `8ac95886a0b5` · 1.106 `9bc6e4034dc7` · 1.107 `2de043796d9f` · 1.111 `b98470879ec4` · 1.125 `f5c59094976d`.
- 🟢 **`1078-R3` — DOS FALSOS NEGATIVOS DE LICENCIA, Y LOS DOS ERAN MÍOS.** [`SAT-CFDI/python-satcfdi`](https://github.com/SAT-CFDI/python-satcfdi) (175★) aparecía como «sin fichero de licencia» y **tiene MIT en `license` EN MINÚSCULAS** (1.056 B / `a5e6ddb3af78`); [`Vorstieg/registrierkasse`](https://github.com/Vorstieg/registrierkasse) no respondía en `main` ni en `master` porque **su rama por defecto es `18.0`** (una versión de Odoo). ⇒ **Toda sonda de licencia prueba minúsculas Y lee `default_branch` del resultado de búsqueda. Asumir `main`/`master` fabrica huecos que no existen.**
- ★★ **BYTE-LENGTH-ES-UNA-CLASE, AHORA TAMBIÉN EN LA BANDA GPL — primera vez en esta KB.** Dos cuerpos **genuinamente GPL-3.0** con longitudes distintas: `Barnetik/tbai-php-lib` **35.149 B** `3972dc9744f6` y `garacil/verifactu` **33.587 B** `121ec2ad8885` — el segundo en `COPYING` y con la cabecera leída, *«GNU GENERAL PUBLIC LICENSE / Version 3, 29 June 2007»*. **No es un GPL-2 mal etiquetado: es v3 en dos longitudes.** Y AGPL-3.0 sí colisiona exacto: `mdiago/VeriFactu` y `invopop/gobl.es.verifactu`, **ambos 34.523 B / `8486a10c4393`**.
- 🟢 **`1078-R4` NUEVA LECTURA DEL EXCESO DE BYTES: por encima del canónico puede significar VENDORIZACIÓN, no anomalía de licencia.** [`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject) (507★) lleva **18.096 B** `ba98dd76bda1` donde el Apache canónico son 11.357 — y los **6.739 B de exceso son un bloque `EXTERNAL COMPONENTS` con los avisos BSD de los componentes que Apache PDFBox empotra.** El SPDX `Apache-2.0` es correcto; el fichero **no** es el cuerpo canónico. ⇒ **Un `LICENSE` más largo que su canónico es una señal de CADENA DE SUMINISTRO: dice que el proyecto empotra terceros. Mídase, no se descarte.**

⚠️ **Lo que NO pude verificar en este pase, dicho para que el pase 45 no lo dé por bueno:** no leí el cuerpo de licencia de `B2Brouter/b2brouter-mcp` ni de `rodrigo-do-carmo/mcp-nota-fiscal` (GitHub informa `NONE` y no hay fichero en las rutas probadas, pero **la ausencia se probó con 5 nombres × 2 ramas, no con 10 sondas**); y las poblaciones de 390 `verifactu`, 1.552 `CFDI` y 780 `Factur-X` **no se sondearon una a una** — sólo los 33 artefactos citados en este pase.

## Puerta 19 — la capa agéntica del DEBER CON RELOJ (pase 45, 2026-12-08) — **DIECINUEVE filas reales; el lado de la OBLIGACIÓN suma 4★ y el lado del CONTENIDO 14.270★, y el único repo del plano que trae una FECHA LÍMITE como dato de primera clase tiene DOS estrellas**

**La Puerta 19** es el deber de notificar un incidente o una vulnerabilidad explotada **dentro de un plazo contado en HORAS desde la CONSCIENCIA**. Lo que la distingue de las dieciocho anteriores: **el entregable no es un documento, es un documento CON UNA MARCA DE TIEMPO DEFENDIBLE.** Todo lo demás del expediente puede reconstruirse después; el instante en que la empresa se enteró, no.

**Existencia de las 19 filas verificada por `repo:owner/name` (19/19) y URL viva por `git ls-remote --exit-code … HEAD` (19/19), con 3/3 controles negativos frescos muertos.** Las licencias marcadas con bytes se leyeron del fichero, no del badge.

### 🅰 La capa que conoce la OBLIGACIÓN — SEIS repos, 4★ entre todos

| Agente | Repo | Licencia | ★ | Qué hace, y por qué importa aquí |
|---|---|---|---|---|
| CISA KEV + BOD | [cyanheads/cisa-cybersecurity-mcp-server](https://github.com/cyanheads/cisa-cybersecurity-mcp-server) | **Apache-2.0** (11.317 B / `7915fc5b0477`) | 2 | KEV de CISA **con los plazos de la BOD 26-04** y priorización SSVC. **El único del plano con una fecha límite como dato de primera clase.** |
| Linters de plazo | [jmshinhwa/rulestamp-mcp](https://github.com/jmshinhwa/rulestamp-mcp) | `NOASSERTION` (1.371 B / `e24e8baa0a2d`, 209 palabras) | 0 | «45 regulation-and-deadline linters» como servidores MCP. La categoría correcta, sin licencia limpia. |
| Linter del CRA | [skupriienko/cra-csaf-openvex-linter](https://github.com/skupriienko/cra-csaf-openvex-linter) | `NOASSERTION`, Apache-2.0 con operativas íntegras (10.477 B / `4f27514aec8c`) | 0 | Valida **CSAF 2.0 + OpenVEX 0.2.0 + CycloneDX contra el Reglamento (UE) 2024/2847**. Cero dependencias. |
| VEX de Red Hat | [crozzy/vex-mcp](https://github.com/crozzy/vex-mcp) | **sin fichero** (11 nombres, control a 200) | 1 | Explora datos VEX y CSAF de Red Hat por MCP. |
| Vigía de inventario | [xordej/invguard](https://github.com/xordej/invguard) | **sin fichero** (11 nombres, control a 200) | 1 | Vigilante autoalojado de vulnerabilidades del hardware y software propios. |
| Base de CVD | [JonasLundin/CVD-knowledge-base](https://github.com/JonasLundin/CVD-knowledge-base) | `NOASSERTION` | 0 | Divulgación coordinada, programa CVE, CSAF, VEX. |

### 🅱 La capa que conoce el CONTENIDO — y es donde está todo el mercado

| Agente | Repo | Licencia | ★ | Qué hace |
|---|---|---|---|---|
| Orquestador de pentest | [0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai) | MIT | 14.270 | **Citado sólo como TECHO DEL CENSO**; orquestación ofensiva, no se propone como base. |
| Escáner de agentes | [affaan-m/agentshield](https://github.com/affaan-m/agentshield) | MIT | 1.497 | Detecta vulnerabilidades en configuraciones de agentes. |
| MCP de Wazuh | [gensecaihq/Wazuh-MCP-Server](https://github.com/gensecaihq/Wazuh-MCP-Server) | **MIT** (1.086 B / `43fb83f537be`) | 291 | 55 herramientas sobre Wazuh SIEM: alertas, agentes, cumplimiento. |
| Caza de amenazas | [thomasxm/CrowdSentinels-AI-MCP](https://github.com/thomasxm/CrowdSentinels-AI-MCP) | GPL-3.0 | 205 | Orquestador MCP de caza y respuesta. Copyleft: condiciona la arquitectura. |
| Agente DFIR | [nebulae/trudi](https://github.com/nebulae/trudi) | **MIT** (1.073 B / `9b57a13889c8`) | 73 | DFIR autónomo sobre **SANS SIFT Workstation** como servidor MCP. |
| Agente de SOC | [M507/AI-SOC-Agent](https://github.com/M507/AI-SOC-Agent) | **MIT** (1.059 B / `e8569ae14c90`) | 57 | Agente de SOC + MCP; base de una presentación de Blackhat 2025. |
| VirusTotal oficial | [VirusTotal/virustotal-mcp](https://github.com/VirusTotal/virustotal-mcp) | **Apache-2.0** (11.358 B / `cfc7749b96f6`) | 49 | Servidor MCP **oficial** de VirusTotal. |
| MITRE Caldera | [mitre/mcp](https://github.com/mitre/mcp) | **Apache-2.0** (11.357 B / `c71d239df917`) | 46 | Plugin de Caldera que orquesta flujos LLM largos. |
| MCP de OpenCTI | [zxzinn/opencti-mcp](https://github.com/zxzinn/opencti-mcp) | MIT **por API; cuerpo NO leído** (sonda inválida, ver abajo) | 44 | Consulta inteligencia, indicadores e informes de OpenCTI. |
| MCP de SIEM | [Sbharadwaj05/sb-siem-mcp](https://github.com/Sbharadwaj05/sb-siem-mcp) | MIT | 14 | Conecta LLMs a Wazuh SIEM. |
| Taxonomía DFIR | [SiteQ8/LLM-DFIR](https://github.com/SiteQ8/LLM-DFIR) | MIT | 13 | Taxonomía de artefactos forenses, triaje y *playbooks* de respuesta. |
| Defender XDR | [MenkW/Defender-MCP](https://github.com/MenkW/Defender-MCP) | MIT | 12 | Incidentes, alertas y máquinas de Microsoft Defender XDR. |
| Respuesta en AWS | [sysdiglabs/aws-ireveal-mcp](https://github.com/sysdiglabs/aws-ireveal-mcp) | **Apache-2.0** | 18 | Respuesta a incidentes en AWS por MCP. |

### 🔢 El recuento que estructura el plano

| | Capa 🅰 (la obligación) | Capa 🅱 (el contenido) |
|---|---|---|
| Repos en el censo | **6** | **585** (`vulnerability MCP server`) |
| Suma de estrellas de los citados | **4★** | **>16.400★** |
| Techo | **2★** | **14.270★** |
| Permisivo en el techo | sí (Apache-2.0) | sí (MIT) |
| ¿Sabe qué día vence? | **uno de seis** | **ninguno** |

⇒ ***!!! **NINGUNO DE LOS TRECE AGENTES DE LA CAPA 🅱 SABE QUÉ DÍA VENCE NADA. SABEN ENCONTRAR, CORRELAR, TRIAR Y EXPLICAR — Y NO HAY UN SOLO CAMPO DE PLAZO EN TODA ESA POBLACIÓN. LA OFERTA ABIERTA DE ESTE PLANO ESTÁ COMPLETA EXACTAMENTE DONDE NO HAY OBLIGACIÓN Y VACÍA EXACTAMENTE DONDE SÍ LA HAY. Es la misma forma que `energy` 37 midió en el cociente del PUE (el denominador sobra, el numerador falta), y aparece aquí en una industria distinta y sobre una magnitud distinta — el TIEMPO.*** !!!***

### ⚠ Lo que no verifiqué de estas filas

- **`zxzinn/opencti-mcp`: licencia NO leída en bytes.** Mi sonda de 11 nombres sobre `main` falló **y el control `README.md` dio 404** ⇒ la rama por omisión no es `main` y **la sonda no prueba ausencia alguna**. La fila reporta el badge, marcado como badge. **Octava confirmación de `1078-R3`.**
- Las **estrellas y fechas** son del instante del censo (2026-12-08) y se mueven.
- `sysdiglabs/aws-ireveal-mcp` tiene su último empuje en **2025-09-02**: está vivo como URL, no necesariamente como proyecto.

## Puerta 20 — la capa agéntica del DEBER DE DEJAR MARCHAR AL CLIENTE (pase 46, 2026-12-08) — **CATORCE filas reales, y la correlación entre estrellas y conocimiento del deber sale INVERTIDA AL 100 %: los 625★ de arriba no saben ni el artículo ni la fecha, y los tres repos que llevan el reloj completo suman CERO estrellas a 35 días del plazo**

**Plano:** el deber de **permitir el cambio de proveedor de servicios de tratamiento de datos** — **Capítulo VI del Data Act**, Reglamento (UE) 2023/2854, arts. 23-31 y 34(2). **La fecha que manda: el 12 de enero de 2027 el cargo por cambio baja a CERO** (art. 29), y este pase se escribe el **2026-12-08**, o sea a **35 días**. Es el primer plano de esta KB cuyo obligado es **el propio proveedor de nube o de SaaS** — es decir, en muchos *engagements*, **Globant o el producto del cliente**, no un tercero regulado.

### 🥇🥇🥇 El hallazgo del pase: la inversión estrella↔reloj, medida repo a repo

Se midió, sobre el `README.md` leído por `raw.githubusercontent.com` (200 verificado), cuántas veces cada artefacto nombra **la fecha de 2027**, **el art. 29**, **el art. 30**, **`egress`** y **`functional equivalence`**. No es una impresión: son recuentos.

| Artefacto | ★ | Fecha 2027 | Art. 29 | Art. 30 | `egress` | `functional equivalence` |
|---|---|---|---|---|---|---|
| [`jabrena/plinth`](https://github.com/jabrena/plinth) | **470** | **0** | **0** | **0** | **0** | **0** |
| [`escapecloud/cloudexit`](https://github.com/escapecloud/cloudexit) | **155** | **0** | **0** | **0** | 5 | **0** |
| [`dragonincjp-droid/eu-data-act-saas-switching-auditor`](https://github.com/dragonincjp-droid/eu-data-act-saas-switching-auditor) | **0** | 5 | 6 | 7 | 9 | 1 |
| [`afkzonagroup/offramp`](https://github.com/afkzonagroup/offramp) | **0** | 8 | 3 | 1 | 2 | 2 |
| [`manea/dataactkit`](https://github.com/manea/dataactkit) | **0** | 8 | 2 | 0 | 5 | 0 |
| [`counselos/eu-data-act`](https://github.com/counselos/eu-data-act) | 1 | 0 | 0 | 0 | 0 | 0 |
| [`oliverschmidtprietz/EU-Data-Act`](https://github.com/oliverschmidtprietz/EU-Data-Act) | 0 | 0 | 0 | 0 | 0 | 0 |

⇒ ***!!! **LOS 625★ DE LA MITAD DE ARRIBA NO CONOCEN NI UN ARTÍCULO NI LA FECHA. LOS TRES ÚNICOS REPOS DEL MUNDO QUE LLEVAN EL RELOJ DEL CAPÍTULO VI SUMAN 0★, 0 FORKS, Y LOS TRES SE CREARON EN NOVIEMBRE DE 2026.** La capa que la gente usa sabe que «hay que poder cambiar de proveedor»; la capa que sabe **cuándo** no la ha estrellado nadie.*** !!!***

**Y el caso de `plinth` es el que más duele, porque no es ignorancia: es ESPECIFICIDAD AUSENTE.** Su `skills/806-regulations-eu-data-act/SKILL.md` (**12.152 B**, leído) dice `switch` **17 veces** y `portability` **11**, y su propia descripción promete «*cloud-switching support*». **Sabe el concepto a fondo y no sabe el número.** Puede decirle a un arquitecto Java que existen obligaciones de cambio de proveedor; **no puede decirle que el cargo se va a cero en 35 días.** Es exactamente el hallazgo de la Puerta 19 («ninguna de sus 57.152 líneas sabe decir CUÁNDO»), ahora con el signo medido sobre estrellas.

### 🔴 La fila que la metodología de 45 pases NO PODÍA VER — §193 reproducido, y es el caso más caro de la flota

[`jabrena/plinth`](https://github.com/jabrena/plinth) — **470★, 96 forks, Apache-2.0, push 2026-12-07** — **NO APARECE EN NINGUNA DE LAS 62 FILAS** que devuelve `search/repositories` para `"EU Data Act"`. Es localizable **sólo** por `search/code`, porque el Data Act vive en un `SKILL.md` **dentro** de un *toolkit* que se describe por otra cosa.

⇒ **470★ es 94 VECES el total de estrellas de todo el Capítulo VI (5★), y era invisible.** Lo mismo con [`ThomasMoreAI/legal-skills-open`](https://github.com/ThomasMoreAI/legal-skills-open) (**156★, 21f, Apache-2.0**), que lleva `de/tmt/skills/data-act-roboterdaten/SKILL.md` (**6.594 B**, leído: `Cloud` ×7, `switch` ×6, `Artikel 29` **0**) — **el mismo repo que `energy` 42 pilló con el Apache mutilado.** 🟢 **Tercera industria de la flota que reproduce §193, y la primera en la que el repo invisible es el MAYOR del plano por dos órdenes de magnitud.**

### 🥇🥇 Las catorce filas reales del plano, verificadas una a una

**Capa A — los que conocen el DEBER (Capítulo VI). Siete filas, 5★ entre todas.**

| Agente / artefacto | Repo | ★ / forks | Licencia **real** | Qué hace, medido |
|---|---|---|---|---|
| **Offramp** | [`afkzonagroup/offramp`](https://github.com/afkzonagroup/offramp) | 0 / 0 | **AGPL-3.0-only + términos §7 POR REFERENCIA** (la API dice `NOASSERTION` y **acierta**) | **El único del mundo que PRODUCE los artefactos del deber:** *information pack*, plan de cambio, acuse del requerimiento, aviso de inviabilidad, confirmación de borrado. Mapea **arts. 23, 25, 26, 28, 29, 30, 31, 34(2) y 50** a comprobaciones, con enlaces profundos a `CELEX:32023R2854`. CLI + web + librería + *GitHub Action* + JSON Schema del perfil de proveedor. **6 issues abiertos, push 2026-12-06.** |
| **EU Data Act SaaS Switching Auditor** | [`dragonincjp-droid/eu-data-act-saas-switching-auditor`](https://github.com/dragonincjp-droid/eu-data-act-saas-switching-auditor) | 0 / 0 | **MIT** (1.082 B / 170 palabras) | **EL ÚNICO SERVIDOR MCP DEL DEBER QUE EXISTE.** Auditor HTTP determinista, **36 SDK de SaaS/nube/GRC con huella digital**, **6 reglas estatutarias**, expuesto como herramienta MCP (Claude Desktop, Cursor, Windsurf) y alojado en Apify. Creado **2026-11-25**. |
| **DataActKit** | [`manea/dataactkit`](https://github.com/manea/dataactkit) | 0 / 0 | **MIT** (1.072 B / 169 palabras) | Reloj contractual del **art. 25**, auditoría de cargos del **art. 29** con el corte `2027-01-12` a EUR 0, y comprobador de **art. 3** (IoT conectado, *access-by-design* desde `2026-09-12`). Auditor CSV multiproveedor, UI bilingüe `EN`/`AR RTL`. Creado **2026-11-24**. |
| **EU Data Act skill (abogados)** | [`counselos/eu-data-act`](https://github.com/counselos/eu-data-act) | 1 / 1 | **AGPL-3.0 + DESCARGO que NO es licencia** (`NOASSERTION`) | *Skill* de redacción y clasificación para abogados. **No nombra el art. 29 ni la fecha.** Su propio descargo aporta el dato de grado de fuente más útil del pase (abajo). |
| **EU Data Act compliance skill** | [`oliverschmidtprietz/EU-Data-Act`](https://github.com/oliverschmidtprietz/EU-Data-Act) | 0 / 0 | **AGPL-3.0** (34.523 B — canónica) | Acceso, intercambio y obligaciones B2B/B2G. **Cero menciones del Capítulo VI.** |
| **Visualización del Omnibus** | [`DionysisKD/omnibus-visualisation`](https://github.com/DionysisKD/omnibus-visualisation) | 0 / 0 | **SIN FICHERO DE LICENCIA** | Visualiza cómo `COM(2025)837` (*Digital Omnibus*) transforma el Data Act. **Único artefacto del mundo que modela la REFORMA EN VUELO.** Sin licencia ⇒ **inusable para empotrar.** |
| **COVESA EU Data Act** | [`COVESA/eu-data-act`](https://github.com/COVESA/eu-data-act) | 4 / 2 | **CC-BY-SA-4.0** (licencia de CONTENIDO) | Trabajo del consorcio de automoción sobre el Data Act. **Techo de estrellas del Capítulo VI y es contenido, no código.** |

**Capa B — los que hacen el TRABAJO y no conocen el deber. Siete filas, 651★.**

| Agente / herramienta | Repo | ★ / forks | Licencia **real** | Nota |
|---|---|---|---|---|
| **Plinth Toolkit** (skill `806-regulations-eu-data-act`) | [`jabrena/plinth`](https://github.com/jabrena/plinth) | **470** / 96 | **Apache-2.0** (11.357 B / `c71d239df917`) | **El artefacto Data Act más estrellado del mundo abierto.** `switch` ×17, fecha ×0. **Invisible al canal de repos.** |
| **Legal skills (DE)** | [`ThomasMoreAI/legal-skills-open`](https://github.com/ThomasMoreAI/legal-skills-open) | **156** / 21 | **Apache-2.0** ⚠️ **MUTILADA −43 B en la cláusula 6** (medido por `energy` 42) | `data-act-roboterdaten`: el Data Act alemán de datos de robot. `Artikel 29` ×0. |
| **CloudExit** | [`escapecloud/cloudexit`](https://github.com/escapecloud/cloudexit) | **155** / 4 | **AGPL-3.0** (34.523 B) | **El techo del sustrato de salida.** Evalúa restricciones de una infraestructura para salir. **`egress` ×5, deber ×0, art. 29 ×0.** Push **2026-12-07**. |
| **CommonAccord** | [`CommonAccord/Cmacc-Org`](https://github.com/CommonAccord/Cmacc-Org) | 50 / 29 | **MIT** | Ensamblado de documentos legales; `2023/2854` aparece como **referencia cruzada en notas al pie del AI Act**, no como objeto propio. |
| **CES importer** | [`cloudogu/ces-importer`](https://github.com/cloudogu/ces-importer) | 13 / 0 | **AGPL-3.0** | **Orquestador de migración entre nubes, y lo dice en su descripción.** Push **2026-12-08** (hoy). Origen **alemán**. |
| **CES exporter** | [`cloudogu/ces-exporter`](https://github.com/cloudogu/ces-exporter) | 11 / 0 | **AGPL-3.0** | La mitad exportadora del par anterior. **8 issues abiertos**, push **hoy**. |
| **Cloud exit cost analyzer** | [`moveinfra/cloud-exit-cost-analyzer`](https://github.com/moveinfra/cloud-exit-cost-analyzer) | 1 / 0 | **Apache-2.0** (11.358 B / `cfc7749b96f6`) | Coste de un clúster hoy frente a su coste fuera. Push **hoy**. |

### 🔴 El CENSO AGÉNTICO, y la frase que resume el plano

| Consulta (`search/repositories`, 2026-12-08) | Repos |
|---|---|
| `kubernetes mcp server` | **895** |
| `terraform mcp server` | **400** |
| `aws cost mcp` | **146** |
| `finops mcp server` | **138** |
| `"cloud migration" mcp` | **7** |
| `"cloud migration" agent LLM` | **3** |
| `"cloud exit" agent LLM` | **0** |
| `"cloud switching" agent` | **0** |

⇒ ***!!! **1.579 REPOS SABEN OPERAR LA NUBE Y COBRARLA. CERO SABEN SALIR DE ELLA POR MANDATO. La capa agéntica del *enterprise* está construida entera del lado del QUEDARSE.*** !!!*** 🟢 **§186 (puerta de forks) CUARTA confirmación consecutiva: 5 de las 7 filas del Capítulo VI tienen CERO forks**, y las dos que tienen (COVESA 2, counselos 1) suman 3.

## Puerta 21 — la capa agéntica del informe estructurado al regulador (pase 47, 2026-12-10)

> **Todo lo de abajo verificado el 2026-12-10**: existencia y metadatos por `search/repositories` con `repo:owner/name`,
> vivacidad por **código de salida** de `git ls-remote` (**24 vivas, 2 controles negativos inventados muertos a exit=128**),
> y **toda licencia marcada `NOASSERTION` resuelta leyendo el cuerpo del fichero por bytes**, con sonda de 14 rutas
> con variantes de caja y **guard del código HTTP** (centinela del 404: 14 B / `d5558cd419c8`).

**La tesis del plano en una frase: la capa agéntica NO se coloca donde está el deber, se coloca donde está el CORPUS DESCARGABLE.**

**Capa A — el lado cuyo resultado NO sale del regulador (DORA, arts. 17-23 y 28). Ocho filas, y entre todas NO LLEGAN A 5★.**

| Agente / artefacto | Repo | ★ / forks | Licencia **real** | Qué hace, medido |
|---|---|---|---|---|
| **DORA report (EBA)** | [`cyr-ius/dora-report`](https://github.com/cyr-ius/dora-report) | 1 / 0 | **MIT** | Presentación de incidentes y amenazas a la **EBA**. El artefacto más cercano al deber, y es de una persona. |
| **DORA compliance MCP** | [`CSOAI-ORG/dora-compliance-mcp`](https://github.com/CSOAI-ORG/dora-compliance-mcp) | 1 / 0 | **MIT** | Expone el Reglamento (UE) 2022/2554 sobre **MCP**: riesgo TIC, incidentes. Empuje **2026-12-08**. |
| **Incident Oracle** | [`ToolOracle/incidentoracle`](https://github.com/ToolOracle/incidentoracle) | 0 / 0 | 🔴 **«MIT» ELIDIDA — 214 B / `9cd372478f41`, SIN derecho escrito a modificar ni redistribuir** (`2047-R2`) | 12 herramientas MCP para arts. 17-23: clasificación, plazos. **NO UTILIZABLE.** |
| **Register Oracle** | [`ToolOracle/registeroracle`](https://github.com/ToolOracle/registeroracle) | 0 / 0 | 🔴 **«MIT» ELIDIDA — mismo cuerpo byte a byte, 214 B / `9cd372478f41`** (`2047-R2`) | 10 herramientas MCP para el art. 28 y exportación ITS. **NO UTILIZABLE.** |
| **DORA ICT register** | [`jvch0512/dora-ict-register`](https://github.com/jvch0512/dora-ict-register) | 0 / 0 | **MIT** | Revisa el Registro de Información: planes de salida ausentes, derechos de auditoría. Empuje 2026-11-16. |
| **EvidenceOS** | [`veera-vsn/EvidenceOS`](https://github.com/veera-vsn/EvidenceOS) | 0 / 0 | **Apache-2.0** | *Copilot* de evidencia y validación del Registro de Información del art. 28. |
| **Incident reporting navigator** | [`Ansvar-Systems/incident-reporting-navigator-skill`](https://github.com/Ansvar-Systems/incident-reporting-navigator-skill) | 1 / 0 | ⚠️ **CC BY 4.0** (1.272 B / `132ba585a64f`) — licencia de **contenido**, no de software: sin concesión de patentes | *Skill* que mapea **un** incidente a NIS2 + GDPR + DORA + CRA a la vez. **La idea más reutilizable de la capa A.** |
| **RoI con contraseña quitada** | [`lesleyxyz/dora-register-of-information`](https://github.com/lesleyxyz/dora-register-of-information) | 1 / 0 | **Unlicense** | La plantilla oficial de las ESA **con la protección del Excel retirada**. ⇒ *El artefacto que mejor retrata el plano: alguien tuvo que desbloquear una hoja de cálculo para poder trabajar.* |

**Capa B — el lado cuyo corpus SE DESCARGA EN BLOQUE. Cinco filas, 679★, y las dos mayores son AGPL.**

| Agente / artefacto | Repo | ★ / forks | Licencia **real** | Qué hace, medido |
|---|---|---|---|---|
| **SEC EDGAR MCP** | [`stefanoamorelli/sec-edgar-mcp`](https://github.com/stefanoamorelli/sec-edgar-mcp) | **393 / 102** | 🔴 **AGPL-3.0** | Servidor MCP sobre EDGAR. **393× el techo entero de la capa A**, y **no empotrable en producto de cliente.** |
| **Equibles** | [`daniel3303/Equibles`](https://github.com/daniel3303/Equibles) | **258 / 34** | 🔴 **AGPL-3.0** | MCP de datos financieros autoalojado para agentes: expedientes SEC, XBRL. Empuje **2026-12-10**. |
| **EDINET MCP** | [`ajtgjmdjp/edinet-mcp`](https://github.com/ajtgjmdjp/edinet-mcp) | 21 / 8 | 🟢 **Apache-2.0** | Librería de parseo XBRL de EDINET + servidor MCP. **El único MCP permisivo y mantenido del plano** (empuje 2026-11-30). |
| **iXBRL skill** | [`MaxSchoon/ixbrl`](https://github.com/MaxSchoon/ixbrl) | 4 / 1 | 🟢 **Apache-2.0** | *Skill* de iXBRL para agentes, **con cada regla trazada al regulador que la dicta**. Empuje 2026-12-09. |
| **xbrlkit** | [`RoboFinSystems/xbrlkit`](https://github.com/RoboFinSystems/xbrlkit) | 3 / 2 | 🟢 **MIT** | Lee XBRL de **SEC y ESEF**: parsea una vez con **Arelle** a un modelo portable. El puente entre los dos lados. |

⇒ ***!!! **CAPA A: 8 artefactos, ≤5★ EN TOTAL, y 2 de los 8 con una licencia que no concede nada. CAPA B: 5 artefactos, 679★, pero las DOS MAYORES SON AGPL-3.0.*** 🔵 **Lectura comercial: donde hay corpus hay oferta, pero la oferta grande llega con la licencia que un cliente *enterprise* no puede empotrar ⇒ el hueco permisivo y mantenido está en la capa B (lo ocupan `edinet-mcp`, `ixbrl` y `xbrlkit`, con 28★ entre los tres), y en la capa A no hay NADA que adoptar: hay que construirlo (Receta 136).**

### 🔴 Lo que NO existe, buscado y no encontrado

| Consulta | Repos |
|---|---|
| `DORA register of information` | 29 (**techo 1★**) |
| `DORA incident reporting` | 24 (**techo 1★**) |
| `DORA ICT register` | 12 (**techo 1★**) |
| `ACRA BizFinx` (Singapur) | **1** |
| `MCA XBRL India` | **1** |
| `CNBV XBRL` (México) | **1** |
| `CVM XBRL Brasil` | **0** |

⚠️ **`DORA` cruda da 18.243 repos y NINGUNO de los 12 primeros por estrellas es el Reglamento: ver `ruido #51` en `repos/trending.md` antes de reutilizar cualquiera de estas cifras.**

## Puerta 22 — la capa agéntica del DEBER DE TENER LICENCIA POR CADA ASIENTO (pase 48, 2026-12-10) — **DOCE filas reales, todas permisivas, y NINGUNA es del deber: el lado del ACCESO al ERP suma 2.978★ y el lado de MEDIR lo que ese acceso cuesta suma 0★**

**El deber:** tener una licencia por cada asiento —y, bajo el modelo *Digital Access* de SAP, por cada **documento**— que se consume. **Es la primera puerta de esta KB cuyo objeto retenido es un recurso FINITO Y DE PAGO**, no información (Puertas 19-21) ni un permiso ligado a una persona jurídica (`automotive`/SERMI). Todas las filas se verificaron hoy, 2026-12-10, con `gh api -X GET search/repositories`, `git ls-remote --exit-code` y **lectura de la licencia por bytes con *token* de contenido positivo**.

### Lo que SÍ existe: sustrato genérico componible (6 filas, 284.656★, MIT las seis)

| Agente / framework | Repo | Licencia | ★ | Para qué sirve en este plano |
|---|---|---|---|---|
| **OpenHands** | [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | **MIT** (1.096 B `e1d1fa9f3a8d`) | 95.282 | agente autónomo de código; el que puede recorrer un inventario y reconciliarlo |
| **CrewAI** | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | **MIT** | 61.691 | orquestación multi-agente por roles (descubrimiento / contrato / conciliación) |
| **LangGraph** | [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | **MIT** | 46.098 | grafo con estado; el que aguanta un ciclo de auditoría largo y reanudable |
| **OpenAI Agents SDK** | [`openai/openai-agents-python`](https://github.com/openai/openai-agents-python) | **MIT** | 31.135 | flujos multi-agente ligeros |
| **Semantic Kernel** | [`microsoft/semantic-kernel`](https://github.com/microsoft/semantic-kernel) | **MIT** | 28.863 | .NET/Java — el runtime que el cliente SAP/Microsoft ya tolera |
| **Pydantic AI** | [`pydantic/pydantic-ai`](https://github.com/pydantic/pydantic-ai) | **MIT** | 21.632 | salida tipada: obligatoria si el resultado es una cifra que se discute con un auditor |

⚠️ **`microsoft/agent-framework`** ([MIT](https://github.com/microsoft/agent-framework), **277★**, *pushed* 2026-12-10) existe y es el sucesor declarado de Semantic Kernel. **277★ no es adopción:** no lo propongas como base de un encargo todavía, pero vigílalo, porque si absorbe Semantic Kernel se mueve el suelo de 28.863★.

### Lo que SÍ existe: acceso agéntico al ERP (6 filas, 2.978★) — **y es la superficie que CREA la exposición**

| Pieza | Repo | Licencia | ★ | Qué hace |
|---|---|---|---|---|
| **Catálogo de MCP de SAP** | [`marianfoo/sap-ai-mcp-servers`](https://github.com/marianfoo/sap-ai-mcp-servers) | **MIT** (1.068 B `0f4829bd4e5c`) | 622 | lista curada de servidores MCP y *skills* de SAP |
| **Pasarela MCP enterprise** | [`HelpCode-ai/anythingmcp`](https://github.com/HelpCode-ai/anythingmcp) | **AGPL-3.0** ⚠️ | 861 | *harness* de agentes y pasarela MCP sobre APIs y bases de datos |
| **Docs de SAP por MCP** | [`marianfoo/mcp-sap-docs`](https://github.com/marianfoo/mcp-sap-docs) | **Apache-2.0** | 258 | documentación SAP servida a un agente |
| **ABAP por MCP** | [`mario-andreschak/mcp-abap-abap-adt-api`](https://github.com/mario-andreschak/mcp-abap-abap-adt-api) | **MIT** | 219 | envuelve `abap-adt-api`: acceso al código ABAP del cliente |
| **S/4HANA por MCP** | [`w1ccc/sap-data-mcp`](https://github.com/w1ccc/sap-data-mcp) | **MIT** (1.077 B `b9066e957dac`) | 206 | *«read-only MCP servers that let AI assistants query SAP S/4HANA»* |
| **Inventario como fuente** | [`allegro/ralph`](https://github.com/allegro/ralph) | **Apache-2.0** (11.351 B `2109aae22860`) | 2.532 | CMDB/activos: el lado del descubrimiento, sin lado de contrato |

🔴 **`HelpCode-ai/anythingmcp` es AGPL-3.0 y es una PASARELA: si la despliegas como servicio para el cliente, la cláusula de red se activa. En un encargo de auditoría de licencias, proponer AGPL es el peor chiste posible. Está en la tabla porque es real y tiene 861★, no porque la recomiende.**

### 🔴 Lo que NO existe, y es el encargo

**Cero agentes del deber.** Censo de hoy: `"indirect access" SAP in:name,description` = **0**; `"digital access" SAP license in:name,description` = **0**; `"effective license position"` = **3**, los tres a **0★** (uno sin fichero de licencia, uno abandonado en 2023, y el único MIT y vivo **declara sus datos sintéticos en su propio README**).

📌 **La asimetría, en una línea: 812 repos abiertos para apuntar un agente a SAP, 0 para contar lo que ese agente consume.** Y el consumo no es hipotético: bajo *Digital Access* la unidad facturable es el **documento**, así que un agente que lee y escribe documentos es, por construcción, un generador de eventos licenciables. **Un «read-only MCP server» protege los datos del cliente y no hace absolutamente nada por su posición de licencia.** ⇒ **Recetas 143, 144 y 148.**

⚠️ **Límite declarado (`2048-G2`):** no he leído ni un contrato de SAP ni de Oracle, y las afirmaciones sobre qué cuenta como acceso indirecto provienen de **firmas que venden defensa ante auditorías** — están etiquetadas como tales en `intel/market.md` y **no son citables como derecho**. Lo que esta KB puede defender es el **censo de oferta abierta**, que no depende de esa interpretación.

## Puerta 23 — la capa agéntica del DEBER DE PACTAR CON UN TERCERO QUE NO ES EL CLIENTE (pase 49, 2026-12-11) — **DIECISÉIS filas reales, y el eje que importa no es la licencia ni las estrellas sino DE QUÉ LADO DE LA MESA ESTÁ EL REPO: `hr agent` da 5.031 repos y `agent Betriebsvereinbarung` da CERO, y de los 16 artefactos del plano NINGUNO es del lado del empleador ni del integrador**

> **Plano medido con la SONDA DE VOCABULARIO ACOTADO sobre los 8 ficheros ANTES de la primera búsqueda web**, y fue otra vez el gasto más rentable del pase: `AI Act` **155** · `DORA` **112** · `accessibility` **74** · `a11y` **48** · `axe-core` **33** · `WCAG` **27** · `retention` **38** · `whistleblow` **20** — contra `Betriebsrat` **0** · `Mitbestimmung` **0** · `collective bargaining` **0** · `employee representative` **0** · `labor-management` **0** · `convenio colectivo` **0** · `Betriebsvereinbarung` **1** · `BetrVG` **3** · `works council` **2**.
>
> ⚠️ **PERO EL HALLAZGO DE LA SONDA ES UN ACOTAMIENTO, NO UN CERO, Y CASI LO PUBLIQUÉ MAL.** El **pase 28** (2026-11-29) ya escribió `works council` **0** · `comité de empresa` **0** · `co-determination` **0**. **Esos ceros son de COBERTURA DEL CORPUS de esta KB, NO censos de GitHub**, y la notación de esta KB **no distingue las dos cosas**: las escribe idénticas, en la misma línea, con el mismo formato de retícula. Entré creyendo que iba a derribar un cero de censo y lo que había era un cero de cobertura. ⇒ `2049-R1` y **Tendencia 136**.
>
> 🟢 **Y el `compose/patterns.md` de esta KB YA NOMBRABA el deber en su Receta del pase 28** («el paso que no es técnico y bloquea el *go-live*»: acuerdo de empresa por § 87(1) n.º 6 BetrVG). **Esta KB sabía que el deber existe, lo llamó bloqueante del arranque, y en 48 pases no censó nunca su capa abierta.** Un plano no está cubierto porque esté *mencionado*.

### La asimetría que vende, y es la más grande que esta KB ha medido

| Capa | Consulta | Repos |
|---|---|---|
| Apuntar un agente a la plantilla | `hr agent in:name,description` | **5.031** |
| Apuntar un agente al reclutamiento | `agent recruiting` | **2.718** |
| MCP hacia RRHH | `mcp hr in:name,description` | **594** |
| MCP hacia el empleado | `mcp employee` | **521** |
| MCP hacia el HCM del cliente | `mcp workday` | **132** |
| **Producir el documento que autoriza el arranque** | `agent Betriebsvereinbarung` | **0** |
| **Agente del derecho de codecisión** | `mcp Mitbestimmung` | **0** |
| **Agente del derecho laboral alemán** | `mcp arbeitsrecht` | **0** |
| **Plantilla de acuerdo de empresa** | `Musterbetriebsvereinbarung` | **0** |
| **El órgano que decide si no hay acuerdo** | `Einigungsstelle` | **0** |
| **El derecho mismo** | `Mitbestimmungsrecht` | **0** |

🟢 **Los seis ceros son citables porque la MISMA forma de consulta da no-cero en seis escrituras distintas y los SEIS controles inventados dan 0**: `Zorpbetriebsxq` 0 · `Zorpondernemingxq` 0 · `Zorpsyndicatxq` 0 · `Zorpsindicatoxq` 0 · `조르프협의회` 0 · `ゾルプ協定` 0. **Sin esos controles un cero no vale nada; con ellos, el cero es del objeto.**

⇒ ***Hay 5.031 maneras abiertas de apuntar un agente a la plantilla del cliente y CERO de producir el documento que legalmente permite encenderlo.*** Es la misma forma que la Puerta 22 (812 contra 0) **sobre un objeto retenido distinto**, así que es una confirmación independiente de la taxonomía, no una repetición.

### El censo real del plano: dieciséis filas, y el eje es el lado de la mesa

| Nombre | Repo | Licencia (leída por BYTES) | ★ | Último empuje | Lado de la mesa | Qué hace |
|---|---|---|---|---|---|---|
| Kommentar zum BetrVG | [`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972) | Apache-2.0 (cuerpo 9.131 B / `d97fc22f2be3`) | 0 | 2026-10-23 | neutral | **El artefacto de más valor del plano.** Los 148 parágrafos del BetrVG extraídos de forma reproducible de la **XML oficial**, con registro de fuentes que trae URL, fecha, HTTP y **SHA-256 por fichero** |
| betriebsrat | [`googlarz/betriebsrat`](https://github.com/googlarz/betriebsrat) | 🔴 **Apache-2.0 con el CUERPO ALTERADO** (9.687 B / `9510a387eb16`) | 2 | 2026-05-13 | empleado | Consulta de derechos laborales en DE/EN anclada al texto oficial; cita parágrafo, plazo y qué debía hacer el empleador |
| BR-Sitzungsmanager | [`tzajah/br-sitzungsmanager`](https://github.com/tzajah/br-sitzungsmanager) | GPL-3.0 (34.285 B / `80d2e2028aa2`) | 0 | 2026-11-25 | comité | Gestión completa de sesiones del comité **offline, sin servidor y cifrada**; emite PDF de convocatoria, lista de asistencia y acta |
| BR Manager | [`Cloud500/br_manager`](https://github.com/Cloud500/br_manager) | EUPL-1.2 (13.648 B / `5ad68a34b6fc`) | 0 | 2026-07-06 | comité | Plataforma Django 5 / PostgreSQL 16 / HTMX. ⚠️ **Su propio README se autodeclara `Status: Work in Progress` y `BetrVG: pending`** |
| BR-OrgBoard | [`mariokobolla/BR-OrgAnalyzer`](https://github.com/mariokobolla/BR-OrgAnalyzer) | 🔴 **SIN FICHERO DE LICENCIA** (404 en las 5 rutas canónicas) | 0 | 2026-12-09 | comité | **El único que produce el documento del deber:** confronta organización IST/SOLL, detecta los cambios sujetos a codecisión y **genera la propuesta de acuerdo**; exporta a PDF, Word, organigrama PPT y Markdown; contempla el § 613a BGB |
| zaehlwerk | [`vxrz/zaehlwerk`](https://github.com/vxrz/zaehlwerk) | Apache-2.0 (cuerpo 9.131 B / `d97fc22f2be3`) | 1 | 2026-12-09 | neutral | Analítica de uso que **no sale de la base de datos de la propia aplicación**: la pieza que permite medir sin caer en el supuesto del § 87(1) n.º 6 |
| BR-WebApp | [`Stoked18/BR-WebApp`](https://github.com/Stoked18/BR-WebApp) | 🟢 **MIT ÍNTEGRO + resumen alemán NO VINCULANTE** (1.949 B / `94653e539c10`) | 0 | 2026-08-26 | comité | WebApp autoalojada para comité de empresa. **La API dice `NOASSERTION` y se equivoca**: el fichero declara que *«rechtlich maßgeblich ist allein der englische Text oben»* |
| Mitbestimmung im Betrieb | [`yVieta/Mitbestimmung-im-Betrieb`](https://github.com/yVieta/Mitbestimmung-im-Betrieb) | CC-BY-4.0 (16.843 B / `cdfbb0982c7a`) | 0 | 2023-02-04 | comité | Material de formación sobre la función del comité. **Dato con atribución, NO código** |
| CyberVK | [`mattih11/union`](https://github.com/mattih11/union) | CC (17.462 B / `bbdc5a000f34`), API dice `NOASSERTION` | 1 | 2026-09-08 | comité | «Faire Digitalisierung durch Mitbestimmung». **Dato, no código** |
| Recht im Betrieb | [`digitalteaching/recht-im-betrieb`](https://github.com/digitalteaching/recht-im-betrieb) | sin fichero legible | 0 | 2026-11-25 | empleado | Material docente de derecho laboral y codecisión |
| BRorNot2BR | [`tschortsch3711/BRorNot2BR`](https://github.com/tschortsch3711/BRorNot2BR) | MIT (1.067 B / `e2c3dcd09516`) | 0 | 2026-02-09 | empleado | Ayuda a decidir si presentarse a la elección del comité |
| BR-Wahl-O-Mat | [`tschortsch3711/br-oder-burnout`](https://github.com/tschortsch3711/br-oder-burnout) | MIT (1.067 B / `e2c3dcd09516`) | 0 | 2026-02-02 | empleado | Autochequeo sobre la candidatura al comité |
| Works-council | [`EugenUgl/Works-council`](https://github.com/EugenUgl/Works-council) | MIT (1.061 B / `d7feb9538231`) | 0 | 2026-12-01 | comité | Sin descripción ni README útil |
| zaehler | [`SandraAhlgrimm/zaehler`](https://github.com/SandraAhlgrimm/zaehler) | sin fichero legible | 0 | 2026-04-24 | comité | Reparto de escaños por **d'Hondt con la regla de género minoritario** — el algoritmo legal de la elección |
| brwahl | [`gsauthof/brwahl`](https://github.com/gsauthof/brwahl) | sin fichero legible | 1 | 2022-02-05 | comité | Cálculo de los plazos de la elección del comité |
| works-council-list-helper | [`techworkersco/works-council-list-helper`](https://github.com/techworkersco/works-council-list-helper) | sin fichero legible | 1 | 2023-04-16 | comité | Modelado de listas de representación para la elección alemana |

🟢 **Las 16 URLs verificadas con `git ls-remote --exit-code` (rc=0), con DOS controles inventados a rc=128.** Licencias leídas **por bytes** desde `raw.githubusercontent.com`, con **token positivo multilingüe** y control de ausencia (el cuerpo de un 404 mide **14 B**).

### 🥇🥇🥇 El hallazgo del pase: la capa abierta de este plano está ÍNTEGRAMENTE al otro lado de la mesa

**11 repos del comité · 3 del empleado · 2 neutrales · CERO del empleador o del integrador.** Y las estrellas lo subrayan: **el plano entero suma 6 ★.**

El propio `googlarz/betriebsrat` lo dice en su primera línea, y es la frase que resume la puerta: *«When your employer hands you a dismissal notice, announces a restructuring, or rolls out new monitoring software — you're at a disadvantage. **They have legal counsel. You have Google.**»*

📌 **Consecuencia comercial, y es el entregable de este apéndice:** en las Puertas 19–22 Globant podía **partir de** la capa abierta. Aquí **no puede**, porque la capa abierta es la del *counterparty*. El **pase 28** ya había visto una versión débil de esto («el repo grande de este plano está al otro lado de la mesa») en el plano del sesgo; **aquí es total y está medido repo a repo.** ⇒ **El trabajo es de CONSTRUCCIÓN y se cotiza como tal** (Recetas 149–154).

🔴 **Y la crueldad del plano, que hay que decir en la propuesta:** el único artefacto que **produce el documento del deber** —`BR-OrgAnalyzer`, que detecta los cambios sujetos a codecisión y **emite la propuesta de acuerdo**, empujado el **2026-12-09**, dos días antes de este pase— **no tiene fichero de licencia en ninguna de las cinco rutas canónicas.** La pieza más cercana al deber es exactamente la que no se puede incorporar.

### El cero de la capa agéntica, declarado y no rellenado

**No existe ningún agente, MCP ni herramienta —permisiva o no— que produzca, negocie o deje expediente de un acuerdo de empresa sobre IA.** `agent Betriebsvereinbarung` 0 · `mcp Mitbestimmung` 0 · `mcp arbeitsrecht` 0 · `Betriebsrat agent` 0 · `Musterbetriebsvereinbarung` 0. Lo más cercano es `Stoked18/BR-WebApp`, cuya propia descripción dice que fue *«coded with Claude Code»* y que es una webapp de gestión del comité, **no del deber**. **Duty nombrado por la ley + artefacto abierto inexistente = la posición más clara de construcción que esta KB ha registrado.**

## Puerta 24 — la capa agéntica del deber de MANTENER el acuerdo (quincuagésimo pase, 2026-12-11)

El plano: un acuerdo de codecisión se pacta sobre **una** versión del sistema. Cuando el modelo cambia, el agente **sale del perímetro pactado**. La pregunta para el *engagement* no es «¿qué agente vigila la deriva?» —hay miles— sino **«¿contra qué objeto se compara la deriva?»**.

### Lo que SÍ existe, medido y construible

| Agente / artefacto | Repo | Licencia | ★ | Qué aporta a este plano |
| --- | --- | --- | --- | --- |
| Corpus normativo del BetrVG | [`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972) | Apache-2.0 | 0 | **148 §§, `verbatim_ratio=1.0`, 2ª pasada independiente.** El único corpus del lado de la norma que está instrumentado |
| Comentario al AI Act | [`LexaurinTheDog/Komentar-AIA-2024-1689`](https://github.com/LexaurinTheDog/Komentar-AIA-2024-1689) | Apache-2.0 | 2 | Art. 26(7) **verbatim**. ⚠️ **Sin instrumentar**: úsalo como fuente de articulado, no como doctrina |
| Agente de derechos laborales | [`googlarz/betriebsrat`](https://github.com/googlarz/betriebsrat) | Apache-2.0 | 2 | Consulta anclada al texto oficial, EN/DE, `mcp` + `cli`. **Del lado del empleado** |
| Comentario laboral (tiempo parcial) | [`LexaurinTheDog/Komentar-DE-TZBFG-2000`](https://github.com/LexaurinTheDog/Komentar-DE-TZBFG-2000) | Apache-2.0 | 0 | Segunda ley laboral de la misma fábrica |
| Comentario laboral (festivos/enfermedad) | [`LexaurinTheDog/Komentar-DE-ENTGFG-1994`](https://github.com/LexaurinTheDog/Komentar-DE-ENTGFG-1994) | Apache-2.0 | 0 | Tercera ley laboral de la misma fábrica |
| Fábrica independiente (MIT) | [`jonashertner/openlegalcommentary`](https://github.com/jonashertner/openlegalcommentary) | **MIT** | 7 | Comentario suizo **actualizado a diario**: el modelo de mantenimiento que este plano necesita, aplicado a la norma |
| Marketplace legal de agentes | [`LexaurinTheDog/riha-legal-plugins`](https://github.com/LexaurinTheDog/riha-legal-plugins) | Apache-2.0 | 4 | Plugins de Claude Code para práctica legal checa, `pushed` 2026-12-01 |

**Siete filas, todas verificadas por `git ls-remote --exit-code` (`rc=0`) contra dos controles inventados a `rc=128`, y todas permisivas.**

### El cero de la capa, declarado y no rellenado

🔴 **No existe ningún agente, MCP ni herramienta que tome un acuerdo de empresa como PERÍMETRO y avise cuando el sistema sale de él.** Censado término a término, sin `OR`, con control inventado: `Änderungsvereinbarung` **0**, `Nachtragsvereinbarung` **0**, `Rahmenbetriebsvereinbarung` **0**, `Dienstvereinbarung` **0**, `Betriebsvereinbarung` **0**, `works council agreement version` **0**, `co-determination change control` **0**, `model change notification employees` **1**.

Y enfrente, la misma pregunta por el lado técnico: `change control` **9.459**, `model drift` **5.217**, `ai policy versioning` **215**, `model registry governance approval` 13, `prompt version audit trail` 12.

📌 **La asimetría es de cinco mil a cero, y no es una laguna de mercado: es una laguna de OBJETO.** La capa de deriva está resuelta; lo que no existe es el documento legible por máquina contra el que medirla. **Eso es exactamente lo que vende la Receta 156, y por qué el entregable es una CLÁUSULA antes que un agente.**

### Qué decirle a un lead de engagement

1. **No prometas un «escáner de cumplimiento» de la Puerta 24.** El deber no está en ninguna ley de ninguna de las cuatro regiones (`2050-R1`, `2050-R2`): está dentro del acuerdo concreto. **Un escáner necesitaría leer un contrato privado que nadie publica.**
2. **Lo que sí se puede vender es ARQUITECTURA DOCUMENTAL**: acuerdo marco + anexo de herramientas versionado, de forma que un cambio de modelo modifique **el anexo** y no el acuerdo. Es lo que ya recomienda la práctica alemana (Tendencia T124) y **no hay un solo repo que lo implemente.**
3. **Si el cliente es alemán, el reloj no lo pone el AI Act**: el art. 26(7) se agota al encender. Lo pone el § 77(5)/(6) del BetrVG, es decir **el plazo de denuncia y la *Nachwirkung* que su propio acuerdo haya pactado** — y las fuentes de la práctica **se contradicen** sobre si conviene excluirla (T125).
4. **Si el cliente es coreano, el reloj ya está en marcha** y no es consultivo: acuerdo sectorial del metal de octubre de 2026, **69 empresas**, con preaviso y medidas pactadas **antes** de adoptar (T126).
5. **No cites la fábrica de comentarios en bloque.** 1.455 repos, 1.404 Apache-2.0, **instrumentación desigual**: comprueba `validation.json` y `REVIEW.md` del repo concreto antes de ponerlo en una propuesta (`2050-R3`).

## Puerta 25 — la capa agéntica del deber de CONSERVAR frente al de BORRAR (quincuagesimoprimer pase, 2026-12-12) — **DIECINUEVE filas reales, y por primera vez en esta KB la capa del deber NO está vacía: el eje que importa es DE QUÉ LADO DE LA VENTANA está el repo, y sale 13 de suelo contra 1 de intersección**

🥇 **Primera puerta de las nueve medidas en que el vocabulario del deber devuelve repositorios en plano.** `ai act article 12 logging` → **14 repos, 13 en plano (93 % de precisión, leídos uno a uno)**, con control positivo `audit log` **26.306** y control inventado **0**. Las Puertas 22, 23 y 24 dieron **cero** aquí. La explicación está en `2051-R3`: **el deber de esta puerta es PÚBLICO y NUMÉRICO, y `180` cabe en un campo de configuración.**

**Las 19 filas. `lado` = qué mitad de la ventana legal implementa: `SUELO` = conservar (append-only, hash-chain, WORM); `TECHO` = borrar/minimizar (redacción, *hashing*, TTL); `AMBOS` = la intersección con cita normativa de las dos.**

| Agente / artefacto | Repo | Licencia | ★ | Último empuje | Lado | Qué hace |
| --- | --- | --- | --- | --- | --- | --- |
| **aiact-audit-log** | [`systima-ai/aiact-audit-log`](https://github.com/systima-ai/aiact-audit-log) | **MIT** 🔬 1.063 B | **9** | 2026-09-28 | 🥇 **AMBOS** | *Logging* a prueba de manipulación con `retention.minimumDays: 180` citado al art. 19(1) **y** `pii.hashInputs` citado al art. 5(1)(c) RGPD. **Único con detector de conflicto suelo-techo** |
| **aulite** | [`el1ght/aulite`](https://github.com/el1ght/aulite) | `NOASSERTION` ⚠️ | **221** | 2026-06-14 | SUELO | *Proxy* HTTP de cumplimiento del AI Act: observa cada interacción con el modelo. **El único del plano fuera del rango ★0-9** |
| **sphragis** | [`sphragis-oss/sphragis`](https://github.com/sphragis-oss/sphragis) | **Apache-2.0** 🔬 11.357 B | 9 | 2026-12-06 | **TECHO** | Pasarela que **redacta** PII y secretos en petición y respuesta, con bóveda y rehidratación. **19 marcas de minimización; CERO menciones del plazo** |
| **infrarails** | [`policyrails/infrarails`](https://github.com/policyrails/infrarails) | `NOASSERTION` ⚠️ | 5 | 2026-09-04 | SUELO | Escáner estático de Terraform para huecos de los arts. 9 y 12 sobre AWS Bedrock |
| **Zero-Trust-AI-Flight-Recorder** | [`Vigneas/Zero-Trust-AI-Flight-Recorder`](https://github.com/Vigneas/Zero-Trust-AI-Flight-Recorder) | **sin fichero** 🔴 | 3 | 2026-09-13 | SUELO | *Logging* criptográfico híbrido post-cuántico, 100 % *air-gapped*, **nombra el art. 19** |
| **aie-audit-chain** | [`AI-Engineering-at/aie-audit-chain`](https://github.com/AI-Engineering-at/aie-audit-chain) | `NOASSERTION` ⚠️ | 3 | 2026-08-12 | SUELO | Rastro de auditoría Ed25519 + Merkle O(log n), orientado a consultoría de PYME |
| **trust-openclaw** | [`komafon/trust-openclaw`](https://github.com/komafon/trust-openclaw) | `NOASSERTION` ⚠️ | 2 | 2026-10-13 | TECHO | Cumplimiento del AI Act para agentes OpenClaw en TypeScript: *logging* + **tokenización de PII** |
| **evidence-verify** | [`Rmasood1122/evidence-verify`](https://github.com/Rmasood1122/evidence-verify) | **Apache-2.0** 🔬 11.356 B | 1 | 2026-11-20 | SUELO | **Verifica** rastros ajenos: integridad de cadena, detección de manipulación y la prueba de independencia |
| **kubernetes-compliance** | [`itdrills/kubernetes-compliance-zum-anfassen`](https://github.com/itdrills/kubernetes-compliance-zum-anfassen) | **MIT** | 1 | 2026-12-04 | SUELO | Código acompañante de un curso de ingeniería de cumplimiento CRA + AI Act sobre Kubernetes |
| **agenttrace** | [`skillshield-hq/agenttrace`](https://github.com/skillshield-hq/agenttrace) | `NOASSERTION` ⚠️ | 0 | 2026-10-26 | SUELO | Rastros de auditoría de decisiones de agentes, encadenados por *hash*, citando el art. 12 |
| **attestly** | [`attestly/attestly`](https://github.com/attestly/attestly) | **Apache-2.0** 🔬 11.350 B | 0 | 2026-07-13 | SUELO | Biblioteca **Rust** de infraestructura de verificación abierta para evidencia del art. 12 |
| **juratify-oss** | [`Saab77/juratify-oss`](https://github.com/Saab77/juratify-oss) | **Apache-2.0** 🔬 11.337 B | 0 | 2026-07-22 | SUELO | SDK + **especificación de formato de evidencia** + verificador *offline* |
| **VouchRail** | [`VouchRail/VouchRail`](https://github.com/VouchRail/VouchRail) | **Apache-2.0** | 0 | 2026-08-01 | SUELO | *Logs* encadenados y firmados, **propiedad del cliente** |
| **actward** | [`Rmkrs/actward`](https://github.com/Rmkrs/actward) | **MIT** | 0 | 2026-08-22 | SUELO | Rastro de auditoría + **interruptor de parada** y puertas de política para agentes |
| **agent-audit** | [`RLASAF12/agent-audit`](https://github.com/RLASAF12/agent-audit) | **MIT** | 0 | 2026-10-04 | SUELO | Panel en tiempo real de cumplimiento del art. 12 sobre decisiones de agentes |
| **skill-agent-audit-trail** | [`theCAMML/skill-agent-audit-trail`](https://github.com/theCAMML/skill-agent-audit-trail) | **sin fichero** 🔴 | 0 | 2026-05-08 | SUELO | *Log* de auditoría *append-only* encadenado por *hash* para agentes |
| **arcaeon-audit** | [`Arcaeon-io/arcaeon-audit`](https://github.com/Arcaeon-io/arcaeon-audit) | **sin fichero** 🔴 | 0 | 2026-08-15 | SUELO | *Logs append-only* sobre `arcaeon-ledger`, orientados a SOC 2 / ISO |
| **agent-compliance-kit** | [`erron-ai/agent-compliance-kit`](https://github.com/erron-ai/agent-compliance-kit) | **MIT** | 0 | 2026-03-18 | SUELO | Clasificación de riesgo + *logging* + gobernanza. **El más antiguo del plano** |
| **spring-aiact** | [`iambilotta/spring-aiact`](https://github.com/iambilotta/spring-aiact) | `NOASSERTION` ⚠️ | 0 | 2026-08-31 | SUELO | Cumplimiento **por anotación** en Spring Boot: *evidence-as-code* para el Anexo IV |

🔬 = **licencia leída por bytes** (5 de 19). ⚠️ `NOASSERTION` = **el campo de la API no resuelve**; esta KB ha documentado **seis causas distintas** de ese valor y **ninguna** significa «sin licencia». 🔴 **sin fichero** = no se encontró fichero de licencia bajo ninguno de los 11 nombres del sondeo de la flota.

### 🔴 El reparto, que es el hallazgo de esta capa

**13 de 19 son SUELO puro. 2 son TECHO. 1 es AMBOS. 3 no clasificados** (`2051-G7`). ⇒ 🥇 **La capa agéntica de esta puerta sabe CONSERVAR y casi no sabe BORRAR** — y eso es coherente con `2051-R1`: como el AI Act se subordina al RGPD **en la misma frase**, el programador que lee sólo el AI Act **nunca ve el techo.** 📌 **El techo no está ausente por difícil: está ausente por invisible en la fuente que esta capa lee.**

### ⚠️ Lo que NO hay en esta capa, y conviene decirlo antes de que lo pregunte el cliente

- **Ningún repo cubre los tres objetos de `T141`.** Todos conservan la **traza de ejecución**; **ninguno** produce el **expediente de gobernanza** coreano ni la **historia de cambio** de Colorado.
- **Ninguno conoce un suelo que no sea el europeo.** Cero menciones de Corea o de Colorado en los 10 READMEs leídos. El único con tabla sectorial (`aiact-audit-log`) tiene filas de **MiFID II, sanidad y empleo** — las tres de marco europeo/británico.
- 🔴 **Y el riesgo de versión silencioso:** `aiact-audit-log` **< 0.2.0 aceptaba `objectLock` y nunca lo aplicaba** (`2051-R10`). **Fijar `>=0.2.0`.** Una biblioteca que acepta el ajuste y lo ignora **produce un informe verde sin protección**, que es el peor estado posible de este plano.

### Cómo vender esta capa sin prometer lo que no hay

1. **Sí se puede prometer la mitad del suelo, hoy, y en MIT.** `aiact-audit-log` es el punto de partida y está citado a artículo.
2. **No prometas «cumplimiento del AI Act» a un banco** sin leer antes el art. 19(**2**)/26(6)-II: para una entidad financiera el plazo **no es** seis meses, **lo fija el derecho financiero sectorial** (`T144`).
3. **No prometas supresión del art. 17 si el *bucket* ya existe con Object Lock `COMPLIANCE`.** No se puede. Y **no se puede arreglar después**: Object Lock sólo se habilita al crear el *bucket* (`2051-R2`).
4. **Para Corea y Colorado no hay punto de partida abierto** (7 y 28 repos frente a 1.356 de la UE, `T142`): es construcción, y conviene cotizarla como tal.

## Puerta 26 — agentes de notificación de incidente grave (pase 52, 2026-12-12)

**Los seis repos del plano, clonados y medidos uno a uno.** Las filas son reales, verificadas con la sonda que **sí** discrimina (`raw.githubusercontent.com`: 200 a los ficheros reales, 404 a tres rutas inventadas) — **no con `curl -sI` a `github.com`, que devolvió `403` tanto a los quince repos reales como al control inventado y por tanto no verifica nada** (`2052-R7`). **Licencias leídas POR BYTES, no por el campo `spdx_id`.**

| Agente | Repo | Licencia (verificada por bytes) | ★ | Qué hace, y qué NO hace |
| --- | --- | --- | --- | --- |
| DORA Incident Desk | [`CVasilopoulos/dora-incident-desk`](https://github.com/CVasilopoulos/dora-incident-desk) | **MIT** (1.078 B) | 0 | 🥇 **El único del plano que modela el HECHO GENERADOR.** App Forge para Jira Service Management: clasificación de incidente, relojes y borradores de informe. `src/dora.js:234` implementa `min(clasificación+4 h, conocimiento+24 h)` con el caso de clasificación tardía **y prueba propia**. ❌ No cubre el art. 73 del AI Act. |
| AI Incident Reporting MCP | [`CSOAI-ORG/ai-incident-reporting-mcp`](https://github.com/CSOAI-ORG/ai-incident-reporting-mcp) | **MIT** (1.090 B) | 0 | Clasificación y notificación multi-régimen sobre MCP (AI Act art. 73, DORA, NIS2). Tiene `awareness` 3× y `classification` 13×. ⚠️ Dueño con **544 repos** (`2052-R3`). ❌ Omite el plazo de 10 días por fallecimiento. |
| Agent Incident Relay MCP | [`CSOAI-ORG/agent-incident-relay-mcp`](https://github.com/CSOAI-ORG/agent-incident-relay-mcp) | **MIT** (734 B, concesión íntegra, **sin límite de responsabilidad**) | 0 | Se anuncia como *«Article 73 5-clock broadcaster»* a AI Act, DORA, NIS2, RGPD e ISO 42001. 🔴 **`aware` aparece CERO veces en su código**: sus cinco relojes son desplazamientos planos de un único `t0` (`server.py:71`, `{"hours": 360}`). **Útil como esqueleto de transporte MCP, NO como calculadora de plazos.** |
| NIS 2 Notification Schema | [`NISD2/nis2-incident-notification-schema`](https://github.com/NISD2/nis2-incident-notification-schema) | **DUAL** (3.133 B): CC BY 4.0 el contenido + licencia de software el código | 4 | Esquema Zod tipado para el art. 23 de NIS 2 con mapeo a portales nacionales; 22 de 25 ficheros son código. 🥇 **La pieza más reutilizable del plano para EMEA.** ⚠️ GitHub le pone `NOASSERTION` por la dualidad: hay que leer el fichero. |
| Incident Oracle | [`ToolOracle/incidentoracle`](https://github.com/ToolOracle/incidentoracle) | 🔴 **«MIT» de 214 B — MUTILADO: no enumera ni un derecho** | 0 | 12 herramientas MCP para DORA art. 17-23 (clasificación, plazos). **NO USAR SIN ACLARAR LA LICENCIA CON EL AUTOR:** el cuerpo no concede `use/copy/modify/merge/publish/distribute/sublicense/sell` ni conserva el aviso (`2052-R5`). Un `spdx_id` que dice MIT no prueba que el cuerpo lo sea. |
| Incident Reporting Navigator | [`Ansvar-Systems/incident-reporting-navigator-skill`](https://github.com/Ansvar-Systems/incident-reporting-navigator-skill) | **CC BY 4.0** (1.272 B) — **licencia de CONTENIDO** | 1 | *Agent skill* que mapea un incidente a NIS2, RGPD, DORA y CRA. **3 ficheros, CERO de código.** ⚠️ Empotrarla en un producto es distribuir contenido con obligación de atribución, no código permisivo. |

🔴 **Lo que NINGUNO de los seis hace, y es el hueco vendible del pase:** **cero de seis implementan el plazo de 10 días del art. 73 por fallecimiento**, y sólo dos implementan siquiera el general de 15 días (`2052-R4`). **Falta el agente que funcione el día en que el incidente mata a alguien.**

📌 **Regla de compra que sale de esta tabla y cuesta un segundo:** `git clone --depth 1 <repo> && grep -rci aware` sobre el código. En este plano **ordena el mercado al revés que su publicidad** (`2052-R2`).

---

## Pase 53 (2026-12-13) — la capa de la ENMIENDA: cuatro agentes/parsers permisivos, y ninguno modela la corrección

Censo del plano de la **Puerta 27** (rectificar un informe ya presentado). **Las cuatro filas son MIT y las cuatro están verificadas por `ls-remote` con rama resuelta**; la quinta y sexta se incluyen **porque son el contraejemplo**, no la recomendación.

| Agente / parser | Repo | Licencia | ★ | Qué hace en el plano | `amend` en código |
| --- | --- | --- | --- | --- | --- |
| edgarParser | [`rsljr/edgarParser`](https://github.com/rsljr/edgarParser) | **MIT** | 105 | Parsea EDGAR; **lee `isAmendment` y `amendmentType`** de la portada del 13F | 2 ficheros (sólo el flag) |
| alpha-pulse | [`andersonvc/alpha-pulse`](https://github.com/andersonvc/alpha-pulse) | **MIT** | 8 | Analizador de 8-K en tiempo real para modelado financiero | **0** |
| edgar-parser | [`henrysouchien/edgar-parser`](https://github.com/henrysouchien/edgar-parser) | **MIT** | 2 | Datos estructurados de 10-Q/10-K/8-K | **0** — pero es el único con `8-K/A` |
| breach-notification-decision-tool | [`beeristasty/breach-notification-decision-tool`](https://github.com/beeristasty/breach-notification-decision-tool) | **MIT** | 0 | CLI que evalúa un escenario de brecha contra CA, NY, TX y AR | **0** |
| py-sec-edgar | [`ryansmccoy/py-sec-edgar`](https://github.com/ryansmccoy/py-sec-edgar) | `NOASSERTION` (campo) | 127 | Descarga y extrae estructura de EDGAR | no medido |
| sec-edgar-toolkit | [`stefanoamorelli/sec-edgar-toolkit`](https://github.com/stefanoamorelli/sec-edgar-toolkit) | **AGPL-3.0** | 43 | Acceso a datos financieros de EDGAR (Python/TS) | no medido |

🔴 **Lo que NINGUNO de los seis hace, y es el hueco vendible del pase: ninguno calcula el vencimiento de una enmienda.** El numeral `71` —los 71 días naturales del item 9.01(b)(2)— aparece **cero veces** en los cuatro repos medidos por `grep`, y la única ocurrencia de `8-K/A` en código ejecutable (`henrysouchien/edgar-parser:edgar_parser/earnings_8k.py:175`) lo mete en una tupla **junto al `8-K` original y lo trata igual**:

```python
if item_type in ("8-K", "8-K/A"):
```

⇒ 📌 **La enmienda, en el ecosistema abierto, es una CADENA en una lista de tipos de formulario. Nunca una REGLA.** Un agente que sepa *que* un documento es una enmienda no sabe **cuándo vencía**, **de qué pendía** ni **a qué informe corrige**. **Las tres cosas son el producto.**

⚠️ **Y la advertencia de licencia que decide la arquitectura, igual que en los pases 48-52: `stefanoamorelli/sec-edgar-toolkit` es AGPL-3.0** — el más capaz del grupo y el que **no se empotra**. Corre tal cual, detrás de una API. **`ryansmccoy/py-sec-edgar` da `NOASSERTION` en el campo y su `LICENSE` no se ha leído en este pase: no se afirma su familia (`2053-G7` de licencias).**

📌 **Regla de compra del plano, y cuesta un segundo:** `git clone --depth 1 <repo> && grep -rci amend --include='*.py' --include='*.js'` **excluyendo lockfiles**. En este plano **no ordena el mercado: lo declara vacío**, que es un resultado más útil que un ranking.

## Puerta 28 — la capa de la LEGITIMACIÓN: quién puede presentar por cuenta de otro (quincuagesimocuarto pase, 2026-12-15)

El pase 53 midió **cuándo** se rectifica. Éste mide **quién puede hacerlo**, y el censo
arranca con una medición que cambia cómo se lee la tabla: 🔴 **el art. 73 del AI Act nombra
CINCO actores y NINGUNO de ellos es un representante.** Medido sobre el espejo con
procedencia declarada: `provider` ×10, `deployer` ×5, `market surveillance authorit*` ×3,
`notified body` ×1, `Commission` ×2 — y `authorised representative` **×0**, `on behalf of`
**×0**, `successor` **×0**, `importer` **×0**, `distributor` **×0**.

⇒ 🥇🥇🥇 **LA LEGITIMACIÓN NO ESTÁ COLOCADA JUNTO AL DEBER.** El equipo que implementa el
art. 73 lee el art. 73, encuentra cinco actores, ninguno es un apoderado, y concluye «lo
presenta el *provider*». Para un *provider* de tercer país eso es operativamente imposible
sin su representante — y **el Reglamento no dice cómo se salva ese hueco.** El hueco está en
la ley, no en la lectura.

| Agente | Repo | Licencia (verificada por bytes) | ★ | Qué hace, y qué NO hace |
| --- | --- | --- | --- | --- |
| edgartools | [`dgunning/edgartools`](https://github.com/dgunning/edgartools) | **MIT** | 2.969 | 🥇 **El ÚNICO de seis repos EDGAR censados que modela la legitimación y no sólo la descarga:** `filer` ×809, `8-K/A` ×46, **`8-K12B` ×15**, **`power of attorney` ×18**. Es el único que sabe que el formulario de SUCESIÓN existe. No presenta: lee. |
| eu-ai-act-mcp | [`lexbeam-software/eu-ai-act-mcp`](https://github.com/lexbeam-software/eu-ai-act-mcp) | **MIT** | 4 | Servidor MCP con herramientas deterministas sobre el articulado del AI Act; sirve el texto a un agente sin que el agente lo alucine. **No modela el mandato del art. 22** — ningún repo censado lo hace. |
| eu-ai-act-toolkit | [`AbdelStark/eu-ai-act-toolkit`](https://github.com/AbdelStark/eu-ai-act-toolkit) | **MIT** | 8 | Clasificación de riesgo y cumplimiento del AI Act. Útil como esqueleto de clasificación; **la capa de quién presenta está ausente**, que es precisamente el hueco de esta Puerta. |
| EU AI Act Knowledge Graph | [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph) | **MIT CON EXCLUSIÓN DE ÁMBITO** (bytes; `NOASSERTION`) — el MIT cubre `tools/` y el contenido editorial generado; **NO cubre el texto del Reglamento reproducido en `EU-AI-Act-Vault/`** (© UE, política de reutilización) | 0 | El articulado como grafo navegable con `duty_bearers` **tipados en el frontmatter** — el único del censo que declara el sujeto obligado como DATO y no como prosa. Base natural para la matriz de legitimación. |
| VerifyWise | [`verifywise-ai/verifywise`](https://github.com/verifywise-ai/verifywise) | `NOASSERTION` (campo) 🔴 | 382 | Plataforma de gobierno de IA y evaluaciones con seguimiento de controles del AI Act. **La licencia decide la arquitectura: va DEBAJO por API, nunca enlazada**, hasta resolver los bytes. |
| awesome-eu-ai-act | [`morganrcu/awesome-eu-ai-act`](https://github.com/morganrcu/awesome-eu-ai-act) | **sin fichero de licencia** | 34 | Índice curado de herramientas y estándares del AI Act. Sirve como mapa de entrada al plano; **no es sustrato**, y sin concesión no se vendoriza. |

**Seis filas, seis repos reales, seis licencias leídas.** No hay una séptima porque no la
hay: la capa del *apoderamiento* en IA no tiene producto abierto, y eso se dice en vez de
rellenarse.

🔴 **Y la medición que invalida un recuento entero, propio y ajeno.** `"filer agent"` da
**201.728** resultados en `search/code`. En una muestra de **30**, los que tratan de la
representación legal son **0**: son *proFILER AGENTs* de JVM — `jvm-profiler`,
`async-profiler`, `gprofiler`, `stackimpact`. 🥇🥇🥇 **ENTRECOMILLAR NO ANCLA FRONTERAS DE
PALABRA: `"filer agent"` ⊂ `profiler agent`.** Medido: `"profiler agent"` = **203.776**, y
`"filer agent" NOT profiler` = **318**. ⇒ **Un sobrerrecuento de 634×, que muere con un solo
operador.** Es un modo NUEVO, distinto de la polisemia (`DORA`, `8-K/A`): allí un token
tenía dos sentidos; aquí **el token ni siquiera es un token, es un subcadena de una palabra
más larga.** 🔧 **El remedio no es entrecomillar más: es medir la SUPERCADENA sospechosa y
restar.**

---

## 🚪 Puerta 29 (pase 55, 2026-12-15) — los agentes que pueden sostener un mandato con fecha de fin

**Plano:** el deber que **sobrevive al mandato que lo creó** (art. 22(3)(b) y 54(3)(b) del AI Act,
medidos este pase sobre 7 y 5 espejos). Lo que sigue no son «agentes de cumplimiento»: son los
marcos sobre los que Globant puede construir el que falta.

🔴 **ADVERTENCIA DE CANAL, MEDIDA EN ESTE PASE, QUE AFECTA A CÓMO SE LEE ESTA TABLA.** La
verificación por `curl -sI https://github.com/owner/repo` **no discrimina en este entorno**: devuelve
`403` tanto para `apache/ofbiz-framework` como para `gmilano/este-repo-no-existe-xyz123`. **Las filas
de abajo NO están verificadas por ese canal.** Están verificadas por los dos que sí funcionan:
**`git ls-remote` (resuelve) y `search/repositories repo:owner/name` (sigue en esta dirección)**, y
**18/18 dieron PRESENTE en ambos**. Metadatos del índice, `2026-12-15`.

| Agente | Repo | Licencia | ★ | `pushed_at` | Para qué sirve en el plano de la Puerta 29 |
| --- | --- | --- | --- | --- | --- |
| **OpenHands** | [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | **MIT** | 95.587 | 2026-12-15 | Agente de ingeniería; el que materialmente escribe el esquema de custodia y sus pruebas. 🔴 **Antes `All-Hands-AI/OpenHands`: se mudó de organización** (hallazgo 8) |
| **CrewAI** | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | **MIT** | 61.899 | 2026-12-15 | Roles explícitos: modela `representante` / `sucesor` / `autoridad` como agentes con deberes distintos |
| **LangGraph** | [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | **MIT** | 46.347 | 2026-12-14 | Grafo con estado durable: el único de la tabla cuyo modelo de ejecución **sobrevive a la terminación de un paso**, que es la forma del problema |
| **OpenAI Agents SDK** | [`openai/openai-agents-python`](https://github.com/openai/openai-agents-python) | **MIT** | 31.259 | 2026-12-15 | Ligero, con *handoffs* de primera clase — el vocabulario más cercano al traspaso que el Reglamento no regula |
| **Semantic Kernel** | [`microsoft/semantic-kernel`](https://github.com/microsoft/semantic-kernel) | **MIT** | 28.881 | 2026-12-15 | Vía .NET para el cliente corporativo europeo; se está plegando en `agent-framework` |
| **Pydantic AI** | [`pydantic/pydantic-ai`](https://github.com/pydantic/pydantic-ai) | **MIT** | 21.710 | 2026-12-15 | Salidas tipadas: convierte «¿quién custodia?» en un modelo validado, no en prosa |
| **Microsoft Agent Framework** | [`microsoft/agent-framework`](https://github.com/microsoft/agent-framework) | **MIT** | 352 | 2026-12-15 | Sucesor declarado de Semantic Kernel. ⚠️ **352 ★: inmaduro, se registra por trayectoria, no se recomienda aún** |

**Siete filas, siete repos reales, siete licencias MIT verificadas, cero filas de ejemplo.**

🔧 **Y la lectura honesta de la tabla: ninguno de los siete sabe qué es un mandato.** La pregunta de
la Puerta 29 —*¿quién custodia el expediente cuando el mandato muere?*— **no tiene hoy ningún agente
que la responda**, y por eso el valor de esta tabla está en la columna de la derecha, no en las ★.

## 🚪 Puerta 30 (pase 56, 2026-12-17) — el agente que vigila un ASIENTO, no un mandato

La Puerta 29 preguntó quién custodia el expediente cuando el mandato muere. La **Puerta 30** mide el
**hueco temporal** y encuentra que lo que queda roto no es el expediente: es **el asiento registral**.
Art. 22(3)(e) del AI Act hace del *«ensure that the information … is correct»* una **tarea del
mandato**, y el art. 22(4) extingue el mandato ⇒ **el acto que vuelve falso el asiento es el mismo que
extingue el deber de corregirlo** (medido en 6 espejos de 6 dueños; detalle en `agents/trending.md`).

🔧 **Lo que eso cambia para la capa agéntica:** el agente útil aquí **no vigila un documento, vigila
una AFIRMACIÓN PUBLICADA sobre el mundo** y la compara con el estado real. Es un agente de
**reconciliación de registro**, no de gestión documental — y esa es una categoría que este plano no
había pedido en 29 puertas.

### Lo que SÍ existe, verificado este pase

| Agente / librería | Repo | Licencia (bytes leídos) | ★ | Rama | Encaje con el plano de la Puerta 30 |
| --- | --- | --- | --- | --- | --- |
| Políticas de cumplimiento en `rego` | [`ynotbhatc/rego_policy_libraries`](https://github.com/ynotbhatc/rego_policy_libraries) | **Apache-2.0** (`11.357 B`) | 26 | `main` | 🥇 **Lo más cercano que existe.** Implementa el **representante autorizado de la CRA (art. 18)** con pruebas y un estado explícito *«applicability not determined»*. **Pero es de otro reglamento** y **no modela el intervalo**: `terminate`=0, `successor`=0, `withdraw`=0, `cease`=0, `expiry`=0, `valid_until`=0, `end_date`=0, `gap`=0; sólo `termination`=1, y clasificado como `good_practice` |
| Derecho europeo como objeto formal | [`pzauner/eu-law-lean`](https://github.com/pzauner/eu-law-lean) | **MIT** (`1.084 B`) | 1 | `main` | La NIS2 en el demostrador **Lean**. No es un agente: es la pieza que permitiría **demostrar** que un estado de cumplimiento se sigue de la norma, en vez de afirmarlo |
| Skills de LGPD | [`goul4rt/lgpd-skills`](https://github.com/goul4rt/lgpd-skills) | **MIT** (`1.064 B`) | **387** | `main` | La capa agéntica LATAM que mi propio sobre dio por inexistente. Cubre el deber del **encarregado**, que es el lado brasileño de esta puerta |
| Corpus ANPD con procedencia | [`manfredjr/legal-br`](https://github.com/manfredjr/legal-br) | **MIT** (`1.075 B`) | 0 | `main` | Fuente del texto del DOU de la **Res. CD/ANPD 18/2024**. ⚠️ Contenido **CC BY-ND 3.0**: el MIT del repo **no cubre lo republicado** |

### El cero, dicho con la forma con que se midió

**No hay ningún agente que reconcilie un asiento registral contra el estado del mandato.** El cero se
midió con **tres ejes** (frase, AND-de-palabras, fragmento de símbolo) y **cambió con el eje**: la
frase encontró el **texto**, el AND-de-palabras encontró **vocabularios de tokenizador** (ruido
estructural, `#342`) y el símbolo encontró **la implementación de la CRA**. 📌 **Por eso este cero se
publica con su forma al lado: es cero de OFERTA ENTREGABLE para el AI Act, y NO es cero de
existencia para la figura.** El pase 55 habría escrito «cero» a secas.

> **Lo vendible hoy no es un agente de catálogo: es el `PartyRelationship` + `CustodyObligation` +
> `RegistryAssertion` de la `Receta 173`, construido sobre la plataforma donde ya vive el registro
> del cliente.** El hueco es de la norma, no del mercado, y se cubre con esquema, no con modelo.
