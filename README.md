---
industry: enterprise
region: Global
updated: 2026-11-30
---

# 🏢 Enterprise KB

> Knowledge base de la industria **Enterprise** para Globant AI Studios.
> SAP, Salesforce, ServiceNow, HubSpot integrations, ERP/CRM agentico

## Estructura

```
enterprise-kb/
├── agents/        # Agentes AI open source de la industria
├── repos/         # Repos MIT/Apache como punto de partida
├── verticals/     # Plataformas verticales customizables con AI
├── intel/         # Mercado, players, tendencias
├── compose/       # Recetas: cómo componer soluciones
└── ingest/        # Scripts de actualización automática
```

## Uso

1. **Nuevo engagement**: leer `intel/market.md` + `repos/foundations.md`
2. **Proponer solución AI**: `agents/top.md` + `compose/patterns.md`
3. **Mantenerse al día**: correr `ingest/update.sh` semanalmente

## Estado de la KB — medido, no estimado (trigesimosegundo pase, 2026-11-30)

| Medida | Valor |
|---|---|
| Archivos de contenido | 9 (8 + README) |
| Líneas de contenido | **27.343** (+770 sobre el árbol real del pase 31) |
| Direcciones de repositorio distintas | **972** (+22) |
| …en `github.com` | **951** (+22) |
| …en `gitlab.com` | 21 (este plano **no añadió ninguna**: es 100 % GitHub, medido) |
| Direcciones **probadas** este pase | **23 una a una** — **23/23 vivas** por `git ls-remote --symref`, rama por defecto registrada y licencia **leída byte a byte** del fichero, **más un control negativo deliberado** (`gmilano/this-repo-does-not-exist-negative-control` → **DEAD**, el único del conjunto) |
| …de ellas **nuevas** para la KB | **22**, por **diferencia de conjuntos** con el mismo regex contra `HEAD` (950 → 972), **0 direcciones perdidas**. La 23ª es `sigstore/rekor`, que ya estaba y se re-verifica porque **en este plano cambia de papel** |
| Recetas numeradas en `compose/patterns.md` | **74** (+72 a 74) |
| Tendencias numeradas en `intel/trends.md` | **63** (+61 a 63) |
| Clases de licencia registradas | **25** (**+1: AGPL-3.0 por referencia CON descargo de garantía, limitación de responsabilidad y CLÁUSULA DE FORO** — `openIMIS`, 1.852 B, derecho público suizo, tribunal de **Berna**: **la primera licencia en 972 direcciones que nombra un TRIBUNAL**) |
| Formas registradas de equivocarse | **83** (+T118 con tres variantes, T119, T120, T121, T122, T123) |
| Tablas / cabeceras+separador / **tablas sin filas de datos** / **cabeceras compiladas como dato** / **descuadres de celda** | **430 / 430 / 0 / 0 / 0** sobre los 8 ficheros de contenido (recorrido estricto, **consciente de bloques de código**, con `re.split(r'(?<!\\)\|', row)` para no partir por pipes escapados) |
| Filas de datos de tabla | **2.188** (+65). **Y por primera vez en cinco pases NO hay brecha de método:** el mismo detector contra el árbol del pase 31 da **415 tablas / 2.123 filas**, que es **exactamente** lo que declara su bloque. El contador de tablas quedó reconciliado |
| Preguntas registradas como **sin resolver** | **41** (+3: si las **aseguradoras europeas** están excluyendo la IA en paralelo a los endosos ISO norteamericanos —**no se halló ni una fuente**—; si la fecha que gobierna la Dir. (UE) 2024/2853 es **«después del 8»** o **«después del 9»** de diciembre de 2026, pendiente de leer la corrección de errores en el DOUE; y si la responsabilidad del `PL 2338/2023` brasileño vive en el **art. 27 §1** o en los **arts. 32-33**, y si el texto está en el Núcleo de Redacción del Senado o ya en la Cámara —**las fuentes se contradicen en ambas cosas**) |

> **Nota de contabilidad, y es honesta en los dos sentidos.** Las **líneas** cuadran al byte: el bloque
> del pase 31 declaraba **26.573** y este detector mide **26.573** para ese mismo árbol. Las
> **tablas** cuadran por primera vez (415 / 2.123, declarado e igual a lo medido). **Pero las
> direcciones no:** el bloque del pase 31 declaraba **951** y el mismo regex con el que se midió este
> bloque da **950** para ese `HEAD` — **una dirección de diferencia, y es de MÉTODO de recuento, no de
> contenido** (este regex normaliza a minúsculas y recorta el punto final). **Sexta brecha de método
> registrada**, y la razón de que los deltas se calculen siempre **por diferencia de conjuntos** y no
> restando las cifras declaradas.

> **Lea esto antes de prometer que un agente puede operar sin seguro.** Treinta y un pases
> construyeron treinta y un límites —lectura, escritura, procedencia, contención, borrado, pesos,
> accesibilidad, consumo, idioma, documento fiscal, calendario, sistema heredado, ciclo de vida, voz,
> tenencia, remitente, firma, contraparte, interruptor, cambio, empleado, precio, acuerdo y activo
> físico— **y los treinta y uno terminan en un registro, un documento, una persona o una máquina.
> Ninguno terminaba en un PAGADOR.** Medido antes de buscar sobre **26.573 líneas**: **32 términos en
> cero** (`underwrit`, `siniestro`, `póliza`, `indemniz`, `actuari`, `reinsur`, `Solvency`,
> `loss ratio`, `E&O`, `D&O`, `NAIC`, `escrow`, `insolven`, `2024/2853`, `product liability`, `AILD`,
> `openIMIS`, `chainladder`, `OpenQuake`, `AIID`, `AVID`, `trillian`, `chain of custody`,
> `burden of proof`, `prueba judicial`…).
> **EL CONTRASTE ESTÁ EN EL PROPIO CORPUS:** `warranty` aparecía **4 veces y las cuatro son el
> *descargo* de una licencia**; `liability` **6 y ninguna es un régimen de responsabilidad**;
> `in-toto` **47** y `sigstore` **49**. **Esta KB leyó 24 clases de licencia byte a byte para saber
> exactamente cómo el proveedor SE EXIME de responder, y en 950 direcciones no preguntó ni una vez
> quién PAGA. Sabía firmar el registro y no sabía quién está obligado a producirlo ante un juez.**
>
> **EL HALLAZGO: ES EL PRIMER LÍMITE EN QUE LA AUSENCIA DEL REGISTRO DECIDE EL CASO.** Los 31
> anteriores pedían un expediente **porque alguien podía preguntar** —un regulador, un auditor, un
> inspector—. La **Dir. (UE) 2024/2853** debe estar transpuesta el **2026-12-09** —**nueve días
> después de este pase**—, su **art. 4(1) hace del *software*, IA incluida, un producto**, el régimen
> es **sin culpa** (defecto + daño + nexo), el **art. 7(2)(c) convierte «seguir aprendiendo» en factor
> de defectuosidad** y **la no revelación de la documentación en el proceso PRESUME el defecto.**
> **El log del agente deja de ser observabilidad y pasa a ser defensa procesal: un registro que no se
> puede producir ante un juez no es un registro incompleto, es una presunción en contra.** Y la
> **AILD está RETIRADA** (DOUE **C/2025/5423**, 2025-10-06) **porque la PLD revisada ya cubre software
> e IA**: «la UE retiró la responsabilidad de la IA» es **exactamente del revés**. Tercera vez en
> cinco pases que el aplazamiento del AI Act no mueve el deber real (28: derecho laboral; 31:
> seguridad del producto; 32: responsabilidad por producto).
>
> **Y LA OFERTA ES UN HOMÓNIMO, medido en la API, no intuido.** `insurance in:name stars:>300` →
> **2 repos en todo GitHub**, y los dos son **corpus de preguntas y respuestas en chino** (uno sin
> escribir desde **2017-01-16**). `claims in:name stars:>100` → **4**: *claims* de **JWT**, una
> competición de Kaggle de 2016, **un mod de Minecraft** de parcelas y una base de datos en memoria de
> 2017. **Ninguno es un siniestro.** Frente a eso, `actuarial` devuelve **14 repos vivos por encima de
> 50 ★**. **El gradiente que decide la propuesta: la matemática de la pérdida es permisiva, viva y
> medible (`chainladder-python` MPL-2.0 293 ★, `lifelib` MIT 230 ★, `OasisLMF` BSD-3 174 ★); el
> registro producible es permisivo y grande (`trillian` Apache-2.0 3.766 ★); el almacén inmutable
> favorito es BSL (`immudb` 9.056 ★); y el sistema de registro de la reclamación NO EXISTE — el único
> creíble, `openIMIS`, tiene 13 ★ y su licencia elige el tribunal de Berna.** Cuarta confirmación
> seguida de la ley de los pases 26, 28 y 31 —**la capacidad se regala, la prueba se factura**— y la
> primera en que lo que falta **no es el expediente de un regulador, sino el de un pagador**.
>
> **LAS CUATRO VERTIENTES SON DISTINTAS, Y DOS SON OPUESTAS. EMEA:** la única con fecha, y cae en
> nueve días; **hueco declarado: nadie publica si las aseguradoras europeas excluyen en paralelo.**
> **NA:** nadie movió la ley, **movieron la póliza** — endosos ISO **CG 40 47 / CG 40 48 / CG 35 08**
> desde enero de 2026 (**y `CG 40 48` toca sólo la Cobertura B, no el daño corporal**), exclusión
> **«absoluta»** de W. R. Berkley en D&O/E&O/fiduciaria que alcanza el **«desarrollo»** —o sea, al
> integrador—, y un mercado afirmativo pequeño (Armilla/Lloyd's, AIUC-1, aiSure de Munich Re,
> Counterpart). **APAC:** la carga de la prueba **NO se invierte** —el *software* no es «producto» en
> la ley japonesa de PL y es disputado en la coreana, y la Ley Marco coreana (en vigor 2026-01-22)
> **no crea presunción causal**—, de modo que **es el primer límite de los 32 en que «registrar menos»
> es la respuesta localmente racional**, y por eso **la política global de evidencia debe fijarse al
> nivel de EMEA o quedará fijada de hecho al de APAC**. **LATAM:** el hallazgo es que **el artículo de
> responsabilidad objetiva fue BORRADO** del `PL 2338/2023` y sustituido por una remisión al **CDC**,
> **así que en relación de consumo el deber ya existe hoy y no espera a la ley**; y la oferta local es
> **cero** — ni un proyecto con domicilio LATAM ni un huso LATAM en las 23 direcciones verificadas.
>
> **Límite declarado.** Licencias, bytes, ramas por defecto, estrellas y fechas de escritura son
> **byte a byte o carril de API**. **Todo lo normativo y todo lo de mercado asegurador es de fuente
> secundaria:** no se leyeron en primario el DOUE de la Dir. (UE) 2024/2853 **ni su corrección de
> errores del 2026-05-07**, ni el aviso C/2025/5423, ni los formularios ISO de Verisk, ni la
> presentación tarifaria de W. R. Berkley, ni el estatuto japonés de PL o la guía de METI del
> 2026-04-09, ni la PLA coreana, ni el texto consolidado del `PL 2338/2023`. **Las dos cifras de
> mercado que circulan —el «>80 % de solicitudes de exclusión aprobadas» (CSIS citando a *The
> Information*, 2026-04-23) y las «90 de 112 combinaciones excluidas»— son de segunda mano y NO se
> verificaron: no cuantificar una exposición de cliente con ellas.**

## Estado de la KB — medido, no estimado (trigesimoprimer pase, 2026-11-30)

| Medida | Valor |
|---|---|
| Archivos de contenido | 9 (8 + README) |
| Líneas de contenido | **26.573** (+563 sobre el árbol real del pase 30) |
| Direcciones de repositorio distintas | **951** (+25) |
| …en `github.com` | **930** (+25) |
| …en `gitlab.com` | 21 (este plano **no añadió ninguna**: es 100 % GitHub, medido) |
| Direcciones **probadas** este pase | **20 una a una** — **20/20 vivas** por `git ls-remote --symref`, rama por defecto registrada y licencia **leída byte a byte** del fichero, **más un control negativo deliberado** (repo inexistente → `DEAD`, el único del conjunto) |
| …de ellas **nuevas** para la KB | **25**, por **diferencia de conjuntos** con el mismo regex contra `HEAD` (926 → 951), **0 direcciones perdidas** |
| Recetas numeradas en `compose/patterns.md` | **71** (+69 a 71) |
| Tendencias numeradas en `intel/trends.md` | **60** (+58 a 60) |
| Clases de licencia registradas | **24** (este pase **no añadió clase**: BSL 1.1 y BSD-3-Clause ya estaban; lo nuevo es el **suelo de versión** dentro de BSL, T114) |
| Formas registradas de equivocarse | **77** (+T114 a T117) |
| Tablas / cabeceras+separador / **tablas sin filas de datos** / **cabeceras compiladas como dato** / **descuadres de celda** | **415 / 415 / 0 / 0 / 0** sobre **los 8 ficheros de contenido** (recorrido estricto, **consciente de bloques de código**, con `re.split(r'(?<!\\)\|', row)` para no partir por pipes escapados) |
| Filas de datos de tabla | **2.123** (+37). **Medido con el MISMO detector contra el árbol del pase 30, que da 407 tablas / 2.086 filas** — y no contra las 398 / 2.042 que declara el bloque rancio del pase 29: **frente al bloque del pase 29 la diferencia NO es brecha de método: es el contenido que el pase 30 añadió sin actualizar el bloque** (+9 tablas, +44 filas). **Pero el propio mensaje de commit del pase 30 declara 410 tablas / 2.941 filas, que este detector NO reproduce sobre ESE MISMO árbol: ahí sí hay brecha de método, y es la quinta registrada.** |
| Preguntas registradas como **sin resolver** | **38** (+3: cuál es la **capacidad real de los organismos notificados** para máquinas antes del 2027-01-20; si el **Anexo I Parte A** o el **Anexo III** es la ubicación correcta de las categorías de IA —las fuentes de proveedor discrepan—; y si el *boilerplate* Apache de 738 B de `mcp-scada` constituye concesión eficaz por referencia) |

> **Nota de contabilidad, y es la MISMA que el pase 26 registró del pase 25: el bloque anterior era del
> PASE 29 porque EL PASE 30 EMPUJÓ CONTENIDO SIN ACTUALIZARLO.** Por eso los deltas de este bloque se
> miden **contra el árbol real de `HEAD`** y no contra la tabla rancia. Y la **brecha de método** vuelve
> a aparecer, **quinta vez**: el bloque del pase 29 declaraba **903** direcciones y **el mismo regex con
> el que se midió este bloque da 926 para ese `HEAD`** — la diferencia es **de método de recuento, no de
> contenido**, y es la razón de que el delta se calcule por diferencia de conjuntos.
> `umbertogriffo/Predictive-Maintenance-using-LSTM` y
> `jiaxiang-cheng/PyTorch-Transformer-for-RUL-Prediction` **se nombran en prosa y no como enlace, y por
> eso no entran en el recuento** — misma regla de los pases 24, 25, 27 y 29.

> **Lea esto antes de prometer que un agente puede operar una máquina.** Treinta pases construyeron
> treinta límites —lectura, escritura, procedencia, contención, borrado, pesos, accesibilidad, consumo,
> idioma, documento fiscal, calendario, sistema heredado, ciclo de vida, voz, tenencia, remitente,
> firma, contraparte, interruptor, cambio, empleado, precio y acuerdo— **y los treinta terminan en un
> registro, un documento o una persona. Ninguno terminaba en MATERIA.** Medido antes de buscar sobre
> **26.378 líneas**: **40 términos en cero**, con `EAM` **0 real** de 237 aparentes, `CMMS` **0**,
> `work order` **0**, `OPC UA` **0**, `FMEA` **0**, `MTBF`/`MTTR` **0**, `2023/1230` **0**,
> `ISO 13849` **0**, `NR-12` **0**. **El contraste:** el pase 27 inventarió la red con **NetBox,
> Apache-2.0, 21.963 ★**, y `failure mode` aparecía **23 veces** — las 23 de un agente o una licencia,
> **ninguna de un equipo**. **Esta KB sabía inventariar un router antes de saber inventariar una bomba.**
>
> **EL HALLAZGO: LA FECHA DEL AI ACT SE MOVIÓ Y LA DE MÁQUINAS NO.** El **Omnibus Digital** —Reg. (UE)
> **2026/1744**, 2026-07-08— modifica el AI Act, la seguridad aérea **y el Reglamento de máquinas**, y
> lleva la IA de alto riesgo **en productos** al **2028-08-02**. Pero el **Reg. (UE) 2023/1230** se
> aplica desde el **2027-01-20** —fecha que una corrección de errores fijó frente a un 14 de enero mal
> impreso— y su **Anexo I Parte A** mete los componentes de seguridad con **comportamiento autoevolutivo
> basado en aprendizaje automático** en la vía de **ORGANISMO NOTIFICADO**. El cliente que oyó
> «aplazaron el AI Act» cree que tiene hasta 2028: **el deber de máquinas aterriza diecinueve meses
> antes y exige un tercero.** Segunda vez en cuatro pases que el aplazamiento no mueve el deber real —
> en el pase 28 lo adelantaba el derecho laboral; aquí, el **derecho de seguridad del producto**.
>
> **Y LA OFERTA SE REFUTÓ A SÍ MISMA EN LA CIMA.** Este pase empezó con «la telemetría es permisiva y
> enorme» y **los ficheros de licencia lo desmintieron**: `thingsboard` (**22.745 ★**) y `emqx`
> (**16.966 ★**) son **BSL 1.1** — **39.711 ★ que no se despliegan a escala sin comprar** (≤100
> dispositivos y una instalación; **un solo nodo**). **T114: la línea `Licensed Work` nombra un SUELO DE
> VERSIÓN** («4.4.0 or later», «5.9.0 or later») y por debajo gobierna la Apache-2.0 anterior, así que
> la ruta permisiva **no es una ausencia, es un fork congelado con número de versión** — y se cotiza
> como adopción de mantenimiento. La cadena limpia existe y está medida: `nanomq`/`magistrala`,
> `node-opcua`, `questdb`, `FUXA`.
>
> **EL GRADIENTE QUE DECIDE LA PROPUESTA, Y VA POR DISTANCIA AL SENSOR:** sensor y protocolo =
> **permisivo y enorme**; plataforma IIoT = **BSL**; sistema de registro de la orden de trabajo = **un
> solo proyecto creíble y es AGPL-3.0** (`Grashjs/cmms`, 881 ★); matemática de fiabilidad = permisiva y
> **58 ★** (`ramstk`, BSD-3); **seguridad de máquinas y conformidad = NO EXISTE** — el único repo de
> marcado CE del registro, `safemachine-ce`, **no tiene fichero de licencia y tiene 0 ★**.
> **Se puede construir el camino al actuador y no se puede empaquetar el registro de lo que se hizo con
> él.** Tercera confirmación seguida de la estructura de los pases 26 y 28 —**la capacidad se regala, la
> prueba se factura**— y la primera en que el fallo **no produce una reclamación, produce un lesionado**.
>
> **Y LAS CUATRO VERTIENTES COMERCIALES SON DISTINTAS. NA:** no hay ley nueva, hay una norma de **1989**
> a punto de reabrirse —LOTO de OSHA, **RIN 1218-AD00**, propuesta prevista para **nov-2026**, con
> **interruptores remotos, circuitos de control y robótica** en el alcance—, ⚠️ pero **una entrada de
> agenda no es una norma publicada** y **OSHA no tiene estándar de robots**. **EMEA:** la única región
> con fecha, y es la que no se movió; **hueco declarado: nadie publica la capacidad de los organismos
> notificados**. **APAC:** la única donde el deber es **penal y personal** —ley coreana de accidentes
> graves, **101 sentencias y 6 con prisión efectiva a mar-2026**, **15 años** al consejero delegado de
> Aricell— y **la guía de proveedor coreana dice que adoptar un sistema con IA NO descarga la
> obligación**. **LATAM:** el hallazgo es que **la actualización que todo el mundo vende no existe** —la
> «NR-12 atualizada 2026» **no está en fuente oficial** y la última modificación real es la **Portaria
> MTE nº 344 de 2024-03-21**—, la oferta local es **cero en dos idiomas** y **no hay un solo huso LATAM
> en el conjunto verificado**; el deber duro entra **por el contrato de exportación**.
>
> **Límite declarado.** Licencias, ramas, fechas de commit y estrellas son **byte a byte o carril de
> git**. **Todo lo normativo es de fuente secundaria:** no se leyeron en primario el DOUE de 2023/1230
> ni su Anexo I, ni el Reg. 2026/1744, ni reginfo.gov / Federal Register para RIN 1218-AD00, ni el
> estatuto coreano o los avisos del MOEL, ni la NR-12 en el **Diário Oficial da União**.
> **No citar a un cliente** la «NR-12 2026» de los blogs comerciales.


| Medida | Valor |
|---|---|
| Archivos de contenido | 9 (8 + README) |
| Líneas de contenido | **25.684** (+720) |
| Direcciones de repositorio distintas | **903** (+26) |
| …en `github.com` | **881** (+26) |
| …en `gitlab.com` | 22 (este plano **no añadió ninguna**: es 100% GitHub, medido) |
| Direcciones **probadas** este pase | **27 una a una** — **27/27 vivas** por `git ls-remote` **después** de escribirlas, rama por defecto registrada y licencia **leída byte a byte** del fichero |
| …de ellas **nuevas** para la KB | **26**, por diferencia de conjuntos con **el mismo regex** contra `HEAD` (855 → 881), **0 direcciones perdidas** |
| Recetas numeradas en `compose/patterns.md` | **65** (+63 a 65) |
| Tendencias numeradas en `intel/trends.md` | **54** (+52 a 54) |
| Clases de licencia registradas | **24** (**+1: `Fair Core License 1.0 (FCL-1.0-ALv2)`**, medida en **0** apariciones antes de este pase) |
| Formas registradas de equivocarse | **73** (+T111 a T113) |
| Proyectos parados-o-archivados pero recomendados por terceros | **28** (+`uselotus/lotus`, **que ningún oráculo de la API declara parado**) |
| Tablas / cabeceras+separador / **tablas sin filas de datos** / **cabeceras compiladas como dato** | **398 / 398 / 0 / 0** (recorrido estricto: toda cabecera exige separador, y toda tabla exige ≥1 fila con alguna celda no vacía; ejecutado sobre los 8 ficheros de contenido) |
| Filas de datos de tabla | **2.042** ⚠️ **con el método declarado al lado** (recorrido estricto). El bloque del pase 28 declaraba **2.794 filas / 391 cabeceras** con **otro** detector: **4ª vez que esta KB registra una brecha de método en un contador propio.** **El número sin el método no es un dato.** |
| Preguntas registradas como **sin resolver** | **35** (+3: si el núcleo de Kill Bill exige uso **pre-agregado** y si *Aviate* es la única salida —afirmado por un **competidor**, no corroborado—; si existe sucesor mantenido de `uselotus/lotus` o si el tier permisivo de precios se queda sin motor; y cuál de las dos cifras de inversión LATAM (**4,3%** vs **15–20%**) es la buena) |

> **Nota de instrumentación: este pase tampoco añadió carril, y usa uno más de los existentes para
> medir ausencias DENTRO de un repositorio.** Los cuatro de siempre —`git ls-remote --symref`
> (existencia + rama por defecto), `raw.githubusercontent.com` con la **escalera de 13 nombres
> incluidas minúsculas** (licencia byte a byte), `git clone --bare --depth 1 --filter=blob:none` +
> `git log -1 --format=%cI` (**fecha real de commit**) y `gh api search/repositories` con
> `repo:… fork:true` (estrellas + SPDX + `pushed_at`)— más **`gh api search/code`**, con el que se
> midió que las cuatro suites de contratación **no contienen el vocabulario de la auditoría**
> (`"adverse impact"`, `"impact ratio"`, `"selection rate"` → **12 ceros sobre 12 consultas**).
>
> **Y dos avisos de instrumento, uno nuevo y grave.** (1) **`git ls-remote` honra en silencio un
> nombre muerto**: `pytorch/captum` y `horilla-opensource/horilla` **devuelven éxito y rama por
> defecto** porque git sigue la redirección, mientras `search/repositories` con `repo:` devuelve
> **422** — los nombres canónicos son **`meta-pytorch/captum`** y **`horilla/horilla-hr`** (cambió
> organización **y** nombre). **Un 422 no significa «no existe», significa «ese nombre ya no es el
> canónico»** (T107, espejo exacto de T94). (2) **`pushed_at` sobreestimó la vida tres veces más**:
> `aiverify` 7,5 meses, `Workday/ai-conversation-bridge` 3 meses, `skills-ml` 19 meses — y en
> `aiverify` la actividad está **en otro repo de la misma organización**, que no es lo mismo que
> estar muerto. **Ramas por defecto: 13 de 43 no son `main`** (una `develop`, una `2.0`, once
> `master`).
>
> **Refutación medida, contra una tentación de esta propia KB: el tamaño del fichero no sirve de
> huella para Apache-2.0.** Los **17 ficheros MIT** de este pase caen en **1 065-1 168 B**, tercera
> confirmación del rango conocido; los **11 ficheros Apache** van de **10 758 a 14 103 B** —**3 345 B
> de rango para el mismo texto**—, los tres inspeccionados **terminan idénticos** (el apéndice está
> en los tres) y el detector de GitHub marcó `NOASSERTION` en uno de 11 078 B mientras aceptaba uno
> de 10 758 B. **Para MIT la huella de tamaño es un buen pre-filtro; para Apache hay que leer la
> cabecera.**
>
> **Recalibración honesta de `NOASSERTION`, que corrige la lectura del pase 27 sin contradecir su
> medición.** Allí fue **falso 3 de 4** (eran MIT y Apache canónicos con la línea de copyright
> envuelta); **aquí fue correcto 4 de 4**: BSL 1.1 real, *clickwrap* académico, **fichero de 1 byte**
> y **doble licencia**. La regla verdadera y más pequeña: **`NOASSERTION` significa «el fichero no es
> una licencia estándar reconocible», y eso es una orden de leer, no un veredicto** (T108).
>
> **Nota de contabilidad.** El bloque anterior declaraba **829** direcciones; **el mismo regex con el
> que se midió este bloque da 827 para ese `HEAD`**, así que **la diferencia de 2 es de método de
> recuento, no de contenido** — tercera vez que esta KB registra esa brecha, y la razón de que el
> delta se calcule **por diferencia de conjuntos y no por aritmética**. `BrianSagini/ai-hiring-bias-detector`
> (sin fichero de licencia, datos sintéticos) y `dssg/skills-ml` (**conjetura propia que 404**: el
> repositorio real es `workforce-data-initiative/skills-ml`) **se nombran en prosa y no como enlace,
> y por eso no entran en el recuento** — misma regla de los pases 24, 25 y 27.

> **Lea esto antes de prometer que un agente puede decidir sobre una persona.** Veintisiete pases
> construyeron veintisiete límites —lectura, escritura, procedencia, contención, borrado, pesos,
> accesibilidad, consumo, idioma, documento fiscal, calendario, sistema heredado, ciclo de vida,
> voz, tenencia, remitente, firma, contraparte, interruptor y cambio— **y ninguno preguntó a quién
> afecta la decisión**. Medido antes de buscar sobre **24.040 líneas**: `Local Law 144` **0** ·
> `bias audit` **0** · `auditoría de sesgo` **0** · `adverse impact` **0** · `four-fifths` **0** ·
> `EEOC` **0** · `Title VII` **0** · `platform work` **0** · `2024/2831` **0** ·
> `algorithmic management` **0** · `works council` **0** · `comité de empresa` **0** ·
> `GDPR art. 22` **0** · `profiling` **0** · `fairlearn` **0** · `aif360` **0** · `fairness` **0** ·
> `equidad` **0** · `disparate impact` **0** · `OrangeHRM` **0** · `OpenCATS` **0** — **36 términos
> en cero**, mientras **`Annex III` aparecía 20 veces**: esta KB citó la lista de alto riesgo veinte
> veces **sin abrir nunca su punto 4, que es empleo**, y ya sabía evaluar modelos (`giskard` 45,
> `promptfoo` 26, `langfuse` 25). **Sabía medir un modelo antes de saber auditar una decisión sobre
> una persona.**
>
> **EL HALLAZGO DEL PASE: ES EL PRIMER LÍMITE DE LA SERIE DONDE EL RETRASO DE LA LEY DE IA NO MUEVE
> LA FECHA.** El **Omnibus Digital** —Reglamento (UE) **2026/1744**, en vigor el **2026-07-27**—
> movió el **Anexo III** a **2027-12-02**, y el punto 4 del Anexo III **es** empleo; la conclusión
> natural del cliente («tengo dos años») **es falsa y se refuta con cuatro fechas anteriores**:
> **RD 723/2026** español **en vigor el 2026-10-05** (informar **por escrito a cada empleado** de
> los algoritmos que deciden sobre él), **Directiva (UE) 2024/2831** con transposición el
> **2026-12-02** y la Comisión declarando que **no cabe prórroga**, **Illinois HB 3773** desde el
> **2026-01-01** y la **Ley Marco de IA coreana** desde el **2026-01-22** con la contratación dentro
> de «alto impacto». **En empleo el deber llega por derecho laboral y por norma local, que son más
> rápidos y más numerosos que la norma de IA** — y por eso el inventario de jurisdicciones va
> **antes** que la arquitectura.
>
> **Y EL HALLAZGO DE OFERTA INVIERTE LA ASIMETRÍA DE LOS 27 PASES ANTERIORES.** El repo grande de
> este plano **está al otro lado de la mesa**: `career-ops-hq/career-ops` (**MIT**, **85 395 ★**,
> 15 618 forks) existe para **adaptar el CV y pasar el ATS que el cliente compró**, mientras la mejor
> herramienta de auditoría de sesgo, `tobiascanavesi/aedt-audit` (**Apache-2.0**, en PyPI, que cita
> la norma por sección), tiene **3 ★**: **28 000 a 1**. Y el reparto se completa solo: **los
> conectores para actuar sobre una persona están mantenidos y son permisivos** —`Workday` publica el
> suyo en **Apache-2.0**, más `sf-mcp`, Greenhouse, Ashby y Huntflow en **MIT**— **mientras el
> artefacto que prueba que la actuación fue lícita es un prototipo de semanas**. Dos consecuencias
> que se dicen en la reunión: **(a)** cualquier medición de «calidad de candidato» de 2026 está
> contaminada —el CV que llega ya pasó por un agente—; **(b)** lo que el cliente no puede comprar
> hecho es **la prueba de que decidió bien**, y eso es exactamente lo que construye un integrador.
>
> **El nudo técnico-jurídico, que decide la arquitectura y no la métrica.** Toda métrica de equidad
> necesita el **atributo protegido**, que es el dato que el RGPD sella. El **art. 10(5) del AI Act**
> abre una excepción **estricta** para detectar y corregir sesgos con condiciones **cumulativas**
> (que no basten datos sintéticos ni anonimizados, pseudonimización, **sin transferencia a
> terceros**, supresión al corregir, razones documentadas) **y su naturaleza está disputada**:
> Engelfriet sostiene que **no es base jurídica autónoma** sino derogación dependiente del
> **art. 9(2)(g) del RGPD**. **El espejo invertido está en APAC: la guía del PDPC de Singapur permite
> expresamente usar datos personales para evaluar sesgo.** Por eso lo que vuelve defendible la
> auditoría es **dónde se computa**: `aedt-audit` corre el cálculo **dentro del navegador** sin subir
> el fichero, que es la forma técnica de cumplir «sin transferencia» (Receta 61).
>
> **Y las vertientes comerciales, que son tres y distintas.** **NA:** la LL144 es la única norma del
> mundo que obliga a **publicar un artefacto** y es también la que **no se aplica** —auditoría del
> Comptroller del Estado de Nueva York, dic-2025: **2 quejas**, **32 empresas revisadas**, **1
> incumplimiento**, **0 sanciones civiles**—, mientras **Illinois no pide auditoría y convierte el
> efecto discriminatorio en violación de derechos civiles**: **el expediente se vende como prueba
> para un litigio, no como cumplimiento**, y lo firma el abogado laboral, no el de cumplimiento.
> **EMEA:** deber datado, comité de empresa (**§ 87(1) nº 6 BetrVG**: no se enciende sin acuerdo) y
> **la primera norma armonizada publicada —EN 18286, 2026-10-14— es de calidad, no de sesgo**.
> **APAC:** permiso del regulador y el **único artefacto del plano respaldado por uno**
> (`aiverify`, Apache-2.0, IMDA). **LATAM: cero medido de oferta en DOS idiomas** (portugués y
> español, 0 repos cada uno) con el derecho entrando por **el juzgado** —LGPD art. 20, **Tema 1.291
> del STF** sobre subordinación algorítmica con ~10 000 procesos, **Convenio nº 193 de la OIT
> adoptado el 2026-06-12**— y por **el contrato de exportación**.
>
> **Límite declarado, y es el de siempre con una vuelta peor.** Licencias, ramas y fechas de commit
> son **byte a byte o carril de git**; **todo lo normativo de este pase es de fuente secundaria**
> —despachos, blogs de cumplimiento y una revista judicial— porque **ninguna fuente primaria del
> hallazgo es alcanzable desde esta sesión**: no se leyeron en primario el Reglamento (UE) 2026/1744,
> el art. 10(5) ni el Anexo III del AI Act, la Directiva (UE) 2024/2831, el RD 723/2026, la Ley
> 12/2021, el § 87 BetrVG, la LL144 (6 RCNY § 5-300), HB 3773, la Ley Marco coreana, la LGPD ni el
> Convenio 193. **Conflictos registrados sin promediar:** las cifras de sanción de la LL144 (tres
> versiones distintas), el alcance de la Directiva 2024/2831, el estado de su transposición, si el
> § 90 BetrVG da codecisión, la fecha de la Workplace Fairness Act singapurense, la vigencia de la
> Ley 21.719 chilena (2026-12-01 frente a oct-2027) y los números de proyecto de Colorado. **Y dos
> afirmaciones que NO deben citarse a un cliente: el acuerdo de $125 000 del DCWP y la multa
> catalana a Amazon, ambas de fuente única y no corroboradas.**

> **Lea esto antes de prometer que un cambio es auditable.** Veintiséis pases construyeron
> veintiséis límites. El vigesimoséptimo construye **el del cambio** —qué existe, quién lo aprobó,
> qué prueba que nada más se movió— y encuentra que **la plataforma está resuelta y es gratis**
> (NetBox **Apache-2.0, 21.963 ★**, el artefacto más estrellado del plano), **el registro de
> aprobación está resuelto y es permisivo** (Atlantis **Apache-2.0, 9.373 ★**, que pone la
> aprobación en el *pull request*), **y lo que no existe es el expediente**. El artefacto mejor
> documentado del mundo para producirlo es el *SOX Change Management Testing Agent* de Microsoft, y
> **es cerrado**. Dos reglas para llevarse: **(a) la fuente de verdad es permisiva cuando inventaría
> una red y copyleft cuando inventaría el negocio** —`allegro/ralph` (Apache-2.0, EMEA) y `bk-cmdb`
> (MIT, APAC) son las dos únicas excepciones a escala—; **(b) bajo licencia permisiva, quitar el
> verbo de escritura es un DEFAULT, no un CONTROL** (T102): el propio README de NetBox invita al
> fork, dos forks ya devolvieron la escritura, **y el control exigible es el alcance del token sobre
> el sistema de registro**, que es lo único que un fork no se puede conceder a sí mismo.

> **Lea esto antes de prometer que un agente se puede apagar.** Veinticinco pases construyeron
> veintiséis límites —lectura, escritura, procedencia, contención, borrado, pesos, accesibilidad,
> consumo, idioma, documento fiscal, calendario, sistema heredado, ciclo de vida, voz, tenencia,
> remitente, firma y contraparte— y **ninguno preguntó cómo se apaga**. Medido antes de buscar
> sobre **22.106 líneas** y los nueve ficheros: `openfeature` **0** · `flagd` **0** · `unleash`
> **0** · `flipt` **0** · `growthbook` **0** · `feature flag` **0** · `killswitch` **0** ·
> `interruptor` **0** · `toggle` **0** · `chaos` **0** · `circuit breaker` **0** · `error budget`
> **0** · `oncall` **0** · `postmortem` **0** · `rollback` **0** · `robusta` **0** ·
> `alertmanager` **0** — y `kill switch` **1** y `canary` **1**, ambos prosa suelta sin repositorio
> detrás. **El contraste es la noticia: el coste del agente sí estaba cubierto** (`openmeter` 7,
> `opencost` 10, `finops` 12, `metering` 21, `facturación` 35). **Esta KB sabía cuánto cuesta el
> agente antes de saber cómo apagarlo.**
>
> **EL HALLAZGO DEL PASE, Y ES EL PRIMERO DE LA SERIE QUE UNA LEY NOMBRA LITERALMENTE.** El
> **art. 14(4)(e) del AI Act** exige que el supervisor humano pueda *«intervenir o interrumpir»* el
> sistema de alto riesgo **mediante un botón de parada o procedimiento similar**, deteniéndolo **en
> un estado seguro**. Los veintiséis límites anteriores se derivaban de principios; **éste está
> escrito como requisito de ingeniería.** Y **la palabra cara es «seguro», no «parada»**: *un
> estado seguro no es lo mismo que detener la ejecución, y sin estado seguro definido el botón no
> tiene a qué parar.* **Toda la capa permisiva que este pase inventarió —flagd, OFREP, 13 SDKs,
> Flagsmith, GO Feature Flag— sabe apagar una funcionalidad y NINGUNA sabe qué es un estado seguro
> para una transacción de agente a medio terminar.** El botón vive en la capa de flags; el estado
> seguro, en la de orquestación del pase 8 (Camel, `dapr-agents` ≥ v1.17, Conductor). **El
> artículo exige las dos y ningún proyecto trae las dos: ése es el engagement** (Receta 54).
>
> **Y el dato comercial, declarado por el propio líder de la capa.** El README de **Unleash**
> (14,3k ★, **AGPL-3.0** confirmada por dos oráculos) pone `kill switches`, *gradual rollouts* y
> *audit logs* **en la edición abierta**, y nombra como **Enterprise**: **RBAC, *change requests*,
> SSO y SCIM**. **El interruptor es gratis; quién puede accionarlo y la aprobación para accionarlo
> se pagan.** Tercera confirmación de la misma frontera en tres capas distintas (pase 7 `onyx`
> `ee/`, pase 22 tenencia, pase 26 interruptor): **la capacidad es el señuelo y el GOBIERNO de la
> capacidad es el modelo de negocio** — y el gobierno es exactamente lo que un integrador
> construye y un producto no puede empaquetar, porque depende del organigrama del cliente.

> **Lea esto antes de prometer que un agente puede firmar algo.** Veintitrés pases construyeron
> catorce límites —lectura, escritura, procedencia, contención, borrado, accesibilidad, pesos,
> idioma, el documento fiscal, el calendario, el sistema heredado, el ciclo de vida, la voz, la
> tenencia y el remitente— y **ninguno preguntó qué hace que lo que el agente produce se
> sostenga**. Medido antes de buscar, sobre **20.141 líneas** y los nueve ficheros: `eIDAS` **0** ·
> `PAdES` **0** · `CAdES` **0** · `e-signature` **0** · `firma electrónica` **0** ·
> `qualified signature` **0** · `RFC 3161` **0** · `sello de tiempo` **0** · `no repudio` **0** ·
> `non-repudiation` **0** · `trust list` **0** · `TSP` **0** · `certificate authority` **0** ·
> `C2PA` **0** · `RFC 9421` **0** · `Web Bot Auth` **0** · `verifiable credential` **0** ·
> `SD-JWT` **0** · `EUDI` **0** · `mDL` **0** · `pyHanko` **0** · `EJBCA` **0** — y `XAdES` **2**,
> `DocuSign` **4**. **El pase noveno dio a esta KB la firma de un *build* (`sigstore` 46,
> `SLSA` 54, `in-toto` 44 apariciones). Firmar un build no es sellar un documento.** El pase 17
> dio el documento fiscal y el 23 el canal para enviarlo; **lo que lo firma no se había hecho
> nunca.**
>
> **EL HALLAZGO DEL PASE: UN AGENTE NO PUEDE *FIRMAR*; SÓLO PUEDE *SELLAR*.** El Reglamento (UE)
> 910/2014 separa dos actos que el castellano comercial mezcla y que ningún listado de
> herramientas distingue. La **firma** electrónica cualificada es de una **persona física**,
> acredita **origen, integridad y voluntad**, y **no es automatizable** porque exige control
> exclusivo del firmante (Art. 25 y ss.). El **sello** electrónico cualificado es de una **persona
> jurídica**, acredita **origen e integridad pero no voluntad**, y **es automatizable: ése es su
> caso de uso** (Arts. 35–40). **Consecuencia de arquitectura, y es la que se factura: el agente
> prepara, rellena, envía y *sella*; la *firma* la pone una persona.** Meter el certificado de
> firma de un humano en una tubería automática **no es un atajo técnico: es una atribución falsa
> de voluntad**, y es el primer defecto que busca un abogado contrario (Receta 49).
>
> **La capa SÍ tiene agentes —al contrario que la tenencia y el remitente— y el único bien
> diseñado pone la puerta en el servidor.** Cuatro verificados: `varops/signed-md` (**AGPL-3.0**,
> commit **2026-11-24**), `imagine-ai-inc/sign` (**MIT**), `hanzoai/sign` (**AGPL-3.0**) y
> `signbee/skill` (**MIT**, que no es un servidor sino una *skill*, y por eso traslada el límite al
> proveedor en vez de resolverlo). El README de `signed-md`, **leído en primario (12.754 B)**, dice
> *«Your agents handle the paperwork. **People approve and sign**»*, *«Only a person approves a
> template, and an agent can only send the exact revision a person saw»* y la frase que importa:
> *«**Guardrails the agent can't talk its way around. These live in the server, not in a
> prompt**»*. **Eso es el reparto firma/sello del Reglamento sin citarlo** — primera vez en 24
> pases que esta KB encuentra una herramienta cuyo diseño coincide con una obligación jurídica que
> la herramienta no menciona. **Y el reparto cruel de la capa: lo que se puede entregar no tiene la
> puerta, y lo que tiene la puerta no se puede entregar.**
>
> **La decisión de presupuesto, medida byte a byte: la biblioteca completa es copyleft y la
> permisiva se declara beta.** `esig/dss` —de la **propia Comisión Europea**, la **única** con
> PAdES + CAdES + XAdES + JAdES **y validación contra listas de confianza**— es **LGPL-2.1**
> (`LICENSE`, **26.530 B**, último commit 2026-10-14). `MatthiasValvekens/pyHanko` —única ruta
> permisiva completa a PAdES— es **MIT** (**1.080 B**) y arrastra un aviso de *beta / not
> production-ready* **mientras recibía un commit el 2026-11-23**: el aviso es más viejo que el
> repositorio, y **se registra la contradicción en lugar de resolverla en su favor**. La LGPL-2.1
> **se enlaza dinámicamente sin contaminar el producto**: lo que decide es el **empaquetado**, no
> el permiso. **Y la pieza del sello automatizado existe y no aparece en ninguna lista de
> «alternativas a DocuSign»**: `Keyfactor/signserver-ce` (**LGPL-2.1**) — porque las listas
> comparan productos para personas y el sello no es un producto para personas.
>
> **Dos fechas de diciembre de 2026 y el agente está justo en medio.** El **Art. 50(2) del AI
> Act** (marcado **legible por máquina** de la salida sintética) es aplicable desde el
> **2026-08-02**, con transición hasta el **2026-12-02** para sistemas ya en el mercado
> (*AI Omnibus*); y el **2026-12-24** cada Estado miembro debe **ofrecer** una **cartera EUDI** y
> el sector público **aceptarla**, con las **partes privadas** obligadas a aceptarla el
> **2027-12-24** (micro y pequeñas exceptuadas). *Conflicto declarado: una fuente da 2026-12-31
> para la cartera; la que sostiene el plazo de 24 meses es el **24**.* **No son dos proyectos, es
> uno: un agente empresarial en la UE tiene que poder marcar lo que genera y aceptar una identidad
> que no emitió él.** Y la respuesta de manual —«usamos C2PA»— **no cubre texto**, porque el
> manifiesto C2PA vive **en el fichero**: para texto hace falta marca de agua en el muestreo
> (`google-deepmind/synthid-text`, **Apache-2.0**). El entregable es una **matriz de divulgación
> por tipo de salida**, no una herramienta (Receta 51).
>
> **El reparto dentro de una misma organización, y es el dato comercial (T95).**
> `eu-digital-identity-wallet` publica **las apps de cartera en AGPL-3.0** (**13.961 B**) y **las
> bibliotecas y el verificador en Apache-2.0** (**9.425 B**). **El lado en el que está una empresa
> cliente —el que verifica— es justo el permisivo:** se puede entregar un verificador de cartera
> dentro de un producto cerrado; **no** se puede forkear la cartera del Estado dentro de uno.
> Cuarta confirmación de que **la licencia es por repo-entregable y no por organización**, y la
> primera que corta justo entre **producto** y **biblioteca**. Y **las especificaciones no son
> código**: el ARF trae `LICENCE` —ortografía británica, **249 B**— con **CC-BY-4.0**, y el perfil
> italiano va en **CC0-1.0**.
>
> **Quinta confirmación consecutiva del reparto permisivo/recíproco.** Las bibliotecas y los
> servidores son MIT/Apache-2.0/BSD/LGPL (`pyHanko`, `bc-java`, `pdfbox`, `c2pa-rs`, `c2patool`,
> `synthid-text`, `credo-ts`, `multipaz`, `sd-jwt-python`, `web-bot-auth`, `cfssl`,
> `smallstep/certificates`, `uts-server`, `dss`, `OpenSC`, `EJBCA-CE`, `SignServer-CE`); **las
> aplicaciones con las que un humano hace el acto jurídico son copyleft sin excepción**:
> `documenso`, `docuseal`, `OpenSign`, `hanzoai/sign` y `signed-md` — **cinco de cinco AGPL-3.0**.
> Los pases 17 (AS4/Peppol), 18 (calendario), 22 (tenencia) y 23 (correo) midieron el mismo
> reparto. **Cinco capas sin relación técnica y la misma ley**, y aquí con una vuelta de tuerca:
> **el acto jurídico es justo el que no se puede automatizar, así que la pieza AGPL es la pieza
> donde está la persona. No es coincidencia: el humano y el copyleft viven en el mismo sitio.**
>
> **La región se invierte, y eso cambia qué se factura.** **EE. UU. no tiene nivel cualificado ni
> lista de confianza**: ESIGN y UETA son **de un solo nivel** y neutrales tecnológicamente (49
> estados con UETA, Nueva York con su **ESRA**), y lo que la ley pide son **intención,
> consentimiento, asociación y retención**. **En la UE se vende el certificado y la lista de
> confianza; en EE. UU. se vende el rastro de auditoría** — el mismo agente, dos dossieres
> (Receta 50). En **APAC** el obstáculo no es la fuerza de la firma sino **el tipo de documento**:
> la **IT Act** india sólo admite técnicas de su **Segunda Lista** (Aadhaar eSign sí, una firma
> tecleada no) y **excluye por completo** inmuebles, títulos negociables, **poderes** y
> fideicomisos, así que **un agente que redacte un poder en India produce algo que ninguna firma
> electrónica puede cerrar**: el clasificador de tipo documental va **antes** del flujo de firma.
> China añade medidas de uso de criptografía en servicios de certificación **en vigor el
> 2026-07-01**. **Cero repositorios de origen APAC en esta capa: es un cero medido**, con una
> hipótesis registrada como hipótesis —donde la validez depende de un proveedor licenciado o de una
> lista cerrada de técnicas, el valor está en el servicio acreditado y no en la biblioteca—.
>
> **EL CERO DE LATAM ERA DEL IDIOMA, Y ESO CORRIGE HACIA ATRÁS VARIOS PASES (T97).** Pases
> anteriores midieron **cero repos de origen latinoamericano** con «el instrumento corto en
> español». **La misma pregunta en portugués devolvió seis**: `demoiselle/signer` (**LGPL-3.0**,
> del **SERPRO**, CAdES+XAdES+PAdES según políticas del **ITI**, **2026-09-04**),
> `junior9283/assinador-icp-brasil` (**MIT**, **2026-10-10**, **el único permisivo y vivo**, un
> solo mantenedor), `evandrojr/signer` (fork, 2026-05-20) y las tres de **`OpenICP-BR`**:
> `libICP` (**2018-09-24**), `wxApp` (**2018-07-11**) y `ktLib` (**sin fichero de licencia**,
> **2018-11-05**). **Cuando una capa depende de una infraestructura estatal obligatoria, el corpus
> libre está en el idioma del Estado que la impuso**, y Brasil es el único país de LATAM con una
> PKI nacional obligatoria (**MP 2.200-2/2001**, raíz en el **ITI**, tres niveles por la **Lei
> 14.063/2020** y presunción del art. 10 §1 sólo para la cualificada). **Pero el no-cero no es una
> buena noticia sin matices: 3 de 6 llevan 8 años sin un commit y son los primeros resultados de
> búsqueda. El hueco de LATAM aquí no es de ausencia: es de mantenimiento**, y eso es una venta
> mejor que un vacío (Receta 52). **Para el resto de LATAM el cero sigue en pie, ahora con el
> instrumento corregido.**
>
> **Cinco reglas de método nuevas, y dos son fallos del propio instrumento.** **T93** — **el texto
> de la GPL-2.0 contiene la cadena «GNU Lesser General Public License»** en su apéndice (línea 18
> del `LICENSE` de `dogtagpki/pki`) mientras su línea 1 dice `GNU GENERAL PUBLIC LICENSE /
> Version 2`: **clasificar por la primera línea de encabezado, nunca por subcadena**; veredicto
> corregido a **GPL-2.0**. **T94** — si la sonda dice «sin licencia», **leer el README para obtener
> el NOMBRE DEL FICHERO**: `open-eid/digidoc4j` y `libdigidocpp` dieron **13 rutas, 13 fallos**, y
> la licencia está en **`LICENSE.LGPL`** (**LGPL-2.1, 26.436 B**); es el **inverso de T92** —una
> insignia no sustituye al fichero, pero el README puede ser su **índice**—, y de propina el README
> **misnombra su propia licencia** («GNU *Library* GPL», que es la 2.0, siendo la 2.1). **T95** —
> dentro de una organización, el corte de licencia separa **producto** de **biblioteca**. **T96** —
> **la afirmación NEGATIVA de un resumen de búsqueda no es un cero medido**: el resumen dijo que
> ningún proyecto documenta puerta humana y el byte a byte dijo lo contrario, y creerlo habría
> descartado **el único** proyecto bien diseñado de la capa. **T97** — **medir LATAM en portugués
> además de en español**.
>
> **Límite declarado, y la asimetría de siempre.** Todo lo de **licencias, ramas por defecto y
> fechas de último commit es byte a byte o medido en el carril de git**. **Todo lo normativo y de
> mercado es a nivel de resumen de búsqueda** y va marcado donde aparece. **Ninguna fuente primaria
> del hallazgo principal es alcanzable desde esta sesión**: `eur-lex.europa.eu`,
> `datatracker.ietf.org` y las páginas de la Comisión no responden. **No se leyeron en primario**
> el Reglamento (UE) 910/2014, el Reglamento (UE) 2024/1183, el Art. 50 del AI Act, el RFC 9421,
> ESIGN, UETA, la MP 2.200-2/2001 ni la Lei 14.063/2020; la distinción firma/sello se sostiene en
> **blogs de proveedores con interés comercial**, y **una de esas fuentes sitúa mal el articulado
> del sello** (lo etiqueta «Art. 25» en vez de 35–40), lo que confirma que la capa se documenta mal
> incluso donde acierta. **Conflictos declarados en lugar de promediados:** la fecha de la cartera
> (24 frente a 31 de diciembre); el estado del borrador de **Web Bot Auth** (grupo IETF constituido
> en 2026 **sin documentos adoptados** a agosto frente a «borrador activo»); si **Googlebot** firma
> sus peticiones o sólo `Google-Agent`; el año de la ley china (2004/2005/revisión 2019) y de la
> japonesa (2000/2001); y la **Resolución 11/2025** argentina, cuyo contenido **no se pudo
> corroborar** y por eso **no debe citarse a un cliente**. **Y un 404 que se registra en lugar de
> borrarse:** `eu-digital-identity-wallet/eudi-srv-web-issuing-qeaa-py` **no existe** — el nombre
> lo dedujo este pase por analogía con sus repos hermanos y no lo verificó antes de escribirlo.
> **De 45 direcciones, 44 reales y 1 conjetura propia.**

---
*Red de KBs Globant AI Studios → [globant-kb](../globant-kb/)*
