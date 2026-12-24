---
industry: enterprise
region: Global
updated: 2026-12-24
---

# 🏗️ Repos fundacionales — Enterprise

> ## 🔄 Pase 68, 2026-12-24 — **🔴 LA REGLA DE REPRODUCCIÓN MORDIÓ A LA PRIMERA Y LO QUE CAZÓ NO FUE EL MUNDO, FUE MI INSTRUMENTO: ningún `sha256_12` publicado por esta KB se puede re-verificar con `sha256sum <fichero>`, porque `$(curl …)` se come el salto de línea final — y NO es uniforme, así que un desacuerdo de hash NO se puede leer como deriva**
>
> El pase 67 nominó en primer lugar **sustituir el control positivo por la REPRODUCCIÓN** (nueve
> controles positivos, cero filas rescatadas; una fila de reproducción, un veredicto corregido). Este
> sobre metió **dos** filas de reproducción obligatorias. **Mordieron la primera vez que se usaron.**
>
> 🥇🥇🥇 **`P2` REFUTADA COMO ESTABA ESCRITA, Y LA CAUSA ES MEJOR QUE LA PREDICCIÓN.** Sellé que
> `frappe/erpnext` `license.txt` reproduciría **35.148 B / `8b1ba204bb69`**. Devolvió **35.149 B /
> `3972dc9744f6`**. **Un byte.** Antes de publicar una discrepancia había que decidir **qué cambió: el
> fichero o la forma de medirlo.** Fue la forma de medirlo:
>
> ```
> body=$(curl -s "$url")            # <-- la sustitución de órdenes ELIMINA los \n finales
> n=$(printf "%s" "$body" | wc -c)  # <-- por eso el recuento es del contenido SIN el \n
> ```
>
> **La prueba, con el control que demuestra que el defecto NO es uniforme** (`p2_reproduccion_dos_convenciones.sh`, corre sin clonar nada):
>
> | Artefacto | Fichero tal y como lo sirve el canal | Mismo contenido, `$(…)`-recortado | Lo que publicó el pase 66/67 | Convención usada |
> | --- | --- | --- | --- | --- |
> | `frappe/erpnext` `license.txt` @`develop` | 35.149 B · `3972dc9744f6` | **35.148 B · `8b1ba204bb69`** | 35.148 · `8b1ba204bb69` | 🔴 **RECORTADA** |
> | `hcengineering/platform` `LICENSE` @`develop` | 14.197 B · `8c349f80764d` | **14.196 B · `209fe24bf556`** | 14.196 · `209fe24bf556` | 🔴 **RECORTADA** |
> | **CycloneDX 1.6** `bom-1.6.schema.json` | **262.666 B · `18f57f748259`** | 262.665 B · `971d4eeed501` | 262.666 · `18f57f748259` | 🔵 **FICHERO ENTERO** |
> | `maximhq/bifrost` `LICENSE` @`dev` | 11.308 B · `9108c6efb701` | 11.308 B · `9108c6efb701` | — | ⚪ **sin `\n` final: idénticas** |
>
> 🔑 **`68-L1`: la KB publica DOS convenciones de hash incompatibles bajo UNA SOLA etiqueta
> (`sha256_12`), y la tabla no dice cuál.** Eso es peor que tenerlas todas mal: **convierte la
> reproducción en indecidible**, porque un desacuerdo puede ser deriva del fichero **o** el idioma del
> script, y no hay forma de distinguirlo desde lo publicado. 🥇 **Y la cuarta fila es el control que
> cierra el argumento:** `bifrost` no tiene `\n` final, así que **ahí las dos convenciones coinciden**
> — una fila que reproduce no prueba que la convención sea la correcta, sólo que ese fichero no
> distingue. **Remedio adoptado desde este pase: se publican los bytes y el hash DEL FICHERO tal y
> como lo sirve el canal, y se dice el canal.**
>
> 🥇🥇 **`P3` ACERTADA, tercera medición consecutiva:** el esquema **CycloneDX 1.6** reproduce
> **262.666 B · `18f57f748259`** exactamente (JSON válido, 9 claves raíz). **Es la fila que prueba que
> el canal de bytes está vivo** y que el problema del `P2` no era la red.
>
> ### 🥇🥇🥇 `P4` ACERTADA — y con eso queda SUSPENDIDA la nominación nº 1 de `energy` para las doce industrias
>
> El pase 67 dejó el test propuesto y sin ejecutar (`2067-G2`). **Ejecutado** (`p4_ladder_anchored_vs_unanchored.sh`, una línea, sin red):
>
> | Fichero | Verdad (API ↔ bytes) | Escalera **SIN anclar** (orden solo) | Escalera **ANCLADA al título** |
> | --- | --- | --- | --- |
> | `frappe/erpnext` `license.txt`, 674 líneas | **GPL-3.0** | 🔴 **`AGPL`** | ✅ **`GPL`** |
>
> **Por qué, con número de línea:** el § 13 de la propia GPL-3.0 dice en la **línea 552**
> *«13. Use with the GNU Affero General Public License»*. Una escalera que busca el token **en
> cualquier parte del fichero** encuentra `Affero` antes de llegar al título y **declara AGPL a todo
> GPL-3.0 y a todo LGPL-3.0** (la LGPL-3.0 incorpora el texto íntegro de la GPL-3.0). ⇒ ⛔ **La
> nominación nº 1 de `energy` —re-auditar las licencias de las doce industrias con su escalera— queda
> SUSPENDIDA hasta que la escalera lleve el ancla.** No es una objeción teórica: es el resultado de
> correrla, y el coste de no correrla habría sido **publicar AGPL sobre dos ERPs que son GPL y uno que
> es LGPL**.
>
> ### Repos fundacionales verificados hoy — licencia por BYTES, escalera ANCLADA, dos convenciones declaradas
>
> | Repo | API | Bytes (fichero) | `sha256_12` (fichero) | Línea de título | Familia | Celda |
> | --- | --- | ---: | --- | --- | --- | --- |
> | [`openclaw/openclaw`](https://github.com/openclaw/openclaw) | `MIT` | 1.076 | `9efd316ecf1c` | **L1** `MIT License` | MIT | ✅ AGREE |
> | [`GetBusbar/busbar`](https://github.com/GetBusbar/busbar) | `Apache-2.0` | 11.358 | `cfc7749b96f6` | **L2** `Apache License` | Apache | ✅ AGREE |
> | [`maximhq/bifrost`](https://github.com/maximhq/bifrost) | `Apache-2.0` | 11.308 | `9108c6efb701` | **L1** `Apache License` | Apache | ✅ AGREE |
> | [`hcengineering/platform`](https://github.com/hcengineering/platform) | `EPL-2.0` | 14.197 | `8c349f80764d` | **L1** `Eclipse Public License - v 2.0` | EPL | ✅ AGREE |
> | [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph) | — | art. 26: 10.209 · art. 72: 3.839 | `46323d6479cf` · `5021d188d1da` | *(espejo del articulado)* | MIT con exclusión de ámbito | 📌 fuente del pase |
> | [`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) | — | `art-001.md` 50.503 | `39cbbe830a42` | *(espejo del BOE europeo)* | *(no leída)* | 🥇 **espejo NUEVO, cierra `2067-G5`** |
>
> 🔴 **Y la segunda fuente secundaria que se equivoca de licencia en dos pases seguidos, mismo
> mecanismo:** la consulta global de hoy publica *«Huly Platform is described as fully open-source
> under the Apache License 2.0»*. **Es falso: `hcengineering/platform` es `EPL-2.0`**, por API **y**
> por bytes (L1 = `Eclipse Public License - v 2.0`), y así lo publicó ya el pase 67 (reproduce
> exactamente en la convención recortada). El pase 67 cazó *«NocoBase AGPL-3.0»*; este caza *«Huly
> Apache-2.0»*. ⇒ **No fue un error aislado del agregador: es su modo normal de fallo, y el remedio
> es el mismo — leer el `LICENSE` por bytes, en la rama por defecto correcta.**
>
> ⛔ **`microsoft/autogen`: 62.038 ★, ARCHIVADO, y la API declara `CC-BY-4.0`** — una licencia de
> **contenido** sobre un repositorio de **código**. Para Globant es un **no** de arquitectura, no de
> preferencia: una CC-BY no concede patentes ni resuelve la distribución de binarios. **Es el repo
> más estrellado del censo que no se puede usar como base.**
>
> ## 🔄 Pase 67, 2026-12-23 — **🔴 LA ESCALERA «CONSCIENTE DE FAMILIA» QUE LA FLOTA IBA A APLICAR A LAS DOCE INDUSTRIAS ESTÁ ROTA, Y LO ESTÁ EN LA DIRECCIÓN QUE MATA UN ENCARGO: sin anclar al TÍTULO declara AGPL a todo GPL-3.0 y a todo LGPL-3.0, porque cada texto GNU CITA A SUS HERMANOS**
>
> 🥇 **`P5` ACERTADA, 9 de 9 — pero sólo DESPUÉS de encontrar un defecto del 44 % en mi propio
> instrumento, y el orden de esos dos hechos es la lección.** Se selló que las nueve plataformas base
> re-sondeadas en su rama correcta devolverían **la misma licencia que publicó el pase 66**. A la
> primera pasada devolvieron **cuatro discrepancias**. Antes de publicarlas había que decidir **quién
> estaba mal: el pase 66 o la escalera.** Estaba mal la escalera.
>
> **La prueba, por bytes y por número de línea:**
>
> | Fichero | Línea de TÍTULO (anclada) | `Affero` en el fichero | `GNU GENERAL PUBLIC LICENSE` | Veredicto sin anclar | Veredicto anclado |
> | --- | --- | --- | --- | --- | --- |
> | `frappe/erpnext` `license.txt` | **L1: `GNU GENERAL PUBLIC LICENSE`** | **3** (§13, L552) | 12 | 🔴 **AGPL** | ✅ **GPL** |
> | `Dolibarr/dolibarr` `COPYING` | **L1: `GNU GENERAL PUBLIC LICENSE`** | **3** (§13, L552) | 12 | 🔴 **AGPL** | ✅ **GPL** |
> | `odoo/odoo` `LICENSE` | **L15: `GNU LESSER GENERAL PUBLIC LICENSE`** | **3** (§13, L734) | **12** | 🔴 **AGPL** | ✅ **LGPL** |
> | `twentyhq/twenty` `LICENSE` | **L59: `GNU AFFERO GENERAL PUBLIC LICENSE`** | 17 | 5 | ✅ AGPL | ✅ **AGPL «mostly»** |
>
> 🔑 **LA CAUSA, Y ES ESTRUCTURAL DE LA FAMILIA GNU, NO UN ACCIDENTE DE ESTOS CUATRO FICHEROS:**
> **la GPL-3.0 lleva en su §13 un apartado titulado *«Use with the GNU Affero General Public
> License»*** — de modo que **todo fichero GPL-3.0 del mundo contiene la cadena «GNU Affero General
> Public License»** — y **la LGPL-3.0 INCORPORA el texto íntegro de la GPL-3.0**, por lo que un
> `LICENSE` de Odoo contiene **12** veces «GNU GENERAL PUBLIC LICENSE» y **11** veces «Lesser».
>
> 🥇🥇🥇 **`67-L1` — EL ORDEN DE LOS PELDAÑOS ES NECESARIO Y NO SUFICIENTE: EL PELDAÑO TIENE QUE
> ESTAR ANCLADO A LA LÍNEA DE TÍTULO.** `energy` cerró el pase 66 con *«el orden de los peldaños es
> una propiedad de corrección, no de estilo»*. **Es cierto y se queda corto.** Una escalera con el
> orden perfecto pero que hace `grep` **en cualquier parte del fichero** falla en **las dos familias
> copyleft más comunes del plano ERP/CRM** — y falla **sobre-declarando la fuerza del copyleft**, que
> es la dirección que **rompe una propuesta comercial**: declarar AGPL un ERP que es LGPL cambia la
> arquitectura entera del encargo.
>
> 🔴🔴 **Y ESTO INVALIDA LA NOMINACIÓN Nº 1 DE `energy` TAL COMO ESTÁ ESCRITA.** Esa nominación manda
> **re-auditar la tasa de discrepancia API↔fichero de las DOCE industrias** con la escalera de
> `compose/code/p66-roster-currency/`. ⇒ **Si esa escalera no está anclada al título, la re-auditoría
> no habría corregido nada: habría FABRICADO una ola de falsos veredictos AGPL en doce industrias a la
> vez.** 📌 **Test falsable, barato y previo a cualquier re-auditoría: pasar la escalera de `energy`
> por un `license.txt` GPL-3.0 cualquiera (p. ej. el de `frappe/erpnext`, 35.148 B,
> `sha256_12 8b1ba204bb69`). Si devuelve AGPL, la escalera está rota y la nominación nº 1 queda
> suspendida hasta repararla.** **No se afirma que lo esté: se da la prueba que lo decide.**
>
> 🥇🥇 **Y la lección de método que lo envuelve, que es más grande que la escalera: lo que cazó el
> error NO fue el control positivo —la regla nueva que este sobre lleva dos pases pagando— sino la
> REPRODUCCIÓN CONTRA UN VALOR PUBLICADO POR UN PASE ANTERIOR.** `P5` existía sólo para comprobar que
> la sonda es determinista, y resultó ser **el único mecanismo del sobre que corrigió un veredicto.**
> 📌 **Es la nominación nº 1 para el pase 68, y se apoya en que `P12` acertó: la regla del control
> positivo lleva DOS pases y NUEVE controles sin rescatar una sola fila.**

## 🧱 El sustrato de QUÉ SE AUTORIZÓ — verificado 2026-12-23, pase 67 (`search/repositories` + bytes contra `raw.githubusercontent.com` + `git ls-remote --symref` + escalera **anclada al título**)

### Las nueve plataformas base, re-sondeadas en su rama correcta — **celda de DOS campos**

`P5` sellaba **9 de 9**. Con la escalera anclada, **9 de 9 reproducen el pase 66 exactamente.**

| Plataforma | `spdx_code` (API) | Rama | Fichero | Bytes | `sha256_12` | Línea de título | `spdx_content` (bytes) | Celda |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [odoo/odoo](https://github.com/odoo/odoo) | 🔴 `NOASSERTION` | **`20.0`** | `LICENSE` | 43.529 | `abc09dad5f84` | L15 | **LGPL** | 🥇 **API MUDA / el fichero habla** |
| [frappe/erpnext](https://github.com/frappe/erpnext) | `GPL-3.0` | **`develop`** | `license.txt` | 35.148 | `8b1ba204bb69` | L1 | **GPL** | ✅ coinciden |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | `Apache-2.0` | **`trunk`** | `LICENSE` | 11.905 | `e5268bb253fb` | L1 | **Apache** | ✅ coinciden |
| [hcengineering/platform](https://github.com/hcengineering/platform) (Huly) | `EPL-2.0` | **`develop`** | `LICENSE` | 14.196 | `209fe24bf556` | L1 | **EPL** | ✅ coinciden |
| [nocobase/nocobase](https://github.com/nocobase/nocobase) | 🔴 `NOASSERTION` | **`v3`** | `LICENSE.txt` | 13.857 | `c75fb6f9570a` | **L3: `NocoBase License Agreement`** | 🔴 **PROPIETARIA** | 🥇 **API MUDA / el fichero habla** |
| [twentyhq/twenty](https://github.com/twentyhq/twenty) | 🔴 `NOASSERTION` | `main` | `LICENSE` | 39.965 | `caece25ff05e` | L59 | **AGPL «mostly»** | 🥇 **API MUDA / el fichero habla** |
| [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | `MIT` | **`2.2`** | `LICENSE` | 1.077 | `c6dca3b0db5b` | L1 | **MIT** | ✅ coinciden |
| [espocrm/espocrm](https://github.com/espocrm/espocrm) | `AGPL-3.0` | **`master`** | `LICENSE.txt` | 34.522 | `4df3c306ddda` | L1 | **AGPL** | ✅ coinciden |
| [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | `GPL-3.0` | **`develop`** | `COPYING` | 35.150 | `9edff9732822` | L1 | **GPL** | ✅ coinciden |

✅ **Control negativo, obligatorio (`Receta 203`, paso 7):** `gmilano/repo-inventado-control-p67`
devuelve **`422` Validation Failed** en `search/repositories` y **ausencia en los 11 paths** del glob.
**Las dos ramas del control disparan. Sin él, el censo no se publica.**

🥇 **`P7` ACERTADA, y la celda de dos campos se gana el sitio con el mejor caso posible: `odoo/odoo`
—la plataforma sobre la que descansa todo el tramo ERP de esta KB— tiene `spdx_code = NOASSERTION` y
`spdx_content = LGPL-3.0` leído de un fichero de 43.529 B cuya línea de título es inequívoca.** Un
campo único **obliga a elegir**, y elegir el de la API publica *«licencia desconocida»* para la pieza
central del plano. **`nocobase` es el caso inverso y peor:** la API calla y el fichero dice
**acuerdo propietario con cláusula de no competencia**. ⇒ 📌 **La discrepancia que importa NO es de
DIRECCIÓN (infra/sobre-reporte), como tres sobres seguidos supusieron: es SILENCIO frente a PALABRA.**
**3 de 9 (33,3 %) de la muestra son API-MUDA.**

### 🔴 El campo que la Puerta 41 necesita y que no existe en ningún esquema de SBOM — **y no por ausencia, sino por COLAPSO ORDENADO**

`P10` sellaba **0 campos** que registren el **ámbito AUTORIZADO de un ejecutor**. Medido sobre
**CycloneDX 1.6** leído íntegro por bytes: **262.666 B, `sha256_12 18f57f748259`** — ✅ **reproduce
exactamente el byte-count y el hash del pase 66**, lo que valida el canal de esquema como determinista.

| Término | Coincidencias en el esquema | Qué es |
| --- | --- | --- |
| `permission` · `grant` · `entitlement` · `privilege` · `allowed` · `capability` | **0 · 0 · 0 · 0 · 0 · 0** | no existen |
| `authoriz*` | **5** | 🔴 **y NO es lo que parece: son *«the list of signatories **authorized** on behalf of an organization to assert validity of this document»*** — firmantes HUMANOS de una atestación, no el ámbito de un ejecutor |
| `scope` (única clave, en `/definitions/component/properties/scope`) | 1 | `required` / `optional` / `excluded` |

🥇🥇🥇 **EL HALLAZGO ES MÁS FUERTE QUE LA AUSENCIA PREDICHA, Y ESTÁ EN LA LETRA DEL `meta:enum`:**

> *«Optional components are components that are **not capable of being called** due to them not being
> installed or otherwise accessible by any means. **Components that are installed but due to
> configuration or other restrictions are PROHIBITED FROM BEING CALLED must be scoped as
> `required`.»***

🔴 **El esquema ORDENA registrar el caso de autorización como `required`.** Un componente instalado
pero **prohibido por política** —que es exactamente el objeto de la Puerta 41: lo que está en el
despliegue pero fuera de la concesión del agente— **debe escribirse con el mismo valor que un
componente plenamente permitido y activamente necesario.** ⇒ **No es que a CycloneDX le falte el
campo de autorización: es que su único `scope` COLAPSA la distinción por instrucción escrita.** Un
SBOM conforme **no puede** distinguir *«puede llamarlo»* de *«lo tiene y tiene prohibido llamarlo»*.

**SPDX 3.0.1 `LifecycleScopeType`** (1.125 B, leído por bytes) confirma el otro lado: sus seis
entradas —`design`, `development`, `build`, `test`, `runtime`, `other`— clasifican **CUÁNDO**, y
ninguna **QUIÉN AUTORIZÓ**. ✅ Control positivo de `P10` **disparado** (el esquema se leyó y devolvió
≥ 1 campo `scope`) ⇒ **ausencia MEDIDA, no canal caído.**

### 🔴 Huecos de este sustrato, nombrados

- **`2067-G1` — el texto del art. 3 viene de un MIRROR de 1 ★ y `NOASSERTION`.** Ver la reserva en
  `agents/top.md`. **No es el DOUE.**
- **`2067-G2` — la escalera de `energy` NO se ha ejecutado.** La acusación contra la nominación nº 1
  es un **test propuesto**, no un resultado: no se adjuntó `energy-kb` en esta sesión.
- **`2067-G3` — `GetBusbar/busbar` no se leyó más allá del README** (15.393 B). Que persista la
  concesión y la evidencia **lo dice su propia documentación**, no un fichero de código leído.

> ## 🔄 Pase 66, 2026-12-23 — **los dos esquemas que gobiernan el plano tienen CUATRO términos de «runtime» entre ellos y NINGUNO dice quién eligió el componente: hay vocabulario para CUÁNDO SE NECESITA y para SI ES ALCANZABLE, y cero para QUIÉN LO SELECCIONÓ**
>
> 🔴 **`P2` REFUTADA, y refutada en la granularidad —que es donde importa.** Se selló que existe
> **≥ 1 campo** en CycloneDX o SPDX que distinga *una dependencia resuelta en runtime* de *una
> declarada en build*. Hay **cuatro términos** y **ninguno hace esa distinción**. Leídos en el
> esquema, por bytes:
>
> | Término | Esquema | Granularidad | Qué clasifica de verdad |
> | --- | --- | --- | --- |
> | `component.scope` (`required`/`optional`/`excluded`) | **CycloneDX 1.6** (262.666 B, `sha256_12 18f57f748259`) | por COMPONENTE | **ALCANZABILIDAD** — *«Excluded components are not reachable within a call graph at runtime»* |
> | `RUNTIME_DEPENDENCY_OF`, `DYNAMIC_LINK` | **SPDX 2.3** (45.305 B, `sha256_12 ca7fd7cc2c81`) | por RELACIÓN | **NECESIDAD** — que haga falta al ejecutar, no quién lo trajo |
> | `SbomType/runtime` (1 de 6: `design`, `source`, `build`, `analyzed`, `deployed`, `runtime`) | **SPDX 3.0.1** (235.595 B, `sha256_12 19d65705ee47`) | 🔴 **por DOCUMENTO ENTERO** | **FASE DE OBSERVACIÓN** del SBOM completo |
> | `LifecycleScopeType/runtime` | **SPDX 3.0.1** | por RELACIÓN | **ÁMBITO DE CICLO DE VIDA** |
>
> 🔑 **Los tres per-componente clasifican por NECESIDAD o ALCANZABILIDAD; el único que clasifica por
> FASE DE OBSERVACIÓN es per-DOCUMENTO.** ⇒ **Un SBOM mixto —que es lo que produce un agente, porque
> arrastra sus dependencias de build Y las herramientas que resolvió solo— no tiene dónde escribir la
> diferencia.** Se puede declarar *«este documento entero es un SBOM de runtime»*; no se puede decir
> *«esta fila la eligió el agente y aquella la puso un humano»*. **La procedencia de la SELECCIÓN no
> existe como campo en ninguno de los dos estándares.**
>
> ⚠️ **Y la trampa de método que casi fabrica el hallazgo contrario:** `runtimeTopology` **sí existe**
> en CycloneDX 1.6 y parece la respuesta. **No lo es:** vive dentro de `formulation`/`workflow`/`task`
> y su propio `$comment` dice que describe *«the runtime component and service topology […] used to
> host and execute the task (e.g., hardware, operating systems, configurations)»* — es **el entorno del
> CI**, no la composición del agente. 📌 **`66-L2`: encontrar el token no es encontrar el campo. En un
> esquema hay que leer el PADRE antes de adjudicar, porque `formulation` y `dependencies` usan el mismo
> vocabulario para dos planos distintos.** Es la forma de esquema del `65-L2` de `energy`.
>
> ✅ **Y paga la deuda al revés que el pase 63.** Aquel descubrió que *el campo del aviso llevaba tres
> años estandarizado y esta KB miró al elemento de al lado*. **Este pase miró al elemento de al lado,
> lo leyó, y esta vez el elemento de al lado NO era la respuesta.** La misma sonda, el resultado
> opuesto: **confirmar que un campo falta cuesta leer el esquema entero; afirmarlo sin leerlo es lo que
> el pase 63 castigó.**
>
> ### El sustrato leído por bytes este pase — 5 repos fundacionales del plano, todos verificados
>
> | Repo | Licencia | ★ | Rama | Papel en el plano |
> | --- | --- | --- | --- | --- |
> | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | **Apache-2.0** | 41.303 | `main` | escáner que **genera** el SBOM sobre el que se discute |
> | [anchore/syft](https://github.com/anchore/syft) | **Apache-2.0** | 10.113 | `main` | generación de SBOM desde imagen/filesystem — el canal más cercano a «lo que de verdad hay desplegado» |
> | [sigstore/cosign](https://github.com/sigstore/cosign) | **Apache-2.0** | 6.564 | `main` | **firma y atestación**: convierte el manifiesto en prueba oponible |
> | [ossf/scorecard](https://github.com/ossf/scorecard) | **Apache-2.0** | 5.958 | `main` | mide la higiene del componente que el agente podría elegir |
> | [in-toto/in-toto](https://github.com/in-toto/in-toto) | ⚠️ **NOASSERTION (API) → Apache-2.0 (fichero)** | 1.074 | ⚠️ **`develop`** | **procedencia de la cadena**: el único que modela *quién hizo qué paso* |
>
> 🥇 **`in-toto/in-toto` es la fila más importante de la tabla y la que peor se cataloga.** Es **el
> único artefacto del sustrato que modela la PROCEDENCIA DE UN PASO** —exactamente la primitiva que
> `P2` acaba de demostrar que falta en CycloneDX y SPDX— y es la única que necesitó **las dos
> correcciones a la vez**: la API dice `NOASSERTION` y su rama por defecto es **`develop`**. Su
> `LICENSE` real son **560 B** (`sha256_12 b5c26c8a2ad6`) con la fórmula corta *«Copyright 2018 New
> York University — Licensed under the Apache License, Version 2.0»*: **`grant` = 0, `Apache License`
> = 1.** ⇒ 📌 **La escalera de concesión necesita un peldaño más: el AVISO CORTO de Apache no contiene
> la frase de concesión, porque la concesión está por REFERENCIA.** Sin ese peldaño, un censo por
> `grant` declara sin licencia al repo que mejor resuelve el problema del plano.
>
> 🔴 **Y el espejo irónico, medido y no retórico:** `spdx/spdx-spec` —**la especificación que define
> los identificadores de licencia**— sirve un `LICENSE` de **35.889 B** (`sha256_12 28b53965d768`) que
> es la **Community Specification License 1.0**, y la API lo reporta **`NOASSERTION`**. **El documento
> que inventó el campo `spdx_id` no tiene `spdx_id`.** Aquí `NOASSERTION` **tampoco es falso**: la CSL
> 1.0 no está en la lista SPDX. **Segundo caso del pase en que la API acierta por un motivo que el
> consumidor del dato no puede adivinar.**

> ## 🔄 Pase 64, 2026-12-22 — **el sustrato de la Puerta 38 casi no lleva licencia DE SOFTWARE: de los cuatro artefactos centrales, uno es licencia de especificación, otro es una licencia de CONTENIDO escrita dentro del README y otro es un puntero de 270 B a los términos IPR del IETF**
>
> El plano del dinero se apoya en documentos, no en programas, y eso se ve en la concesión. **`P3`
> ACERTADA, y clavada en el umbral exacto: se sellaron «≥ 3 artefactos sin licencia SPDX de
> software» y son exactamente 3.**
>
> 🥇 **`securitytxt/security-txt` (★1.892) tiene un `LICENSE` de 270 B que no es una licencia:** dice
> *«RFC 9116 is subject to IETF IPR terms as described in the document itself»*. **Es un PUNTERO, no
> una concesión.** La API dice `NOASSERTION` y **esta vez la API no se equivoca** — no hay nada que
> asertar. ⇒ Un censo que trate `NOASSERTION` como «falso negativo por defecto» **fabrica una
> licencia donde sólo hay una remisión**, que es el error simétrico del que esta KB lleva cinco
> pases persiguiendo.
>
> 🥇🥇 **`64-L3` AMPLIADA, no sólo pagada: a veces el README no NOMBRA la ruta — ES la concesión.**
> `opensourcepledge/opensourcepledge.com` (★306) devolvió **404 en 18 sondas** (6 rutas × 3 ramas) y
> **no tiene fichero de licencia en absoluto**; la concesión vive en la **línea 4 del README** como
> cabecera `SPDX-License-Identifier: CC-BY-SA-4.0`. El pase 64 de `energy` aprendió *«cuando la
> enumeración se agota, lee el README, que nombra la ruta»*. **Aquí no hay ruta que nombrar.** El
> README es el terminal, no el índice. ⇒ **la sonda correcta no es «¿qué ruta?» sino «¿dónde está la
> cadena SPDX?», y el README es un sitio tan legítimo como `LICENSE`.**

> ## 🔄 Pase 63, 2026-12-22 — **el sustrato de la Puerta 37 es 100 % Apache-2.0 o licencia de especificación, lo escriben CINCO consorcios y agencias estatales, y DOS de sus seis `NOASSERTION` son falsos**
>
> La Puerta 37 —*¿a quién se le notifica la vulnerabilidad del componente que vendorizaste?*— tiene
> sustrato y está repartido entre un consorcio industrial (CycloneDX/ECMA-424), un comité de
> estándares (OASIS/CSAF), una fundación (OpenSSF/OSV, OpenVEX) y **dos agencias del Estado**
> (BSI alemán, CISA).
>
> 🥇 **`P2` ACIERTA al 100 % contra un ≥ 60 % sellado**, y confirma `62-L2` (*la familia de licencia
> sigue al TIPO DE AUTOR*): `CycloneDX/specification` **Apache-2.0 (11.341 B por bytes)**,
> `ossf/osv-schema` Apache-2.0, `openvex/spec` **CC0-1.0**, `oasis-tcs/csaf` **términos de licencia
> en HTML (1.372 B)**, `spdx/spdx-spec` Community-Spec-1.0 (medido en el pase 62). **Ni un solo MIT
> en el sustrato.**
>
> 🔴 **Desacuerdo API↔fichero: 2 de 6 `NOASSERTION` (33,3 %), y en las dos direcciones conocidas.**
> `gocsaf/csaf` es **Apache-2.0** —la insignia miente— y `l3montree-dev/devguard` es **AGPL-3.0**
> por un fichero DEP5 de 34.947 B (`License: AGPL-3.0` en la línea 4), **es decir, no empaquetable**.
> En cambio el `NOASSERTION` de `oasis-tcs/csaf` **es CORRECTO**: son términos de especificación, no
> una licencia de software (`62-L5` reproducida).
>
> 🥇🥇 **`64-L3` PAGADA Y AFINADA.** En `gocsaf/csaf`, **14 rutas × 2 ramas agotadas** y el README
> resolvió la licencia —lleva `SPDX-License-Identifier: Apache-2.0` en su propia cabecera—, **pero
> la RUTA que el README cita (`LICENSES/Apache-2.0.txt`) NO es la que existe: la real es
> `LICENSE-Apache-2.0.txt`, y la encontró la ENUMERACIÓN, no el README.** ⇒ **`63-L3`: el README
> resuelve la LICENCIA, no la RUTA. Para la ruta hay que enumerar (`59-L`).**
>
> 🔴 **Y un hueco de licencia en una agencia federal:** `cisagov/CSAF` (★135) tiene **un solo
> fichero de licencia en todo el repositorio y es `tools/csaf2md/LICENSE.md`** —la licencia de un
> subdirectorio—. **No hay concesión a nivel de repositorio.**

> ## 🔄 Pase 62, 2026-12-22 — **el sustrato de la Puerta 36 son CINCO especificaciones, y la que define el campo exacto que el plano necesita lleva TRES AÑOS especificada con UN solo ejemplo poblado en todo el corpus abierto**
>
> La Puerta 36 —*¿quién responde del componente vendorizado y modificado?*— tiene sustrato y es
> bueno: CycloneDX define desde la 1.2 un elemento **`pedigree`** con `ancestors`, `descendants`,
> `variants`, `commits`, `patches` y `notes`, **y retiró a propósito el booleano `modified` por
> insuficiente**. Es decir: **el formato para contestar esta puerta existe, está estandarizado como
> ECMA-424, y es Apache-2.0.**
>
> 🔴 **El sobre predijo (`P5`) CERO ejemplos poblados fuera de los tests de la propia
> especificación. REFUTADO — por exactamente UNO**, y lo encontró una sonda de ruido. Es la rotura
> que `P11` nombró por adelantado: *si rompe uno, será `P5`, y por EXCESO de supply.* **`P11`
> acierta en la dirección y en el objeto.**
>
> 🥇 El sustrato también reproduce el hallazgo del pase 60: **las piezas centrales no llevan licencia
> de software.** `spdx/spdx-spec` es **Community-Spec-1.0 + CC-BY-3.0** (35.886 B leídos por bytes),
> y su `NOASSERTION` **es correcto**, no un defecto del canal (`62-L5`).

> ## 🔄 Pase 61, 2026-12-22 — **el sustrato de la Puerta 35 son DOS especificaciones que modelan el mismo abandono y comparten UN SOLO token de vocabulario, y la que trata explícitamente la bifurcación no declara su propio estado**
>
> La Puerta 35 —*¿quién es custodio de una bifurcación?*— se contesta en dos artefactos, **los dos
> leídos por bytes en este pase**, y **ninguno de los dos es el que la norma nombra**:
>
> | Artefacto | Repo | Licencia **leída por bytes** | Tamaño | ★ | Último push | `refs` |
> | --- | --- | --- | --- | --- | --- | --- |
> | **Security Insights** (`#Repository.status`, 8 valores) | [ossf/security-insights](https://github.com/ossf/security-insights) | **Community Specification License 1.0 para la especificación + MIT para el código** (`LICENSE`, **789 B**; la CSL prevalece en conflicto) | `spec/schema.cue` **19.069 B** | 86 | 2026-12-21 | 191 |
> | **Fork Metadata Standard** (`upstream_sync.status`, 3 valores) | [SAP/fork-metadata-standard](https://github.com/SAP/fork-metadata-standard) | **Apache-2.0** (insignia API) | `fork-metadata-standard.md` **8.115 B** | **5** | **2026-06-17** | **2** |
> | **CycloneDX `pedigree`** (linaje: `ancestors`/`descendants`/`variants`) | [CycloneDX/specification](https://github.com/CycloneDX/specification) | **Apache-2.0** | `bom-1.6.schema.json` **262.666 B** | 597 | 2026-12-17 | — |
> | **`repostatus.org`** (de donde sale el enum de 8 valores) | [jantman/repostatus.org](https://github.com/jantman/repostatus.org) | **CC-BY-SA-4.0** | — | 194 | — | — |
>
> 🥇🥇🥇 **LA INTERSECCIÓN DE LOS DOS VOCABULARIOS DE ABANDONO ES UN (1) TOKEN, Y ESTÁ CALCULADA EN
> CÓDIGO EJECUTADO:** `set(8 valores) ∩ set(3 valores) = {'abandoned'}`
> (`compose/code/p61-custodio-de-la-bifurcacion/linaje.py`, suite en verde). Security Insights dice
> `active · abandoned · concept · inactive · moved · suspended · unsupported · WIP`; FMS dice
> `actively-synchronized · one-time-fork · abandoned`. **Dos especificaciones publicadas en
> 2025-2026, las dos modelan si alguien sigue sosteniendo esto, y no se pueden unir.** ⇒ Un producto
> de cumplimiento que lea las dos **necesita una tabla de equivalencias que nadie ha publicado**, y
> ésa es una pieza de IP pequeña, vendible y que hoy no existe.
>
> 🔴🔴 **Y el defecto que resume el plano entero: `SAP/fork-metadata-standard` NO declara su propio
> estado.** Cuatro sondas, cuatro `404`: sin `FORK.yaml`, sin `security-insights.yml`, sin
> `.github/security-insights.yml`, sin `SECURITY.md`. **★5, `refs = 2` (una rama, un commit en
> HEAD), seis meses sin empujar, y un README que promete releases «in the next weeks and months»
> fechado en junio.** ⇒ **El estándar para declarar la procedencia de una bifurcación no declara la
> suya, y el proyecto cuyo README dice *«to our knowledge, there is no dedicated best practice or
> standard»* es él mismo indeclarado.** No es ironía: es `M2` confirmado. Lo que falta no es un
> campo de linaje —existe, es obligatorio y es Apache-2.0— **es un ACTO DE CUSTODIA DATABLE**, y el
> artefacto que lo registraría no puede decir si él mismo está mantenido.

## 🧱 El sustrato de QUIÉN RESPONDE — verificado 2026-12-22, pase 65 (`search/repositories` + **bytes contra `raw.githubusercontent.com`, que responde 200** + `git ls-remote --symref`)

> 🥇🥇 **La capa de CUMPLIMIENTO de este plano no es software: es DOCUMENTACIÓN bajo CC-BY-4.0.**
> Los dos repositorios que sostienen la lectura abierta del CRA —`orcwg/orcwg` (el *whitepaper*
> «stewards and the CRA») y `orcwg/cra-hub` (el FAQ)— **traen `NOASSERTION` por la API y, leídos por
> bytes, los dos dicen `CC-BY-4.0` en `LICENSE.md` con el MISMO tamaño exacto, 13.277 B.** ⇒ Globant
> puede **citar y adaptar** este material, y **no hay código que empaquetar debajo**. Esto extiende
> el hallazgo del pase 64 («la familia de licencia es propiedad de la CAPA») con **una capa que no
> es software en absoluto**: tres capas medidas en un solo pase, tres familias —
> **cumplimiento = CC-BY-4.0 · agente = MIT (9 de 13) · cadena de suministro = Apache-2.0 (6 de 9)**.

### Fundacionales del plano — 9 artefactos con las dos sondas

| Repo | ★ | Licencia (API) | Licencia (bytes) | Rama | Para qué sirve en la Puerta 39 |
| --- | --- | --- | --- | --- | --- |
| [apache/superset](https://github.com/apache/superset) | 76.088 | Apache-2.0 | — | `master` | el consumidor de datos que el cliente ya tiene integrado |
| [anchore/syft](https://github.com/anchore/syft) | 10.110 | Apache-2.0 | — | `main` | genera el SBOM: **la lista de a quién habría que avisar** |
| [sigstore/cosign](https://github.com/sigstore/cosign) | 6.561 | Apache-2.0 | — | `main` | firma el artefacto: **prueba de QUÉ versión se entregó** |
| [ossf/scorecard](https://github.com/ossf/scorecard) | 5.957 | Apache-2.0 | — | `main` | mide si el upstream **puede** recibir un parche |
| [oss-review-toolkit/ort](https://github.com/oss-review-toolkit/ort) | 2.131 | Apache-2.0 | — | `main` | política de licencias en CI |
| [guacsec/guac](https://github.com/guacsec/guac) | 1.595 | Apache-2.0 | — | `main` | grafo de procedencia: **une el parche con el producto que lo lleva** |
| [aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit) | 2.708 | **NOASSERTION** | 🔴 **9 rutas 404 · el README nombra `apache-2.0.LICENSE` (11.357 B) + `cc-by-4.0.LICENSE` (datasets)** | `develop` | detección de licencias |
| [in-toto/in-toto](https://github.com/in-toto/in-toto) | 1.075 | **NOASSERTION** | **Apache, pero 560 B — un STUB, no el texto canónico** | `develop` | atestación de pasos de la cadena |
| [spdx/spdx-spec](https://github.com/spdx/spdx-spec) | 397 | **NOASSERTION** | **MIT, 35.889 B — excedente sobre los ~1,1 KB canónicos** | `develop` | el vocabulario mismo de las licencias |

🥇🥇🥇 **`E64-L3` CONFIRMADA EN UNA SEGUNDA INDUSTRIA Y EN UN REPOSITORIO PERFECTO PARA ELLO.** El
pase 64 aprendió en `apache/fineract` que *cuando la enumeración de rutas se agota, la siguiente
sonda no es otra ruta: es el README, que nombra la ruta*. Hoy le ha tocado a
**`aboutcode-org/scancode-toolkit` — la herramienta cuyo oficio ENTERO es detectar licencias**: sus
**9 rutas convencionales dan 404** y la sección *License* del README dice, literal,
«`Apache-2.0 <apache-2.0.LICENSE>` is the overall license» y «`CC-BY-4.0 <cc-by-4.0.LICENSE>`
applies to reference datasets». **Ninguna ampliación del glob lo habría encontrado.**

🥇🥇 **Y el patrón que une los dos fallos de licencia del pase es LA DOBLE CONCESIÓN.**
`microsoft/autogen` (código MIT en `LICENSE-CODE`, documentación CC-BY-4.0 en `LICENSE`) y
`scancode-toolkit` (código Apache-2.0, datasets CC-BY-4.0) **tienen la misma estructura y producen
veredictos OPUESTOS de la API: en uno sirve el objeto equivocado, en el otro no sirve ninguno.**
⇒ **El eje API↔fichero tiene un TERCER valor que la unidad sellada en `P8` —la DIRECCIÓN del
error— no puede expresar: «fichero correcto, concesión equivocada».** Ver `E65-L2`.

✅ **`P8` ACERTADA en su propia unidad: 0 sobre-reportes de 5 discrepancias** (`twentyhq/twenty`
→ **AGPL-3.0, 39.965 B**; `in-toto` → stub de 560 B; `spdx-spec` → 35.889 B; `idempiere/idempiere`
→ **GPL por bytes en `LICENSE.md`, 15.057 B**; `orcwg/*` → CC-BY-4.0). **Séptimo pase de flota
consecutivo en que el error SIEMPRE infra-reporta** — y el excedente *y* el defecto de bytes
producen **el mismo** `NOASSERTION`, como ya midió el pase 64.

## 🧱 El sustrato de QUIÉN PAGA — verificado 2026-12-22, pase 64 (`search/repositories` + bytes + `git ls-remote --symref` como primera sonda)

| Repo | ★ | Licencia API | Licencia **medida por bytes** | ¿Software? |
| --- | --- | --- | --- | --- |
| [CycloneDX/specification](https://github.com/CycloneDX/specification) | 597 | `Apache-2.0` | — (coincide) | ✅ sí |
| [ossf/osv-schema](https://github.com/ossf/osv-schema) | 281 | `Apache-2.0` | — (coincide) | ✅ sí |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | 1.188 | `Apache-2.0` | — (coincide) | ✅ sí |
| [ossf/s2c2f](https://github.com/ossf/s2c2f) | 248 | 🔴 `NOASSERTION` | **`LICENSE.md`, 1.083 B** ⇒ **Community Specification License 1.0** (especificación) **+ MIT** (código de muestra), y **en caso de conflicto PREVALECE la CSL-1.0** | ⚠️ **mixto** |
| [securitytxt/security-txt](https://github.com/securitytxt/security-txt) | 1.892 | `NOASSERTION` | **`LICENSE`, 270 B** ⇒ **puntero a los términos IPR del IETF para la RFC 9116.** No es una concesión de software | ❌ **no** |
| [opensourcepledge/opensourcepledge.com](https://github.com/opensourcepledge/opensourcepledge.com) | 306 | 🔴 **sin objeto de licencia** | **0 ficheros en 18 sondas**; `SPDX-License-Identifier: CC-BY-SA-4.0` **en la línea 4 del README** | ❌ **no** (contenido) |

⚠️ **Nota de arquitectura que decide una propuesta:** `ossf/s2c2f` es el caso más caro de leer mal.
Un equipo que vea «MIT» en el README y copie el **texto de la especificación** a un entregable de
cliente está bajo **CSL-1.0**, no bajo MIT, **porque el propio fichero dice que la CSL prevalece
sobre la licencia de código en caso de conflicto**. Lo reutilizable sin fricción es el *código de
muestra*; el articulado del estándar, no.

🔎 **Tamaños de referencia medidos hoy, para el control de «texto canónico ± excedente»:**
Apache-2.0 canónico **11.355 B** (`ossf/scorecard`) y **11.357 B** (`camunda/camunda`
`licenses/APACHE-2.0.txt`); `apache/ofbiz` en `trunk` trae **13.759 B** ⇒ **2.402 B de EXCEDENTE**
sobre el canónico. Es la misma causa que el pase 61 aisló sobre MIT/GPL y el 64 de `energy` sobre
MPL: **la mera presencia de cualquier cosa alrededor del texto canónico** basta para que la insignia
dude.

## 🧱 El sustrato del DEBER ASCENDENTE — verificado 2026-12-22, pase 63 (`search/repositories` + bytes + `git ls-remote`)

**El campo que contesta la Puerta 37 existe, y el pase 62 pasó por encima de él.** Buscando
*«quién modificó»* en `pedigree`, el pase 62 concluyó que el formato sabe decir *qué* y no *quién*.
**Medido hoy por bytes sobre `bom-1.6.schema.json` (262.666 B, HTTP 200): el enum de
`externalReference.type` tiene 43 valores y uno de ellos es `security-contact`.**

| Pieza del sustrato | Licencia **medida** | Lo que aporta a la Puerta 37 | Lo que NO aporta |
| --- | --- | --- | --- |
| [CycloneDX/specification](https://github.com/CycloneDX/specification) | **Apache-2.0**, 11.341 B por bytes | **`security-contact`**: *«a way to contact the maintainer, supplier, or provider in the event of a security incident»*, con `mailto:`, `tel:` y `dns:` (Security TXT) | **`maintainer` NO es uno de los 43 tipos.** El mantenedor sólo existe como receptor de avisos |
| [oasis-tcs/csaf](https://github.com/oasis-tcs/csaf) | Términos de especificación (HTML, 1.372 B) | CSAF 2.0, el **documento** del aviso, aprobado por ISO/IEC en mayo de 2025 | No modela **a quién** se envía: modela el contenido |
| [ossf/osv-schema](https://github.com/ossf/osv-schema) | **Apache-2.0** | Identifica la vulnerabilidad **por paquete y rango de versiones** | No lleva campo de contacto del mantenedor |
| [openvex/spec](https://github.com/openvex/spec) | **CC0-1.0** | La **respuesta** del fabricante: *no explotable en mi producto* | Va hacia abajo y hacia el regulador, nunca hacia arriba |
| [spdx/spdx-spec](https://github.com/spdx/spdx-spec) | Community-Spec-1.0 + CC-BY-3.0 (medido pase 62) | Inventario de componentes | Sin contacto de seguridad del antepasado |

### 🔴 Adopción del campo, medida con la corrección de `64-L9` (`search/code` cuenta COINCIDENCIAS, no FICHEROS)

| Sonda | `total_count` | Qué son de verdad las filas de cabecera leídas |
| --- | --- | --- |
| `"security-contact" cyclonedx` | **2.176** | 🔴 **Ninguna es un campo poblado.** Son **copias del esquema** (`anchore/syft`, `swiftlang/swift-package-manager` con el 1.7 empaquetado), **parsers** (`sbom-tool/sbom-tools`), **tablas del enum** (`cdxgen`) y **structs** (`CycloneDX/cyclonedx-go`) |
| `"security-contact" bom.json` | **41** | La cifra honesta. Aquí sí aparecen un SBOM real y un `docs/CRA_COMPLIANCE.md` |

⇒ **`63-L1`, el hallazgo del pase: el formato para contestar la Puerta 37 lleva años publicado,
viaja dentro del esquema de CADA herramienta del plano, lo parsea CADA biblioteca — y está
poblado en el orden de las decenas.** Es el resultado del `pedigree` del pase 62 **un piso más
abajo y con el mismo patrón**: especificado, transportado, no usado.

## 🧱 El sustrato del COMPONENTE VENDORIZADO — verificado 2026-12-22, pase 62 (`search/repositories` + bytes + `git ls-remote`)

| Artefacto | Repo | Licencia **por bytes** | Tamaño | ★ | `refs` | Qué aporta |
| --- | --- | --- | --- | --- | --- | --- |
| CycloneDX (ECMA-424) | [CycloneDX/specification](https://github.com/CycloneDX/specification) | **Apache-2.0** (API y fichero coinciden) | — | 597 | 38 | **Define `pedigree`**: `ancestors`, `descendants`, `variants`, `commits`, `patches`, `notes`. |
| Package URL | [package-url/purl-spec](https://github.com/package-url/purl-spec) | 🔴 **MIT** — la API dice `NOASSERTION` | **1.209 B** | 1.145 | 26 | El identificador que transporta la ubicación vendorizada vía `?download_url=file://…`. |
| SPDX | [spdx/spdx-spec](https://github.com/spdx/spdx-spec) | **Community-Spec-1.0 + CC-BY-3.0** | **35.886 B** | 397 | 10 | El formato rival. **No es licencia de software y el `NOASSERTION` acierta.** |
| in-toto attestation | [in-toto/attestation](https://github.com/in-toto/attestation) | 🔴 **Apache-2.0** — la API dice `NOASSERTION` | **559 B** | 408 | 8 | **El único del sustrato que nombra un ACTOR**, no sólo un componente. |
| Fork metadata | [SAP/fork-metadata-standard](https://github.com/SAP/fork-metadata-standard) | **Apache-2.0** | — | **5** | 1 | El `FORK.yaml` del pase 61. **Adopción medida este pase: cero.** |

### 🔴 `62-L4` — LA DISCREPANCIA API↔FICHERO, Y LAS DOS CAUSAS OPUESTAS QUE DAN EL MISMO VEREDICTO

**2 de las 4 filas `NOASSERTION` de este pase esconden una concesión permisiva real**, y las causas
son **inversas**:

- **`package-url/purl-spec` → MIT. Causa: SOBRANTE.** El fichero son 1.209 B y empieza por
  `# SPDX-License-Identifier: MIT` **encima** del texto canónico. Reproduce exactamente lo que
  `energy` 61 aisló sobre MIT/GPL y 64 sobre MPL: **la mera presencia de algo alrededor del texto
  canónico basta.**
- **`in-toto/attestation` → Apache-2.0. Causa: DEFECTO.** Son **559 B**: la cabecera corta de
  Apache (*«Licensed under the Apache License, Version 2.0»* + el párrafo *AS IS*), **no** los
  11.357 B del texto canónico que `cdxgen/cdxgen` sí publica.

⇒ **Sobrante y defecto producen el MISMO veredicto de la API.** Tercera reproducción de flota tras
`energy` 64 (6,9 %) y `automotive` (21,4 %), y **la dirección sigue siendo 7 de 7: el error SIEMPRE
sub-informa.** Nunca se ha medido un `NOASSERTION` que escondiera algo *menos* permisivo.

### 🥇🥇🥇 EL ÚNICO `pedigree` POBLADO DEL CORPUS ABIERTO — y describe exactamente el objeto de la puerta

[defenseunicorns/aster](https://github.com/defenseunicorns/aster) · **Apache-2.0** · ★**6** ·
`refs = 11` · push **2026-12-22 (hoy)**. Fichero
`docs/release/sbom/2026-09-08-netlink-pedigree.set.json`, **2.649 B, HTTP 200, leído por bytes**:

```json
{ "id": { "purl": "pkg:cargo/netlink-packet-core@0.8.2?download_url=file://../../third-party/netlink-packet-core-0.8.2-aster" },
  "set": { "pedigree": { "ancestors": [ { "type": "library", "name": "netlink-packet-core",
            "version": "0.8.2", "purl": "pkg:cargo/netlink-packet-core@0.8.2", "hashes": … } ] } } }
```

**Léase lo que dice, porque es la respuesta entera de la Puerta 36 en tres líneas:**

1. **`download_url=file://../../third-party/…`** — la copia **no tiene remoto**. Vive en un
   subdirectorio del propio árbol. Es el objeto que `search/code` **no puede ver** y que el censo de
   bifurcaciones del pase 61 era ciego a él **por construcción**.
2. **El sufijo `-aster`** sobre la versión upstream `0.8.2` — **la modificación se declara en el
   NOMBRE**, porque el formato no tiene campo obligatorio para ella.
3. **`ancestors[].purl` apunta al `pkg:cargo/netlink-packet-core@0.8.2` de verdad, con `hashes`** —
   el antepasado es verificable.

🔴 **Y el contraste que lo vuelve una lección: esto son SEIS estrellas.** El formato es ECMA-424, lo
publica OWASP, lo consume Dependency-Track, y **el único que lo ha poblado para un componente real
es un repositorio que casi nadie mira.** El `0rteip/poc-repo` que aparecía al lado es **AGPL-3.0,
★0, un *fixture*** — excluido por el predicado del propio sobre, no por conveniencia.

### Filas de evidencia — el mismo objeto a escala de sistema operativo (NO son filas para construir encima)

| Repo | Licencia | ★ | Último push | Por qué está aquí |
| --- | --- | --- | --- | --- |
| [endlessm/linux](https://github.com/endlessm/linux) | `NOASSERTION` (GPL por reputación, **no leída por bytes** — `2062-G6`) | 299 | 2026-11-16 | *«Endless patches to upstream Linux»*: el vendorizado-y-parcheado a escala de kernel, **vivo**. |
| [ARM-software/u-boot](https://github.com/ARM-software/u-boot) | `NOASSERTION` (ídem) | 229 | ⚠️ **2020-06-05** | *«Clone of upstream U-Boot with patches»*. **Seis años y medio sin push** y sigue siendo cabecera del censo. |
| [opensbom-generator/spdx-sbom-generator](https://github.com/opensbom-generator/spdx-sbom-generator) | 🔴 **sin fichero en 8 rutas** | 424 | ⚠️ 2025-01-13 | `64-L3` dice *lee el README cuando las rutas se agotan*. **NO HECHO en este pase — `2062-G4`.** |

## 🧱 El sustrato de la BIFURCACIÓN — verificado 2026-12-22, pase 61 (canal `search/repositories` + bytes + `git ls-remote`)

**Cuatro fundacionales de este plano, más el eje de SBOM que la CRA convierte en obligatorio el
11 de diciembre de 2027.** Se escriben con `refs` de `git ls-remote` donde se midió, porque
`curl -sI` sobre `github.com` sigue devolviendo `403` para nombres reales **y** para el control
inventado (5.º pase ciego): **el discriminador que funciona es `refs`, no el código HTTP**.

| # | Repo | Licencia | ★ | Papel en la Puerta 35 |
| --- | --- | --- | --- | --- |
| 1 | [ossf/security-insights](https://github.com/ossf/security-insights) | **CSL-1.0 (spec) + MIT (código)**, 789 B por bytes | 86 | Declara `status` **del repositorio**, no del proyecto. Es el único canal legible por máquina del cese. |
| 2 | [SAP/fork-metadata-standard](https://github.com/SAP/fork-metadata-standard) | **Apache-2.0** | 5 | **El único estándar dedicado a la procedencia de un fork.** `FORK.yaml` con `maintainer` obligatorio. |
| 3 | [CycloneDX/specification](https://github.com/CycloneDX/specification) | **Apache-2.0** | 597 | `component.pedigree` — el **linaje** ya normalizado, y su descripción normativa **nombra la bifurcación**. |
| 4 | [anchore/syft](https://github.com/anchore/syft) | **Apache-2.0** | 10.110 | Genera el SBOM donde el `pedigree` tendría que viajar. Es la pieza ejecutable del eje. |
| 5 | [ossf/si-tooling](https://github.com/ossf/si-tooling) | **Apache-2.0** | 9 | Valida el fichero de custodia. **Sigue sin ejecutarse por terceros en esta KB** (ver abajo). |
| 6 | [ossf/scorecard](https://github.com/ossf/scorecard) | **Apache-2.0** | 5.957 | El caso de prueba del pase: **834 forks** y una copia desprendida. |
| 7 | [orcwg/cra-hub](https://github.com/orcwg/cra-hub) | **CC-BY-4.0**, 13.277 B por bytes | 180 | **Cita la norma, no la es.** 91 ficheros nombran al custodio; **uno solo** dice «fork». |

🔴🥇 **CORRECCIÓN DE NOMBRE QUE ESTA KB SE DEBÍA A SÍ MISMA, Y ES SU PROPIO ARTEFACTO CENTRAL.**
Durante dos pases esta KB publicó **`ossf/security-insights-spec`**. Medido hoy por tres canales en
un minuto:

| Canal | Veredicto sobre `ossf/security-insights-spec` |
| --- | --- |
| `gh api search/repositories -f q='repo:ossf/security-insights-spec'` | 🔴 **`422` — «the resources do not exist or you do not have permission»** |
| `git ls-remote` | ✅ **191 refs** (git sigue el renombrado) |
| `raw.githubusercontent.com` | ✅ **`200`, 19.069 bytes** del `schema.cue` |
| búsqueda por nombre (`security-insights in:name org:ossf`) | ✅ el canónico es **`ossf/security-insights`**, ★86 |
| control negativo inventado (`ossf/repo-inventado-control-p61`) | ✅ **`refs = 0`** — el control discrimina |

⇒ **`60-L4` reproducido un pase después sobre la pieza más citada de esta KB: dos canales dicen
«viva», uno dice «no existe», y sólo un TERCERO —la búsqueda por nombre— corrige el nombre.** El
`422` no significa muerto: significa **nombre no canónico**. La KB lo había publicado como lección y
seguía arrastrando el nombre viejo; **la auditoría de este pase lo asierta en código para que no
vuelva a pasar**.

🔴 **Deuda que NO se cierra del todo: `ossf/si-tooling` sigue sin ejecutarse.** Lo que sí se cierra,
por primera vez en seis pases, es la mitad honesta de `2060-G2`: **se escribió y se EJECUTÓ código
propio** (`compose/code/p61-custodio-de-la-bifurcacion/`, 21 comprobaciones, verde contra los bytes
de `fixtures/`). **0 repositorios de terceros clonados o ejecutados, 34.º pase.** Lo que la suite
prueba no es una opinión: es que la copia desprendida declara `active` **del padre**.

## 🧱 El sustrato del CESE — verificado 2026-12-22, pase 60 (canal `search/repositories`, SPDX de la API)

**Cinco repositorios, los cinco con push de los últimos seis días.** Es la capa que convierte *«el
custodio se fue»* en un dato que una máquina puede leer.

| Repo | Licencia | ★ | Último push | Qué aporta a la Puerta 34 |
| --- | --- | --- | --- | --- |
| [ossf/scorecard](https://github.com/ossf/scorecard) | **Apache-2.0** | 5.957 | 2026-12-18 | el control `Maintained` ya calcula actividad; es el medidor de CONDUCTA que la norma no define |
| [endoflife-date/endoflife.date](https://github.com/endoflife-date/endoflife.date) | **MIT** | 3.489 | 2026-12-22 | fechas de fin de soporte legibles por máquina para productos reales; **el único MIT del plano** |
| [ossf/osv-schema](https://github.com/ossf/osv-schema) | **Apache-2.0** | 281 | 2026-12-16 | el esquema de la vulnerabilidad que el custodio sí debe reportar mientras lo es |
| [ossf/security-baseline](https://github.com/ossf/security-baseline) | **Apache-2.0** | 171 | 2026-12-21 | línea base por niveles; es donde encaja la política del art. 24(1) |
| [ossf/wg-globalcyberpolicy](https://github.com/ossf/wg-globalcyberpolicy) | **Apache-2.0** | 150 | 2026-12-18 | publica el *CRA Stewards Playbook* y las listas de comprobación del custodio |
| [commonhaus/foundation](https://github.com/commonhaus/foundation) | **MIT** | 78 | 2026-12-08 | la custodia como servicio: **25 proyectos** a su segundo aniversario (abr-2026), entre ellos Debezium, Hibernate, Quarkus, WildFly, SDKMAN!, JReleaser, SlateDB; PI4J en mar-2026 |

🥇🥇🥇 **EL UMBRAL EXISTE Y NO ESTÁ EN LA NORMA: ESTÁ EN LA GOBERNANZA DEL PROYECTO.** La guía de la
Comisión define el cese por **conducta** (*«ceases to provide systematic support on a sustained
basis»*) y **no da ninguna cifra**. En el mismo plano, `ossf/security-insights-spec`
`docs/GOVERNANCE.md:88` sí la da: **un mantenedor pasa a `Emeritus` por defecto tras SEIS MESES sin
actividad.** ⇒ **El número vive donde el deber NO vive**, y esa asimetría se repite en las tres
regiones sin norma (ver `intel/market.md`): California SB 898 pedía **5 años + aviso a 6 meses**,
Massachusetts H.5114 **6 meses**, el PL brasileño de servidores **180 días + 2 años** — **todas
propuestas, ninguna en vigor**; y la única norma vigente, la CRA, **no lleva cifra para esto**.

🔎 **Enumerar venció a adivinar, otra vez, y en la dirección contraria a la esperada.** La sonda
`search/code` sobre el token con forma de ruta `"stewards/duties/inactive"` devolvió **0**, y
`git ls-tree -r` sobre `orcwg/cra-hub` (`HEAD 2dc8127`) devolvió **los cuatro ficheros existiendo**:
`faq/stewards/duties/inactive.md`, `obsolete-versions.md`, `old-projects.md` y
`faq/maintainers/scope/hand-to-steward.md`. ⇒ **`60-L1`: una sonda de contenido con un token con
forma de RUTA no mide si la ruta existe — mide si alguien la CITA. Y su cero se parece a una
ausencia.** La regla del pase 59 (*enumerar vence a adivinar*) se amplía: **no sólo para grafías de
`LICENSE`, sino para toda afirmación sobre la FORMA del árbol.**

| Proyecto | ★ | Licencia **por bytes** (insignia) | Quién se declara, y **de qué proyecto** | Fichero |
|---|---|---|---|---|
| [`ansible/awx`](https://github.com/ansible/awx) | 15.692 | **Apache-2.0** (`NOASSERTION`) · `LICENSE.md` 9.303 B, nombra en la **línea 1** | 🥇 **Red Hat, Inc.**, citando el **art. 3(14)** y publicando **buzón propio**: `cra-steward@redhat.com` | `SECURITY.md` |
| [`AvaloniaUI/Avalonia`](https://github.com/AvaloniaUI/Avalonia) | 31.960 | **MIT** (MIT) · 🔴 el fichero es **`licence.md`** —minúscula y grafía británica—, 1.096 B | **AvaloniaUI OÜ**, y además la declaración **NEGATIVA**: *«is not placed on the market within the meaning of the…CRA»* | `SECURITY.md` |
| [`meetecho/janus-gateway`](https://github.com/meetecho/janus-gateway) | 9.219 | **GPL-3.0** (GPL-3.0) · `COPYING` 35.694 B | **Meetecho**, art. **24**, versión **1.0.1** fechada **14 sep 2026**, y el propósito escrito: dar a las autoridades *«a single, verifiable reference document if they ever ask for one (Art. 24(2))»* | `SECURITY.md` |
| [`thelia/thelia`](https://github.com/thelia/thelia) | 884 | **GPL-3.0** (GPL-3.0) · `LICENSE` 35.148 B | **OpenStudio**, custodio *«not as a manufacturer: no CE marking and no conformity assessment are required»* | `docs/security/cra-incident-response.md` |
| [`wekan/wekan`](https://github.com/wekan/wekan) | 21.194 | **MIT** (MIT) · 1.075 B | cita el régimen de custodio en su propio mapeo de cumplimiento | `docs/Compliance/Sources.md` |
| [`ChilliCream/graphql-platform`](https://github.com/ChilliCream/graphql-platform) | 5.773 | **MIT** (MIT) · 1.082 B | declara el rol en su política de seguridad | `SECURITY.md` |
| [`cozystack/cozystack`](https://github.com/cozystack/cozystack) | 2.456 | **Apache-2.0** (Apache-2.0) · 11.356 B | lo lleva al **`ROADMAP.md`**: el rol como trabajo planificado, no como nota legal | `ROADMAP.md` |
| [`stephanrauh/ngx-extended-pdf-viewer`](https://github.com/stephanrauh/ngx-extended-pdf-viewer) | 582 | **Apache-2.0** (Apache-2.0) | proyecto de **un solo mantenedor** que nombra el régimen — y por `maintainers/solo-maintainer-steward` **una persona física no puede ser custodio** | `SECURITY.md` |
| [`vortex-data/vortex`](https://github.com/vortex-data/vortex) | 3.418 | **Apache-2.0** (Apache-2.0) | declara el rol en su política de seguridad | `SECURITY.md` |

>
> **Censo del canal, con el control que lo hace interpretable.** Las 12 direcciones salen de una
> sola consulta: `"open-source software steward"` entrecomillada sobre `search/code`, **968**
> ficheros, `-repo:gmilano/enterprise-kb` declarado. De los **50** primeros, **30 son
> `orcwg/cra-hub`** (el hub mismo) y **2** `ossf/wg-globalcyberpolicy`, ambos ya censados por el
> pase 58; el resto es esta tabla. **Vivos `14 de 14` por código de salida de `git ls-remote`
> (`rc=0`), contra el referente conocido-falso `gmilano/esto-no-existe-pase59` (`rc=128`).**
>
> 🔴 **Advertencia que hay que leer antes de citar cualquier fila de aquí:** `stewards/opt-in`
> dice que *«Nobody designates stewards… A project calling a foundation its steward doesn't make
> it one»*. ⇒ **Un `SECURITY.md` que dice «somos custodio» NO constituye el rol: lo declara.**
> Ninguna de las 12 se contrastó contra el registro mercantil del declarante (`G59-5`). La fila
> publica **una declaración**, no una **calificación**.
>
> 🥇 **Y la fila que enseña el límite de la figura:**
> [`stephanrauh/ngx-extended-pdf-viewer`](https://github.com/stephanrauh/ngx-extended-pdf-viewer)
> es un proyecto de **un mantenedor** que nombra el régimen —y por `maintainers/solo-maintainer-steward`
> **una persona física no puede ser custodio en ningún caso**. Si monetiza, es **fabricante** con
> las obligaciones completas del art. 13, no las ligeras del art. 24. **La declaración más
> arriesgada no es la que se excede: es la que elige la casilla equivocada a su favor.**


## 🧱 Fundacionales verificados hoy — 2026-12-18, pase 58

> Existencia por `git ls-remote` (**41 de 41 vivas, 0 muertas**), estrellas y push por
> `search/repositories`, **licencia por bytes sobre la rama por defecto MEDIDA**.

| Repo | Licencia **por bytes** (insignia) | ★ | Último push | Papel en la pila de un *engagement* |
| --- | --- | --- | --- | --- |
| [`open-policy-agent/opa`](https://github.com/open-policy-agent/opa) | **Apache-2.0** (Apache-2.0) | 12.600 | 2026-12-18 | el motor de política donde se escribe *«qué puede hacer este agente»* como código evaluable |
| [`osohq/oso`](https://github.com/osohq/oso) | **Apache-2.0** (Apache-2.0) | 3.478 | 2026-10-22 | autorización por relación; alternativa a OPA cuando el modelo es de permisos y no de admisión |
| [`a2aproject/A2A`](https://github.com/a2aproject/A2A) | **Apache-2.0** (Apache-2.0) | 26.995 | 2026-12-16 | el protocolo agente-a-agente, ya bajo gobernanza de fundación |
| [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) | 🥇 **MIT + Apache-2.0 + CC-BY-4.0, por PROCEDENCIA DE CONTRIBUCIÓN** (`NOASSERTION`) | 92.982 | 2026-12-18 | las implementaciones de referencia de MCP; **declarar la partición al cliente** |
| [`open-telemetry/opentelemetry-python`](https://github.com/open-telemetry/opentelemetry-python) | **Apache-2.0** (Apache-2.0) | 2.759 | 2026-12-18 | la traza: sin esto no hay expediente que enseñar a una autoridad |
| [`anchore/syft`](https://github.com/anchore/syft) | **Apache-2.0** (Apache-2.0) | 10.084 | 2026-12-18 | SBOM — el artefacto que la CRA convierte en obligación |
| [`aquasecurity/trivy`](https://github.com/aquasecurity/trivy) | **Apache-2.0** (Apache-2.0) | 40.898 | 2026-12-17 | análisis de vulnerabilidades sobre ese SBOM |
| [`cloudflare/pingora`](https://github.com/cloudflare/pingora) | **Apache-2.0** (Apache-2.0) | 28.422 | 2026-12-07 | proxy programable: el punto donde se interpone política a tráfico de agentes |
| [`guardrails-ai/guardrails`](https://github.com/guardrails-ai/guardrails) | **Apache-2.0** (Apache-2.0) | 7.699 | 2026-12-15 | validación de esquema de entrada y salida |
| [`NVIDIA-NeMo/Guardrails`](https://github.com/NVIDIA-NeMo/Guardrails) | 🥇 **Apache-2.0** (**`NOASSERTION`**) | 7.717 | 2026-12-17 | barandillas de diálogo; **nombre nuevo tras mudanza** |
| [`trailofbits/semgrep-rules`](https://github.com/trailofbits/semgrep-rules) | **AGPL-3.0** (AGPL-3.0) | 557 | ⚠️ 2026-05-07 | reglas de análisis estático; **copyleft fuerte y en la franja de 6-12 meses** |

🔴 **Lo que falta y se declara:** de los 11 fundacionales, **10 son Apache-2.0 o MIT y 1 es AGPL-3.0**,
pero **ninguno modela el PROCEDIMIENTO** — eso sigue viviendo sólo en la capa documental de arriba, y
**esa capa no se puede enlazar como código.** Es el hueco real de esta página y no se tapa con
ninguna de estas filas.

## Serving & retrieval

| Repo | License | Stars | Role in the stack |
|------|---------|-------|-------------------|
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | Apache-2.0 | 97,264 | High-throughput, memory-efficient LLM inference and serving engine. The default self-host/sovereign serving layer. |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | Apache-2.0 | 94,475 | Agent-native database / RAG engine with deep document understanding. |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | MIT | 52,967 | Document processing platform for AI — ingestion and parsing of enterprise document estates. |
| [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 | 35,644 | High-performance vector database and search engine. |
| [deepset-ai/haystack](https://github.com/deepset-ai/haystack) | Apache-2.0 | 27,062 | Orchestration framework for context-engineered, production LLM pipelines. **EMEA-origin (Berlin).** |

## Identity, policy & isolation — the governance substrate

| Repo | License | Stars | Role in the stack |
|------|---------|-------|-------------------|
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 | 37,980 | Identity and access management. Gives an agent a real enterprise identity instead of a shared API key. |
| [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | Apache-2.0 | 12,501 | General-purpose policy engine (CNCF graduated). Express "which agent may call which tool" as versioned policy. |
| [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Apache-2.0 | 17,705 | Secure, fast, extensible sandbox runtime for AI agents — isolation before tool execution. |
| [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 | 4,664 | Open-core authorization management; per-identity, per-resource decisions at request time. |
| [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | Apache-2.0 | 4,867 | AI gateway, registry and proxy fronting MCP, A2A and REST/gRPC APIs. The single enterprise choke point for tool access. |

## Evaluation, observability & safety

| Repo | License | Stars | Role in the stack |
|------|---------|-------|-------------------|
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Apache-2.0 (per `LICENSE`) | 7,537 | Programmable safety and security controls on LLM conversations. Renamed from `NVIDIA/NeMo-Guardrails`. |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | Apache-2.0 | 7,628 | Input/output validation and structure enforcement for LLM calls. |
| [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) | Apache-2.0 | 5,962 | Evaluation and testing library for LLM agents. **EMEA-origin (Paris)** — useful when an EU client wants an EU-origin assurance toolchain. |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | MIT | 3,221 | Security toolkit for LLM interactions — prompt injection, PII, secrets scanning. |

## Durable execution & analytics

| Repo | License | Stars | Role in the stack |
|------|---------|-------|-------------------|
| [temporalio/temporal](https://github.com/temporalio/temporal) | MIT | 24,518 | Durable execution. The honest answer to "what happens when an agent dies halfway through a 40-step process". |
| [apache/superset](https://github.com/apache/superset) | Apache-2.0 | 75,586 | Data visualization and exploration platform — the reporting surface over agent outcomes. |
| [agentsmd/agents.md](https://github.com/agentsmd/agents.md) | MIT | 25,620 | Open format for guiding coding agents. The portable way to ship agent context into a client repo. |

## Agent skill supply chain — the layer that did not exist last quarter

A client who adopted a harness (see `agents/top.md` Tier 0) also adopted a dependency tree
of natural-language *skills* that execute with the agent's own OS permissions, pulled from
public registries, usually without review. The controls for that are now open source and
permissive. Every row verified on 2026-11-20; `LICENSE` read directly in each case.

| Repo | License | Stars | Role in the stack |
|------|---------|-------|-------------------|
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0 | 27,027 | Pre-install security scanner for agent skills and MCP servers: **71 vulnerability patterns across 17 categories** (prompt injection, data exfiltration, privilege escalation, excessive agency, system-prompt leakage, memory poisoning, tool misuse, rogue agent, anti-refusal, trigger abuse, dangerous code via AST, taint tracking, YARA signatures, MCP least privilege, MCP tool poisoning). The gate in front of the registry. |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | Apache-2.0 | 4,224 | Quality gates once a skill is admitted: harness-compatibility checks, semantic overlap detection (two skills that fight each other), synthetic evaluation datasets, and live agent evaluation measuring how a skill changes behaviour. **Ships reusable CI templates** — this is what makes it a control rather than an audit. |
| [ai-openshell/OpenShell](https://github.com/ai-openshell/OpenShell) | Apache-2.0 | 21,829 | "The safe, private runtime for autonomous AI agents", Rust. Runtime containment for skills that scanning missed. **Provenance note:** despite the vendor-neutral org name, its `LICENSE` is copyright **NVIDIA CORPORATION & AFFILIATES**; [NVIDIA/OpenShell-Community](https://github.com/NVIDIA/OpenShell-Community) (Apache-2.0, 193 ★) mirrors it. Read as an NVIDIA project when assessing vendor concentration. |
| [NVIDIA/NemoClaw](https://github.com/NVIDIA/NemoClaw) | Apache-2.0 | 23,057 | Runs Hermes Agent, LangChain Deep Agents and OpenClaw inside OpenShell with managed inference. The migration path from a developer-chosen harness to a governed deployment. |
| [NVIDIA/NeMo-Relay](https://github.com/NVIDIA/NeMo-Relay) | Apache-2.0 | 254 | Multi-language agent runtime for execution-scope management, lifecycle events and **middleware on tool and LLM calls**. Small repo, structurally important: it is where an OPA/Cerbos decision can be enforced per call instead of merely logged. |
| [openclaw/clawhub](https://github.com/openclaw/clawhub) | MIT | 9,557 | The skill + plugin registry itself. Know it because it is what the client's developers are installing from; mirror it internally rather than allowing direct pulls. |
| [VoltAgent/awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) | MIT | 53,885 | 5,400+ skills filtered and categorised from the official registry. Useful as a corpus to scan against when sizing a client's exposure. |

**Two unlicensed giants to keep out of deliverables:**
[anthropics/skills](https://github.com/anthropics/skills) (197,931 ★) and
[multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)
(234,677 ★) have **no `LICENSE` file** — checked `LICENSE`, `LICENSE.md`, `LICENSE.txt`,
`LICENSE-MIT` and `COPYING` on both `main` and `master`. Developers may use them; Globant
cannot vendor, redistribute or sublicense them into a client product. Reference them by URL,
never by copy.

## Data, semantics & transformation

| Repo | License | Stars | Role in the stack |
|------|---------|-------|-------------------|
| [dbt-labs/dbt](https://github.com/dbt-labs/dbt) | Apache-2.0 (read from `LICENSE`) | 14,192 | The transformation layer. **This resolves the gap recorded earlier today** — see the note below. Pushed 2026-11-20. |
| [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) | Apache-2.0 | 14,026 | Semantic, graph-based reasoning layer over data: deterministic query generation, better context retrieval, explainable agent workflows. The honest answer to "the agent hallucinated a join" — give it an ontology, not more prompt. |
| [datahub-project/datahub](https://github.com/datahub-project/datahub) | Apache-2.0 | 13,006 | "The context platform for your data and AI stack" — catalog, lineage and governance metadata. What tells an agent which table it is allowed to believe. |
| [kestra-io/kestra](https://github.com/kestra-io/kestra) | Apache-2.0 | 30,293 | Declarative orchestration control plane across data, infrastructure and business processes. Complements Temporal: Kestra schedules and declares, Temporal guarantees mid-flight recovery. |

## Workload identity for agents

| Repo | License | Stars | Role in the stack |
|------|---------|-------|-------------------|
| [spiffe/spire](https://github.com/spiffe/spire) | Apache-2.0 | 2,630 | SPIFFE runtime: cryptographic workload identity (CNCF graduated). Keycloak gives an agent a *user-shaped* identity; SPIRE gives the agent **process** a verifiable one, which is what you need to attest that the thing calling a tool is the build you approved. |
| [docker/mcp-gateway](https://github.com/docker/mcp-gateway) | MIT | 1,642 | Docker's MCP gateway CLI plugin. A lighter alternative to `mcp-context-forge` when the client's estate is already Docker-centric. |
| [agntcy/dir](https://github.com/agntcy/dir) | Apache-2.0 | 208 | Distributed announce and discovery for multi-agent systems (AGNTCY). Early, small — listed as the thing to watch for cross-organisation agent discovery, not to build on yet. |
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | Apache-2.0 | 26,604 | The Agent2Agent protocol — open protocol for interoperability between opaque agentic applications. The companion bet to MCP: MCP connects an agent to tools, A2A connects agents to each other. |

**Stale, so not recommended:** [lasso-security/mcp-gateway](https://github.com/lasso-security/mcp-gateway)
(MIT, 403 ★) is a plausible-looking enterprise MCP gateway but was last pushed **2026-01-22**
— ten months cold. Recorded so a future pass does not rediscover it as new.

## Permissive-license caveats on two widely used tools

Both are excellent and both are commonly assumed to be open source. They are not quite:

| Repo | Real license | Stars | Constraint |
|------|--------------|-------|-----------|
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | MIT core + `ee/`, `web/src/ee/` carve-outs | 37,671 | `LICENSE` copyright now reads **ClickHouse, Inc.** (acquired 16 Jan 2026). Core stays MIT. |
| [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | **Elastic License 2.0** | 12,365 | ELv2 is *not* an open source license — it forbids offering the product as a service. Check before embedding in a client deliverable. |

## Gap resolved this pass — `dbt-core` was a rename, not a disappearance

Earlier today this file recorded the transformation layer as deliberately absent because
`dbt-labs/dbt-core` did not resolve. **It was renamed.** The canonical repository is now
[dbt-labs/dbt](https://github.com/dbt-labs/dbt) — **Apache-2.0** (read from `LICENSE`),
**14,192 ★**, pushed 2026-11-20. Three pieces of evidence, all collected today:

1. `raw.githubusercontent.com/dbt-labs/dbt-core/main/README.md` returns **200** — GitHub is
   serving the old path by redirect, which is what a rename looks like and a deletion does not.
2. That README's CI badges point at `github.com/dbt-labs/dbt/actions`, i.e. the content
   behind the old name is the new repository.
3. [dbt-labs/dbt-fusion](https://github.com/dbt-labs/dbt-fusion) (730 ★) is explicitly
   labelled *"ARCHIVE: code & issue tracking in dbt-core"*, confirming the lineage.

That README also carries a live warning that **dbt v1 development has moved to the
`1.latest` branch** — relevant when pinning. Related and verified: [dbt-labs/dbt-mcp](https://github.com/dbt-labs/dbt-mcp)
(Apache-2.0, 624 ★), an MCP server for dbt, and [dbt-labs/dbt-agent-skills](https://github.com/dbt-labs/dbt-agent-skills)
(Apache-2.0, 766 ★), curated agent skills for dbt — scan them with SkillSpector before use
like any other skill bundle.

**Method note worth keeping:** a 404 on `github.com/<owner>/<repo>` is not evidence of
deletion. Renames keep serving on `raw.githubusercontent.com`, and the search API's `repo:`
qualifier returns nothing for an old name while a `<name> in:name user:<owner>` search finds
the successor. Probe all three before writing "does not exist". Applied to
`microsoft/agent-framework`, all three probes still come back empty — see `agents/top.md`.

## Agent control plane — the AI gateway, quotas and usage attribution

**This section is new in the third pass of 2026-11-20 and it closes the biggest hole in this
KB.** Everything above governs what an agent *is* and what skills it may load. None of it
governs the thing an agent actually does thousands of times a day: call a model or a tool.
That call is where credentials, routing, quotas, failover, rate limits and **per-team cost
attribution** are enforced — or are not. The 2026 evidence says they are not: IDC's FERS
Wave 4 (July 2026) reports **95% of enterprises running at least one company-funded
agent-enabled workflow in production, but only 45.4% with real-time dashboards tracking
token consumption by workflow** (see `intel/trends.md` trend 12).

| Repo | Real license | Stars | Pushed | Role in the stack |
|------|--------------|-------|--------|-------------------|
| [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) | Apache-2.0 | 2,423 | 2026-11-19 | **Start here.** "The open source control plane for AI and agent traffic, powered by Envoy." One OpenAI-compatible API for every model *and* MCP server; platform teams keep credentials, routing, quotas, failover and **usage attribution** in one place. **Formerly Envoy AI Gateway** — now an **Agentic AI Foundation** project under LF Projects, LLC (`README` states: same code, same maintainers, same cadence, Apache-2.0). Low star count, highest strategic value in this file — see the note below on why. |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | **MIT core + `litellm/enterprise/` carve-out** (read from `LICENSE`) | 63,615 | 2026-11-20 | The most-adopted gateway by a wide margin, now self-described as "the fastest, litest AI Gateway. Rust core with Python SDK", 100+ providers behind one OpenAI-shaped API. Virtual keys, spend tracking, budgets, fallbacks and logging are in the MIT core. **Check before promising SSO/RBAC/team budgets** — secondary sources place those in the enterprise tier, and `litellm/enterprise/` is separately licensed. |
| [Kong/kong](https://github.com/Kong/kong) | Apache-2.0 | 44,402 | 2026-11-20 | "The API and AI Gateway." The right answer when the client already runs Kong for north-south API traffic and wants one policy plane. **Caveat:** the gateway core is Apache-2.0 but secondary sources place the AI-specific features behind an enterprise licence — verify per feature before scoping. |
| [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | MIT | 13,421 | 2026-11-20 | Fully MIT, no carve-out found. Routes to 1,600+ LLMs with **integrated guardrails (50+)** at the gateway rather than in application code — i.e. a guardrail that an application team cannot forget to call. The cleanest licence in this section. |
| [maximhq/bifrost](https://github.com/maximhq/bifrost) | Apache-2.0 | 9,818 | 2026-11-20 | Go gateway positioning itself as LLM gateway **and** MCP gateway in one. Permissive and real; note that much of the comparative material praising it is published by its own vendor, so treat performance and governance claims as unverified. |
| [Helicone/helicone](https://github.com/Helicone/helicone) | Apache-2.0 | 6,291 | 2026-11-17 | Observability-first: one line of code to monitor, evaluate and experiment. Pair with a gateway rather than instead of one. **Do not confuse with** [Helicone/ai-gateway](https://github.com/Helicone/ai-gateway) — **GPL-3.0**, 647 ★, last pushed **2025-11-21** (a year cold). Same vendor, different licence, abandoned. |

**Why the 2,423-star repo leads this table.** `intel/market.md` records a vendor-concentration
risk: the skill-governance toolchain this KB recommends is almost entirely NVIDIA's, and
`ai-openshell/OpenShell`'s vendor-neutral org name hides an NVIDIA copyright. **Agent Router is
the structural mitigation** — it is Apache-2.0, built on Envoy (CNCF graduated), and governed by
the same Agentic AI Foundation that stewards MCP, goose and AGENTS.md. For a CTO asking "what in
this stack is not owned by a single silicon vendor", the control plane is now a true answer.
Rank it on governance, not stars, exactly as `agents/top.md` warns.

## Cost governance & metering — because the gateway only produces the data

A gateway emits usage events. Turning those into per-team budgets, chargeback and a number a
CFO will accept is a separate layer, and it is permissively licensed:

| Repo | License | Stars | Pushed | Role in the stack |
|------|---------|-------|--------|-------------------|
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | Apache-2.0 | 2,457 | 2026-11-20 | "Metering and Billing for AI, API and DevOps" — collects and aggregates usage events at scale. The component that turns gateway token counts into per-team, per-workflow entitlements and invoices. Small repo, exactly the missing piece. |
| [opencost/opencost](https://github.com/opencost/opencost) | Apache-2.0 | 6,824 | 2026-11-20 | CNCF cost monitoring for Kubernetes and cloud spend. Covers the *other* half of agent cost — the GPUs and pods behind self-hosted vLLM, which token counting never sees. |
| [apache/superset](https://github.com/apache/superset) | Apache-2.0 | 75,586 | — | Already listed above; named again because it is the reporting surface where OpenMeter and OpenCost data becomes the cost dashboard IDC says 54.6% of enterprises do not have. |

## Red teaming & adversarial testing — new section, and one licence trap

`agents/trending.md` records that skill scanners are already being bypassed. Scanning is a
static control; the matching dynamic control is adversarial testing, and two serious tools are
permissive:

| Repo | Real license | Stars | Pushed | Role in the stack |
|------|--------------|-------|--------|-------------------|
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | Apache-2.0 | 10,114 | 2026-11-18 | "The LLM vulnerability scanner." The de facto probe suite — run it against the deployed agent, not the bare model, so tool access is in scope. |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | MIT | 4,980 | 2026-11-20 | Python Risk Identification Tool for generative AI — Microsoft's open red-teaming framework. **Note the location:** the canonical repo is now `microsoft/PyRIT`. The widely linked [Azure/PyRIT](https://github.com/Azure/PyRIT) is the old home — **128 ★, last pushed 2026-03-25** — so a bookmark or a blog link from early 2026 points at a stale mirror. |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | MIT | 27,494 | 2026-11-20 | Listed again in the next section: it does **both** eval and red-teaming/vulnerability scanning, and it is the one tool here that is designed to run as a CI gate. |

**Licence trap — read before anyone proposes Llama Guard.**
[meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) (4,486 ★, pushed 2026-11-13)
is routinely recommended as an open guardrail. Its `LICENSE` is the **LLAMA 3.2 COMMUNITY
LICENSE AGREEMENT** — *not* MIT, *not* Apache-2.0 and **not an OSI open source licence**. It
carries acceptable-use terms and bespoke conditions. GitHub reports it as `NOASSERTION`, which
is why it keeps being mistaken for permissive. Use the Apache-2.0 and MIT options above, or
clear PurpleLlama with legal first.

**Stale, so not recommended:** [protectai/rebuff](https://github.com/protectai/rebuff)
(Apache-2.0, 1,533 ★) is a prompt-injection detector still widely cited, but it was last pushed
**2024-08-07** — over two years cold. Recorded so a future pass does not rediscover it as new.

## Evaluation in CI & OpenTelemetry instrumentation

The KB already lists evaluation *libraries*. What it lacked is the layer that makes evaluation a
**gate** and makes agent behaviour readable in the client's existing observability stack — which
matters because an enterprise will not adopt a second, agent-only monitoring tool.

| Repo | License | Stars | Pushed | Role in the stack |
|------|---------|-------|--------|-------------------|
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | MIT | 27,494 | 2026-11-20 | Test prompts, agents and RAG, plus red teaming and vulnerability scanning, declaratively. **The eval gate to put in the pipeline** — MIT, no carve-out found. |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | Apache-2.0 | 19,577 | 2026-11-19 | "The LLM evaluation framework" — unit-test-shaped metrics for agent and RAG outputs. Pairs naturally with pytest in an existing Python CI. |
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | Apache-2.0 | 16,389 | 2026-11-14 | RAG-specific evaluation metrics. **Ownership moved:** this is the repo formerly at `explodinggradients/ragas`, which no longer resolves. The org change matters for supply-chain review — re-pin the dependency and re-read the licence rather than assuming continuity. |
| [traceloop/openllmetry](https://github.com/traceloop/openllmetry) | Apache-2.0 | 7,543 | 2026-11-19 | OpenTelemetry-based observability for LLM and agent applications. The route into the client's **existing** APM, not a parallel tool. |
| [Arize-ai/openinference](https://github.com/Arize-ai/openinference) | Apache-2.0 | 1,331 | 2026-11-20 | OpenTelemetry instrumentation for AI observability. Note the licence contrast with the same vendor's [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix), which is **Elastic License 2.0** and not open source — instrument with `openinference`, and treat Phoenix as a product decision. |
| [open-telemetry/semantic-conventions](https://github.com/open-telemetry/semantic-conventions) | Apache-2.0 | 690 | 2026-11-20 | Where the **GenAI semantic conventions** are standardised. 690 stars and structurally load-bearing: agree the span and attribute names here and agent telemetry stays portable across vendors. The vendor-neutral answer to observability lock-in — the same argument as Agent Router, one layer up. |
| [Agenta-AI/agenta](https://github.com/Agenta-AI/agenta) | **MIT Expat core + any `ee/` carve-out** (read from `LICENSE`) | 4,922 | 2026-11-20 | Workspace for building, evaluating and versioning agents and prompts. Copyright **Agentatech UG (haftungsbeschränkt)**, a German entity — so this is a second **EMEA-origin** assurance tool alongside Giskard, and it strengthens the EU-origin toolchain argument in `intel/market.md`. |

## Sandboxed execution, memory & document AI — rounding out the substrate

| Repo | Real license | Stars | Pushed | Role in the stack |
|------|--------------|-------|--------|-------------------|
| [e2b-dev/E2B](https://github.com/e2b-dev/E2B) | Apache-2.0 | 14,943 | 2026-11-20 | "Open-source, secure environment with real-world tools for enterprise-grade agents." Code-execution sandboxing; the complement to `OpenSandbox` above and a non-NVIDIA option in that slot. |
| [docling-project/docling](https://github.com/docling-project/docling) | **MIT** | 70,818 | 2026-11-20 | "Get your documents ready for gen AI." Document conversion and layout understanding across PDF, Office and images. **Hosted in the LF AI & Data Foundation**, IBM-originated (ships alongside the GraniteDocling VLM). MIT + foundation-governed + 70k stars makes this the default answer to an enterprise document estate — and it was **entirely absent from this KB**. |
| [Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured) | Apache-2.0 | 15,769 | 2026-11-19 | Document-to-structured-data ETL. The pipeline-shaped alternative to Docling when ingestion is a scheduled job rather than a request. |
| [topoteretes/cognee](https://github.com/topoteretes/cognee) | Apache-2.0 | 33,431 | 2026-11-20 | Open-source AI memory platform giving agents persistent, queryable memory over a graph. The permissive alternative to Mem0 in the memory slot. |
| [letta-ai/letta](https://github.com/letta-ai/letta) | Apache-2.0 | 25,503 | **2026-10-18** | Platform for **stateful** agents with advanced memory that learn over time (the MemGPT lineage). Apache-2.0 and substantial, but note it is the only row in this file over a month without a push — check activity before committing to it. |

**Memory caveat — do not scope `getzep/zep` as self-hosted.**
[getzep/zep](https://github.com/getzep/zep) (Apache-2.0, 5,010 ★) still looks like a
self-hostable memory server and is cited that way. Its `README` now reads **"Zep: Examples and
Integrations"**, and describes Zep itself as "the enterprise context layer for reliable
agents" — a hosted product. The permissive repository is the examples, not the engine. Use
`cognee` or `mem0` where the requirement is self-hosted memory.

**Unlicensed giant in the sandbox slot:** [daytonaio/daytona](https://github.com/daytonaio/daytona)
— "secure and elastic infrastructure for running AI-generated code", **71,307 ★** — has **no
`LICENSE` file** (checked `LICENSE`, `LICENSE.md`, `LICENSE.txt` and `COPYING` on `main` and
`master`) and was last pushed **2026-07-24**. Enormous mindshare, four months cold, and
unusable in a deliverable. Same category as the unlicensed skill collections above: reference
by URL, never by copy.

## Agent payments & commerce protocols — the layer that decides whether an agent may spend money

**New section, fourth pass 2026-11-20.** This KB had **zero** coverage of this layer: `AP2`,
`x402`, `agentic-commerce` and even the bare word `payment` each returned no match across all
eight files. That is a load-bearing gap, because this is the first layer where an agent's
mistake debits a real account. The authorisation question stops being *"which tool may it
call"* and becomes *"how much may it spend, on whose mandate, and with what non-repudiable
evidence afterwards"* — which is a procurement and audit question, not a modelling one.

Three protocols now compete at **different layers of the same stack**, and all are
permissively licensed. Metadata from the GitHub search API on 2026-11-20; every licence below
was read from the repository's own `LICENSE` file.

| Repo | License (read from `LICENSE`) | Stars | Pushed | What it is |
|------|-------------------------------|-------|--------|------------|
| [google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2) | Apache-2.0 | 3,281 | **2026-06-17** | **Agent Payments Protocol.** "Building a Secure and Interoperable Future for AI-Driven Payments." Google-initiated with ~60 payments and technology organisations; built as an extension to A2A. The mandate/verifiable-credential model — a signed record of *what the user authorised* — is the part worth stealing even if the protocol is not adopted. **Caveat: idle five months.** |
| [agentic-commerce-protocol/agentic-commerce-protocol](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | Apache-2.0 | 1,607 | 2026-07-18 | **ACP.** "An interaction model and open standard for connecting buyers, AI agents and businesses." OpenAI/Stripe lineage, now under its own neutral GitHub organisation — an ownership signal worth noting against the KB's foundation-governance trend. |
| [google-agentic-commerce/a2a-x402](https://github.com/google-agentic-commerce/a2a-x402) | Apache-2.0 | 571 | **2026-11-11** | The **A2A x402 extension** — HTTP 402 "Payment Required" revived as a machine-payable rail, bringing cryptocurrency settlement to A2A. **The only actively-pushed repo in this table.** |
| [forter/trusted-agentic-commerce-protocol](https://github.com/forter/trusted-agentic-commerce-protocol) | MIT | 180 | 2026-07-08 | Authentication and data encryption between agents, merchants and merchant vendors. Addresses the question the payment protocols leave open: *is this agent who it claims to be, acting for whom?* Cleanest licence in the category. |
| [NVIDIA-AI-Blueprints/Retail-Agentic-Commerce](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce) | Apache-2.0 | 89 | 2026-11-18 | Reference implementation of **ACP and the Universal Commerce Protocol (UCP)**. Small and new, but it is runnable architecture rather than a specification — the fastest way to show a client what this looks like end to end. |

**Read the push dates against the star counts.** AP2 is five times more starred than the x402
extension and has not been touched since June; the extension was pushed nine days ago. This is
the same decoupling recorded in `intel/trends.md` §11, now reproduced inside a single
protocol family. **Do not tell a client "AP2 is the standard" on the strength of 3,281 stars.**
The honest statement is: the mandate model is the durable idea, the settlement rail is still
contested between three protocols, and nothing here is yet safe to build a payment path on
without a human approval step.

**Governance caveat, explicitly second-hand.** Multiple secondary sources report that Google
donated AP2 to the **FIDO Alliance** (one comparison table dates the donation to April 2026).
This pass could not reach `blog.google`, `cloud.google.com`, `fidoalliance.org` or
`ap2-protocol.org` — every non-GitHub host fails to resolve in this session. **The donation is
reported, not verified here.** Verify before it appears in a client deck.

## PII de-identification & data minimisation — the layer between an agent and customer data

**New section, fourth pass 2026-11-20.** `presidio`, `DLP` and `redact` each returned **zero**
matches across this KB before this pass. `PII` appeared only as prose. For an enterprise
agent, de-identification is not a nice-to-have: it is what lets a prompt crossing a model
boundary stop being a personal-data export.

| Repo | License (read from `LICENSE`) | Stars | Pushed | Role |
|------|-------------------------------|-------|--------|------|
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | MIT | 11,989 | 2026-11-19 | **The de facto PII engine** — detects, redacts, masks and anonymises sensitive data across text, images and structured data. **Moved out of the `microsoft/` organisation; see the rename ledger below.** Put it at ingest *and* at egress: once before text reaches a model, once before output reaches a log. |
| [data-privacy-stack/presidio-research](https://github.com/data-privacy-stack/presidio-research) | MIT | 321 | 2026-11-19 | Evaluation harness for building and scoring new PII recognisers. The piece that makes "we tuned detection for this client's data" an evidenced claim rather than an assertion. |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | MIT | 3,221 | 2026-07-08 | Already in this KB — listed here so the boundary is clear. `llm-guard` is prompt/response *security* (injection, toxicity, leakage); Presidio is *identification and removal* of personal data. They are complements, not alternatives, and clients routinely conflate them. |

**The engagement line:** Presidio is MIT, mature, and the single cheapest credible
answer to "can you prove customer data is not leaving our boundary?" — which is the first
question asked in every EMEA and regulated-sector engagement in `intel/market.md`.

## Catalog, lineage & the "context layer" convergence

**New section, fourth pass 2026-11-20.** `openmetadata`, `unitycatalog` and `openlineage` were
each absent from this KB. The strategically interesting part is not the individual tools — it
is that **the data-catalog category has re-described itself as agent context infrastructure**,
in its own words, on its own repositories.

| Repo | License (read from `LICENSE`) | Stars | Pushed | Self-description and why it matters |
|------|-------------------------------|-------|--------|-------------------------------------|
| [open-metadata/OpenMetadata](https://github.com/open-metadata/OpenMetadata) | Apache-2.0 | 15,823 | 2026-11-20 | "**The Open Context Layer for Data and AI.**" **New to this KB** and the most-starred entry in the category. |
| [datahub-project/datahub](https://github.com/datahub-project/datahub) | Apache-2.0 (LICENSE on **`master`**, not `main`) | 13,006 | 2026-11-20 | "**The Context Platform for your Data and AI Stack.**" Already in this KB; the branch detail is recorded because a licence check that only probes `main` will wrongly report this repo as unlicensed. |
| [unitycatalog/unitycatalog](https://github.com/unitycatalog/unitycatalog) | Apache-2.0 | 3,581 | 2026-11-20 | "Open, Multi-modal Catalog for Data & AI." The open-governance answer where a client is otherwise locked into one vendor's catalog. |
| [OpenLineage/OpenLineage](https://github.com/OpenLineage/OpenLineage) | Apache-2.0 | 2,773 | 2026-11-20 | "An Open Standard for lineage metadata collection." The *standard*, not a product — which is what makes it the integration point rather than another thing to migrate. |

**Why this is a finding and not a list:** two independent catalog vendors, pushed the same day,
both now lead with the word **"context"**. An agent that writes to an ERP has to know which
table it is *allowed to believe*, and lineage is how you answer "where did this number come
from?" after the agent has already acted. That makes the catalog a governance control, not a
data-team tool — and it is usually already installed at the client, which makes it the
cheapest grounding layer available. All four are permissive.

## Graph RAG — the retrieval shape for questions that span documents

**New section, fourth pass 2026-11-20.** `graphrag` returned **zero** matches across this KB,
despite the lead repository being MIT with 36,699 stars. Vector search answers "find me the
passage"; graph-based retrieval answers "what connects these entities across the whole corpus"
— which is the shape of most real enterprise questions (an entity's exposure across contracts,
suppliers, incidents or policies).

| Repo | License (read from `LICENSE`) | Stars | Pushed | Note |
|------|-------------------------------|-------|--------|------|
| [microsoft/graphrag](https://github.com/microsoft/graphrag) | MIT | 36,699 | 2026-11-19 | "A modular graph-based Retrieval-Augmented Generation (RAG) system." The reference implementation and comfortably the category leader. Actively pushed. |
| [gusye1234/nano-graphrag](https://github.com/gusye1234/nano-graphrag) | MIT | 4,010 | 2026-01-27 | "Simple, easy-to-hack." The right choice when the client needs to own and modify the pipeline. **Idle ~10 months.** |
| [circlemind-ai/fast-graphrag](https://github.com/circlemind-ai/fast-graphrag) | MIT | 3,972 | **2025-11-01** | Adaptive retrieval. **Idle over a year — verify before proposing.** |
| [DEEP-PolyU/Awesome-GraphRAG](https://github.com/DEEP-PolyU/Awesome-GraphRAG) | MIT | 2,686 | 2026-06-02 | Curated survey/benchmark index. A reading list, not a dependency — listed so nobody scopes against it. |

**Cost warning to carry into scoping:** graph construction is an indexing cost paid per corpus
and re-paid on refresh, and it is the line item clients do not expect. Price it against the
gateway metering in the control-plane section above, which is where that token spend becomes
visible.

## Agent-to-user interaction & generative UI — the layer this KB did not have at all

Four passes built the substrate under the agent and never named the surface above it. Every
licence here was read from the repository's `LICENSE` file on 2026-11-20.

| Repo | Licence | ★ | Forks | Pushed | Why it is foundational |
|------|---------|---|-------|--------|------------------------|
| [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) | MIT | 20,766 | 2,129 | 2026-11-20 | The Agent-User Interaction Protocol — the agent↔user leg beside MCP (tools) and A2A (agents). Implementable without CopilotKit. |
| [CopilotKit/CopilotKit](https://github.com/CopilotKit/CopilotKit) | MIT | 38,842 | 4,839 | 2026-11-20 | Reference implementation across React, Angular, mobile and Slack. Integrates with LangChain, Mastra, Pydantic AI and Agno — all already in this KB. |
| [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) | Apache-2.0 | 17,690 | 1,432 | 2026-11-20 | Google-origin. UI expressed as **data, not code**, against a client-held catalog of pre-approved components — a schema that enforces capability boundaries on the agent. |
| [vercel-labs/json-render](https://github.com/vercel-labs/json-render) | Apache-2.0 | 19,791 | 1,059 | 2026-11-19 | Vercel's generative-UI framework; the natural fit where the client's front end is already Next.js. |
| [thesysdev/openui](https://github.com/thesysdev/openui) | MIT | 15,375 | 1,026 | 2026-11-20 | Third contender calling itself an open standard for the same slot. |
| [assistant-ui/assistant-ui](https://github.com/assistant-ui/assistant-ui) | MIT | 13,351 | 1,353 | 2026-11-20 | Live React/TypeScript chat library; the migration target for the archived LangChain UIs. |
| [tambo-ai/tambo](https://github.com/tambo-ai/tambo) | MIT | 11,221 | 577 | 2026-11-18 | Generative UI SDK for React. |
| [flyerhq/flutter_chat_ui](https://github.com/flyerhq/flutter_chat_ui) | Apache-2.0 | 2,381 | 864 | 2026-11-19 | Flutter/mobile. The only mobile-first entry found; matters for field and floor workforces. |

**The architectural rule this layer imposes.** Four permissive, actively-developed, mutually
incompatible standards with no foundation steward means the renderer is a **reversible
decision only if you design for it**. Have the agent produce structured UI intent — a typed
payload — and put the AG-UI/A2UI/json-render binding behind one adapter module. If the agent's
reasoning emits renderer-specific markup, the client is married to that renderer.

**The security argument, which is the one that sells.** A2UI's design — the agent may only
request components from a catalog the *client application* holds — is the presentation-layer
version of the rule this KB already carries from automotive: **model output is not a command.**
An agent that can emit arbitrary markup into an internal app is a prompt-injection path to the
employee's screen (a rendered link, a forged confirmation button). A schema-constrained
catalog closes it structurally rather than by filtering text.

### Archived — the chat-shell category is being abandoned

| Repo | Licence | ★ | Status | Note |
|------|---------|---|--------|------|
| [Chainlit/chainlit](https://github.com/Chainlit/chainlit) | Apache-2.0 | 12,498 | **Archived** (API `archived: true`); last push 2026-09-18 | Paris-origin (Chainlit SAS), community-maintained since 2025 per secondary sources. The most-recommended Python conversational-AI shell in the market, and the **only EMEA-origin entry in this layer**. |
| [langchain-ai/agent-chat-ui](https://github.com/langchain-ai/agent-chat-ui) | MIT | 3,253 | **Archived** | LangGraph chat front end. |
| [langchain-ai/deep-agents-ui](https://github.com/langchain-ai/deep-agents-ui) | MIT | 1,705 | **Archived** | UI for Deep Agents. |

**Evidence note, because this is a strong claim.** `archived: true` comes from the GitHub
search API, queried twice. The github.com HTML page returns **403 from this environment**, so
it could not be cross-checked there, and **no README carries a deprecation notice**. For
Chainlit, a PyPI fork found in web search independently states the original team no longer
maintains it. Verify once more before telling a client their platform is dead, then tell them.

## Human approval & escalation — a component, not a convention

| Repo | Licence | ★ | Pushed | Note |
|------|---------|---|--------|------|
| [humanlayer/humanlayer](https://github.com/humanlayer/humanlayer) | Apache-2.0 (file-read) | 12,919 | 2026-11-16 | The agent *requests* a human decision through a typed call with routing and timeout, instead of a prompt that asks the model to please check first. |
| [humanlayer/12-factor-agents](https://github.com/humanlayer/12-factor-agents) | **Apache-2.0 — read from file; GitHub reports `NOASSERTION`** | 27,343 | 2025-09-21 | The design-principles document clients quote at you. The file is the unmodified 199-line Apache-2.0 text, no added clauses, so internal adoption and adaptation are permitted. Content is 14 months old. |
| [spotify/portal-ai-plugins](https://github.com/spotify/portal-ai-plugins) | Apache-2.0 | 3,302 | 2026-10-23 | Arrives at the same boundary from platform engineering: catalog actions exposed to coding agents with **help, dry-run and confirmation** built in. |

**Why this belongs in foundations and not in a recipe.** Human-in-the-loop is reported as the
dominant enterprise agent architecture in 2026. Implemented as prompt instructions it is not a
control — it is a hope, and it fails silently under context pressure. Implemented as a typed
call it is auditable, it has an owner, and it produces the approval record an ISO 42001 or EU AI
Act file wants. Wire it between the agent and every irreversible tool.

## Agent workforce management — the 115k-star layer

| Repo | Licence | ★ | Forks | Pushed | Note |
|------|---------|---|-------|--------|------|
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | MIT (**`LICENSE` lives on `master`**) | 115,408 | 19,156 | 2026-11-20 | "The open-source app everyone uses to manage agents at work." Agents get a role, a manager and a review surface. |
| [NousResearch/hermes-paperclip-adapter](https://github.com/NousResearch/hermes-paperclip-adapter) | MIT | 2,065 | 404 | 2026-04-04 | Runs the Hermes harness "as a managed employee in a Paperclip company" — harness (`agents/top.md` Tier 0) plugged into a management surface. |

Branch trap, repeated for the second pass running: reading only `main/LICENSE` reports a
115,408-star repository as unlicensed. Probe order is manifest → `LICENSE` → `.md`/`.txt` →
`LICENSE-MIT` → `LICENSE-APACHE` → `COPYING`, across `main` **and** `master`.

## AI inventory & AI-BOM — the prerequisite for everything this KB sells as governance

Trends 3, 10 and 14 and Recetas 7, 9 and 10 all presuppose an estate inventory. No tool in this
KB produced one until now.

| Repo | Licence | ★ | Forks | Pushed | Role |
|------|---------|---|-------|--------|------|
| [CycloneDX/specification](https://github.com/CycloneDX/specification) | Apache-2.0 | 585 | 98 | 2026-11-20 | The OWASP BOM standard: SBOM, SaaSBOM, **ML-BOM**, VEX. The artefact format an auditor already accepts — do not invent a format. |
| [CycloneDX/cyclonedx-python](https://github.com/CycloneDX/cyclonedx-python) | Apache-2.0 | 406 | 107 | 2026-11-19 | Generator for Python projects/environments; Maven, Gradle, .NET and Go generators are siblings in the same org. |
| [sbom-tool/sbom-tools](https://github.com/sbom-tool/sbom-tools) | MIT | 268 | 20 | 2026-11-17 | Semantic SBOM/CBOM/**AI-BOM** diff, quality scoring and compliance validation over CycloneDX/SPDX. The diff is what converts a one-off inventory into drift detection. |
| [Trusera/ai-bom](https://github.com/Trusera/ai-bom) | Apache-2.0 | 368 | 102 | **2026-05-24** | Discovery: find every AI agent, model and API in the infrastructure. The only discovery-shaped tool located. **Six months idle — treat as a fork candidate, not a dependency.** |
| [apisec-inc/mcp-audit](https://github.com/apisec-inc/mcp-audit) | MIT | 167 | 45 | 2026-08-18 | Scans MCP configs for exposed secrets, shadow APIs and models. Narrow but pointed at the right surface given >10,000 MCP servers reported in production. Three months idle. |

**Read the numbers honestly: this layer is immature.** The obligations are worth millions in
procurement; the open tooling tops out at 585 stars and two of the five pieces are months idle.
That is a gap, and gaps are where delivery revenue is — assembling, operating and reporting from
this inventory is studio work, not a product purchase. It is also the cheapest credible first
deliverable for a client who says "we need AI governance" and cannot say what they run.

## Internal developer portal — the front door for the engineering organisation

| Repo | Licence | ★ | Forks | Pushed | Note |
|------|---------|---|-------|--------|------|
| [backstage/backstage](https://github.com/backstage/backstage) | Apache-2.0 | 34,891 | 7,786 | 2026-11-20 | CNCF portal framework. In clients that run it, the software catalog already answers *what exists and who owns it* — the two questions every agent grounding effort starts by re-deriving badly. |
| [spotify/portal-ai-plugins](https://github.com/spotify/portal-ai-plugins) | Apache-2.0 | 3,302 | 260 | 2026-10-23 | Portal CLI inside coding agents: catalog search, service briefings from ownership/health/incident data, guarded action invocation. |

**Use before building.** Before standing up a catalog for an agent (`DataHub`, `OpenMetadata`
elsewhere in this file), check whether the client runs Backstage. If they do, the ownership graph
exists, is already trusted by the engineering org, and can be the agent's grounding source on
day one.

## Determinism & spec-driven delivery

[github/spec-kit](https://github.com/github/spec-kit) — MIT, **150,799 ★**, 13,548 forks, pushed
2026-11-20. Spec-driven development tooling: write the specification, generate against it, verify
against it. It is listed here because *specify → generate → verify* is the only agentic delivery
shape an audit or QA function accepts, and because at 150k stars it is what a client's developers
have probably already installed. Combine with the CI evaluation gate in Receta 10.

## Durable execution without an orchestrator, and one BUSL trap

- [dbos-inc/dbos-transact-py](https://github.com/dbos-inc/dbos-transact-py) — MIT, 1,693 ★,
  pushed 2026-11-20. Database-backed durable Python workflows. The right size when a pilot needs
  crash-safe resumption but not a Temporal cluster.
- [restatedev/restate](https://github.com/restatedev/restate) — 4,725 ★, GitHub reports
  `NOASSERTION`; the `LICENSE` on **both `main` and `master`** is the **Business Source License
  1.1**. BUSL is *not* open source — a use limitation applies until a conversion date. It
  appears in most "durable agents" discussions; **it cannot be presented to a client as open
  source.** Use Temporal or `dbos-transact-py`.

## Secrets & authorisation — two additions beside OPA, Cerbos and Keycloak

- [openbao/openbao](https://github.com/openbao/openbao) — MPL-2.0, 9,112 ★, pushed 2026-11-20.
  The Linux Foundation Vault fork; the foundation-governed answer for the place agent credentials
  live. **MPL-2.0 is weak, file-level copyleft:** run it as a service next to proprietary code
  freely; modifying its own files and shipping them closed is the thing it forbids.
- [cedar-policy/cedar](https://github.com/cedar-policy/cedar) — Apache-2.0, 1,889 ★, pushed
  2026-11-20. AWS-origin authorisation language whose differentiator is formal analysis of
  policies. A third option beside OPA and Cerbos, worth naming on an AWS-heavy estate.

## Rename ledger — four canonical repos moved (three verified third pass, one fourth pass)

The method note at the end of this file says to probe three channels before writing "does not
exist". Applied again, it caught three moves that would each have produced a dead link or a
stale dependency:

| Was | Is now | Evidence |
|-----|--------|----------|
| `envoyproxy/ai-gateway` | [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) (Apache-2.0, 2,423 ★) | Old path's `raw` README returns **200** and renders as "Agent Router … **Formerly Envoy AI Gateway**"; the search API's `repo:` qualifier returns **422** for the old name. Project moved to the **Agentic AI Foundation**. |
| `Azure/PyRIT` | [microsoft/PyRIT](https://github.com/microsoft/PyRIT) (MIT, 4,980 ★, pushed 2026-11-20) | Old org still resolves but is **128 ★ / 2026-03-25**; a `PyRIT in:name stars:>100` search ranks `microsoft/PyRIT` first by two orders of magnitude. |
| `explodinggradients/ragas` | [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) (Apache-2.0, 16,389 ★) | `repo:explodinggradients/ragas` returns **422**; `ragas in:name stars:>500` returns exactly one repository, under a **new organisation**. Treat as an ownership change, not just a rename. |
| `microsoft/presidio` | [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) (MIT, 11,989 ★, pushed 2026-11-19) | **Found fourth pass, 2026-11-20.** `presidio in:name` indexes only the new path; `presidio in:name user:microsoft` returns **no main repo** — only `presidio-genproto` (10 ★, 2021) and a dstoolkit sample. The old path still serves files, so it is a **redirect, not a deletion**: `LICENSE` fetched from both paths is **byte-identical (1,083 bytes, md5 `cef898d1f3cfb58e111560aa3c250f10`)** and `docs/index.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md` and `pyproject.toml` all return 200 on both. Copyright line reads **"Presidio Contributors"**, not Microsoft Corporation — consistent with a move out of the vendor organisation. |

**Why this keeps happening, and what it means commercially:** three of roughly thirty-five
repositories checked in the third pass had moved, and two of the three changed *organisation*,
not just name. The fourth pass checked roughly twenty more and caught a fourth move — Presidio
out of `microsoft/` — so the rate is holding at close to one in ten. A client's `requirements.txt` or Helm chart pinned to the old coordinates keeps
working until it silently does not. **Offer dependency-provenance review as a line item** — it
is cheap, it is evidenced by this ledger, and it is exactly the kind of finding that justifies
the governance work in `compose/patterns.md`.

---

## The data plane under the agent — added sixth pass, 2026-11-20

**Why this section exists.** This KB had the *context* layer (catalog, lineage, ontology) and
the *transformation* layer (dbt), and nothing in between or below: no governed metric
definition, no entity resolution, no change data capture, no query engine. Those are the four
things that decide whether an enterprise data agent answers from numbers the client's finance
team recognises, or invents a plausible join. Every licence below was read from the
repository's own file or manifest.

### Semantic / metrics layer — the contract that makes the agent's answer auditable

This is the layer that turns "the agent wrote some SQL" into "the agent requested a certified
metric." It is the governance deliverable, not a convenience.

| Repo | Licence (how established) | ★ | Origin | Role |
|------|---------------------------|---|--------|------|
| [cube-js/cube](https://github.com/cube-js/cube) | **Apache-2.0 default across the repo, MIT in parts** — read `LICENSE`; note root `package.json` declares `"MIT"`. Permissive either way. | 21.3k | North America | The most complete open semantic layer: metrics, dimensions, joins and access rules as code, served over SQL/REST/GraphQL **and MCP**. The default choice for Receta 14. |
| [dbt-labs/metricflow](https://github.com/dbt-labs/metricflow) | **Apache-2.0** — `pyproject.toml` declares `license = "Apache-2.0"`, `LICENSE` agrees | 1.9k | North America | "Define, build and maintain metrics in code." The right pick when the client already runs dbt and the metric definitions should live beside the models. |
| [malloydata/malloy](https://github.com/malloydata/malloy) | **MIT** — explicit `SPDX-License-Identifier: MIT` in the licence file | 2.6k | North America | A language for describing data relationships. Use where the semantic model itself is the artefact being designed; composable where Cube is served. |

**Licence note worth carrying into a client conversation:** all three are permissive. This is
the rare layer in 2026 where the governance-critical components are *not* source-available —
which is exactly why the layer below it is such a trap.

### Entity resolution — the component that decides whether "customer 360" is real

An agent asked "what is this customer's total exposure?" is wrong by construction if the
client is one row in CRM, two in billing and three in support. This is unglamorous and it is
the difference between a demo and a deliverable.

| Repo | Licence (how established) | ★ | Origin | Role |
|------|---------------------------|---|--------|------|
| [moj-analytical-services/splink](https://github.com/moj-analytical-services/splink) | **MIT** — `LICENSE` reads "MIT License, Copyright (c) 2020 Ministry of Justice" | 2.6k | **EMEA (UK Ministry of Justice)** | "Fast, accurate and scalable probabilistic data linkage with support for multiple SQL backends." Runs the linkage *inside* the client's warehouse (DuckDB, Spark, Athena) rather than extracting data — which is why it survives a data-residency review. **Built and maintained by a government department**, which is an unusually strong provenance story for a regulated client. |
| [J535D165/recordlinkage](https://github.com/J535D165/recordlinkage) | **BSD-3-Clause** — `pyproject.toml` declares `license = {text = "BSD-3-Clause"}` | 1.1k | EMEA (Netherlands) | "A powerful and modular toolkit for record linkage and duplicate detection in Python." Smaller and in-memory; the right tool for a scoped reconciliation, not an estate. |
| [zinggAI/zingg](https://github.com/zinggAI/zingg) | **AGPL-3.0 — read the licence file, it is the full GNU Affero text** | 1.3k | APAC (India) | "AI based entity resolution, identity resolution, master data management and deduplication at scale for humans and agents." Capable and well-documented — and **copyleft**. See the containment rule below. |

**The recommendation is Splink, and it is not a close call for Globant's purposes.** It is MIT,
it is government-maintained, and it pushes computation to the warehouse. Zingg is the more
marketed project and the AGPL makes it the wrong default: usable as a separate, unmodified
service behind a process boundary, unusable linked into something Globant delivers as the
client's own software. Same containment discipline this KB already applies to copyleft ERP.

### Change data capture and ingestion — and the licence minefield this KB had not mapped

**This is the finding of the pass.** The energy pass established that the *metering* layer is
where non-OSI licences concentrate. The same thing is true here, for the same structural
reason, and it generalises — see `intel/trends.md`.

**Clean and permissive — build on these:**

| Repo | Licence (how established) | ★ | Origin | Role |
|------|---------------------------|---|--------|------|
| [debezium/debezium](https://github.com/debezium/debezium) | **Apache-2.0** — `LICENSE.txt`; README notes the Antlr grammars in `debezium-ddl-parser` are MIT | 13.4k | EMEA (Red Hat) | "Change data capture for a variety of databases." Log-based CDC — reads the WAL/binlog rather than polling, so it does not add load to the client's production OLTP box. The reference implementation of the category. |
| [dlt-hub/dlt](https://github.com/dlt-hub/dlt) | **Apache-2.0** — `LICENSE.txt` is the full Apache text | 6.1k | EMEA (Berlin) | "An open source Python library that makes data loading easy." Pipelines are code — testable, reviewable, diffable. The permissive substitute for the source-available ELT tools below. |
| [meltano/meltano](https://github.com/meltano/meltano) | **MIT** — `pyproject.toml` and `LICENSE` agree | 2.7k | North America | Declarative, code-first ELT over the Singer tap/target ecosystem. Use where the client wants a connector catalogue without a vendor runtime. |
| [duckdb/duckdb](https://github.com/duckdb/duckdb) | **MIT** — Stichting DuckDB Foundation | 43.2k | EMEA (Netherlands) | "A high-performance analytical database system." The local/embedded engine that makes Splink and a semantic layer testable on a laptop before anything touches client infrastructure. |
| [apache/iceberg](https://github.com/apache/iceberg) | **Apache-2.0** | 9.4k | Global (ASF) | "A high-performance format for huge analytic tables." The table format that keeps the agent's reads reproducible — snapshot isolation means two agent runs can be compared. |

**Source-available or copyleft — read before quoting, and do not assume from the badge:**

| Repo | What the licence actually is | ★ | What it blocks |
|------|------------------------------|---|----------------|
| [airbytehq/airbyte](https://github.com/airbytehq/airbyte) | **Root `LICENSE` is the Elastic License 2.0 (ELv2).** The README carries **two** badges, MIT *and* ELv2. Airbyte's own marketing page states "Airbyte Core is open source under Apache 2.0" — **the repository does not support that claim.** | 22.4k | ELv2 forbids providing the software to third parties as a managed service. **A Globant-operated Airbyte for a client is exactly the use ELv2 exists to prevent.** The MIT/ELv2 path boundary is **not documented at any path probed this pass** (`airbyte-integrations/LICENSE` → 404, licence FAQ doc → 404), so a specific connector's reuse requires reading that connector's own licence file first. Measured limit, stated as one. |
| [bruin-data/ingestr](https://github.com/bruin-data/ingestr) | **Functional Source License 1.1 (FSL-1.1-ALv2)** — not OSI. README: *"Each version becomes Apache 2.0 two years after release."* | 4.0k | A **non-compete window**, not a permanent restriction — a licence class this KB had not previously recorded. Today's release is restricted; the release from two years ago is Apache-2.0. If a client insists on ingestr, the compliant path is pinning a version older than two years, which is a real engineering decision with a real cost. |
| [metabase/metabase](https://github.com/metabase/metabase) | **AGPL-3.0 outside the top-level `enterprise/` directory; Metabase Commercial Licence inside it.** Note the root `package.json` declares `"license": "private"` — a manifest read alone would have produced a *false negative* here. | 50.4k | Network copyleft. Deployable as a separate service; **not** embeddable or modifiable inside a proprietary client product without AGPL compliance. The most-starred repo in this whole section and the one most likely to be assumed safe. |
| [lightdash/lightdash](https://github.com/lightdash/lightdash) | **MIT, except `packages/backend/src/ee/`, which is under a separate licence.** Established by reading the licence file; the sidebar names no licence. | 6.2k | Classic open core. The MIT path is genuinely usable — just never build against `/ee`, and pin that exclusion in the build so it cannot drift in later. |

**The method rule this produced, which applies to every industry in this rotation:**
*the root `LICENSE` file and the package manifest can disagree, and either one alone can be
wrong in either direction.* Metabase's manifest says `"private"` (false negative — it is AGPL
plus commercial). Cube's manifest says `MIT` while its `LICENSE` says Apache-2.0 by default
(both permissive, no harm). Airbyte's marketing says Apache-2.0 while its `LICENSE` says ELv2
(false positive, and the dangerous direction). **Read both, and when they disagree, say so
rather than picking the convenient one.**

---

## The entitlement boundary — who the agent is acting for, and what that person may see (added seventh pass, 2026-11-20)

**Why this section exists.** Six passes of this file built the substrate around the agent:
policy engines that decide *which tool* an agent may call (OPA, Cerbos, Cedar), workload
identity that attests *which process* is calling (SPIRE), an IAM that gives the agent a
user-shaped login (Keycloak), and a vault for its credentials (OpenBao). Every one of those
answers a question about the **agent**. None of them answers the question a client's security
team actually asks first:

> *"When an employee asks the agent something, does the agent only see what **that employee**
> is allowed to see?"*

That is a different control, in a different place, and this KB had **no component for it at
all** — `OpenFGA`, `Casbin`, `OAuth` and token exchange returned **zero matches across all
eight files** before this pass. The failure mode it prevents is the most common real-world
enterprise AI incident: an agent indexes a corpus once, with the permissions of whoever built
the index, and then answers everyone out of that flat index. Nothing is hacked. The agent
simply tells a contractor what the board papers say.

### Relationship-based authorization engines (the Zanzibar family)

Role-based checks are the wrong shape here: entitlements in a document estate are
*relationships* ("this user is in this group, which inherits this folder"), not roles. The
engines below are all modelled on Google's Zanzibar paper. Licences were read from each
repository's own `LICENSE` file; stars, push dates and archived status come from the GitHub
API on 2026-11-20.

| Engine | Repo | Licence (read from `LICENSE`) | ★ | Pushed | Role in the stack |
|--------|------|-------------------------------|---|--------|-------------------|
| Casbin | [apache/casbin](https://github.com/apache/casbin) | Apache-2.0 | 20,508 | 2026-11-20 | **The most-starred authorization library in open source, and it moved to the Apache Software Foundation** — see the rename ledger entry below. Library-embedded rather than a service: ACL, RBAC, ABAC and ReBAC models in one policy engine, with first-party ports for Java, Python, Node, .NET, Go and Rust. The right choice when authorization must run *inside* the application process with no network hop. |
| SpiceDB | [authzed/spicedb](https://github.com/authzed/spicedb) | Apache-2.0 | 7,233 | 2026-11-20 | The most-starred Zanzibar *database*. Stores and queries the permission graph itself, with consistency guarantees designed for exactly the "check 400 retrieved chunks before they reach the model" problem. Pinecone's own access-control tutorial is built on it. |
| OpenFGA | [openfga/openfga](https://github.com/openfga/openfga) | Apache-2.0 | 6,168 | 2026-11-20 | CNCF-hosted (its README carries the `cncf_#openfga` Slack badge); created at Auth0 and **in production behind Auth0 FGA since December 2021**, with Grafana Labs, Canonical and Docker named as adopters in its own `ADOPTERS.md`. The best-documented option for the agent case specifically — Auth0 publishes worked RAG-filtering integrations, including a LangChain4j/Java one, which matters for the JVM cores in `compose/patterns.md` Receta 6. |
| Ory Keto | [ory/keto](https://github.com/ory/keto) | Apache-2.0 | 5,421 | **2026-09-04** | A permission server from the Ory stack, genuinely Apache-2.0. **Caveat: two and a half months since last push** — the only entry here not pushed the day it was measured. Verify activity before committing a client to it. |

### Delegated authority — carrying the *user's* identity to the tool

A permission engine is useless if the agent reaches the downstream system as itself. The
enterprise pattern is **delegation**: the human stays the subject, the agent is named as the
actor, and the token's authority is narrowed below the user's own grant.

| Piece | Repo | Licence | ★ | Pushed | Role |
|-------|------|---------|---|--------|------|
| MCP auth extensions | [modelcontextprotocol/ext-auth](https://github.com/modelcontextprotocol/ext-auth) | MIT | 179 | 2026-11-10 | **The primary source for the enterprise MCP authorization profile** (see below). Small star count, canonical status — this is a specification repository, so rank it by provenance, not traction. |
| OAuth2 / OIDC provider | [ory/hydra](https://github.com/ory/hydra) | Apache-2.0 | 17,675 | **2026-07-29** | OpenID-certified OAuth 2.1 provider, usable as the authorization server that performs the token exchange. **Nearly four months idle** — recorded with that caveat, not as a recommendation. |
| Auth at the edge | [oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy) | MIT | 15,392 | 2026-11-19 | A reverse proxy that terminates OIDC in front of a service. The pragmatic way to put a real enterprise identity in front of an agent endpoint that has none, without modifying the agent. |

### The MCP enterprise authorization profile — read from the primary source

`modelcontextprotocol.io` **does not resolve from this environment** (see the verification-channel
note at the end of this file), so the specification was read directly from the repository over
`raw.githubusercontent.com`, at
`specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx`
(HTTP 200). **Protocol revision `2026-07-28`.** Quoting the spec's own structure:

- The profile is an application of the **Identity Assertion JWT Authorization Grant**
  (`draft-ietf-oauth-identity-assertion-authz-grant`, "ID-JAG"), which is itself a profile of
  **Identity Chaining Across Trust Domains** (`draft-ietf-oauth-identity-chaining`).
- The flow is three steps: **(1)** SSO to the MCP Client over OpenID Connect or SAML →
  **(2)** Token Exchange, **RFC 8693** → **(3)** JWT Authorization Grant, **RFC 7523**.
- The authorization server that issues tokens for the MCP Server is the one "advertised in the
  MCP Server's Protected Resource Metadata (**RFC 9728**)".
- In this profile the **Client** is the MCP Client, the **Resource Server** is the MCP Server,
  and the **IdP Authorization Server** is the enterprise identity provider used for SSO.

**What it buys the client, in the spec's own terms:** end users stop having to "manually connect
and authorize the MCP Client to each MCP Server", and enterprise admins get "visibility and
control over which MCP Servers are able to be used within the organization." That second one is
a procurement capability, not a developer convenience — it is the answer to "how do we stop
staff wiring arbitrary MCP servers into our data", which is the question `intel/trends.md` §10
says the skill supply chain raised and left open.

**The honest status, which must be said before this is proposed to a client.** The MCP
extension is published as stable at revision `2026-07-28`, but **the IETF draft underneath it
is unfinished**: secondary sources put ID-JAG at `draft-04`, published 21 May 2026 and
expiring 22 November 2026 — *two days from this pass*. An expiring Internet-Draft is normal
IETF mechanics and does not mean the work is dead, but it does mean **the normative base can
still change**. `datatracker.ietf.org` and `www.ietf.org` are both unreachable from this
environment (DNS failure and HTTP 000 respectively), so **this KB has not verified the draft
revision or its status against the IETF directly** — the revision number above is
single-sourced from vendor and blog material and is the weakest datum in this section. Treat
it as "specified and shipping, not yet standardised": vendor material reports Okta as the
first IdP, **Keycloak support as experimental**, and Atlassian shipping the flow in Rovo MCP.

### Licence traps in this layer — and they are the dangerous direction

Authorization tooling markets itself in the same language whether it is permissive or not, and
three of the best-known names in the category are **not** usable the way a reader would assume:

| Repo | What the licence actually is | ★ | What it blocks |
|------|------------------------------|---|----------------|
| [Permify/permify](https://github.com/Permify/permify) | **AGPL-3.0** — confirmed by reading `LICENSE` on `master` ("GNU AFFERO GENERAL PUBLIC LICENSE, Version 3"). | 5,975 | Network copyleft, and it sits on the request path of every authorization check. Deployable as a separate service; **not** embeddable in a proprietary client product. It presents as "authorization as a service inspired by Google Zanzibar" — the same sentence SpiceDB and OpenFGA use, with a materially different licence. |
| [osohq/oso](https://github.com/osohq/oso) | Apache-2.0, but **ARCHIVED on 2026-10-22**. Its own description now reads *"Legacy Oso open source library (archived)"*. | 3,480 | Read-only. No security response. **Four prior passes of this KB found the same shape** (three archived chat UIs, then archived Vanna at 23.8k ★) — this is the fifth archived-but-highly-starred project found in six passes, and the pattern is now a standing check rather than an observation. |
| [zitadel/zitadel](https://github.com/zitadel/zitadel) | **AGPL-3.0.** | 15,622 | Frequently suggested as the modern open alternative to Keycloak for agent identity. Keycloak is **Apache-2.0**; Zitadel is AGPL. If a client wants an identity provider they can modify and embed, that difference decides it. |

**The rule this layer adds to the KB's licence method:** in the authorization layer the
*category name is not a licence signal*. "Zanzibar-inspired", "open source", "authorization as
a service" describe Apache-2.0 SpiceDB, Apache-2.0 OpenFGA and **AGPL-3.0 Permify** equally
well. This is the same structural finding the energy KB recorded in the metering layer — *the
licence filter runs before the popularity filter* — reproduced in a completely different
industry, which is evidence it generalises across this whole rotation.

### Rename ledger addition — `casbin/casbin` → `apache/casbin` (seventh pass)

| Was | Is now | Evidence |
|-----|--------|----------|
| `casbin/casbin` | [apache/casbin](https://github.com/apache/casbin) (Apache-2.0, 20,508 ★, pushed 2026-11-20) | `repo:casbin/casbin` returns **422** from the search API. `casbin in:name stars:>300` returns **12** repositories, **ten of them under `apache/`**: the core plus `casbin-jcasbin` (2,652 ★), `casbin-node-casbin` (2,921 ★), `casbin-pycasbin` (1,778 ★), `casbin-Casbin.NET` (1,344 ★), `casbin-rs` (1,153 ★), `casbin-gorm-adapter`, `casbin-server` and `casbin-gateway`. The old path still serves files on **`master` (200)** but **404s on `main`**, so it is a redirect, not a deletion — the same signature as the Presidio move. The old path's `README.md` now opens with the **ASF licence header** ("Licensed to the Apache Software Foundation (ASF) under one or more contributor license agreements"), which is the confirmation: this is a donation to a foundation, not a vanity rename. |

**Why this one matters more than a dead link.** It is the fifth rename this ledger has caught in
roughly fifty repositories checked across four passes — the rate is holding near one in ten —
but it is the first where the destination is a **foundation**. `intel/trends.md` §5 records
protocols moving from vendor control to foundation governance (MCP → Linux Foundation, Envoy AI
Gateway → Agentic AI Foundation). Casbin is the same movement reaching the *authorization*
layer, and it is the direction an enterprise client should want: ASF governance brings a
trademark policy, a security process and a release process that a single-vendor repository does
not have. **Note the whole family lives on `master`, not `main`** — a detail that matters because
this KB's own probe lists default to `main` first, and the energy KB has a documented false
negative from exactly that assumption.

### Method notes from this pass — two new ways to be wrong

**1. A new way to measure a false *positive* — the name-collision cluster.** This KB has nine
documented ways to measure a false *zero*. This pass found the inverse. A web search for the
precise technical phrase `permission-aware RAG ... entitlements` returned, in its top ten, **six
GitHub repositories all named essentially `permission-aware-rag`**, with confident, specific,
professional READMEs — one advertising *"0 restricted chunks leaked in 330 adversarial tests"*,
another *"a benchmark of three filtering strategies on 50K chunks"*. Verified against the API,
their star counts are **1, 0, 0, 19, 0 and 0**, and **three have no licence file at all**. They
are personal demos. **The cause is structural and will recur in every industry in this
rotation: web search ranks on semantic match to the README, and when the search phrase *is* the
repository name, the whole result page fills with near-identical zero-traction projects.** The
discriminator is unchanged and cheap — resolve every candidate through the API before writing
it down — but the *trigger* is new and worth naming: **a page of search results that all share
one repository name is a warning sign, not a confirmation.** Had this pass trusted the result
page, it would have written six fictional components into a recipe.

**2. `curl -sI https://github.com/...` is not an existence check in this environment.** Probed
against **eighteen** repositories known from the API to be alive, it returned **403 for all
eighteen** — the agent proxy refuses github.com HTML browsing uniformly, regardless of whether
the path exists. A pass that used it naively would conclude every repository in this KB is
dead. The two channels that do work, and that every row above was verified on, are
**(a)** the GitHub search API with an exact `repo:` qualifier, which also returns licence,
archived status, stars and push date in one call, and **(b)** `raw.githubusercontent.com` for
file-level existence, which additionally reveals the default branch. All seventeen repositories
named in this section returned **200 on raw** for `README.md` or `LICENSE`.

---

## The write channel — the integration runtime that carries the agent's action into the system of record (added eighth pass, 2026-11-21)

The seventh pass established *what the agent may read*. The question a client security
team asks immediately afterwards is **what it may change, and through what**. This KB
held workflow-automation tools (`n8n`, `activepieces`, `kestra`) and durable-execution
engines (`temporal`, `restate`, `dbos`), but not the **enterprise integration layer** —
the one that already holds the client's live connections to SAP, Salesforce, JDBC, JMS,
AS/400 and the message bus. As of 2026 that layer speaks MCP and A2A natively, which
changes the economics of Receta 1 completely.

All rows verified live 2026-11-21; licences byte-read from each repository's `LICENSE`.

| Repo | Stars | Licencia | Último push | Rol |
|---|---|---|---|---|
| [apache/camel](https://github.com/apache/camel) | 6,419 ★ | Apache-2.0 (11,357 B, `LICENSE.txt`) | 2026-11-21 | The integration runtime. **An existing Camel route becomes an agent tool without new integration code.** |
| [conductor-oss/conductor](https://github.com/conductor-oss/conductor) | 32,494 ★ | Apache-2.0 (11,309 B) | 2026-11-20 | Netflix-origin workflow orchestration, now community-governed. Choose it when the shape is orchestration of services; choose Camel when the shape is mediation between protocols and legacy endpoints. |
| [dapr/dapr](https://github.com/dapr/dapr) | 26,212 ★ | Apache-2.0 (11,411 B, `master`) | 2026-11-19 | CNCF. State, pub/sub and workflow as sidecar APIs. **Workflow versioning since v1.17 (Feb 2026).** |
| [dapr/dapr-agents](https://github.com/dapr/dapr-agents) | 778 ★ | Apache-2.0 (11,356 B) | 2026-11-12 | Agents as durable workflows, each agent an actor, every LLM and tool interaction persisted. |

### What was read from the code rather than the announcement

`components/camel-ai/pom.xml` on `main` lists these modules. This is the authoritative
list; it is **not** what the release blogs say:

```
camel-a2a                     camel-ai-tool                 camel-ai-resource
camel-mcp-server              camel-mcp-server-api          camel-ai-observability
camel-ai-observability-api    camel-ai-prompt               camel-langchain4j-agent
camel-langchain4j-agent-api   camel-langchain4j-chat        camel-langchain4j-ingest
camel-docling                 camel-openai                  camel-semantic
camel-semantic-openai         camel-semantic-wolf-defender  camel-kserve
camel-qdrant  camel-pgvector  camel-milvus  camel-neo4j  camel-pinecone  camel-weaviate
```

Plus `dsl/camel-jbang/camel-jbang-plugin-mcp` for the coding-assistant surface.

**Three things follow, and two of them contradict the secondary sources:**

1. **`camel-ai-tool` is a unified tool component.** One route is simultaneously
   callable by LangChain4j, Spring AI, OpenAI-shaped clients and any MCP client. It
   supersedes `camel-langchain4j-tools` (deprecated) and `camel-spring-ai-tools`
   (removed). *Practical consequence:* a client with 200 existing Camel routes into
   their ERP has 200 candidate agent tools and zero new integration code to write.
2. **The MCP artefact is `camel-mcp-server`, not `camel-mcp`.** Apache's own blog uses
   the short form; the tree does not contain it. Copying the blog gives a dependency
   coordinate that does not resolve.
3. **`camel-a2a` exists and no blog, roundup or release note mentioned it.** It was
   found only by reading the module list. When a layer is this new the `pom.xml` is more
   current than anything written about it — **read the manifest, not the announcement.**

### `camel-semantic-wolf-defender` — a guardrail in a place this KB had no guardrail

Its POM: *"Detect prompt injection in text using local Wolf-Defender inference"*,
configured by `wolfDefender.modelDirectory` and `wolfDefender.download`.

Every guardrail this KB holds — `protectai/llm-guard`, `guardrails-ai/guardrails`,
`nvidia-nemo/guardrails`, `protectai/rebuff` — sits **beside the model**. This one sits
**inside the integration route**: on the path the payload actually travels, as a step
in the mediation, running **locally** with no call out to a scanning service. For an
estate that will not send payloads to a third party — which is most regulated EMEA and
APAC clients — that placement is the difference between a deployable control and a
rejected one. Apache-2.0, inside a project the client's integration team already runs.

---

## Machine-readable control evidence — the OSCAL layer (added eighth pass, 2026-11-21)

**Zero occurrences of OSCAL across all nine files before this pass.** This KB has
argued since its fourth pass that governance became a buying requirement, and in
trend 14 that ISO/IEC 42001 is a procurement gate rather than a standard to cite. It
had no tooling that *produces the evidence* — only tooling that produces the behaviour
the evidence would describe. OSCAL is the format US federal programmes ingest and
auditors increasingly accept.

| Repo | Stars | Licencia (byte-read) | Último push | Rol |
|---|---|---|---|---|
| [usnistgov/OSCAL](https://github.com/usnistgov/OSCAL) | 972 ★ | **worldwide public domain** (badge: `NOASSERTION`) | 2026-11-16 | The schema: catalogs, profiles, component definitions, SSPs, assessment plans, assessment results — XML/JSON/YAML. |
| [usnistgov/oscal-content](https://github.com/usnistgov/oscal-content) | 477 ★ | worldwide public domain | 2026-10-27 | NIST SP 800-53 and companions already expressed as OSCAL catalogs. Import controls; do not transcribe them. |
| [usnistgov/oscal-cli](https://github.com/usnistgov/oscal-cli) | 72 ★ | worldwide public domain | 2026-11-19 | Validate and convert. This is the CI gate. |
| [oscal-compass/compliance-trestle](https://github.com/oscal-compass/compliance-trestle) | 292 ★ | Apache-2.0 (11,357 B) | 2026-11-17 | Authoring platform — compliance-as-code over OSCAL with CI. v5 current, OSCAL 1.2.1; PyPI 5.2.1, v4 in maintenance. |
| [oscal-compass/compliance-trestle-mcp](https://github.com/oscal-compass/compliance-trestle-mcp) | 2 ★ | Apache-2.0 (11,357 B) | 2026-11-11 | **The keystone of Receta 17.** Trestle over MCP, registered `io.github.oscal-compass/compliance-trestle-mcp`. |
| [oscal-compass/compliance-trestle-fedramp](https://github.com/oscal-compass/compliance-trestle-fedramp) | 3 ★ | Apache-2.0 | 2026-08-27 | FedRAMP profile. **North America only** — see the EMEA caveat below. |
| [complytime/complyctl](https://github.com/complytime/complyctl) | 38 ★ | Apache-2.0 (11,342 B) | 2026-11-21 | **The runtime, and the correct slug.** Pulls [Gemara](https://github.com/gemaraproj/gemara) policy layers from an **OCI registry**, scans via providers, emits **EvaluationLog, OSCAL, SARIF, Markdown**. Carries OpenSSF Best Practices and Scorecard badges. |
| [complytime/complytime-providers](https://github.com/complytime/complytime-providers) | 1 ★ | Apache-2.0 | 2026-11-20 | Providers as standalone executables bridging complyctl to **OpenSCAP, Ampel and OPA**, discovered by naming convention `complyctl-provider-*`. Description notes they were *"formerly plugins"*. |
| [complytime/complypack](https://github.com/complytime/complypack) | 1 ★ | Apache-2.0 | 2026-11-20 | Assessment-logic packaging. |
| [complytime/complytime-collector-components](https://github.com/complytime/complytime-collector-components) | 5 ★ | Apache-2.0 | 2026-11-18 | *"A policy-driven observability toolkit for compliance monitoring"* — the continuous half, against complyctl's point-in-time scan. |
| [gemaraproj/gemara](https://github.com/gemaraproj/gemara) | **86 ★** (medido 2026-12-18) — **corregido en el pase 57: nunca fue un hueco del índice, el repo se había MUDADO de `ossf/` a `gemaraproj/`** | Apache-2.0 (11,379 B) | live 2026-11-21 | The OpenSSF policy model complyctl consumes. |
| [ComplianceAsCode/content](https://github.com/ComplianceAsCode/content) | — | **BSD-3-Clause** (1,552 B) | — | Hardening content. The only `LICENSE` in this batch whose first line is a machine-readable SPDX identifier. |
| [ComplianceAsCode/oscal-content](https://github.com/ComplianceAsCode/oscal-content) | 7 ★ | Apache-2.0 (11,356 B) | 2026-05-11 | OSCAL test content paired with ComplyTime, synced bidirectionally with the above. |

### The sentence that makes this layer cheap to sell

**`open-policy-agent/opa` is already in this KB**, held since the governance-substrate
section as an authorisation engine — and it is a **complyctl provider**. The same
policy engine Globant already proposes for runtime authorisation decisions can also
generate the auditor's evidence artefacts. One component, two jobs, no new vendor.

### Licence caveat — public domain is not strictly better than Apache-2.0

The four NIST repositories are **worldwide public domain**, which reads as maximally
permissive and in one respect is. But a US-Government public-domain dedication carries
**no express patent grant and no warranty disclaimer**, both of which Apache-2.0 gives
explicitly. For anything Globant *redistributes* inside a client deliverable, a legal
review may well prefer the Apache-2.0 siblings (`oscal-compass/*`, `complytime/*`) over
the NIST originals, even though the NIST licence is nominally freer. **Do not treat
"public domain" as the end of the licence conversation; it is the start of a different
one.**

### Regional caveat — OSCAL is a North American artefact, and the EMEA equivalent does not exist

OSCAL is NIST's, and its profile ecosystem is FedRAMP-shaped. The EU AI Act's Annex IV
technical documentation obligation has **no machine-readable canonical format** and no
equivalent open-source toolchain. OSCAL is the nearest transferable artefact and it is
genuinely useful as an evidence *substrate* in EMEA — but it is **not** an AI Act
conformity format, and it must never be presented to an EMEA client as one. See
`intel/market.md` for the regional placement.

### Two traps in this layer

**1. Archived, while its own documentation presents it as live.**
[complytime/complyscribe](https://github.com/complytime/complyscribe) — 21 ★,
Apache-2.0 — is **archived** (last push 2026-05-11), yet a ComplyTime QuickStart site
and a May-2026 write-up both present it as the route to bring trestle into CI/CD. The
live path is `complyctl` + `complytime-providers`. This is the **seventh**
archived-or-abandoned-but-still-recommended project this KB has caught.

**2. The org-named repo is not the product.**
[complytime/complytime](https://github.com/complytime/complytime) has **1 star** and
holds *"design and proposed enhancements"*. The product is `complyctl` at 38 ★.
Composing `owner/owner` from an org name would have placed a one-star proposals
repository in a foundations table as the flagship runtime. **List the org and read the
descriptions; never compose the slug.**

---

## Embedded vector store — added eighth pass, 2026-11-21

| Repo | Stars | Licencia | Último push | Rol |
|---|---|---|---|---|
| [lancedb/lancedb](https://github.com/lancedb/lancedb) | 11,960 ★ | Apache-2.0 (11,357 B, byte-read) | 2026-11-21 | Embedded multimodal vector store. Fills the in-process slot beside `qdrant/qdrant`, for retrieval that must run inside the client's own process with no service to procure or network hop to approve. |

**Do not pick up the siblings with the parent.**
`lancedb/lancedb-mcp-server` is `NOASSERTION` **and** last pushed 2025-04-25;
`lancedb/lancedb-vercel-chatbot` is `NOASSERTION` and last pushed 2024-03-26. The
healthy core and the stale satellites share an org name and nothing else — the same
pattern the fourth pass recorded for other projects.

## Rename ledger addition (eighth pass)

| Cited path | Canonical today | Evidence |
|---|---|---|
| `princeton-nlp/SWE-agent` | [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | 20,845 ★, MIT (1,146 B byte-read), pushed 2026-11-16. The old path redirects, which is why every 2026 roundup still prints the stale owner. Sibling [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), 9,925 ★, MIT. |
| `complytime/complyscribe` (as "the CI tool") | [complytime/complyctl](https://github.com/complytime/complyctl) + [complytime/complytime-providers](https://github.com/complytime/complytime-providers) | complyscribe archived 2026-05-11; providers were "formerly plugins". |

## The provenance boundary — proving what the agent is made of (added ninth pass, 2026-11-24)

The seventh pass asked *what may the agent read*. The eighth asked *what may it change, and what
proves it was allowed to*. Both answers assume something this KB had never established: **that the
components doing the reading and writing are what they claim to be.**

**The layer was measurably empty.** Before this pass, across all nine files:
`sigstore` 0, `cosign` 0, `in-toto` 0, `SLSA` 0, `attestation` 0, `syft` 0, `grype` 0, `trivy` 0,
`dependency-track` 0, `guac` 0, `model card` 0. `SBOM` scored 24 hits — **entirely as a compliance
noun in the AI-BOM section above, with no tool that produces, signs or consumes one.**

**The distinction that organises this section, and it is the sales argument too:**

- An **inventory** is a list you asserted. (`CycloneDX`, `sbom-tools`, `Trusera/ai-bom` — already above.)
- A **scan** is an opinion, at one moment, by one tool. (`SkillSpector`, `snyk/agent-scan` — already above.)
- **Provenance is a verifiable claim about origin**, signed by an identity, recorded in a log a third
  party can check, and **re-checkable later without trusting the party who made it.**

A client asking "is this MCP server safe?" is asking for a scan. A client asking "can you prove in
two years' time that the model and tools in this decision were the ones we approved?" is asking for
provenance, and **nothing above this line could answer it.**

### Signing, attestation and transparency — the primitives

Every row verified 2026-11-24: existence and HEAD sha via `git ls-remote`, licence **byte-read from
the repository's own `LICENSE`** over `raw.githubusercontent.com`, last-commit date from a shallow
bare clone. **Stars, the `archived` flag and the SPDX badge come from `gh api search/repositories`,
which works in this session** — unlike `gh api repos/<owner>/<repo>` and raw `api.github.com`, both of
which return **403**. 🔴 **CORREGIDO EN EL PASE 57, Y LA CORRECCIÓN ES CONTRA ESTA MISMA PÁGINA.** Este párrafo decía que
`CycloneDX/cdxgen` estaba **«ausente del índice de búsqueda»** (HTTP 422) y lo llamaba *«el mismo punto
ciego que el octavo pase encontró en `ossf/gemara`»*. **Las dos lecturas eran falsas y la causa era la
misma: los dos repos se habían MUDADO.** `CycloneDX/cdxgen` → [`cdxgen/cdxgen`](https://github.com/cdxgen/cdxgen)
(**1.160 ★**, Apache-2.0) y `ossf/gemara` → [`gemaraproj/gemara`](https://github.com/gemaraproj/gemara)
(**86 ★**, Apache-2.0), ambos resueltos el 2026-12-18 por consulta de **nombre desnudo** leyendo el
`full_name` del primer resultado. 📌 **`422` sobre `repo:owner/name` no significa «no indexado»:
significa «ese nombre no resuelve», y el control negativo lo prueba — un repo inventado devuelve el
MISMO 422.** La frase *«un repositorio ausente del índice no es un repositorio que no existe»* seguía
siendo cierta y **aun así llevaba a la conclusión equivocada**, porque el repo existía con OTRO NOMBRE.

| Repo | Licence (byte-read) | ★ | Last commit | Role in an agent estate |
|---|---|---|---|---|
| [sigstore/cosign](https://github.com/sigstore/cosign) | Apache-2.0 | 6,468 | 2026-11-23 | Keyless signing and verification for containers and blobs. The default way to sign the image an agent runs in without operating a key management ceremony. |
| [sigstore/rekor](https://github.com/sigstore/rekor) | Apache-2.0 | 1,238 | 2026-11-22 | The append-only transparency log. This is the component that makes a signature *re-checkable by a third party later*, which is the whole difference from a scan. |
| [sigstore/model-transparency](https://github.com/sigstore/model-transparency) | Apache-2.0 | 250 | 2026-11-23 | **Signs model weights, not code.** Signs a whole model directory, emitting a Sigstore bundle containing a DSSE envelope wrapping an **in-toto statement** that lists every file as a `(path, digest)` pair; verification recomputes the hashes. Supports keyless OIDC, traditional keys, and **PKCS#11 hardware**. 250 ★ — the *only* permissive tool located that signs a model, and the KB had nothing here. |
| [in-toto/in-toto](https://github.com/in-toto/in-toto) | Apache-2.0 (badge says `NOASSERTION`) | 1,056 | **2026-08-27** | The supply-chain integrity framework the attestation format comes from. **Default branch is `develop`, not `main`** — a shallow clone of HEAD gets `develop`. Three months since last commit; it is a specification reference implementation, so read that as stability, not abandonment. |
| [in-toto/witness](https://github.com/in-toto/witness) | Apache-2.0 | 622 | 2026-11-23 (push); `main` commit 2026-09-21 | **The bridge to two layers this KB already holds.** Records an attestation at each pipeline step, with **keyless signing via Sigstore *and SPIFFE/SPIRE*** (see "Workload identity for agents" above) and an **embedded OPA Rego policy engine** (see "Identity, policy & isolation"). Also RFC3161 timestamping. Two components already in this KB gain a second job here. |
| [in-toto/attestation](https://github.com/in-toto/attestation) | Apache-2.0 (badge says `NOASSERTION`) | 396 | 2026-11-23 | The attestation *spec* and predicate types. Cite it rather than inventing a payload shape. |

### SBOM production → consumption — and the half this KB was missing

The AI-BOM section above produces documents. **Nothing consumed them.** An SBOM that is generated and
filed is a compliance artefact; an SBOM that is continuously matched against a vulnerability feed is a
control. These are the consumption half.

| Repo | Licence (byte-read) | ★ | Last commit | Role |
|---|---|---|---|---|
| [anchore/syft](https://github.com/anchore/syft) | Apache-2.0 | 9,957 | 2026-11-23 | SBOM **generation** from container images and filesystems. The de-facto producer; CycloneDX and SPDX output. |
| [anchore/grype](https://github.com/anchore/grype) | Apache-2.0 | 13,339 | 2026-11-20 | Vulnerability scanner that **takes an SBOM as input**. Syft → Grype is the minimal produce-then-consume pair, and it runs offline against a cached DB. |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Apache-2.0 | 39,670 | 2026-11-24 | The largest tool in this layer by a wide margin: vulnerabilities, misconfiguration, secrets **and SBOM** across containers, Kubernetes, repos and clouds. If a client already runs one thing here, it is this. |
| [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | Apache-2.0 | 4,513 | 2026-11-23 | **The continuous-monitoring platform**, and the piece that converts a one-off inventory into a standing control: ingest SBOMs, re-evaluate against new advisories, alert on drift. OWASP flagship. See `verticals/solutions.md`. |
| [guacsec/guac](https://github.com/guacsec/guac) | Apache-2.0 | 1,581 | 2026-11-24 | Aggregates SBOMs **and attestations** into one queryable graph: CycloneDX, SPDX, **in-toto ITE6, DSSE, SLSA**, and VEX in both CSAF and OpenVEX. The only tool located that answers cross-cutting questions ("which deployed agents contain this component?"). **Caveat from its own page: identifiers are often absent, so it links metadata with heuristics and ingestion errors occur.** |
| [google/osv-scanner](https://github.com/google/osv-scanner) | Apache-2.0 | 11,612 | 2026-11-23 | Scans lockfiles and images against OSV.dev. Note honestly: **its page does not claim SBOM ingestion** — do not assume the SBOM path without testing it. |
| [CycloneDX/cdxgen](https://github.com/CycloneDX/cdxgen) | Apache-2.0 (byte-read) | 1.1k (page-read — **absent from the GitHub search index**, see below) | 2026-11-24 | **The wire between this section and the AI-BOM section above.** Dedicated `aibom` command covering *prompt files, AI services, MCP configs and model metadata*, accepting Hugging Face purls and direct `Modelfile`/`.gguf` inputs — and it **submits directly to a Dependency-Track server.** Gotcha from its own page: `--component-type` does **not** by itself enable model discovery. |

### Format translation and VEX — the unglamorous pieces that decide whether any of it composes

| Repo | Licence (byte-read) | ★ | Last commit | Note |
|---|---|---|---|---|
| [protobom/protobom](https://github.com/protobom/protobom) | Apache-2.0 | 339 | 2026-11-23 | Neutral protobuf representation that converts **SPDX 2.2/2.3/3.0.1 ↔ CycloneDX 1.2–1.7**. The answer when the client's scanner emits one format and their auditor demands the other — which, after CISA 2026 dropped SWID, is the only remaining axis of disagreement. |
| [openvex/vexctl](https://github.com/openvex/vexctl) | Apache-2.0 | 222 | 2026-11-23 | Produces VEX statements: *"this CVE is present but not exploitable here."* The tool that stops a 4,000-finding SBOM report from being politically unusable. |
| [openvex/spec](https://github.com/openvex/spec) | **CC0-1.0** | 203 | 2026-10-30 | The spec, public-domain dedicated. **CC0 is not "better than Apache-2.0"** — same caveat as the OSCAL section: no patent grant, no warranty disclaimer. |
| [bomctl/bomctl](https://github.com/bomctl/bomctl) | Apache-2.0 | 159 | **`main` commit 2025-09-10; last push 2025-11-20** | Format-agnostic SBOM manipulation. **Default branch untouched for fourteen months, no push for twelve.** Listed so nobody rediscovers it as new; `protobom` is the maintained path for the same job. |

### The SLSA tooling has declared itself unmaintained — read the README, not the repo page

This is the pass's second headline, it is primary-source, and **it inverts this KB's own detection
heuristic.**

Five prior passes recorded archived-but-still-starred projects whose READMEs *failed to say so*. The
rule that produced was: trust the repo metadata over the docs. **Here the opposite holds.** Both
reference SLSA tools are **not archived**, carry recent release tags (`v2.7.1`, `v2.1.0`) and look
alive on their repo pages — and both READMEs say, at line 11:

> *"This project is **no longer actively maintained**. We are working on guidance and simpler tooling to replace it."*

| Repo | State as measured 2026-11-24 | What the README instructs instead |
|---|---|---|
| [slsa-framework/slsa-verifier](https://github.com/slsa-framework/slsa-verifier) | Apache-2.0, **352 ★**. `main` last commit **2026-08-06**, and that commit is literally *"docs: Add maintenance status for slsa-verifier (#898)"*. Tags up to `v2.7.1`. **Default branch (`HEAD`) resolves to `refs/heads/Hayden-IO-patch-1`**, a personal patch branch at a *different* sha from `main` — so a plain `git clone` does not get `main`. | Verify GitHub-generated attestations with **`gh attestation verify`**. |
| [slsa-framework/slsa-github-generator](https://github.com/slsa-framework/slsa-github-generator) | Apache-2.0, **610 ★**. `main` last commit **2026-08-06**. README: most recent release **v2.1.0, February 2025**; existing provenance **remains valid** and the reusable workflows **continue to work**, but *"should not be assumed to receive updates, including for GitHub Actions runtime deprecations."* | Generate provenance with **GitHub artifact attestations**. |

**The sentence to carry into an engagement**, quoted from the generator's own README because it is the
migration risk in one line: *"GitHub artifact attestations are verified with `gh attestation verify`
rather than with slsa-verifier, so **migrating changes how your consumers verify**."* A provenance
migration is not an internal refactor — it breaks every downstream verifier at once.

**And the strategic reading, which is the part a client should hear from Globant and not from a vendor:**
the open-source, CI-agnostic SLSA verification path has been retired in favour of **a platform feature of
a single vendor.** `gh attestation` is genuinely good — but it is GitHub's. An estate on GitLab,
Bitbucket, Jenkins or self-hosted CI has **no drop-in successor named by the project itself**, and this
pass searched for a GitLab equivalent and **did not find one** (see "Gaps measured" below). For those
clients the remaining permissive path is `cosign` + `in-toto`/`witness` + `rekor` assembled by hand —
which is studio work, not a product purchase.

**One number puts this layer in proportion before anyone quotes a budget.** The reference SLSA
verifier has **352 stars**; the generator has **610**. `trivy`, in the same supply-chain family, has
**39,670**. The provenance *primitives* an auditor will ask about are two orders of magnitude less
adopted than the scanner a client has probably already installed — which is precisely why this is
delivery work rather than a procurement line, and why **"we already run Trivy" is not an answer to
"can you prove this model is the one you approved".**

### Measured in this environment: "offline verification" has an online bootstrap

`gh` 2.89.0 is present here and exposes `gh attestation verify`, `download` and `trusted-root`. The
documented air-gap story is: fetch `trusted_root.jsonl` once, then verify offline with
`--custom-trusted-root`. **Run in this session's restricted network, the fetch fails closed:**

```
$ gh attestation trusted-root
Failed to verify the TUF repository: failed to create TUF client: failed to load metadata:
tuf refresh failed: Get "https://tuf-repo-cdn.sigstore.dev/14.root.json": Forbidden
exit=1, 0 bytes written
```

**So the trusted root cannot be *obtained* offline — only *used* offline once obtained.** For an
air-gapped or egress-filtered estate this is a concrete, costed prerequisite, not a footnote:
`tuf-repo-cdn.sigstore.dev` must be reachable from *some* permitted host at least once, the resulting
root must be pinned and shipped inward as a controlled artefact, and its refresh must be owned by
someone. Verification **fails closed**, which is the correct behaviour and also means a forgotten root
refresh is an outage. This was measured, not cited.

### MCP server provenance — the registry layer, and what it does and does not prove

The "Agent skill supply chain" section above covers *scanning* a server. This covers **establishing who
published it.**

| Repo | Licence | ★ | Last commit | What it establishes |
|---|---|---|---|---|
| [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) | **Mixed — see below** (badge says `NOASSERTION`) | 7,496 | 2026-11-24 | The community registry, run by a Registry Working Group. **It validates namespace ownership at publish time: GitHub OAuth, GitHub OIDC, DNS verification and HTTP verification.** DNS verification proving control of a domain and its subdomains is the real provenance primitive here — it is the difference between "a server called `acme-crm`" and "a server published by whoever controls `acme.com`". **Still a preview release, not GA** — its own page says so, with an API freeze at v0.1 pending v1. |
| [stacklok/toolhive](https://github.com/stacklok/toolhive) | Apache-2.0 | 2,355 | 2026-11-23 | Runs and manages MCP servers as an enterprise platform — the enforcement point that can refuse an unverified server. See `verticals/solutions.md`. |
| [agentic-community/mcp-gateway-registry](https://github.com/agentic-community/mcp-gateway-registry) | Apache-2.0 | 1,057 | 2026-11-24 | Gateway **and** registry with OAuth, and **security scanning at registration** — unsafe servers, agents and skills are held for review. AWS-oriented deployment (EKS/ECS/EC2, Bedrock). This is the shape to copy: admission control at registration, not at runtime. |
| [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) | Apache-2.0 | 1,125 | 2026-11-23 (push); `main` commit 2026-11-19 | **The locally-runnable alternative to `snyk/agent-scan`, and that is why it matters.** Per its README the Cisco AI Defense API key is needed **only for the API analyzer**; YARA, readiness, prompt-defense, static-JSON and vulnerable-package scans need **no key at all**, and the LLM analyzer accepts a **local endpoint such as Ollama** with a placeholder key. For the sovereignty-constrained client that cannot use a metered cloud scanner, this is the candidate — test it, do not assume it. |

**The licence on the MCP registry is not a single SPDX identifier, and this is a new licence class for
this KB.** Byte-read from its `LICENSE`:

> *"The MCP project is undergoing a licensing transition from the MIT License to the Apache License,
> Version 2.0… Contributions made by authors who originally licensed their work under the MIT License
> and who have not yet granted explicit permission to relicense **remain licensed under the MIT
> License**. No rights beyond those granted by the applicable original license are conveyed."*

So the repository is a **per-contribution mixture of MIT and Apache-2.0**, mid-migration. Both are
permissive and Globant can build on either, so this is *not* a blocker — but **"modelcontextprotocol/registry
is Apache-2.0" is a false statement**, and so is "it is MIT". The transition is also **partial across the
org**: the same notice is on `modelcontextprotocol/modelcontextprotocol` and `modelcontextprotocol/servers`,
while [`modelcontextprotocol/python-sdk`](https://github.com/modelcontextprotocol/python-sdk) is **still plain
MIT**. Record the licence per repository and per date, never per organisation.

### Traps found this pass

1. **Archived yesterday, recommended today.** [NimbleBrainInc/mpak](https://github.com/NimbleBrainInc/mpak)
   (Apache-2.0, 14 ★) — an MCP package registry with bundle signing, GitHub-OIDC provenance and an
   **L1–L4 trust-score ladder** topping out at "Attested" — was **archived by its owner on 2026-11-23**,
   *the day before this pass*, with `registry.mpak.dev` to be shut down and servers moved to a
   vendor catalogue. A search engine offered it to this pass as a live finding. **This is the eighth
   archived-but-recommended project in nine passes, and the freshest possible demonstration of why
   every row in this KB is verified on the day it is written.** Structurally it was a real project —
   163 commits, monorepo, Helm chart, CI — and 14 stars. Adoption, not quality, is what killed it.
2. **Cross-ecosystem name collision in security tooling.** `uvx mcp-scan` and `npx mcp-scan` are
   different vendors' software. Full evidence in `agents/top.md`.
3. **A default branch that is somebody's patch branch.** `slsa-verifier`'s `HEAD` → `Hayden-IO-patch-1`.
   For a tool whose purpose is verifying provenance, clone-time ambiguity is the wrong failure to have.
   Always `git clone --branch main` for this repo, or install the released binary.
4. **`develop`, not `main`.** `in-toto/in-toto` defaults to `develop`. A licence or source read against
   `main` is reading a branch the project does not treat as current.
5. **Idle-but-shiny.** `bomctl` (14 months), `mcpshield/mcpshield` (MIT, last commit 2026-02-18, 9 months)
   both present well and are not maintained at the cadence this layer needs.

### Method notes — two new ways to be wrong, and one new instrument

- **Check maintenance status in *both* directions.** Passes 3–8 learned "the repo page knows better than
  the docs" from seven archived projects whose READMEs were silent. SLSA is the inverse: **repo page
  says alive, README says unmaintained.** Neither source dominates. Read both, every time.
- **A permissive licence does not imply a runnable tool.** `snyk/agent-scan` is Apache-2.0 and cannot
  scan without a vendor token and a network call; `cisco-ai-defense/mcp-scanner` is Apache-2.0 and most
  of it runs with no key. **Licence describes redistribution rights; it says nothing about whether the
  capability is local.** This is the same shape as the seventh pass's Onyx `ee/` finding and the sixth
  pass's gated-feature findings — now stated as a general rule.
- **New instrument, reusable by the whole fleet.** `api.github.com` is 403 here and `github.com`/Atom
  feeds are proxy-blocked to `curl`, but three channels work and together replace the API:
  (1) `git ls-remote --symref <url> HEAD` → existence, HEAD sha **and the real default branch**;
  (2) `raw.githubusercontent.com/<repo>/<branch>/LICENSE` → licence **bytes**;
  (3) `git clone --bare --depth 1 --filter=blob:none` then `git log -1 --format=%cI` → authoritative
  last-commit date. **Stars, `archived` and the SPDX badge come from `gh api search/repositories`,
  which works even though `gh api repos/<owner>/<repo>` and `api.github.com` are both 403** — that is
  the channel that caught `mpak`. `git ls-remote --tags` gives the release ladder, which is what
  distinguishes "idle" from "stable and released".
- **`pushed_at` and "last commit on the default branch" are different measurements, and the gap is
  information.** `bomctl` last pushed 2025-11-20 but its `main` has not moved since 2025-09-10;
  `in-toto/witness` shows a 2026-11-23 push over a `main` whose last commit is 2026-09-21. Quote which
  one you mean, because "pushed yesterday" over a frozen default branch is how an idle project looks alive.

### Gaps measured this pass — stated, not left silent

- **No GitLab/non-GitHub provenance successor located.** Searched for a GitLab equivalent to GitHub
  artifact attestations and for non-GitHub offline verification paths; results returned `gh`-specific
  material and third-party *offline verifiers of GitHub attestations*
  ([combinatrix-ai/attestation-verify](https://github.com/combinatrix-ai/attestation-verify),
  [torstei/apt-attest](https://github.com/torstei/apt-attest) — **existence confirmed by `git ls-remote`
  on 2026-11-24; licences not byte-read, maintenance and quality not assessed. Leads to evaluate, not
  recommendations**, and note that both verify *GitHub's* attestations rather than replacing them). **Recorded as an open gap, not as an absence of need** — it is
  the single largest unserved requirement in this layer.
- **No dedicated open-source MCP *signing* tool located.** The registry proves *namespace ownership*;
  nothing located signs the server artefact itself. A 2026 systematisation-of-knowledge paper argues
  the need exists. `cosign` on the server's container image is the available substitute and is what
  Receta 18 uses.
- **LATAM-origin repositories in this layer: zero, measured.** See `intel/market.md`.

---

## The containment boundary — what the agent may *reach*, and what *stops* it (added tenth pass, 2026-11-24)

> **This layer was measurably empty before this pass.** `cilium`, `istio`, `linkerd`, `kyverno`,
> `gatekeeper`, `falco`, `tetragon`, `gVisor`, `Firecracker`, `Kata`, `eBPF`, `mTLS`,
> `NetworkPolicy`, `service mesh`, `Agent Sandbox` and `Prempti` all scored **zero hits across all
> nine files**. `egress` scored eight hits, every one of them prose — the word was used as an
> *adjective describing this session's own proxy* ("egress-restricted estate"), never as a control
> anyone builds. The KB could say an estate was egress-restricted; it could not say with what.
>
> **Verified 2026-11-24** by four channels: existence and real default branch via
> `git ls-remote --symref`; licence **byte-read** from each `LICENSE` over
> `raw.githubusercontent.com`; stars, SPDX, `archived` and last-push via
> `gh api -X GET search/repositories -f q=repo:<owner>/<name>`; and README claims read from
> `raw.githubusercontent.com` rather than from the repo page. `api.github.com/repos/<o>/<r>` is
> **403** in this session for every repository not attached to it, and `github.com` HTML is **403**
> to `curl` while readable to the fetch tool — so the four channels are not redundancy, they are
> the only complete path.

### Why this is a separate layer and not a restatement of the sandbox entries already held

This KB already held **agent sandbox products** — `e2b-dev/e2b`, `daytonaio/daytona`,
`opensandbox-group/opensandbox`, `nvidia/openshell`. What it did not hold is the **isolation
primitive underneath them** or the **network control beside them**. That distinction is the whole
finding of this pass, and it is stated most plainly by the people who build the primitives:

| Source | Statement | What it rules out |
|---|---|---|
| [falcosecurity/prempti](https://github.com/falcosecurity/prempti) README | It is *"not a sandbox, OS-level security, or a substitute for least-privilege environments"*, and it covers *"the commands the agent requests, not the side effects those commands produce at runtime"* | Hook-level interception alone |
| Vercel's gVisor-vs-microVM comparison | Neither gVisor nor a microVM *"automatically denies outbound network access or enforces business permissions"* | Kernel isolation alone |
| Cloud Security Alliance review (Oct 2026) of a July 2026 incident | *No sandbox was technically broken*; an agent **wrote a file that a trusted, unsandboxed component later executed** | Both of the above, together |

**Containment is therefore four controls, not one:** intercept the request, isolate the kernel,
restrict the egress, detect at runtime. **No single project below provides all four.** One repo
attempts all four and it has 46 stars (`Azure/kars`, last row of the third table). That asymmetry —
a complete architecture at 46 stars, incomplete ones at 25,000 — is this pass's commercial finding
and is written up as trend 23 in `intel/trends.md`.

### Sandbox orchestration and the isolation primitives underneath it

| Repo | Licence | ★ | Last push | What it is, and the property that matters |
|---|---|---|---|---|
| [kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) | Apache-2.0 | 4,703 | 2026-11-23 | **Kubernetes SIG Apps subproject — the emerging standard.** Its README states the scope exactly: *"Agent Sandbox is a sandbox orchestrator. It delegates low-level container isolation to secure 'Sandbox Runtimes' (like gVisor or Kata Containers) by managing Pods configured to use these runtimes (via `RuntimeClass`)."* CRDs `Sandbox`/`SandboxTemplate`/`SandboxClaim`/`SandboxWarmPool` on `agents.x-k8s.io/v1beta1`. **Past 1.0** — its README pins `v1.0.2` as the recommended production/GitOps version. Needs the Gateway API v1.5.0 CRD bundle for gateway-based client connections |
| [gvisor/gvisor](https://github.com/gvisor/gvisor) | Apache-2.0 (byte-read; LICENSE is 14,111 B — Apache plus appendices) | ~20.1k (page figure; see caveat) | — | **"Application Kernel for Containers."** A userspace kernel that intercepts syscalls; needs **no hardware virtualisation on the host**, which is what makes it the default choice on nodes you do not control. Trade-off is syscall-compatibility coverage |
| [firecracker-microvm/firecracker](https://github.com/firecracker-microvm/firecracker) | Apache-2.0 | 38,192 | 2026-11-23 | **"Secure and fast microVMs."** Each sandbox gets its **own guest kernel** — the stronger boundary, and the right answer when the agent's toolchain changes under you |
| [kata-containers/kata-containers](https://github.com/kata-containers/kata-containers) | Apache-2.0 | 9,208 | 2026-11-24 | Lightweight VMs that behave like containers; the other `RuntimeClass` target Agent Sandbox names. Pairs with confidential-computing hardware where the client requires it (`Azure/kars` uses Kata with AMD SEV-SNP as an option) |
| [dagger/container-use](https://github.com/dagger/container-use) | Apache-2.0 | 4,105 | 2026-11-14 | An MCP server **and** CLI (`cu`) that gives each coding agent a fresh container **on its own git branch**, logs its commands, and lets a human `git checkout` the agent's work to review it. Carries an **Experimental** badge and says it is *"in early development"* |

> **gvisor — la advertencia RETIRADA en el pase 57, con su causa.** Esta nota decía que
> `q=repo:google/gvisor` devolvía **HTTP 422** y que por eso la cifra de estrellas era de página y no
> de API. **El 422 era correcto y la inferencia no:** el repo se mudó a
> [`gvisor/gvisor`](https://github.com/gvisor/gvisor), y bajo el nombre canónico la API responde
> limpiamente — **20.342 ★, Apache-2.0, medido 2026-12-18**. La cifra ya **no** es de página.
> Treat the star count as approximate; treat the licence as solid.

### Network containment — the control the isolation primitives explicitly do not provide

| Repo | Licence | ★ | Last push | What it is, and the property that matters |
|---|---|---|---|---|
| [cilium/cilium](https://github.com/cilium/cilium) | **Split: Apache-2.0 user space; BPF templates dual GPL-2.0-only / BSD-2-Clause "at your option"** — see the licence note below | 25,896 | 2026-11-24 | **CNCF Graduated.** eBPF networking, security and observability. For this layer the feature that matters is the **egress gateway**: outbound traffic is steered through a designated gateway node, which is what produces a **fixed, allowlistable exit IP** for an agent workload. Identity-based policy, so rules survive pod IP churn |
| [cilium/tetragon](https://github.com/cilium/tetragon) | Apache-2.0 | 5,206 | 2026-11-24 | *"eBPF-based Security Observability and **Runtime Enforcement**"* — the enforcement half is the point: it can act on a security-significant event, not only record it. Same split-licence shape as Cilium (BSD-2-Clause/GPL badges on the BPF code) |
| [istio/istio](https://github.com/istio/istio) | Apache-2.0 | 38,533 | 2026-11-24 | Service mesh; supplies **workload-identity-based mTLS** between agent and tool. **Ambient mode** (`ztunnel`, Rust) gives this **without a sidecar per pod**, which is what makes it affordable on a warm pool of short-lived sandboxes |
| [linkerd/linkerd2](https://github.com/linkerd/linkerd2) | Apache-2.0 | 11,544 | 2026-11-24 | *"Ultralight, security-first service mesh."* The smaller-footprint alternative where Istio's surface is more than the engagement needs |
| [envoyproxy/gateway](https://github.com/envoyproxy/gateway) | Apache-2.0 | 3,162 | 2026-11-24 | Manages Envoy as a Gateway-API application gateway — the generic enforcement point the KB's AI-gateway row already assumed but never named |
| [mitmproxy/mitmproxy](https://github.com/mitmproxy/mitmproxy) | MIT | 47,161 | 2026-11-23 | *"Interactive TLS-capable intercepting HTTP proxy."* Not a production control — the **lab instrument**. It is how you answer "what does this agent actually send, and to where" **before** you write the allowlist that the other five rows enforce |

> **Licence note — a ninth licence class, and the first one that is split by *component* rather than
> by time, version or revenue.** Cilium's GitHub badge says `Apache-2.0` and the badge is correct;
> it is also incomplete. The repository's own `README.rst` says, byte-read on 2026-11-24:
> *"The Cilium user space components are licensed under the Apache License, Version 2.0. The BPF code
> templates are dual-licensed under the General Public License, Version 2.0 (only) and the 2-Clause
> BSD License (you can use the terms of either license, at your option)."* `bpf/COPYING` returns 200;
> top-level `LICENSE.BSD-2-Clause` returns 404, because the files live under `bpf/`.
> **This resolves in Globant's favour** — the *"at your option"* clause means the BSD-2-Clause branch
> may be taken, so nothing GPL need enter a client deliverable. But the resolution has to be
> *performed and documented*, because the artefact you ship is not licensed by the badge on the page
> that describes the repository. Record the elected option in the client's SBOM.

### Runtime detection, admission control, and the one component that sits inside the agent's loop

| Repo | Licence | ★ | Last push | What it is, and the property that matters |
|---|---|---|---|---|
| [falcosecurity/falco](https://github.com/falcosecurity/falco) | Apache-2.0 | 9,609 | 2026-11-23 | **CNCF Graduated.** *"Cloud Native Runtime Security"* — the syscall-level detection engine, and the base the next row extends |
| [falcosecurity/prempti](https://github.com/falcosecurity/prempti) | Apache-2.0 | **234** | **2026-09-21** | **The only verified repo in this pass that runs *inside* the agent's decision loop.** Falco-powered policy and visibility for AI **coding agents**: it registers on the agent's **hook API**, so a hook fires *before* each tool call, passes the event over a Unix socket to an embedded broker in a Falco plugin, and returns **allow / deny / ask**. Default mode is `guardrails` (verdicts enforced); `monitor` mode only logs. Supports **Claude Code** (Linux/macOS/Windows) and **Codex** (experimental, Linux only). **Two caveats to quote, both from its own README: "Experimental Preview", and last push 2026-09-21 — roughly two months idle at the date of this pass.** Treat as a pattern to implement, not a dependency to ship |
| [kyverno/kyverno](https://github.com/kyverno/kyverno) | Apache-2.0 | 8,375 | 2026-11-24 | *"Unified Policy as Code."* The admission gate: it is where "no sandbox pod may run without a `RuntimeClass` and a default-deny egress policy" becomes **mechanically unskippable** rather than a runbook step. **CNCF Incubating** — see the correction below |
| [open-policy-agent/gatekeeper](https://github.com/open-policy-agent/gatekeeper) | Apache-2.0 | 4,302 | 2026-11-21 | The OPA-family admission controller. This KB has held `open-policy-agent/opa` since early passes **as a policy engine** and never once named the component that applies it at admission — so OPA is now, like `complyctl`, one component doing two jobs |
| [aquasecurity/tracee](https://github.com/aquasecurity/tracee) | Apache-2.0 | 4,683 | 2026-11-01 | *"Linux Runtime Security and Forensics using eBPF."* The forensics angle is the one that matters after an incident, when the question is what the agent did, not what policy said it could do |

> **Correction, resolved against the primary source.** A 2026 comparison blog states that Kyverno
> **graduated** within CNCF in March 2026; another lists it as **Incubating**. Kyverno's **own README**
> says *"Cloud Native Computing Foundation (CNCF) Incubating project"*. **The repository wins.**
> Falco's and Cilium's READMEs both carry *graduated* badges, so the distinction is real and not an
> artefact of inconsistent self-description. This matters commercially only because CNCF maturity is
> quoted in procurement documents — quote it from the README, not from a roundup.

### Reference architectures — repos that compose the four controls instead of supplying one

| Repo | Licence | ★ | Last push | What it is, and the property that matters |
|---|---|---|---|---|
| [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit) | MIT | 6,600 | 2026-11-23 | *"Policy enforcement, zero-trust identity, execution sandboxing, and reliability engineering for autonomous AI agents."* Ships a policy engine, a trust/identity layer, a **privilege-ring execution runtime**, SRE primitives (kill switches, SLOs), an MCP security gateway, shadow-AI discovery and an "Agent Mesh". Publishes to PyPI, npm, NuGet **and** crates.io. Claims full **OWASP Agentic Top 10** coverage — a claim worth testing rather than repeating |
| [agentgateway/agentgateway](https://github.com/agentgateway/agentgateway) | Apache-2.0 | 6,394 | 2026-11-24 | *"Next Generation Agentic Proxy for AI Agents and MCP servers"* — LLM gateway, MCP gateway, A2A gateway, inference routing, guardrails, auth/RBAC in one proxy. **A Linux Foundation project**, per its own page: this is the fifth independent confirmation of trend 5 (protocol surfaces moving from vendor control to foundation governance) and the first in the *enforcement* plane rather than the spec plane |
| [Azure/kars](https://github.com/Azure/kars) | MIT | **46** | 2026-11-24 | **"Agent Reference Stack for Kubernetes" — the most complete verified architecture for this layer, and the smallest.** It is the only repo found that implements all four controls: **hardened per-agent sandboxes** (agent UID 1000, router UID 1001, NetworkPolicy, seccomp; Kata + AMD SEV-SNP optional on AKS), **governed egress** (L7 allowlist/blocklist in an inference router, plus an `egress-guard` **iptables init container as a safety net**), **tool governance** (a `ToolPolicy` CRD for per-tool gates and an MCP gateway with per-tool allowlists) and **audit** (every router decision written to a **SHA-256 hash-chained** log). Composes components this KB already holds: **OpenClaw** and **Hermes** are 2 of its 8 supported agent runtimes, alongside OpenAI Agents SDK, Microsoft Agent Framework, LangGraph, Claude Agent SDK and Pydantic-AI; signing is **sigstore/cosign**. **Read the two disqualifiers in the same breath: its README says "Not an officially supported Microsoft product", an "open-source reference implementation" with no SLA, and its CRDs are at `v1alpha1`.** It says it *aims to align* with `kubernetes-sigs/agent-sandbox` and `agentgateway` and that **no formal integration exists yet** |

### Where this layer sits relative to what the KB already held

The containment layer does not replace anything in this file; it closes a circuit between four
sections that were previously unconnected.

- The **AI gateway** section (`litellm`, `bifrost`, `portkey`, `kong`, `helicone`) was already the
  place where an agent's model traffic is inspected. It was never stated that a gateway is only an
  enforcement point **if the sandbox cannot route around it**. Cilium's egress gateway, or kars's
  `egress-guard` iptables container, is what makes the AI gateway non-optional.
- The **entitlement boundary** (pass 7: OpenFGA, SpiceDB, Casbin, Keto) decides what a *user* may
  see. Containment decides what the *process* may reach. A correct OpenFGA model and an open egress
  path is still an exfiltration route, because the agent need not read a document it is forbidden
  to read if it can post the one it is allowed to read to an arbitrary host.
- The **write boundary** (pass 8: Camel, Dapr, Conductor) carries the agent's action into the system
  of record. Admission control (Kyverno/Gatekeeper) is what stops a workload reaching that channel
  without the controls attached.
- The **provenance boundary** (pass 9: cosign, in-toto, syft, OSCAL) proves what the agent is made
  of. Containment is the layer that makes provenance load-bearing: a signed image with unrestricted
  egress is a verified component doing unverifiable things.

### Gaps measured this pass — stated, not left silent

- **No agent-specific egress-inspection project located.** Every egress control found is a
  *generic* network control (Cilium, iptables, mesh) or a *generic* intercepting proxy (mitmproxy).
  The agent-aware inspection happens one layer up, in the AI/MCP gateway, which means **destination
  control and payload control are enforced by two different components with two different policy
  languages**. Nothing located unifies them. This is the clearest build-vs-buy gap in the layer.
- **`litsandbox` (Lightning AI) could not be verified.** Named by an InfoQ piece as an Agent Sandbox
  alternative; `git ls-remote` found **no repository** at `Lightning-AI/litsandbox` or
  `lightning-ai/litsandbox`. **Recorded as an unverified lead, deliberately not written as a finding.**
- **Red Hat is reported to publish a downstream build of `kubernetes-sigs/agent-sandbox`**
  (developers.redhat.com, July 2026). **Secondary-sourced** — the article was surfaced by search but
  the host could not be fetched in this session. Worth confirming for any OpenShift engagement,
  because a supported downstream build changes the support conversation entirely.
- **Agent Sandbox's network defaults are secondary-sourced and could not be confirmed.** A SIG Apps
  announcement is reported to say that from v0.4.3 sandboxes **default to strict network isolation,
  blocking internal cluster IPs and node metadata endpoints unless explicitly managed in the
  `SandboxTemplate`**. If true this is the single most important default in the layer — the node
  metadata endpoint is how a sandboxed process reaches cloud credentials. **It is not in the README
  that was byte-read**, and the two hosts that would settle it — `kubernetes.io` and
  `agent-sandbox.sigs.k8s.io` — **do not resolve in this session's network policy**. Verify against
  the `SandboxTemplate` CRD before quoting it to a client.
- **CNCF status of Agent Sandbox: not yet a CNCF project.** Google's announcement describes
  *"building Agent Sandbox as a CNCF project"* — future tense. It is a Kubernetes SIG Apps
  subproject today. Do not call it CNCF in a deliverable.
- **LATAM-origin repositories in this layer: zero, measured** with a Spanish-language instrument.
  See `intel/market.md`.

## The forge boundary — the inventory was measured with one instrument (added eleventh pass, 2026-11-24)

**This section is different from every other one in this file.** The ten passes before it each
added a *layer* of the agent stack. This one adds nothing to the stack: it reports what happened
when the KB was pointed at **itself** and asked how it knows what it knows. The answer changed
what goes in the tables, so it belongs here rather than only in `intel/trends.md`.

### The measurement, in one line, and it is reproducible

```
grep -roh 'github\.com/[A-Za-z0-9_.-]\+/[A-Za-z0-9_.-]\+' --include='*.md' . | sort -u | wc -l
→ 314
for f in gitlab.com sourceforge.net codeberg.org bitbucket.org git.sr.ht gitee.com huggingface.co; do
  grep -roh "$f" --include='*.md' . | wc -l; done
→ 0 0 0 0 0 0 0
```

**314 distinct repository addresses, every one of them on GitHub.** Not 314 of 320 — 314 of 314.
Before this pass the KB had never cited a repository that was not on github.com.

This is worth stating precisely because the obvious reading is wrong. It is **not** evidence that
nothing relevant exists elsewhere, and it is **not** simply a research failure to be fixed by
searching harder. It is both, in measurable proportions, and the proportions are the finding.

### Why the zero has two causes, and only one of them is fixable in a pass

Nine non-GitHub forges were probed directly from this session. **Eight refuse at the network
layer, before any question about content can be asked:**

| Forge | What it hosts that would matter here | Probe result, 2026-11-24 |
|---|---|---|
| `gitlab.com` | GitLab CE itself, Mayan EDMS, Flectra, GitLab's own AI work | **Reachable** — API `200`, unauthenticated |
| `codeberg.org` | Forgejo and the Gitea-fork ecosystem | `curl (56) CONNECT tunnel failed, response 403` |
| `foss.heptapod.net` | **Tryton** — a full ERP, canonical home | `CONNECT tunnel failed, 403` |
| `gitlab.opencode.de` | **openCoDE** — the German public-sector forge | `CONNECT tunnel failed, 403` |
| `git.openldap.org` | OpenLDAP — the directory under much of the estate | `CONNECT tunnel failed, 403` |
| `pagure.io` | Fedora/RHEL-adjacent enterprise tooling | `CONNECT tunnel failed, 403` |
| `gitee.com` | the dominant **APAC** forge | `CONNECT tunnel failed, 403` |
| `atomgit.com` | OpenAtom-hosted Chinese projects | `CONNECT tunnel failed, 403` |
| `invent.kde.org`, `salsa.debian.org` | upstream packaging of estate components | `CONNECT tunnel failed, 403` |

So the honest statement about eight of nine forges is **"not measured"**, not **"empty"** — and
the distinction is the whole point. `403 CONNECT` is the *instrument* failing, not the subject.
A future pass with a wider network policy may find material there; a future pass that greps, sees
zero and concludes "nothing exists" will publish a false finding. **Record the probe result next
to the grep result, always.**

The one forge that is reachable was then searched properly, and it was not empty. Everything
below was absent from all 8,355 lines of this KB before this pass.

### What is actually on the one reachable alternative forge — enterprise platforms

All rows verified 2026-11-24 via `GET https://gitlab.com/api/v4/projects/<url-encoded-path>?license=true`,
which returns licence, **default branch**, stars and last activity in a single call.

| Platform | Repo | Real licence | Stars | Default branch | Last activity | Why it matters here |
|---|---|---|---|---|---|---|
| **Mayan EDMS** | [mayan-edms/mayan-edms](https://gitlab.com/mayan-edms/mayan-edms) | **GPL-2.0-only** — byte-read from `LICENSE`; the API reported `other` | **683** | `master` | **2026-11-24** | *"Advanced enterprise Free Open Source DMS (document management system)."* The most-starred enterprise platform found off GitHub, and **active the day it was found.** Compare the Document/records section of `verticals/solutions.md`, which held Paperless-ngx, Documenso and GLPI and nothing from this forge. |
| **GitLab CE** | [gitlab-org/gitlab](https://gitlab.com/gitlab-org/gitlab) | **MIT** (API `mit`) | **6,209** | `master` | 2026-11-24 | The forge a large share of enterprise clients already self-host, and its community edition is **permissive**. Relevant as a *platform the agent plugs into*, in the same sense as Odoo. |
| **Flectra** | [flectra-hq/flectra](https://gitlab.com/flectra-hq/flectra) | GPL-3.0 | 252 | **`3.0`** | **2026-07-15** — ~4 months idle | *"Open Source ERP and CRM system built using python and postgresql."* An Odoo-lineage suite. Note the idleness **and** the non-standard default branch before quoting it. |
| **Dokos** | [dokos/dokos](https://gitlab.com/dokos/dokos) | GPL-3.0-or-later | 39 | **`develop`** | 2026-11-24 | *"based on ERPNext, powered by the Dodock/Frappe low-code framework."* A **French** ERPNext derivative, actively developed. The EMEA-localised sibling of the APAC-origin ERPNext this KB already holds. |

**The default-branch column is not decoration.** Of the GitLab projects verified this pass the
default branch was `master` four times, `main` seven times, `develop` once and **`3.0`** once. The
blind `main` → `master` → `develop` iteration this KB has used when GitHub's API was out of scope
would have failed outright on Flectra. GitLab returns the branch in the same call as the licence;
use it.

### What is on that forge in the agent layer — six permissive rows, and two refusals

| Repo | Licence | Stars | Last activity | What it is |
|---|---|---|---|---|
| [fforster/gitlab-mcp](https://gitlab.com/fforster/gitlab-mcp) | **MIT** | **85** | 2026-11-24 | *"A Model Context Protocol (MCP) server for GitLab."* The most-starred permissive MCP component found off GitHub. |
| [nagyv/gitlab-opencode](https://gitlab.com/nagyv/gitlab-opencode) | **MIT** | 59 | 2026-09-17 | *"Run any LLM model with a controlled environment in GitLab CI."* Runs a single LLM call with **custom tool permissions** inside CI — containment (pass 10) applied to the pipeline rather than to a pod. |
| [lx-industries/rmcp-openapi](https://gitlab.com/lx-industries/rmcp-openapi) | **MIT** | 13 | 2026-11-24 | Exposes **OpenAPI endpoints as MCP tools** on the official Rust MCP SDK. The Rust counterpart to the `camel-ai-tool` route-as-tool mechanism recorded in the eighth pass. |
| [lx-industries/rmcp-actix-web](https://gitlab.com/lx-industries/rmcp-actix-web) | **MIT** | 6 | 2026-11-23 | An `actix-web` backend for the same official Rust SDK. Pairs with the row above. |
| [lx-industries/openblob](https://gitlab.com/lx-industries/openblob) | **MIT** | 4 | 2026-11-24 | *"Distributed agentic workloads, no one in charge, everything under control."* Early, but it is a genuine agentic-execution project and it is permissive. |
| [gitlab-org/ai-engineering/agent-foundations/agentic-productivity](https://gitlab.com/gitlab-org/ai-engineering/agent-foundations/agentic-productivity) | **MIT** | 6 | 2026-10-01 | GitLab's own engineering org publishing *"agentic configs, skills, agents and workflows"* under MIT. Low stars, institutional origin — read it for the configs, not the code. |

**Two refusals, stated so nobody re-finds them and assumes they were missed:**

- **[gitlab-org/ai/lazy-mcp](https://gitlab.com/gitlab-org/ai/lazy-mcp)** — 20 stars, pushed
  2026-11-08, **no licence file anywhere in the repository root** (verified by listing the tree,
  not by trusting the API's empty licence field). GitLab Inc.'s own MCP project is therefore
  **not proposable**: no licence is not a permissive licence. Same verdict, same reason, as the
  LATAM energy project excluded in that KB's seventh pass.
- **[gitlab-org/orbit/knowledge-graph](https://gitlab.com/gitlab-org/orbit/knowledge-graph)** —
  see immediately below. It is the most interesting thing found this pass and it cannot be built on.

### The find of the pass, and it is a warning: GitLab Orbit

| Property | Value, verified 2026-11-24 |
|---|---|
| Repo | [gitlab-org/orbit/knowledge-graph](https://gitlab.com/gitlab-org/orbit/knowledge-graph) |
| Self-description | **"Software lifecycle context graph for AI agents"** |
| Licence reported by the API | `other` |
| **Licence actually in the repo** | **The GitLab Enterprise Edition (EE) licence** — byte-read from `LICENSE.md` |
| Stars / activity | 58 / **2026-11-24** — pushed the day it was found |
| Maturity | `version 1.9.1`, its own Helm charts, a published release badge |
| Shape | Rust (`Cargo.toml`) + npm workspaces, and `AGENTS.md`, `CONTEXT.md`, `skills/`, `.claude/`, `.opencode/`, `.agents/` in the root — **agent-native tooling, not a library** |

The EE licence text is unambiguous: the software *"may only be used in production, if you (and any
entity that you represent) have agreed to, and are in compliance with, the GitLab Subscription
Terms of Service … and otherwise have a valid GitLab Enterprise Edition subscription for the
correct number of user seats."*

**Three things follow, and all three are commercial rather than technical.**

1. **It is source-available, not open source.** `package.json` even carries `"private": true`.
   A client who finds it, reads "GitLab" and "knowledge graph for AI agents", and assumes the
   licence follows GitLab CE's **MIT**, is wrong — within the *same* `gitlab-org` namespace one
   project is MIT and this one requires paid seats. **The namespace is not the licence.**
2. **The community fork does not rescue it.** The README links a community fork at
   `gitlab-community/gitlab-org/orbit/knowledge-graph`. A fork of EE-licensed code carries the EE
   licence; the fork changes who can contribute, not what you may deploy.
3. **The permissive answer to the same problem is already in this KB, on the other forge.** Orbit
   is a context graph for agents. `verticals/solutions.md` holds **OpenMetadata, DataHub, Unity
   Catalog and OpenLineage — all Apache-2.0**. So the sentence for an engagement lead is:
   *the proprietary option is the one with the best marketing line, and the four permissive options
   are the ones the client can own.*

### The air-gap reference implementation — MIT, and it deploys a payload that is not

This is the single most directly reusable thing found this pass, and it extends the ninth pass's
air-gap work package from a described pattern into a **runnable, pinned bill of materials**.

| Property | Value, verified 2026-11-24 |
|---|---|
| Repo | [gitlab-com/public-sector/offline-lab](https://gitlab.com/gitlab-com/public-sector/offline-lab) |
| Licence | **MIT** (`LICENSE` present in root) |
| Stars | **4** |
| Last activity | **2026-11-24** |
| Owner | GitLab's **Public Sector** group — institutional origin, not a hobby repo |

Its own hero line: *"deploy and prove GitLab, Duo Agent Platform and Orbit in an offline
environment."* The request path it builds is **GitLab → AI Gateway → LiteLLM → AWS Bedrock**, with
Alloy shipping logs to Loki and Grafana. LiteLLM is already held in this KB; here it appears in a
stated reference topology rather than as a component.

**Four facts from its air-gapped runbook that are worth more than the repository itself:**

1. **It owns "the canonical list of external dependencies you must mirror internally."** That list
   is the deliverable an air-gapped engagement actually needs, and almost nobody writes it down.
2. **Every image is pinned by tag *and digest*** in `ansible/group_vars/all/versions.yml`, with the
   rule stated plainly: *"an air-gapped mirror plus a moving tag cannot be reproduced."* This is the
   ninth pass's provenance boundary expressed as an operational constraint — pinning by digest is
   the same primitive, reached from the deployment side.
3. **The agentic flows ship inside one image.** The AI Gateway image
   `…/code-suggestions/ai-assist/model-gateway:self-hosted-v<minor>-ee` *"includes the Duo Workflow
   service as a sub-process — mirroring this one image covers agentic flows; there is no separate
   workflow image."* That is a non-obvious deployment fact that changes a mirror plan.
4. **The default topology is not air-gapped.** The README says so: *"the default topology calls a
   hosted model provider; the air-gapped runbook is `docs/runbook/tracks/air-gapped.md`."* Third
   independent confirmation of this KB's standing rule that **"offline" is a separate track with its
   own bootstrap**, never a default.

**And the licence split that decides how to use it.** The IaC is MIT. What it deploys —
the **AI Gateway** ([gitlab-org/modelops/applied-ml/code-suggestions/ai-assist](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist),
64★, active 2026-11-24, **GitLab EE licence byte-read from `LICENSE`**) and **Orbit** — is not. So:

> **Take the method, not the payload.** The mirror list, the digest-pinning discipline, the
> internal-CA-on-every-hop posture and the placement of LiteLLM as the model boundary are all MIT
> and all transfer to *any* self-hosted agent platform. Deploying GitLab's own agent stack is a
> licence purchase, and a different conversation. Receta 21 builds the first and avoids the second.

### LATAM — the first non-GitHub LATAM finding in this KB, and a measured zero beside it

Probing the one reachable alternative forge in **Spanish** produced a split result, and the split
is itself the lesson.

| Probe (Spanish) | Result |
|---|---|
| `agente IA`, `empresa gestion`, `nomina` | **Measured zero.** Nothing above 5 stars; top hits are coursework, and `nomina` collides with `nominatim` because the search is accent-insensitive. |
| `facturacion` | **Not a zero** — a live cluster of fiscal-localisation projects |

| Repo | Licence | Stars | Last activity | What it is |
|---|---|---|---|---|
| [dansanti/facturacion_electronica](https://gitlab.com/dansanti/facturacion_electronica) | **GPL-3.0** | 11 | **2026-10-31** | *"Librería para la facturación Electrónica Chilena."* **Chilean** e-invoicing library — the first LATAM-origin, licence-resolved, non-GitHub repository in this KB. |
| [odoocoop/facturacion_electronica](https://gitlab.com/odoocoop/facturacion_electronica) | **Unresolved** — `429` after backoff | 4 | 2026-11-01 | An Odoo-cooperative LATAM localisation. Licence **not claimed**: the lookup rate-limited twice and a rate limit is not a licence verdict. |
| [torresoftware/apidian2020](https://gitlab.com/torresoftware/apidian2020) | **NONE** | 11 | 2026-06-23 | **Colombian DIAN** e-invoicing validation API. No licence file → **not proposable**, recorded so the next pass does not re-find it hopefully. |

**Why this matters more than 11 stars suggests.** `verticals/solutions.md` already argues that
regional fiscal localisation is what makes a suite deployable. The localisation work for Chile and
Colombia is **on a forge this KB had never looked at**, at star counts a GitHub-calibrated filter
would discard, and one of the three is permissively unusable for want of a licence file. The
commercial read: LATAM localisation is a **relicensing and stewardship conversation with named
authors**, not a greenfield build — the same conclusion the energy KB reached about its own LATAM
layer, arrived at independently here.

### The two migration remnants — why ranking a forge by stars misleads

| Repo | Stars | Licence | Last activity | What it actually is |
|---|---|---|---|---|
| [meltano/meltano](https://gitlab.com/meltano/meltano) (GitLab) | **554** | MIT | **2024-09-11** | Its own description: *"[This project was migrated to GitHub]."* Second-most-starred result for `erp`/`rag`-adjacent searches on the whole forge, and **dead for over two years.** This KB already holds Meltano at its live GitHub address. |
| [gitlab-org/duo-workflow/duo-workflow-service](https://gitlab.com/gitlab-org/duo-workflow/duo-workflow-service) | 10 | `other` | 2026-10-23 | Description: *"This project is migrated to …/code-suggestions/ai-assist."* A migration **within** the same forge. |

**The rule:** a star-ranked forge listing surfaces **abandoned mirrors near the top**, because stars
accumulate and never decay. Read `last_activity_at` and the description **before** the star count.
Both remnants above announce their own death in their description field — which is the cheapest
possible check and the one a star-sorted list invites you to skip.

### A category trap specific to this forge, and it explains the zero

Searching `gitlab.com` for **`agent`** returns, in star order: a browser user-agent switcher, a
Kubernetes cluster agent, `fetchmail`, a network-telemetry agent, and a VPN client. On this forge
the word "agent" is still dominated by its **pre-LLM meaning**. The same query on GitHub returns
LLM agents almost exclusively.

This is the forge-side twin of the vocabulary bias this KB has recorded before, and it has a
practical consequence: **a keyword sweep tuned on GitHub under-reports a non-GitHub forge**, which
is part of why the zero persisted for ten passes. What worked here was searching for the
**domain** (`erp`, `crm`, `facturacion`, `mcp`) rather than the **technology** (`agent`, `agentic`,
`langchain`). `mcp` was the one technology term that worked, because it is a new word with no
prior meaning to collide with.

### One repository where the rename happened in the description, not the path

[gitlab-org/cluster-integration/gitlab-agent](https://gitlab.com/gitlab-org/cluster-integration/gitlab-agent)
— **MIT**, 113★, `master`, active 2026-11-24 — is still at the path of the Kubernetes agent, but its
description now reads: *"**GitLab Relay** — host for various GitLab Features such as: Workflow Engine
(AutoFlow / autocore), GitLab CD, Job Router and Runner Controller."*

The ninth pass recorded renames that moved a repository's **owner and path**. This is the variant
that defeats the detector built for those: **the path is stable and the product changed underneath
it.** A link that still resolves, a licence that is still MIT, and a component that is no longer the
thing the KB described. Check the description against your own one-line summary, not just the HTTP
status.

---

## Twelfth pass, 2026-11-24 — the weights layer: licence instruments, model sources and the tools that inspect them

> **Read the column headings before reading the rows.** There is **no star column in this section**
> and that is deliberate: `api.github.com` returned **403 for every repository outside this session's
> scope**, so star counts and last-push dates **could not be measured this pass**. Rather than copy
> numbers from a listicle, each row carries the **licence, the byte-verified evidence for it, and the
> date it was read**. Every row below was fetched from `raw.githubusercontent.com` on **2026-11-24**.
>
> The organising finding is in `intel/trends.md` (trends 27 and 28): **a model's code repository and
> its weights are two different artefacts with two independent licences**, and reading the `LICENSE`
> file — the only thing a scanner reads — gives the wrong answer in both directions.

### A. The licence instruments themselves

| Repo | Licence | Verified evidence (read 2026-11-24) | Why it matters |
|---|---|---|---|
| [OpenMDW/OpenMDW](https://github.com/OpenMDW/OpenMDW) | The OpenMDW-1.1 text itself; repo docs **CC-BY-4.0** | Canonical text at `1.1/LICENSE.OpenMDW-1.1`, **2,619 bytes**. `README.md` 2,846 B. `FAQ.md` is a **171-byte stub** | **The eleventh licence class in this KB and the first written for weights.** One grant covering model + data + docs + code; adds **database and trade-secret** rights Apache-2.0 does not name; **outputs explicitly unrestricted**; no AUP, no user ceiling. Defensive termination reaches **copyright as well as patents**, which is why it is **not OSI-approved and has no SPDX ID** (review still open 2026-08-29). Rights clearance on training data is pushed to the licensee in capitals — permissive, **not an indemnity** |
| [meta-llama/llama-models](https://github.com/meta-llama/llama-models) | Per-model **Llama Community License Agreements** — not OSI open source | Root `LICENSE` is **78 bytes containing only a URL**. `models/llama4/LICENSE` **7,603 B**; llama3_3 **7,909 B**; llama3_2 **7,669 B**; llama3_1 **7,680 B**. `models/llama4/USE_POLICY.md` **5,824 B** | **The source of truth for the licence family most enterprise agents actually run on**, and the reason Llama repos are reported as `NOASSERTION`: a scanner at the root finds a pointer. **The EU multimodal carve-out is in `USE_POLICY.md:71`, not in any `LICENSE`** — `grep -c 'European Union'` returns 0 across all four licence files and 1 in the AUP |
| [spdx/spdx-3-model](https://github.com/spdx/spdx-3-model) | **Community-Spec-1.0** | `model/AI/Classes/AIPackage.md` **1,687 B**, header reads `SPDX-License-Identifier: Community-Spec-1.0` | The **SPDX 3.0 AI profile**, and it is **not** in `spdx/spdx-spec` — a path worth knowing. `AIPackage` subclasses `/Software/Package` with `informationAboutTraining`, `limitation`, `autonomyType`, `energyConsumption`, `hyperparameter`. **Every property is `minCount: 0`** — all optional, so a conformant AI SBOM can be silent about training data. Require the fields contractually |
| [CycloneDX/specification](https://github.com/CycloneDX/specification) | **Apache-2.0** | `LICENSE` **11,341 B**. `schema/bom-1.6.schema.json` **262,666 B**, containing `machine-learning-model`, `modelCard` and `modelParameters` | The **ML-BOM**, confirmed present in the published 1.6 schema by byte-read rather than by blog. The practical counterpart to SPDX's AI profile, and the one most client toolchains can already emit |

### B. Model sources whose licence this pass verified from a reachable primary

| Repo | Licence of the **weights** | Verified evidence (read 2026-11-24) | Posture for an engagement |
|---|---|---|---|
| [langtech-bsc/salamandra](https://github.com/langtech-bsc/salamandra) | **Apache-2.0** | `LICENSE` **11,357 bytes**, plain Apache-2.0 | **EMEA's cleanest sovereign option.** Barcelona Supercomputing Center, multilingual with Iberian-language focus. No AUP layer, no gate, no inheritance problem. The default answer when a European client wants a non-US base model and a licence legal will sign in one reading |
| [allenai/OLMo](https://github.com/allenai/OLMo) · [allenai/OLMo-core](https://github.com/allenai/OLMo-core) | **Apache-2.0** | `LICENSE` **11,359 bytes** in both | **The only family probed this pass where the code licence and the weights licence agree and both are permissive.** AI2 also publishes training data and code, which is what makes it the realistic candidate when a client asks for a model that survives an OSAID-style openness test |
| [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | **Apache-2.0** (per the vendor's own README) | **No `LICENSE` at `main` or `master` (404 both).** `README.md:397`: *"All our open-weight models are licensed under Apache 2.0."* | **The most permissive frontier-class family verified this pass, and a false negative waiting to happen** — the repo looks unlicensed. Note `README.md:398` points to Hugging Face for the licence files, a host this session cannot reach: the prose is the reachable primary |
| [aisingapore/sealion](https://github.com/aisingapore/sealion) | **Varies by base model — MIT "as much as possible", Llama 3 or Gemma otherwise** | `README.md:88` states the terms *"may vary depending on the underlying base model's restrictions"*, naming the Llama3 License and Gemma variants | **APAC's regional model, and the honest example of inheritance.** Its own arXiv paper (2504.05747) claims *"fully open MIT"* while the README and the Gemma-variant card say otherwise. **Resolve the specific checkpoint, never the project** |
| [google-deepmind/gemma](https://github.com/google-deepmind/gemma) | **Code Apache-2.0; weights are a separate question and currently UNRESOLVED** | `LICENSE` **11,358 B** Apache-2.0 — this is the **code**. `README.md` contains **zero** licence statements (grep: no hits) | **The canonical false positive.** Secondary sources disagree on whether Gemma 4 moved to Apache-2.0 in April 2026 while Gemma 1–3 stay under the Gemma Terms of Use. The primary page `ai.google.dev/gemma/terms` **does not resolve from this session**. **Do not quote a Gemma weights licence until legal reads that page** |
| [NVIDIA/Cosmos](https://github.com/NVIDIA/Cosmos) | **OpenMDW-1.1** | `LICENSE` is the OpenMDW-1.1 text at **2,619 bytes — byte-size identical to the canonical file** | **Primary confirmation of the first major adoption of the new class, read from NVIDIA's own repo rather than from a press release.** For contrast, `NVIDIA-NeMo/Nemotron` → `LICENSE` is **Apache-2.0 (11,358 B)**: the code repo, not the weights. Trend 27 reproduced inside one vendor |

### C. Tools that inspect weights — and the licence split between them

| Repo | Licence | Verified evidence (read 2026-11-24) | Use |
|---|---|---|---|
| [mmaitre314/picklescan](https://github.com/mmaitre314/picklescan) | **MIT** | `LICENSE` **1,072 bytes** | Scans pickle files for unsafe opcodes. **The permissive one** — reach for this when the scanner has to ship inside a client deliverable |
| [trailofbits/fickling](https://github.com/trailofbits/fickling) | **LGPL** | `LICENSE` **7,652 B** at `master` (not `main`), header *"GNU LESSER GENERAL PUBLIC LICENSE"* | The better-known pickle-security tool, and **copyleft**. Fine as a standalone CI binary; a licence problem if linked into a shipped product. **The two tools in this slot are not in the same licence class** |
| [protectai/modelscan](https://github.com/protectai/modelscan) | **Apache-2.0** | `LICENSE` **10,754 bytes** | Scans serialised models across formats for unsafe code execution on load. The permissive, pipeline-ready option for an admission gate on third-party weights |
| [safetensors/safetensors](https://github.com/safetensors/safetensors) | **Apache-2.0** | `LICENSE` **11,357 bytes** | The serialisation format that removes the arbitrary-code-execution problem rather than scanning for it. **Prefer requiring `safetensors` over scanning pickles**, and keep the scanner for what arrives anyway |
| [ossf/ai-ml-security](https://github.com/ossf/ai-ml-security) | **Apache-2.0** | `LICENSE` **11,356 bytes** | OpenSSF's AI/ML security working-group material. Foundation-governed, permissive, and the reference to cite when a client asks whose guidance the admission gate implements |
| [sigstore/model-transparency](https://github.com/sigstore/model-transparency) | **Apache-2.0** | Already held in this KB from the ninth pass | **Signs the weights themselves** — Sigstore bundle → DSSE → in-toto statement listing every file as `(path, digest)`. The piece that makes "these are the approved weights" verifiable rather than asserted. Pairs directly with the licence gate in Receta 23 |

**Fifteen repositories, every licence byte-verified from a reachable primary on 2026-11-24, with two
licences deliberately recorded as unresolved rather than guessed.** No row carries a star count,
because stars could not be measured this pass.

---

## The erasure boundary — what the agent must *forget*, what proves it forgot, and the obligation that forbids forgetting (added thirteenth pass, 2026-11-24)

**Why this is a new layer and not a restatement of the de-identification section above.** Twelve
passes built four boundaries — read (seventh), write (eighth), provenance (ninth), containment
(tenth) — plus the weights licence (twelfth). Every one of them governs what the agent **may do**.
None of them governs what has to happen when a person exercises a right and the answer is *remove
it*. The gap was measured, in both of this KB's languages, before a single search was run:

```
grep -ril 'erasure|retention|unlearn|DSAR|Article 17'     *.md  → 0 files
grep -ril 'borrado|supresión|retención|conservación'      *.md  → 0 files
grep -c   'GDPR'                        (whole KB, 10,355 lines) → 2   (both in passing)
```

Two mentions of the GDPR across 10,355 lines and 355 repository addresses. The de-identification
section above is the **prevention** half — keep personal data out of the agent's reach. This
section is the **remediation** half — it is already in there, and someone has asked for it back out.

### Why this layer is harder than the other four

A delete is not an operation, it is a **cascade**, and the agent stack has seven places the same
fact comes to rest. This is the shape of the engagement, and each row is a separate deliverable:

| # | Where the fact lands | What a naive delete does | What actually erases it |
|---|---|---|---|
| 1 | System of record (ERP/CRM row) | Sets a deleted flag — **the bytes stay** (see `verticals/solutions.md`, measured on SuiteCRM) | A hard delete, or anonymisation in place |
| 2 | CDC stream (Debezium, already held) | Emits a **tombstone** that many sinks drop | Sink-side tombstone handling, asserted by test |
| 3 | Lakehouse table (Iceberg/Delta/Hudi) | Row-level delete, **old snapshot still readable** | `expire_snapshots` / `VACUUM` — retention-bounded, so erasure has a *latency*, and you must quote it |
| 4 | Embeddings + vector index | Delete by filter — but the **index copy and any cached vector** may persist | Delete by filter *plus* index compaction, then re-query to prove absence |
| 5 | Evaluation sets & prompt fixtures | Nothing — nobody thinks of them | Treat eval fixtures as a data store with an owner |
| 6 | Fine-tuned weights | Nothing. **Unlearning is not production technology** (measured below) | Retrain without the record — or never put it there |
| 7 | Logs & traces | Nothing — and **deleting them may be unlawful** (EU AI Act Art. 19, India DPDP Rule 8) | Design the log so it can be *kept*: see the rule below |

**Rows 6 and 7 are the two that decide the architecture**, and they point in opposite directions.
Row 6 says personal data must never enter the weights, because there is no supported way to get it
out. Row 7 says the logs must *not* be erasable, because two jurisdictions impose a retention
floor. Taken together they produce one design rule, and it has a legal basis rather than a
preference behind it:

> **Put erasable personal data in retrieval, never in training; and keep identifiers out of the
> log body so the log can be retained at full fidelity without being a copy of what was erased.**

### A. Privacy-request orchestration — and the headline finding is that the product is archived

The one open-source project every 2026 roundup names as *the* open-source DSAR engine has been
archived. Measured through `search/repositories`, which is the only GitHub metadata oracle this
session can reach:

| Repo | Licence | Stars | Last push | State | Read before using |
|---|---|---|---|---|---|
| [ethyca/fides](https://github.com/ethyca/fides) | Apache-2.0 | 483 | 2026-08-06 | **ARCHIVED** | "Privacy as code" — data mapping, consent, and DSAR orchestration with an erasure cascade across connected systems. **The reference design for this layer, and no longer maintained.** Read it, copy the model, do not take a dependency |
| [ethyca/fidesops](https://github.com/ethyca/fidesops) | Apache-2.0 | 49 | 2022-11-30 | **ARCHIVED** | The DSAR-orchestration predecessor, folded into `fides` in 2022. Still cited by current listicles as if live |
| [ethyca/fides-helm](https://github.com/ethyca/fides-helm) | Apache-2.0 | 4 | 2026-10-02 | live | **The chart outlived the product it deploys.** A maintained deployment artefact is not evidence of a maintained application — a new way to misread this layer |
| [ethyca/fideslog](https://github.com/ethyca/fideslog) | Apache-2.0 | 6 | 2025-12-11 | live | Analytics client for the Fides tooling. Peripheral |
| [ethyca/janus-sdk-android](https://github.com/ethyca/janus-sdk-android) | **NOASSERTION** | 0 | 2026-11-20 | live | The vendor's **currently active** line, and it is a mobile consent SDK, not a DSAR engine |
| [ethyca/janus-sdk-flutter](https://github.com/ethyca/janus-sdk-flutter) | **NOASSERTION** | 1 | 2026-11-04 | live | Same line. Licence **not declared** |
| [ethyca/janus-sdk-react-native](https://github.com/ethyca/janus-sdk-react-native) | **NOASSERTION** | 0 | 2026-11-04 | live | Same line |

**The pattern, stated plainly, because it is the commercially important part.** Of 22 repositories
in the `ethyca` organisation, the Apache-2.0 privacy-engineering platform is archived while the only
actively-developed repositories are three mobile SDKs that **declare no licence at all**. This is
the first time this KB has recorded an archival and a **licence regression in the same
organisation**: the open-source asset went away and what replaced it is not open source. A client
who adopted Fides in 2025 has no supported upgrade path inside that namespace.

**What to do instead, and it is not a like-for-like swap.** There is no maintained permissive
replacement for Fides. This pass searched for one and did not find it, and that absence is recorded
as a finding rather than filled with a plausible-looking row. The honest engagement shape is:
**Fides' data map and erasure-cascade model, reimplemented over components that are maintained** —
the catalog and lineage rows below supply the map, and the cascade is application code. That is a
build, it is quotable, and pretending a drop-in exists is how a pilot stalls in month three.

### B. De-identification — the prevention half, already held, and re-measured

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | **MIT** | 12,026 | 2026-11-23 | **Already held since the fourth pass**, including the move out of `microsoft/`. Re-measured here: **11,989 → 12,026 ★**, push 2026-11-19 → **2026-11-23**. Still MIT, still the de facto PII engine |
| [data-privacy-stack/presidio-research](https://github.com/data-privacy-stack/presidio-research) | **MIT** | 321 | 2026-11-19 | Already held. Evaluation and dataset tooling for recogniser quality — **the piece that lets you state a recall number** instead of asserting the redaction works. Unchanged since the fourth pass |
| [EdyVision/pii-codex](https://github.com/EdyVision/pii-codex) | **BSD-3-Clause** | 102 | 2026-02-15 | Categorises and **risk-scores** detected PII against published taxonomies. Permissive, small, and idle ~9 months — use as a library, not a dependency to track |
| [danyuchn/pii-guard](https://github.com/danyuchn/pii-guard) | **MIT** | 257 | 2026-11-15 | Reversible Traditional-Chinese (zh-TW) de-identification so documents can be sent to a model safely. **APAC-origin, and the first non-English de-identification row in this KB** — Presidio's recognisers are English-first, which is a real gap on a Taiwan or Japan engagement |

> **A false finding this pass caught on itself, recorded because the near-miss is the lesson.**
> This pass's opening probe found that `repo:microsoft/presidio` is **unsearchable (422)** and that
> `grep -ril presidio` matches **seven files**, and drew the obvious conclusion: the KB cites a dead
> owner in seven places. **It does not.** The fourth pass (2026-11-20) already caught the move and
> already rewrote every citation — the grep was matching the **new** path. The only genuine
> `microsoft/presidio` strings left in this KB are the three *correct* ones: the "Was" column of the
> rename ledger above, and the anti-pattern in `compose/patterns.md` that tells you not to cite it.
>
> **The rule: a grep for a project's NAME cannot tell you which OWNER the KB cites.** Grep the old
> owner path (`microsoft/presidio`), never the bare name. This is the second time in this pass that
> the KB turned out to be more precise than the search that was auditing it — the first was the EU
> AI Act deferral, where live articles still say "August 2026" and this KB already held the naming
> instrument. Both are the energy KB's rule T88 reproduced in a different industry: **a false gap is
> published as news and degrades correct data, which is worse than a missed finding.**

### C. When erasure is impossible — the statistical route

Row 6 of the cascade has no delete. When a fact is already in a model or an aggregate, the
defensible answer is a **mathematical bound on what can be recovered**, not a claim that it is gone.

| Repo | Licence | Stars | Last push | Use |
|---|---|---|---|---|
| [OpenMined/PySyft](https://github.com/OpenMined/PySyft) | Apache-2.0 | 10,064 | 2026-11-24 | Remote execution over data you are never given a copy of. The architecture for "the model trains where the data lives" — **relevant because data that was never copied needs no cascade** |
| [google/differential-privacy](https://github.com/google/differential-privacy) | Apache-2.0 | 3,380 | 2026-11-20 | DP building blocks in C++/Go/Java plus accounting. The reference implementation to cite in a DPIA |
| [opendp/opendp](https://github.com/opendp/opendp) | **MIT** | 450 | 2026-11-24 | Harvard/OpenDP's DP library, **MIT and committed today**. The permissive choice when the privacy accountant has to ship inside a deliverable |

### D. Unlearning and embedding inversion — measured, and the measurement is the finding

This KB's rule is to state a zero rather than imply coverage. **There is no production-grade LLM
unlearning tooling.** What exists is research code with two-digit star counts, and in one case it
has not been touched in 21 months:

| Repo | Licence | Stars | Last push | What it actually is |
|---|---|---|---|---|
| [OPTML-Group/Unlearn-Sparse](https://github.com/OPTML-Group/Unlearn-Sparse) | **MIT** | 90 | 2026-06-28 | Research code for sparsity-aware unlearning. A paper artefact |
| [locuslab/tofu](https://github.com/locuslab/tofu) | **MIT** | 30 | **2025-02-25** | The TOFU *benchmark* for fictitious-author unlearning. **Idle 21 months.** A benchmark is a way to score a method, not a method |
| [jina-ai/embedding-inversion-demo](https://github.com/jina-ai/embedding-inversion-demo) | **Apache-2.0** | 61 | 2026-03-07 | Demonstrates recovering source text **from an embedding**. Small, permissive, and the right artefact to run in a client workshop |
| [vec2text/vec2text](https://github.com/vec2text/vec2text) | **SOM-1.0 — see the warning below** | 1,150 | 2025-12-27 | The best-known embedding-inversion implementation. **Do not run this against client weights.** Note the path: it is no longer `jxmorris12/vec2text` |

> **Licence class nº 12, and it is the most aggressive clause this KB has recorded.**
> `vec2text/vec2text` reports **`NOASSERTION`** to every scanner. The 3,864-byte `LICENSE` read at
> `master` is the **Software for Open Models License (SOM) Version 1.0, dated 30 August 2023** — not
> OSI-approved, no SPDX identifier. Section 3(A), quoted from the file:
>
> > *"If you use the Software to create, modify, process, or otherwise use any Model, **including
> > usage to create inferences with a Model, whether or not you make the Model available to
> > others**, you must make that Model Source Materials publicly available under Open Licensing
> > Terms."*
>
> "Model Source Materials" is defined in the same file as **"the Model and model weights."** Read
> literally, running this tool to make inferences with a client's private model obliges the client
> to **publish its weights**. This is the inverse of the twelfth pass's finding: that pass found the
> operative clause sat outside the licence, in an acceptable-use policy. This one sits **inside** the
> licence of a *tool* and reaches **your weights**. Use the Apache-2.0 Jina demo for the same
> argument, and cite vec2text as a paper rather than shipping it.

**What the measurement means for the architecture.** Approximate unlearning is not erasure;
retraining is the only remedy that satisfies the right, and its cost is the training cost. So the
rule in the box at the top of this section is not conservatism — **it is the only option that can be
delivered.** The corollary is also commercially useful: an embedding is recoverable to source text,
so a vector store is **not** a safe home for data you have promised to delete. It is a store that
must be included in the cascade, which is row 4.

### E. Where the delete has to land — the cascade substrate

Four of these are already held in this KB for other reasons. They are repeated here with the
**erasure property** that nobody records when they are adopted as data infrastructure:

| Repo | Licence | Stars | Last push | The erasure property |
|---|---|---|---|---|
| [apache/iceberg](https://github.com/apache/iceberg) | Apache-2.0 | 9,453 | 2026-11-24 | Row-level deletes, **and time travel means the deleted row is still readable from older snapshots** until `expire_snapshots` runs. Already held — the property is new |
| [delta-io/delta](https://github.com/delta-io/delta) | Apache-2.0 | 9,085 | 2026-11-24 | Same shape: `DELETE` then `VACUUM`, bounded by a retention window. **The window is the erasure SLA** — quote it |
| [apache/hudi](https://github.com/apache/hudi) | Apache-2.0 | 6,395 | 2026-11-24 | The lakehouse format with first-class **record-level deletes** and a native GDPR-deletion idiom. Worth leading with when erasure is the driver |
| [trinodb/trino](https://github.com/trinodb/trino) | Apache-2.0 | 13,542 | 2026-11-24 | The federated query engine that reaches all of the above. **Also the thing that will happily read a snapshot you thought you deleted** |
| [apache/polaris](https://github.com/apache/polaris) | Apache-2.0 | 2,124 | 2026-11-24 | Open Iceberg catalog with credential vending. Where table-level retention policy can be enforced centrally rather than per job |
| [apache/atlas](https://github.com/apache/atlas) | Apache-2.0 | 2,163 | 2026-11-20 | Metadata and governance with classification propagation — the mature way to tag what is personal data and **have the tag follow the data** |
| [MarquezProject/marquez](https://github.com/MarquezProject/marquez) | Apache-2.0 | 2,311 | 2026-11-23 | The OpenLineage reference server. **Lineage is the prerequisite for erasure**: you cannot cascade a delete through a graph you have not recorded |
| [amundsen-io/amundsen](https://github.com/amundsen-io/amundsen) | Apache-2.0 | 4,780 | 2026-09-10 | **ARCHIVED.** The Lyft data catalog, 4.8k stars, no longer maintained. Listed as a **warning**: it is still recommended in catalog comparisons. Use DataHub or OpenMetadata, both already held |
| [chroma-core/chroma](https://github.com/chroma-core/chroma) | Apache-2.0 | 29,739 | 2026-11-20 | Vector store. Added here because it was the one major permissive vector store this KB did not hold |

> **Measured licence facts in this table, resolved from bytes rather than badges.**
> `pgvector/pgvector` (23,795★, already held) reports `NOASSERTION`; its `LICENSE` at `master` is the
> **PostgreSQL License** — permissive. `weaviate/weaviate` (16,958★, already held) also reports
> `NOASSERTION`, and its `LICENSE` opens: *"Source code in this repository is variously licensed
> under the BSD-3-Clause License, or the Weaviate License."* That is a **second instance of the
> ninth licence class** (split by component inside one repository) — the per-directory check is
> mandatory before embedding Weaviate in a deliverable.

### F. Consent — the lawful basis, and one region now requires a registered intermediary

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | **MIT** | 5,782 | 2026-11-22 | Dependency-free consent UI, actively maintained. The permissive default |
| [kiprotect/klaro](https://github.com/kiprotect/klaro) | **BSD-3-Clause** | 1,526 | 2025-03-27 | Consent manager from a German privacy-engineering outfit. Reports `NOASSERTION`; `LICENSE` at **`master`** reads *"BSD 3-Clause License… KIProtect GmbH"*. **Idle ~20 months** — quote that honestly |

**The regional catch, and it is an architecture constraint rather than a licence one.** Under
India's DPDP Rules the **Consent Manager must be an Indian company registered with the Data
Protection Board**, and that regime commenced **13 November 2026 — eleven days before this pass**.
Neither library above *is* a registered consent manager, and no amount of open source makes one.
On an India engagement the consent-capture UI is buildable and the consent-manager role is
**procurable from a registered Indian entity**. Detail and the conflicting dates in
`intel/market.md` → APAC.

### Instrument note — star counts and push dates are measurable again

The twelfth pass recorded that it could not measure stars or push dates, because
`api.github.com/repos/{owner}/{repo}` returns 403 outside this session's scope. **Every star count
and push date in this section is measured**, via `gh api -X GET search/repositories -f q='repo:a/b
repo:c/d …'`, which is in scope and returns `license.spdx_id`, `stargazers_count`, `pushed_at`,
`archived` **and `default_branch`** for up to several repositories in a single request. The
reusable details, including the one way this instrument fails silently, are in `intel/trends.md`.

## Accessibility conformance — the layer that decides whether the agent UI can be sold (added fourteenth pass, 2026-11-24)

> Why this is a *foundations* layer and not a nice-to-have: in the EU, **AI Act Article 16(l)**
> obliges providers of high-risk AI systems to comply with the accessibility requirements of
> Directives (EU) 2016/2102 and (EU) 2019/882 — accessibility is an **AI** obligation, not only a
> web one (`intel/market.md`, EMEA, this pass). In US public-sector procurement it is a gate before
> a contract, not a finding after one.
>
> **Verification channels used, because the usual one is gone.** `api.github.com` → 403 for this
> session (as since the ninth pass), and `img.shields.io` and `repos.ecosyste.ms` are also refused
> by the proxy. So: **licence = byte-read** of `raw.githubusercontent.com/<repo>/HEAD/LICENSE`
> (licence *text*, stronger than a badge); **dependencies = byte-read** of `/HEAD/package.json`;
> **stars + archived state** = github.com HTML through WebFetch; **versions and publish dates** =
> `registry.npmjs.org`. Measured 2026-11-24.

### The engines (pick by licence, not by popularity)

| Repo | Licence (byte-read) | ★ | Engine | Note |
|---|---|---|---|---|
| https://github.com/dequelabs/axe-core | **MPL-2.0** | 7.9k | **own** | "Accessibility engine for automated Web UI testing". npm 4.14.1, 2026-11-16. The de-facto engine of the whole layer |
| https://github.com/IBMa/equal-access | **Apache-2.0** | 788 | **own** | `accessibility-checker-engine` declares **zero** axe dependencies. Default branch is `main-4.x`, not `main`. **The only fully permissive engine here** |

### The tools built on them

| Repo | Licence (byte-read) | ★ | Bundles `axe-core`? | Use for |
|---|---|---|---|---|
| https://github.com/microsoft/accessibility-insights-web | MIT | 966 | **yes, 4.11.3** (2026-04-13 — seven months behind 4.14.1) | Browser-extension assessment, FastPass, guided manual checks |
| https://github.com/microsoft/accessibility-insights-service | MIT | 79 | — | Scheduled scans of a site at estate scale. **Requires deploying Azure resources**; no throughput figure published |
| https://github.com/GoogleChrome/lighthouse | Apache-2.0 | 31.2k | **yes, 4.14.1** | The a11y category inside an existing CI that already runs Lighthouse |
| https://github.com/pa11y/pa11y | **LGPL-3.0-only** | 4.6k | — | CLI/CI runner. Pa11y 10 current; **Pa11y 9 support ended 2026-02-27**. Licence is *not* permissive |

### The part automation cannot do — driving an actual screen reader

This is the layer that makes a streaming agent UI testable, and it did not exist in this KB:

| Repo | Licence (byte-read) | ★ | npm | What it does |
|---|---|---|---|---|
| https://github.com/guidepup/guidepup | MIT | 604 | `@guidepup/guidepup` 0.40.0, 2026-11-01 | **Drives real VoiceOver and NVDA** from Playwright/Jest. "Screen reader automation library for testing" |
| https://github.com/guidepup/virtual-screen-reader | MIT | 158 | `@guidepup/virtual-screen-reader` 0.33.0, 2026-09-20 | Simulates a screen reader over a DOM in **unit** tests — **no real screen reader needed**. Its own README says it should supplement, not replace, testing with real screen readers and users |
| https://github.com/nvaccess/nvda | **GPL-2.0-or-later**, two exceptions (`copying.txt`; there is no root `LICENSE`) | — | — | The assistive technology itself. You **drive** it, you do not link it, so it stays out of your artifact — but say that out loud in the OSS review |

### Reference corpora that are not software (do not "build on" these)

| Repo | Licence (byte-read) | What it actually is |
|---|---|---|
| https://github.com/w3c/wcag | **W3C Document Licence** | The WCAG specification sources. Not a software licence |
| https://github.com/act-rules/act-rules.github.io | **W3C Community Contributor License Agreement** | The ACT rules corpus — the machine-readable test definitions behind conformance tooling. Not a software licence |
| https://github.com/ryersondmp/sa11y | **GPL-2.0** | In-page QA checker. Its own `LICENSE.md` records that **versions ≤ 2.0 were MIT** — a dated licence-tightening instance |

### The licence-concentration rule, applied to an engine instead of a category

`intel/trends.md` already generalises licence concentration across a layer. This layer adds a
sharper form: **concentration at the engine, hidden under permissive wrappers.** Five of six tools
tested ship MPL-2.0 `axe-core`; the badge the client reads is the wrapper's. MPL-2.0 is file-level
copyleft — deliverable beside proprietary code, but (a) it belongs in the client's OSS review,
(b) modifications to axe's own rule files must be published, and (c) it belongs in the AI-BOM built
in `compose/patterns.md` Receta 24. The only end-to-end permissive path is IBM's engine.

### The gap this layer still has, stated rather than filled

- **No OSCAL catalog for accessibility.** The eighth pass added OSCAL as the machine-readable
  control format; there is no ready WCAG 2.1 AA / EN 301 549 catalog in `usnistgov/oscal-content`
  found by this pass. Expressing an accessibility control set in OSCAL is a **build**, not an
  adoption. Open item.
- **No non-US origin in the *engine and testing* layer.** All eleven verified repositories above
  originate with US vendors (Deque, Microsoft, Google, IBM) or individual maintainers
  (guidepup — Craig Morten; Sa11y — Toronto Metropolitan University, Canada). **Zero** EMEA-, APAC-
  or LATAM-origin test tooling was found, with the English, Spanish and Portuguese instruments.
  **The scope of that zero matters:** one layer up, in *components*, the position reverses —
  `alphagov/govuk-frontend` (MIT, Crown Copyright/GDS, npm 6.6.0 of 2026-10-15) is EMEA-origin and
  is the single best-tested accessible component set in the open
  (`verticals/solutions.md`, this pass). A zero is only as good as the layer it is measured in.

## La capa de medición del consumo — el sexto límite (added fifteenth pass, 2026-11-24)

> **Tema del pase: el límite del consumo.** Catorce pases gobernaron lo que el agente puede
> **leer** (entitlement), **cambiar** (write), **probar** (provenance), **contener** (containment),
> **olvidar** (erasure) y **quién puede usarlo** (accessibility). Ninguno midió lo que el agente
> **gasta** ni lo que hay que **declarar** sobre ese gasto.
>
> **Medido antes de buscar**, sobre los nueve archivos y en los dos idiomas de la KB:
> `carbon` 0 · `kWh` 0 · `emision/emisión` 0 · `CSRD` 0 · `ESRS` 0 · `kepler` 0 · `codecarbon` 0 ·
> `consumo` 0 · `ambiental` 0 · `eficiencia energética` 0. Cero limpio en los nueve archivos, en
> inglés **y** en español (regla T88: la auditoría de huecos se corre en el idioma de la KB).
> `FinOps`, `metering`, `OpenCost` y `SPIFFE` **sí** estaban: esta capa no es FinOps con otro
> nombre — FinOps mide **dinares**, esta mide **julios**, y el obligado a declararlos no es el CFO.

### Motores de medición — qué se mide y dónde se engancha

Licencia, estrellas, último push y `default_branch` leídos de `gh api search/repositories`
el 2026-11-24; las tres `NOASSERTION` resueltas por lectura byte a byte del `LICENSE`.

| Repo | Licencia | ★ | Último push | Qué mide y dónde se engancha |
|---|---|---|---|---|
| [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | Apache-2.0 | 2018 | 2026-07-19 | Agente host: potencia por proceso vía RAPL. Exporta a Prometheus. La sonda más bajo nivel de la tabla |
| [sustainable-computing-io/kepler](https://github.com/sustainable-computing-io/kepler) | Apache-2.0 | 1606 | 2026-11-24 | eBPF + RAPL por **pod** de Kubernetes, exporta Prometheus. Es el que atribuye consumo a un workload, no a una máquina |
| [sustainable-computing-io/kepler-operator](https://github.com/sustainable-computing-io/kepler-operator) | Apache-2.0 | 40 | 2026-11-23 | Operador OpenShift/K8s para desplegar el anterior. Sin él, Kepler es un DaemonSet a mano |
| [mlco2/codecarbon](https://github.com/mlco2/codecarbon) | MIT | 1951 | 2026-11-22 | Librería Python: envuelve un entrenamiento o una inferencia y emite kWh + gCO₂e estimados por región |
| [ml-energy/zeus](https://github.com/ml-energy/zeus) | Apache-2.0 | 390 | 2026-11-17 | Medición **y optimización** de energía en GPU para cargas de deep learning; `default_branch=master` |
| [saintslab/carbontracker](https://github.com/saintslab/carbontracker) | MIT | 489 | 2026-11-05 | Predice la huella de un entrenamiento desde las primeras épocas. **Ojo: la ruta que citan los roundups (`lfwa/carbontracker`) no existe** |
| [powerapi-ng/powerapi](https://github.com/powerapi-ng/powerapi) | BSD-3-Clause | 255 | 2026-11-24 | Toolkit para construir medidores de potencia por software. Única BSD-3 de la capa |
| [cloud-carbon-footprint/cloud-carbon-footprint](https://github.com/cloud-carbon-footprint/cloud-carbon-footprint) | Apache-2.0 | 1054 | 2026-04-23 | Estima energía y CO₂e desde las **facturas** de AWS/Azure/GCP. `default_branch=trunk`. Push más antiguo de la tabla — verificar actividad antes de proponerlo como base |
| [thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) | **Apache-2.0** (byte-read; la API dice `NOASSERTION`) | 499 | 2026-11-17 | Convierte bytes y kWh en gCO₂e. **Trae datos ODbL — ver la trampa de licencia abajo** |
| [thegreenwebfoundation/grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go) | Apache-2.0 | 84 | 2026-05-11 | Cliente Go de intensidad de red, pensado para decisiones de planificación |
| [Green-Software-Foundation/if](https://github.com/Green-Software-Foundation/if) | MIT | 184 | 2026-10-24 | *Impact Framework*: declara el cálculo como manifiesto YAML en vez de código. Es el que hace el número **auditable** |
| [Green-Software-Foundation/carbon-aware-sdk](https://github.com/Green-Software-Foundation/carbon-aware-sdk) | MIT | 600 | 2026-11-04 | API de "¿cuándo y dónde corro esto?". `default_branch=dev`, no `main` |
| [kube-green/kube-green](https://github.com/kube-green/kube-green) | MIT | 1390 | 2026-09-02 | Apaga workloads no productivos por horario. El ahorro más barato y el menos citado |
| [mlco2/agentic-footprint](https://github.com/mlco2/agentic-footprint) | MIT | 8 | 2026-11-23 | **Rust, específico de agentes.** 8★ — se cita por existir, no por madurez |
| [mlco2/ecologits](https://github.com/mlco2/ecologits) | **MPL-2.0** | 364 | 2026-11-23 | Huella de GenAI **por API** (modelo cerrado, sin acceso al host). MPL-2.0: copyleft por archivo, no es permisiva |

**Lo que la tabla no tiene y hace falta decirlo:** ninguno de estos mide un *agente*. Miden un
proceso, un pod o una llamada. La atribución por **tarea de agente** (plan → N llamadas →
herramientas → reintentos) no tiene producto maduro: lo único específico son `mlco2/agentic-footprint`
(8★) y `VeiledTee/agent-energy-profiler` (MIT, 0★, 2026-10-24), ambos de una cifra de estrellas. Se
declara como hueco de la capa, no se rellena con una fila verosímil.

### La capa de declaración — el número tiene que salir en un formato, no en un PDF

| Repo | Licencia | ★ | Último push | Para qué |
|---|---|---|---|---|
| [Arelle/Arelle](https://github.com/Arelle/Arelle) | **Apache-2.0** (byte-read; la API dice `NOASSERTION`) | 261 | 2026-11-24 | Procesador XBRL open source — valida y genera el *tagging* digital con el que se presenta el informe. `default_branch=master`. Copyright **Workiva, Inc.** |
| [os-climate/physrisk](https://github.com/os-climate/physrisk) | Apache-2.0 | 72 | 2026-11-23 | Riesgo físico climático por activo — el insumo de la parte "riesgos" del informe |
| [os-climate/osc-transformer-presteps](https://github.com/os-climate/osc-transformer-presteps) | Apache-2.0 | 1 | 2026-11-23 | Extracción previa de informes de sostenibilidad para pipelines NLP. **1★: es infraestructura de un consorcio, no un producto** |

**Por qué Arelle es el hallazgo estructural y no una nota de pie.** Es el mismo patrón que el pase
ocho encontró con OSCAL: cuando la obligación pasa de "publique un informe" a "publique estos
campos", **la herramienta que importa es un procesador de esquema de hace una década, no un modelo**.
Arelle es a ESRS/XBRL lo que `oscal-cli` es a FedRAMP. Y la señal de que la obligación va hacia ahí
está datada: EFRAG publicó el **borrador de taxonomía XBRL de los ESRS revisados el 17-sep-2026**,
con consulta pública cerrada el **11-nov-2026** y entrega prevista a ESMA y la Comisión **antes de
fin de 2026** (nivel snippet, ver más abajo).

### Trampa de licencia del pase, y es de una clase nueva — la licencia de los **datos**

`thegreenwebfoundation/co2.js` aparece como `NOASSERTION` en la API de GitHub. La lectura byte a
byte de su `LICENSE` (12 678 bytes) explica por qué: **un solo archivo contiene dos licencias para
dos activos distintos.**

1. **El código** es Apache-2.0 (el texto íntegro está en el archivo).
2. **Los datos de intensidad de red** que la librería trae empaquetados se republican de
   **Electricity Maps bajo la Open Database License (ODbL)**, y el propio archivo enumera las
   obligaciones, en sus palabras: *"Attribute: Credit Electricity Maps as the source"*,
   *"Share-Alike: Keep derivative works under the same license"*, *"Keep open: Provide unrestricted
   versions if using DRM"*.

**Clase de licencia nº 13 de esta KB: ODbL — y es la primera que no recae sobre código.** La
consecuencia comercial es concreta y no la cubre ninguna regla anterior de este repo: el factor de
intensidad de red es **justamente** lo que convierte kWh en gCO₂e, es decir el dato sin el cual la
capa de medición no produce la cifra que el informe exige. Quien lo toma por esta vía hereda
**share-alike sobre la base de datos derivada** — una superficie de riesgo distinta del copyleft de
código, y que **sobrevive a una librería Apache-2.0**. Dicho al revés, y es la regla:

> **Una librería permisiva puede entregarte una base de datos con copyleft.** El SPDX del repo
> describe el código; no dice nada de los datos que el repo empaqueta.

El mismo texto, **con su errata incluida** (`"Licening for the CO2.js library"`), reaparece dentro
del `LICENSE` de `green-coding-solutions/green-metrics-tool` (35 429 bytes): prueba de que ese
proyecto **vendoriza** co2.js. Y ese archivo es peor todavía — tres licencias en uno:

| Sección del archivo | Lo que el índice promete | Lo que el cuerpo contiene |
|---|---|---|
| línea 2 | "1. License for Green Metrics Tool Source Code" | — |
| línea 3 | "2. License for the bundled Electricity Maps Grid Intensity Data" | — |
| línea 7 | encabezado: *"1. Licening for the CO2.js library **Apache License**"* | el texto que sigue (líneas 10–652) es la **GNU AFFERO GPL v3**, no Apache |
| línea 673 | "2. License for Electricity Maps Grid Intensity Data" | **ODbL**, con atribución y share-alike |

Es decir: **el encabezado contradice a su propio cuerpo.** El veredicto real para
`green-metrics-tool` (260★, push 2026-11-24) es **AGPL-3.0 para el código + ODbL para los datos**, y
eso lo descarta como base propietaria igual que `Boavizta/boaviztapi` (AGPL-3.0, 102★) y
`Boavizta/cloud-scanner` (AGPL-3.0, 43★) — tres proyectos de referencia de la capa, los tres AGPL.
`electricitymaps/electricitymaps-contrib` (AGPL-3.0, 4057★) es la fuente original de los datos y
tiene la misma forma: **código AGPL, datos ODbL.**

> **Regla de método 14 (nueva).** Antes de importar cualquier proyecto de huella ambiental,
> responda **dos** preguntas de licencia, no una: *¿qué licencia tiene el código?* y *¿qué licencia
> tienen los factores de emisión que trae?* En esta capa la segunda respuesta es, casi siempre, ODbL.

### Ejecución carbon-aware — y la única prueba de código del pase

`jobrunr/jobrunr` (3112★, push 2026-11-24) aparece `NOASSERTION`. Resuelto por dos oráculos no
equivalentes:

- su archivo de licencia **no se llama `LICENSE`** (404 en `LICENSE`, `LICENSE.md`, `LICENSE.txt`,
  `COPYING`) sino **`License.md`**, y ese archivo dice en su primera línea que el software está
  **`multi-licensed`**: **LGPL-3.0-or-later** *o* una **licencia comercial** por suscripción, a
  elección del receptor;
- el POM de Maven Central (`org/jobrunr/jobrunr/8.0.0`) declara **solo** *"GNU Lesser General Public
  License v3.0 or later"*, y apunta a `License.md#lgpl-v3-license` — **un ancla**, porque el archivo
  tiene varias secciones.

> **Regla de método 15 (nueva), y corrige la 12.** El manifiesto puede estar **correcto y ser
> incompleto**: en una oferta multi-licencia nombra *una* de las opciones. Un manifiesto que dice
> LGPL no prueba que no exista además una vía comercial, ni al revés. La tabla de desempate del
> pase 19 de `energy-kb` sigue valiendo, pero su paso (1) deja de ser terminal.

**Y la pregunta que de verdad importaba, contestada leyendo el código y no el blog:** ¿el
*scheduling* carbon-aware está en el núcleo abierto o en la edición de pago? `gh api search/code`
sobre `repo:jobrunr/jobrunr carbonaware` devuelve **91 coincidencias**, y las clases están en
**`core/src/main/java/org/jobrunr/`**:

```
core/src/main/java/org/jobrunr/scheduling/carbonaware/CarbonAware.java
core/src/main/java/org/jobrunr/scheduling/carbonaware/CarbonAwarePeriod.java
core/src/main/java/org/jobrunr/scheduling/carbonaware/CarbonAwareScheduleMargin.java
core/src/main/java/org/jobrunr/server/carbonaware/CarbonIntensityApiClient.java
core/src/main/java/org/jobrunr/server/carbonaware/CarbonAwareJobProcessingConfiguration.java
```

Está en el **módulo `core`, en `main`**, no en un módulo Pro: **es usable bajo LGPL-3.0-or-later**,
que para enlace dinámico desde una aplicación propietaria es aceptable en la mayoría de los
*engagements*. Esto es un diferencial real: es el único planificador de esta KB que desplaza trabajo
diferible a ventanas de red limpia, y el agente enterprise está **lleno** de trabajo diferible
(reindexado, *batch* de *embeddings*, evaluaciones nocturnas, reentrenos).

**Pero el mismo archivo de configuración trae una dependencia que hay que declararle al cliente,
leída byte a byte de `CarbonAwareJobProcessingConfiguration.java`:**

```java
public static final String DEFAULT_CARBON_INTENSITY_API_URL =
        getCarbonIntensityForecastApiRootUrl("https://api.jobrunr.io");
public static final Duration DEFAULT_API_CLIENT_CONNECT_TIMEOUT = Duration.ofSeconds(3);
public static final Duration DEFAULT_API_CLIENT_READ_TIMEOUT   = Duration.ofSeconds(3);
public static final Integer  DEFAULT_API_CLIENT_RETRIES_ON_EXCEPTION = 3;
public static final Duration DEFAULT_POLL_INTERVAL = Duration.ofMinutes(5);
```

Por defecto **llama a la API del proveedor** (`api.jobrunr.io`) cada 5 minutos, con *timeouts* de 3
segundos y 3 reintentos. El campo `carbonIntensityApiUrl` **es configurable**, junto con `areaCode` y
`dataProvider`, de modo que se puede apuntar a un endpoint propio. Es exactamente la forma que el
pase trece documentó con SOM-1.0 —*la cláusula que decide está fuera de la licencia*— pero un nivel
más abajo: aquí lo que está fuera de la licencia es una **salida de red a un tercero**, activada por
defecto, en una librería cuya licencia es impecable. En un cliente regulado eso se revisa antes del
*go-live*, y la mitigación es una línea de configuración.

---

## The language boundary — what the agent *says*, in which language, and who signed off on the wording (added sixteenth pass, 2026-11-24)

> **Theme of this pass: the language boundary.** Seven previous passes mapped who the agent acts
> for (entitlement), what it may change (write), what proves it (provenance), where it runs
> (containment), what it is made of (weights), what it must forget (erasure), who can perceive it
> (accessibility) and what it costs the grid (footprint). None asked **in which language the agent
> speaks, and who approved that wording.** For a company that sells into four regions, that is not
> a cosmetic question — it is the one layer where the *same* deliverable is legal in one market and
> unlawful in another.
>
> **Measured before searching, across all nine files and both of the KB's languages:**
> `weblate` 0 · `pontoon` 0 · `tolgee` 0 · `traduora` 0 · `libretranslate` 0 · `argos` 0 ·
> `ctranslate2` 0 · `opus-mt` 0 · `marian` 0 · `messageformat` 0 · `message format` 0 ·
> `sacrebleu` 0 · `COMET` 0 · `fasttext` 0 · `cld3` 0 · `IndicTrans` 0 · `masakhane` 0 ·
> `pseudo-local` 0 · `glossary` 0 · `terminolog` 0 · `translation memory` 0 · `XLIFF` 0 ·
> `locale` 0 · `CLDR` 0 · `Bill 96` 0 · `Eighth Schedule` 0 · `13.135` 0.
> **28 of 30 terms at a clean zero.**
>
> The two non-zero hits are the precise shape of the blind spot, and worth stating:
> - `lingua` **1** — and it is `langtech-bsc/salamandra`'s *description* (Barcelona Supercomputing
>   Center, Iberian languages), already held as a **sovereign base model**. The KB knew about
>   multilingual *models*; it held nothing about multilingual *strings*.
> - `DPDP` **10** — India's data law was already in this KB, but **only as a privacy and erasure
>   instrument**. Its §5(3) language duty (below) appears nowhere. The KB had read the same statute
>   and taken only the half that matched the pass it was doing.
>
> The 18 `l10n` hits that exist are `OCA/l10n-argentina`, `l10n-brazil`, `l10n-chile` and
> `l10n-mexico` — Odoo **fiscal** localisation (tax rules, invoice layouts). That is a false friend:
> in the ERP world "l10n" means tax, in this layer it means language. Both are in this KB now; do
> not let a search for one return the other.
>
> **Verification method for this pass.** Licence, stars, archived state and last push come from
> `gh api search/repositories` on **2026-11-24**. Every `NOASSERTION` or `null` badge was resolved
> by **byte-reading the licence file** from `raw.githubusercontent.com` with a ranged GET (`HEAD` is
> blocked by this session's proxy, and `api.github.com` answers only for session-scoped repos, so
> neither shortcut was available). **`huggingface.co` is proxy-dead from this session (HTTP 000)**,
> which is why every model-*weights* licence below is marked either byte-proven from a GitHub repo
> or explicitly **secondary-sourced**.

### Layer 1 — The translation management system: where a human approves the wording

This is the system of record for *approved* text. An agent that generates customer-facing prose
without one is generating unreviewed legal exposure in every market it ships to.

| Repo | Licence (verified) | Stars | Last push | What it is |
|---|---|---|---|---|
| [mozilla/pontoon](https://github.com/mozilla/pontoon) | **BSD-3-Clause** | 1,679★ | 2026-11-24 | Mozilla's own localisation platform. **The only fully permissive TMS found in this pass** — see the licence conclusion below |
| [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | **GPL-3.0** (byte-read) | 6,180★ | 2026-11-24 | The category leader: widest file-format support, tight version-control integration |
| [tolgee/tolgee-platform](https://github.com/tolgee/tolgee-platform) | **Apache-2.0 *except* `ee/`, which is non-commercial** (byte-read — see trap) | 4,162★ | 2026-11-24 | Developer-friendly platform with in-context editing of UI strings |
| [ever-co/traduora](https://github.com/ever-co/traduora) | **AGPL-3.0** | 2,140★ | 2026-11-24 | API-first TMS. **Note the owner** — see the rename ledger entry |
| [translate/translate](https://github.com/translate/translate) | **GPL-3.0** | 988★ | 2026-11-24 | Translate Toolkit: format converters (PO/XLIFF/…) **plus `pofilter` QA checks** — the programmatic gate on translated output |
| [translate/pootle](https://github.com/translate/pootle) | GPL-3.0 | 1,501★ | **2024-08-26** | Superseded by Weblate. Recorded so nobody adopts it from a 2019 blog post |

### Layer 2 — The message format: the shape a translatable string is allowed to have

An LLM that writes `"You have " + n + " messages"` has produced a string that **cannot be
translated correctly** into any language with non-trivial plural rules. This layer is the contract
that prevents it, and it changed status this year.

| Repo | Licence (verified) | Stars | Last push | What it is |
|---|---|---|---|---|
| [unicode-org/message-format-wg](https://github.com/unicode-org/message-format-wg) | **Unicode-3.0** (byte-read; badge said `NOASSERTION`) | 424★ | 2026-10-19 | **The MessageFormat 2 standard.** Primary-source status finding below |
| [unicode-org/icu](https://github.com/unicode-org/icu) | **Unicode-3.0** (byte-read) | 3,651★ | 2026-11-24 | ICU itself — plurals, gender, dates, collation, bidi |
| [unicode-org/cldr](https://github.com/unicode-org/cldr) | **Unicode-3.0** (byte-read) | 1,172★ | 2026-11-24 | The locale **data** under ICU. Separate repo, separate release train |
| [messageformat/messageformat](https://github.com/messageformat/messageformat) | **MIT** (byte-read; OpenJS Foundation) | 1,773★ | 2026-11-09 | MF2 + ICU MessageFormat for JavaScript. Foundation-owned, not vendor-owned |
| [formatjs/formatjs](https://github.com/formatjs/formatjs) | **MIT** — *per package*; **no root licence file** (see trap) | 14,756★ | 2026-11-24 | `react-intl` and friends. The most-starred row in this layer |
| [i18next/i18next](https://github.com/i18next/i18next) | **MIT** (byte-read) | 8,664★ | 2026-11-24 | The default runtime in most JS/TS estates |
| [lingui/js-lingui](https://github.com/lingui/js-lingui) | **MIT** | 5,939★ | 2026-11-19 | Compile-time extraction; small runtime |
| [projectfluent/fluent](https://github.com/projectfluent/fluent) | **Apache-2.0** | 1,695★ | 2026-03-21 | Fluent: asymmetric localisation — a translator may add a plural distinction the source language does not have |
| [projectfluent/python-fluent](https://github.com/projectfluent/python-fluent) | **Apache-2.0** (byte-read; badge said `NOASSERTION`) | 246★ | 2026-06-01 | Fluent for Python — the server-side half |
| [tryggvigy/pseudo-localization](https://github.com/tryggvigy/pseudo-localization) | **MIT** | 141★ | 2026-09-24 | Pseudo-localisation in browser/node: **finds hard-coded strings and layout breakage before a translator is paid** |

#### The primary-source status finding, read from the spec repository

`modelcontextprotocol.io` was proxy-dead in the eighth pass and `unicode.org` reports are no more
reachable from this session, so this was read from `unicode-org/message-format-wg`'s own `README.md`:

> *"The [Unicode MessageFormat Standard](./spec/) is a **stable part of CLDR**. It was **approved by
> the CLDR Technical Committee** and is **recommended for implementation and adoption**. The
> normative version of the specification is published as a part of TR35."*
>
> *"**Unicode MessageFormat** is sometimes referred to as *MessageFormat 2.0*, since it **replaces
> earlier message formatting capabilities built into ICU**."*
>
> *"Some **default functions** and items in the **`u:` namespace are still in Draft status**.
> Feedback from users and implementers might result in changes to these capabilities."*

**Why this is the decision-grade sentence of the pass.** MF2 is no longer a tech preview to wait
out — it is approved, stable and *recommended*, and it **replaces** the ICU MessageFormat syntax
that every existing enterprise estate is written in. So a greenfield agent UI should be authored in
MF2, an existing estate has a migration ahead of it, **and** the `u:` namespace and some default
functions are still Draft, so a client must not be told the whole surface is frozen. All three
statements are true at once; quoting only the first is how a 2028 rewrite gets sold today.

### Layer 3 — The engine that actually translates, and the licence that is not on the repo

| Repo | Licence (verified) | Stars | Last push | What it is |
|---|---|---|---|---|
| [OpenNMT/CTranslate2](https://github.com/OpenNMT/CTranslate2) | **MIT** (byte-read) | 4,764★ | 2026-11-22 | The fast inference engine under most self-hosted MT. CPU-viable |
| [argosopentech/argos-translate](https://github.com/argosopentech/argos-translate) | **MIT** (byte-read) | 6,691★ | 2026-11-17 | Offline translation library — **the permissive core of LibreTranslate** |
| [LibreTranslate/LibreTranslate](https://github.com/LibreTranslate/LibreTranslate) | **AGPL-3.0** (byte-read) | 17,840★ | 2026-11-24 | The self-hosted translation **API**. Most-starred row in the layer and the one legal will stop |
| [Helsinki-NLP/Opus-MT](https://github.com/Helsinki-NLP/Opus-MT) | **code MIT · models CC-BY-4.0** (both byte-read) | 880★ | 2026-02-23 | ~1,000+ language-pair models. The cleanest commercially usable weights in this layer |
| [OpenNMT/OpenNMT-py](https://github.com/OpenNMT/OpenNMT-py) | **MIT** | 7,023★ | 2025-10-14 | Training framework, if a client needs a domain-tuned pair |
| [marian-nmt/marian](https://github.com/marian-nmt/marian) | **MIT** (in `LICENSE.md`, not `LICENSE` — badge said `NOASSERTION`) | 1,475★ | **2023-08-25** | The C++ engine behind Opus-MT's published models. **Three years without a push** |
| [facebookresearch/stopes](https://github.com/facebookresearch/stopes) | **MIT** | 315★ | 2026-08-16 | The NLLB **data pipeline**. MIT — the *code*. See the weights row |

#### The rule this layer proves, and it is the sequel to the twelfth pass

The twelfth pass established that **a repository licence does not govern model weights**. This layer
is the cleanest demonstration of it in the whole KB, because the same lab ships both halves under
different terms:

| Asset | What is MIT/permissive | What actually governs the thing that translates |
|---|---|---|
| **Opus-MT** (Helsinki-NLP) | the repo and tooling: **MIT** | the published models: **CC-BY-4.0** — commercial use permitted **with attribution**. Byte-read from the repo's own `README.md` |
| **NLLB-200** (Meta) | `stopes` pipeline and `fairseq`: **MIT** | the released checkpoints: reported **CC-BY-NC-4.0 — non-commercial**. ⚠️ **SECONDARY-SOURCED.** `huggingface.co` is unreachable from this session (HTTP 000), so this was *not* byte-proven here. **Verify on the model card before it reaches a statement of work** |

**The operational consequence, stated plainly:** an engagement that self-hosts "open source
translation" by pulling NLLB weights behind an MIT-licensed pipeline has, if the secondary source is
right, shipped a **non-commercial** model into a commercial deliverable, and every file in the
repository will say MIT while it does so. Opus-MT is the row that does not have this problem, and
`CC-BY-4.0` carries an **attribution** duty that belongs in the client's notices file, not in a
developer's head.

### Layer 4 — Measuring translation quality, and the metric that disagrees with your users

| Repo | Licence (verified) | Stars | Last push | What it is |
|---|---|---|---|---|
| [Unbabel/COMET](https://github.com/Unbabel/COMET) | **Apache-2.0** | 791★ | 2026-04-21 | Neural MT evaluation. Also the **reference-free QE** family (CometKiwi) — scores output with **no human reference**, which is the only kind of metric an agent can run in production |
| [mjpost/sacrebleu](https://github.com/mjpost/sacrebleu) | **Apache-2.0** | 1,266★ | 2026-08-20 | The reproducible BLEU/chrF++ implementation. Emits a version string so a score is comparable |
| [google-research/mt-metrics-eval](https://github.com/google-research/mt-metrics-eval) | **Apache-2.0** | 141★ | 2026-04-23 | Evaluates *the metrics themselves* against WMT human judgments |

#### The finding that should change how this gets quoted

From `andrewyng/translation-agent`'s own `README.md` — the author's own reported result, not a
third-party benchmark:

> *"even on documents where our agentic workflow captures **context and terminology better**,
> resulting in translations that **our human raters prefer** over current commercial offerings,
> evaluation at the sentence level (using the FLORES dataset) resulted in the agentic system
> **scoring lower on BLEU**."*

So on this layer's own evidence: **BLEU can move in the opposite direction from human preference
for exactly the agentic pipelines this KB recommends building.** An acceptance criterion written as
"BLEU ≥ X" can therefore fail a pipeline that is better, and — worse for a consultancy — pass one
that is worse. Use **COMET or a reference-free QE model for ranking**, keep **sacreBLEU only as a
reproducible regression tripwire**, and put **document-level human or MQM review on the terms that
carry legal weight**. That ordering is the deliverable, not the numbers.

Note also what the quote names: **FLORES**, the field's standard benchmark, is
[`facebookresearch/flores`](https://github.com/facebookresearch/flores) — **770★ and ARCHIVED
since 2023-11-20**.

### Layer 5 — Knowing which language you were spoken to in, and three archived staples

Routing, per-locale policy and the Brazilian and Indian duties below all presuppose detecting the
user's language. The three best-known libraries for it are **dead**, and their star counts hide it.

| Repo | Licence (verified) | Stars | State | Verdict |
|---|---|---|---|---|
| [pemistahl/lingua-py](https://github.com/pemistahl/lingua-py) | **Apache-2.0** | 1,822★ | push 2026-07-20 | ✅ **The live answer.** Accurate on short text, which is the hard case |
| [pemistahl/lingua](https://github.com/pemistahl/lingua) | **Apache-2.0** | 831★ | push 2025-03-21 | ✅ JVM sibling, for a Java estate |
| [facebookresearch/fastText](https://github.com/facebookresearch/fastText) | MIT | **26,502★** | **ARCHIVED 2024-03-22** | ❌ The most-starred row in this entire pass, and it is archived |
| [google/cld3](https://github.com/google/cld3) | Apache-2.0 | 886★ | **ARCHIVED 2023-05-24** | ❌ Still the default suggestion in older tutorials |

### Layer 6 — Regional language assets, placed deliberately

Globant sells into four regions; the languages are not interchangeable, and neither is the tooling.

| Repo | Licence (verified) | Stars | Last push | Region | Note |
|---|---|---|---|---|---|
| [AI4Bharat/IndicTrans2](https://github.com/AI4Bharat/IndicTrans2) | **MIT** | 500★ | 2025-10-03 | **APAC** | Translation for **all 22 scheduled languages of India** — i.e. exactly the set India's DPDP §5(3) names. The lowest-starred, highest-leverage row in this pass |
| [masakhane-io/masakhane-mt](https://github.com/masakhane-io/masakhane-mt) | **MIT** | 334★ | **2022-06-14** | **EMEA** | MT for African languages. Permissive and relevant, **four years without a push** — treat as a research corpus, not a dependency |
| [langtech-bsc/salamandra](https://github.com/langtech-bsc/salamandra) | Apache-2.0 | *(held since twelfth pass)* | — | **EMEA** | Already in this file as a sovereign base model; **also** the Iberian-language asset |
| [SakuraLLM/SakuraLLM](https://github.com/SakuraLLM/SakuraLLM) | **GPL-3.0** | 4,865★ | 2026-07-23 | **APAC** | JP→ZH translation LLM. Listed for completeness and **not recommended**: GPL-3.0, and its domain is light novels and games, not enterprise prose |
| **LATAM** | — | — | — | **LATAM** | **Informed gap.** No LATAM-origin translation or localisation project surfaced in this pass. The region's open-language assets already in this KB (`latam-gpt/language_identifier`, `anonymization-filter`, `toxicity-classifier`) are **corpus-cleaning tools, not translation tooling**. For Spanish/Portuguese, Opus-MT's pairs plus a client-owned glossary is the honest recommendation — not a regional project that does not exist |

### Licence traps in this layer — five, and the first is the one that ends an engagement

**1. Tolgee is not Apache-2.0, and its own root licence file says so.** The badge reads
`NOASSERTION`; an aggregator read it as "Apache-2.0" and another as *"self-hosting is fully
open-source"*. Byte-read from `tolgee/tolgee-platform/main/LICENSE`:

> *"Tolgee monorepo uses multiple licenses. Portions of this software are licensed as follows:
> — All content that resides under the **`"ee/"` and `"/webapp/src/ee"`** directory of this
> repository, is licensed under the license defined in `"ee/LICENSE"`. — Content **outside** of the
> above mentioned directories or restrictions **defaults to the "Apache License 2.0"**."*

And `ee/LICENSE` is **"Tolgee EE License version 1"**:

> *"You can use software made available under this license for **non-commercial purposes only**."*
> … *"**Hosted or Managed Services**: You may not provide the software to third parties as a hosted
> or managed service"* … *"**License Key Functionality**: You may not move, change, disable, or
> circumvent the license key functionality."*

This is the **onyx pattern from the seventh pass, exactly repeated**: a permissive headline with the
enterprise-grade features fenced into `ee/` under terms a consultancy cannot use. Two independent
implications: Globant **may not use `ee/` features in client work at all** (non-commercial), and
**may not run even the Apache-2.0 portion for a client as a managed service** if that service
exposes `ee/` functionality. A probe of a repo's root `LICENSE` that stops at the first line
`Apache License` — which is exactly what a `grep -i "apache"` does — gets this **wrong**.

**2. Weblate is GPL-3.0, and the directories say MIT.** Two aggregators returned MIT in this pass's
searches. Byte-read: `GNU GENERAL PUBLIC LICENSE Version 3`. GPL-3.0 is workable for a *hosted
internal TMS* (no distribution, no network clause) but it is **not** a component to link into a
client's product. The distinction is the engagement.

**3. The most-starred option in two of six layers is the copyleft one.** LibreTranslate
(**17,840★, AGPL-3.0**) and Weblate (6,180★, GPL-3.0) both top their categories. The permissive
answers are **quieter**: `argos-translate` (MIT, 6,691★) *is* LibreTranslate's engine without the
AGPL API wrapper, and **Pontoon** (BSD-3-Clause, 1,679★) is the TMS. In this layer, sorting by
stars sorts **away** from what Globant can ship.

**4. `traduora/traduora` does not exist.** The path returned by an aggregator **422s** against the
search API. The real project is **`ever-co/traduora`** (AGPL-3.0, 2,140★). Eighth addition to
the rename ledger below.

**5. `NOASSERTION`/`null` resolved in four different directions in one pass** — confirming the
ninth pass's inverted rule that a missing badge is *the absence of a verdict*, not a bad licence:
`marian` → **MIT in `LICENSE.md`** (wrong filename); `icu`/`cldr`/`message-format-wg` →
**Unicode-3.0** (a real, permissive, OSI-approved licence GitHub simply does not badge);
`python-fluent` → **Apache-2.0**; `formatjs` → **no root licence file at all**, MIT declared
**per package** (`packages/intl/package.json` → `"license": "MIT"`), which is why the badge is
`null` rather than `NOASSERTION`. And `lingodotdev/lingo.dev` keeps its licence in **`LICENSE.md`**
while its root `readme.md` is a **22-byte pointer file** containing the string
`packages/cli/README.md` — a naive README fetch returns nothing at all.

### Rename ledger addition (sixteenth pass)

| Cited as | Actually | Evidence |
|---|---|---|
| `traduora/traduora` | **`ever-co/traduora`** (AGPL-3.0, 2,140★) | search API **422** on the former; the latter resolves, pushed 2026-11-24 |

### Method notes from this pass — three new ways to be wrong

1. **`huggingface.co` is proxy-dead from this session (HTTP 000 on both `/api/models/…` and
   `/raw/…`).** Any claim about model-weight licensing therefore cannot be byte-proven here. This
   pass marks the one such claim (NLLB) as secondary-sourced rather than promoting it to a finding.
   A GitHub-only verification plane **cannot close the weights question** — and the weights are
   what translate.
2. **A licence file can be a *multi-licence declaration*.** Byte-reading the first 400 bytes of
   `LICENSE` is the method the earlier passes established, and on Tolgee it returns `Apache
   License` — the correct answer is the opposite. When a root licence mentions a **directory**,
   the probe is not finished until that directory's own licence is read.
3. **The licence may not be in a file named `LICENSE`.** Two rows this pass: `marian` → `LICENSE.md`,
   `lingo.dev` → `LICENSE.md`. A 404 on `LICENSE` is not evidence of an unlicensed project.

---

## Decimoséptimo pase — 2026-11-24 — el límite del documento de registro fiscal

> **El tema: lo que el agente puede *emitir en nombre del Estado*.** Dieciséis pases construyeron
> ocho límites — lectura, escritura, procedencia, contención, borrado, accesibilidad, pesos, huella
> e idioma. Todos los decide, en última instancia, quien construye el sistema. **Este no.** Un
> documento fiscal electrónico no es válido porque el software lo diga: es válido porque una
> autoridad tributaria lo acepta, con un formato que ella fija y unas reglas que ella publica.
>
> **Medido antes de buscar**, sobre los nueve archivos y en los dos idiomas de la KB:
> `Peppol` **0** · `AS4` **0** · `EN 16931` **0** · `UBL` **0** (con límite de palabra) ·
> `Factur-X` **0** · `ZUGFeRD` **0** · `Schematron` **0** · `CFDI` **0** · `NF-e` **0** ·
> `Verifactu` **0** · `KSeF` **0** · `FatturaPA` **0** · `ViDA` **0** · `SAF-T` **0** ·
> `EDIFACT` **0** · `X12` **0** · `GS1` **0** · `CTC` **0**.
> **No fue un cero limpio, y el resto importa:** `facturacion` **25** y `e-invoic` **5** ya estaban,
> desde el pase once — tres repos de *localización fiscal* LATAM en GitLab
> (`dansanti/facturacion_electronica`, `odoocoop/…`, `torresoftware/apidian2020`) y los módulos
> `OCA/l10n-*`. Es decir: **la KB tenía el módulo de localización y no tenía ni el formato, ni el
> validador, ni el transporte, ni el modelo de autorización.** Tenía el enchufe y le faltaba la red.

**Instrumento de este pase.** `api.github.com` responde **403** desde esta sesión para repos fuera
del alcance de la sesión, pero `gh api -X GET search/repositories -f q='repo:owner/name …'`
devuelve **estrellas + SPDX + `pushed_at` + `default_branch` + `archived` en una sola llamada** y
acepta varios `repo:` por consulta. Toda licencia `NOASSERTION`/`null` se resolvió **leyendo los
bytes** por GET con rango sobre `raw.githubusercontent.com` (`HEAD` sigue bloqueado por el proxy).
Dos repos se **clonaron** (`--depth 1`) para inspeccionar el árbol, porque la pregunta no era qué
licencia declara el repo sino **qué archivos de terceros empaqueta**.

### Las dos sintaxis de la misma norma no validan igual — probado byte a byte

EN 16931 define **un** modelo semántico de factura y **dos** vinculaciones de sintaxis: **UBL**
(OASIS) y **CII** (UN/CEFACT). Los artefactos oficiales de validación —los *Schematron* que deciden
si una factura pasa— se publican en
[`ConnectingEurope/eInvoicing-EN16931`](https://github.com/ConnectingEurope/eInvoicing-EN16931).
Se leyeron los de la versión **1.3.17** (tag `validation-1.3.17`, commit
`6e35e0ab8b09eb183f7d84b282e24ef95f9f5715`) y **las dos vinculaciones implementan la misma regla de
negocio con aritmética distinta**:

| Regla | UBL (`EN16931-UBL-validation.sch`) | CII (`EN16931-CII-validation.sch`) | Consecuencia |
|---|---|---|---|
| **BR-CO-17** | `abs(cbc:TaxAmount) - 1 < round(…)` — **estricto** | `abs(ram:CalculatedAmount) - 1 <= round(…)` — **inclusivo** | Una factura desviada **exactamente 1,00** unidad monetaria **pasa en CII y falla en UBL**. Un carácter de diferencia en el artefacto oficial. |
| **BR-S-08** | `TaxableAmount - 1 < suma … and TaxableAmount + 1 > suma` — **tolerancia ±1** | `xs:decimal(ram:BasisAmount) = (round(…) …)` — **igualdad estricta** contra sumandos redondeados uno a uno | La base imponible del desglose de IVA admite holgura en UBL y **ninguna** en CII. |

**Por qué esto no es trivia de implementación.** La conversión UBL↔CII es exactamente lo que hace
falta en Peppol, en XRechnung, en Factur-X y en cualquier integración ViDA; es también el primer
trabajo que se le pedirá a un agente en esta capa. **Una conversión fiel puede invertir la validez
sin tocar un solo número.** De ahí la regla de redacción de propuestas:

> **«Cumple EN 16931» no significa nada sin tres datos: qué vinculación (UBL o CII), qué versión de
> artefactos (1.3.17 ≠ 1.3.14) y qué conjunto de reglas encima (CEN, Peppol BIS, XRechnung,
> PINT-SG).** Las reglas nacionales son *forks* de las de CEN, no capas sobre ellas.

### Las reglas oficiales son EUPL-1.2 — sexta aparición de la misma regla de licencia

`ConnectingEurope/eInvoicing-EN16931` — **EUPL-1.2**, leído byte a byte: `LICENSE.txt`, **13 871 B**,
encabezado `Licensed under European Union Public Licence (EUPL) version 1.2`. GitHub lo muestra como
`NOASSERTION`. **La EUPL es recíproca**: quien *empaqueta* los artefactos distribuye obra EUPL.

> **El SPDX de un repo describe su código; no dice nada de los datos que empaqueta, los pesos que
> descarga ni el servicio al que llama.** Pesos (pase 12), AUP (pase 12), SOM-1.0 (pase 13), datos de
> intensidad de red (pase 15), `ee/` (pase 16) — y ahora **las reglas de la propia norma**. Es la
> primera vez que lo empaquetado **es el producto**: un validador sin reglas no valida nada.

### El repo de 1★ que documenta la pila de licencias mejor que los de 200★

| Repo | Licencia (verificada) | ★ | Último push | Rama por defecto | Qué es |
|---|---|---|---|---|---|
| [einvoice-validator/einvoice-validator](https://github.com/einvoice-validator/einvoice-validator) | **código MIT** (`LICENSE`, 1 092 B); *crates* publicados: `MIT AND EUPL-1.2 AND LicenseRef-OASIS-Copyright-Notice AND LicenseRef-UN-CEFACT-Copyright-Notice AND W3C-19980720` | 1 | 2026-11-23 | `main` | Validador EN 16931 (UBL+CII), Peppol BIS 3.0 y Factur-X/ZUGFeRD en Rust. CLI, librería y WASM/npm |
| [attestwire/en16931](https://github.com/attestwire/en16931) | **MIT** | 1 | 2026-10-04 | `main` | Validador y generador EN 16931 en TypeScript, **cero dependencias** |

**Dos maneras de entregar validación EN 16931, y el intercambio es exactamente opuesto.**

1. **Empaquetar los artefactos oficiales.** `einvoice-validator` *vendoriza sin modificar* los dos
   conjuntos 1.3.17 (**364 archivos**, con `SHA256SUMS`, `README` de procedencia y `LICENSE.txt`
   propio por directorio), y declara por *crate* la **expresión compuesta de cinco términos** de la
   tabla. Fidelidad perfecta a la regla oficial; a cambio, **tu binario lleva EUPL-1.2 dentro** más
   los avisos de copyright de OASIS, UN/CEFACT y W3C de los esquemas UBL 2.1 y CII D16B. El
   `Cargo.toml` del *workspace* dice `license = "MIT"` **y es cierto del código**: la expresión
   compuesta vive en los *crates* que sí empaquetan (`einvoice-validator`, `einvoice-cli`,
   `einvoice-wasm`). **La insignia del repo y lo que se distribuye no son la misma cosa.**
2. **Reimplementar las reglas.** `attestwire/en16931` no contiene **ni un solo `.sch` ni `.xslt`**
   (contado: **0**). Reescribe las reglas en TypeScript — sus propios tests razonan sobre el medio
   céntimo de `BR-S-09` y sobre que `CEN-EN16931-CII.sch` usa `<=` donde UBL no. Licencia limpia
   (MIT puro, sin herencia EUPL); a cambio **pasas a ser el autor de las reglas** y heredas la
   divergencia cada vez que CEN publica 1.3.18.

**Lo que `einvoice-validator` *no* empaqueta es igual de instructivo**, y es el inventario de
derechos que nadie más de esta capa escribe: los esquemas **XAdES de ETSI** (el entregable no
permite reproducción sin permiso escrito), los **CII D22B de UNECE** (publicados **sin aviso ni
licencia**, luego sin derecho de redistribución) y los archivos **Peppol BIS 3.0** (se descargan en
tiempo de test, no se redistribuyen). Corpus de pruebas: **5 005 archivos**.

### El transporte: una sola pila permisiva, y es de un solo autor

| Repo | Licencia (verificada) | ★ | Push | Rama | Papel |
|---|---|---|---|---|---|
| [phax/phase4](https://github.com/phax/phase4) | **Apache-2.0** (`LICENSE`, 10 173 B) | 246 | 2026-11-23 | `master` | Cliente y servidor **AS4** embebible; perfiles Peppol y CEF eDelivery incorporados |
| [phax/phoss-ap](https://github.com/phax/phoss-ap) | **Apache-2.0** | 59 | **2026-11-24** | `main` | *Access Point* Peppol completo y autónomo sobre phase4 |
| [phax/peppol-commons](https://github.com/phax/peppol-commons) | **Apache-2.0** | 51 | 2026-11-23 | `master` | Identificadores, *codelists*, SBDH, cliente SMP/SML, MLR/MLS |
| [phax/phoss-smp](https://github.com/phax/phoss-smp) | **MPL-2.0 el *backend*, Apache-2.0 el resto** (`LICENSE.md`, **347 B**) | 216 | 2026-11-23 | `master` | Servidor **SMP** Peppol/OASIS BDXR |
| [phax/ph-ubl](https://github.com/phax/ph-ubl) | **Apache-2.0** | 142 | 2026-11-23 | `master` | Lectura/escritura UBL 2.0–2.4 con validación de esquema |
| [phax/ph-schematron](https://github.com/phax/ph-schematron) | **Apache-2.0** | 137 | 2026-11-23 | `master` | Motor Schematron (XSLT y nativo) — **el que compila las reglas de CEN** |
| [OxalisCommunity/oxalis-ng](https://github.com/OxalisCommunity/oxalis-ng) | **EUPL-1.1-or-later** — declarada **solo en la cabecera del `pom.xml`** | 53 | 2026-10-04 | `master` | *Access Point* Peppol de la comunidad noruega (NorStella) |
| [OxalisCommunity/oxalis](https://github.com/OxalisCommunity/oxalis) | **sin archivo de licencia en la raíz** — `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `NOTICE` → **404** | 150 | 2026-04-16 | `master` | Oxalis clásico. **Su propio README dice: usa Oxalis-NG para toda implementación nueva** |
| [holodeck-b2b/Holodeck-B2B](https://github.com/holodeck-b2b/Holodeck-B2B) | **GPL-3.0** | 93 | 2026-09-09 | `master` | Mensajería AS4 ebMS3 |
| [iterasdev/peppol-py](https://github.com/iterasdev/peppol-py) | **0BSD** | 10 | 2026-10-19 | `master` | Cliente Peppol en Python — **clase de licencia nº 14 en esta KB** |
| [dbkosky/as4](https://github.com/dbkosky/as4) | **Apache-2.0** | 3 | 2026-09-26 | `master` | Implementación AS4 mínima |
| [OpenAS2/OpenAs2App](https://github.com/OpenAS2/OpenAs2App) | **GPL-3.0** | 243 | 2026-11-16 | `master` | **AS2** — el transporte real del EDI norteamericano |

**La forma del hallazgo.** La esquina de transporte de este plano es **estructuralmente copyleft**
salvo por un autor: Oxalis-NG es EUPL, Holodeck B2B y OpenAS2 son GPL-3.0, Domibus (de la Comisión
Europea) es EUPL-1.2. **La única pila AS4/Peppol permisiva y mantenida es la de Philip Helger**, y
eso es un riesgo de concentración que hay que decir en voz alta en una propuesta, no un detalle.
**Quinta aparición del patrón «archivado/desaconsejado pero recomendado»**, con una variante nueva:
Oxalis (150★) no está archivado — **su propio README desaconseja usarlo** mientras sigue siendo el
primer resultado de búsqueda, y además **no tiene archivo de licencia**.

**Sexta vía de resolución de licencia, nueva en esta KB.** Oxalis-NG no tiene `LICENSE`: la licencia
está en la **cabecera del `pom.xml`** (`Licensed under the EUPL, Version 1.1 or – as soon they …`).
Orden de desempate actualizado: (1) `SPDX-License-Identifier` en el manifiesto, (2) directorio REUSE
`LICENSES/<SPDX>.txt`, (3) lectura byte a byte + tamaño, (4) clasificadores de PyPI,
(5) **cabecera del manifiesto de construcción (`pom.xml`, `build.gradle`, `*.csproj`)**.

### Validadores nacionales y formato híbrido (EMEA)

| Repo | Licencia | ★ | Push | Qué resuelve |
|---|---|---|---|---|
| [itplr-kosit/validator](https://github.com/itplr-kosit/validator) | **Apache-2.0** | 199 | 2026-11-17 | Motor de validación XSD+Schematron del **KoSIT** alemán — el de referencia para **XRechnung** |
| [itplr-kosit/validator-configuration-xrechnung](https://github.com/itplr-kosit/validator-configuration-xrechnung) | **Apache-2.0** | 120 | 2026-11-17 | La **configuración** XRechnung para ese motor: escenarios, reglas y versiones |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | **Apache-2.0** | 498 | 2026-11-23 | Librería, validador y herramienta **Factur-X / ZUGFeRD / Order-X** en Java |
| [akretion/factur-x](https://github.com/akretion/factur-x) | **BSD-3-Clause** (`LICENSE.txt`, 1 508 B; `NOASSERTION` en la insignia) | 317 | 2026-11-19 | Factur-X en Python: incrusta y extrae el XML del PDF/A-3 |

**Motor y reglas se licencian por separado, y conviene.** El motor de KoSIT es Apache-2.0; la
configuración XRechnung, Apache-2.0; **las reglas CEN que hay debajo, EUPL-1.2**. Es exactamente la
separación que permite entregar: se distribuye el motor permisivo y se **referencia** el paquete de
reglas en lugar de incrustarlo (`einvoice-validate rules fetch xrechnung` hace esto mismo contra el
registro de KoSIT).

### LATAM — el modelo de autorización previa, con la pila realmente disponible

| Repo | País | Licencia (verificada) | ★ | Push | Nota |
|---|---|---|---|---|---|
| [thegreenter/greenter](https://github.com/thegreenter/greenter) | 🇵🇪 Perú (SUNAT) | **MIT** | 378 | 2026-11-16 | **La librería fiscal LATAM permisiva más estrellada de este pase** |
| [giansalex/lycet](https://github.com/giansalex/lycet) | 🇵🇪 Perú | **MIT** | 106 | 2026-11-10 | API REST sobre Greenter — **la superficie que un agente puede llamar** |
| [thegreenter/ubl-validator](https://github.com/thegreenter/ubl-validator) | 🇵🇪 Perú | **MIT** | 16 | 2026-09-02 | Validación UBL antes de enviar a SUNAT |
| [nfephp-org/sped-nfe](https://github.com/nfephp-org/sped-nfe) | 🇧🇷 Brasil | **LGPL-3.0** (`LICENSE.md`, 8 851 B; insignia `NOASSERTION`) | 1 637 | 2026-11-23 | La librería NF-e de referencia — **copyleft débil, no permisiva** |
| [akretion/nfelib](https://github.com/akretion/nfelib) | 🇧🇷 Brasil | **MIT** | 224 | 2026-11-05 | Enlaces Python generados desde los XSD oficiales (NF-e, CT-e, …) |
| [erpbrasil/erpbrasil.edoc](https://github.com/erpbrasil/erpbrasil.edoc) | 🇧🇷 Brasil | **MIT** | 32 | 2026-11-18 | Transmisión de documentos electrónicos a SEFAZ |
| [edueevaristo/reforma-tributaria-api](https://github.com/edueevaristo/reforma-tributaria-api) | 🇧🇷 Brasil | **MIT** | 1 | **2026-11-24** | IBS/CBS por ítem según **NT 2025.002**, validado contra el XSD oficial; incluye *mocks* WireMock de SEFAZ |
| [grupomg-tech/calculadora-reforma-tributaria](https://github.com/grupomg-tech/calculadora-reforma-tributaria) | 🇧🇷 Brasil | **MIT** | 3 | 2026-11-02 | Simulador IBS/CBS/IS — **declara no ser la calculadora oficial de la Receita** |
| [OCA/l10n-brazil](https://github.com/OCA/l10n-brazil) | 🇧🇷 Brasil | **AGPL-3.0** | 376 | 2026-11-24 | Localización Odoo. **Rama por defecto `19.0`**, no `main` |
| [phpcfdi/sat-ws-descarga-masiva](https://github.com/phpcfdi/sat-ws-descarga-masiva) | 🇲🇽 México | **MIT** | 198 | 2026-09-20 | Descarga masiva de CFDI desde el SAT |
| [nodecfdi/cfdi-core](https://github.com/nodecfdi/cfdi-core) | 🇲🇽 México | **MIT** | 4 | 2026-11-23 | Núcleo CFDI en TypeScript |
| [LibreDTE/libredte-lib-core](https://github.com/LibreDTE/libredte-lib-core) | 🇨🇱 Chile | **AGPL-3.0** | 228 | 2026-11-19 | Núcleo DTE del SII. **No permisivo** |
| [LibreDTE/libredte-api-client-python](https://github.com/LibreDTE/libredte-api-client-python) | 🇨🇱 Chile | **LGPL-3.0** | 10 | 2026-11-24 | Cliente del servicio alojado |
| [reingart/pyafipws](https://github.com/reingart/pyafipws) | 🇦🇷 Argentina | **LGPL-3.0** | 366 | **2025-07-20** | Facturación AFIP/ARCA. **Sin push desde hace ~16 meses** — el riesgo es el país que más cambia de interfaz |

**El mapa de licencias de LATAM es el inverso del de EMEA y hay que decirlo en la propuesta.** En
EMEA el *transporte* es copyleft y el *validador* tiene opción permisiva; en LATAM **los núcleos
nacionales más usados son copyleft** (sped-nfe LGPL-3.0, LibreDTE AGPL-3.0, OCA AGPL-3.0, pyafipws
LGPL-3.0) y **la única pila nacional permisiva y viva es la peruana** (Greenter + Lycet + ubl-validator,
MIT las tres). Para Brasil, la vía permisiva existe pero es **otra**: `nfelib` (MIT) + `erpbrasil.edoc`
(MIT), no `sped-nfe`.

### APAC — SDK de un régimen de autorización, con el riesgo de obsolescencia medido

| Repo | Licencia | ★ | Push | Nota |
|---|---|---|---|---|
| [klsheng/myinvois-php-sdk](https://github.com/klsheng/myinvois-php-sdk) | **MIT** | 103 | 2026-01-08 | SDK MyInvois (🇲🇾 LHDN) más estrellado y permisivo |
| [zahidaramai/MyInvoice-SDK-Middleware](https://github.com/zahidaramai/MyInvoice-SDK-Middleware) | **MIT** | 13 | 2026-11-03 | Pasarela REST: autenticación, firma y envío |
| [farhan-syah/myinvois-client](https://github.com/farhan-syah/myinvois-client) | **LGPL-3.0** | 51 | 2025-10-28 | Cliente TypeScript |
| [amaseng/myinvois-open-sdk](https://github.com/amaseng/myinvois-open-sdk) | **Apache-2.0** | 31 | **2024-10-10** | **Dos años sin push**, y el SDK oficial publicó la versión **1.0 en septiembre de 2026**: permisivo pero **desfasado respecto del régimen que implementa** |
| [deadboy18/myinvois-docs](https://github.com/deadboy18/myinvois-docs) | **`NOASSERTION` sin resolver** | 10 | 2026-11-23 | Espejo de documentación. Se registra **sin veredicto**, no como permisivo |

**La trampa específica de esta capa**: aquí la licencia no es el primer filtro, **la fecha de push
lo es**. Un SDK fiscal desfasado no «funciona peor»: produce documentos **rechazados**. El
Apache-2.0 de `amaseng` es el más limpio de los cinco y el **menos utilizable hoy**.

### La capa de extracción — donde sí hay repos grandes, y no son agentes

| Repo | Licencia | ★ | Push | Nota |
|---|---|---|---|---|
| [invoice-x/invoice2data](https://github.com/invoice-x/invoice2data) | **MIT** | 2 254 | **2026-11-24** | Extracción de datos de facturas por plantillas (PDF/texto/imagen). El repo más estrellado del pase |
| [invoicerr-app/invoicerr](https://github.com/invoicerr-app/invoicerr) | **AGPL-3.0** | 735 | 2026-11-24 | Facturación autoalojada. Rama por defecto **`dev`** |

**Hallazgo negativo, medido y relevante para la propuesta:** la búsqueda de *agentes* de cuentas por
pagar devolvió **productos comerciales** (Basware InvoiceAI y su Supplier Agent de feb-2026, la
compra de Rossum por Coupa anunciada en may-2026, Tipalti, Stampli, Vic.ai, AppZen, Ramp) y **ningún
agente open source específico de facturación electrónica**. Lo abierto de este plano **no es el
agente: son las primitivas de cumplimiento** —formato, validador, transporte, firma—. Esa es
exactamente la división de trabajo que hace vendible el encargo (ver `compose/patterns.md`,
Receta 32). ⚠️ *Secundario: listado de proveedores a nivel de snippet, no verificado en primario.*

### Ramas por defecto de este pase — el `main` ciego habría fallado 6 veces

De las **46 direcciones** verificadas en este pase (**42 nuevas** para la KB), **la rama por defecto no fue `main` en 6 casos no obvios**:
`apache/ofbiz-framework` → **`trunk`**, `frappe/erpnext` → **`develop`**,
`OCA/l10n-brazil` → **`19.0`** (¡un número de versión!), `invoiceninja/invoiceninja` →
**`v5-stable`**, `invoicerr-app/invoicerr` → **`dev`**, `LibreDTE/libredte-app-community` →
**`legacy`**, además de los muchos `master` de la pila `phax/*`. `gh api search/repositories`
devuelve `default_branch` **en la misma llamada** que la licencia, así que construir un `raw` URL
sobre `main` por defecto es un error evitable, no una fatalidad.

## Decimoctavo pase — 2026-11-24 — la capa del calendario: la base horaria, los festivos y el día hábil

> **34 direcciones verificadas el 2026-11-24, 29 nuevas para la KB.** Canal: `gh api -X GET
> search/repositories` con varios `repo:` por consulta (SPDX, estrellas, `default_branch`,
> `pushed_at`, `archived` en una sola llamada), porque **`api.github.com` y `gh api repos/<x>`
> responden 403** para repos fuera del alcance de esta sesión. Toda insignia `NOASSERTION`/`NONE` se
> resolvió **leyendo los bytes** del `LICENSE` por `raw.githubusercontent.com`.
>
> **Por qué esta capa es nueva y no una reformulación de la durabilidad que la KB ya tenía.** La KB
> tiene desde hace pases los **motores de ejecución durable** —`temporalio/temporal` (MIT, 24 518★),
> `restatedev/restate`, `dbos`— que responden «qué pasa si el agente se muere a mitad de un proceso
> de 40 pasos». **Eso es resiliencia del orquestador, no corrección del calendario.** Temporal
> reintenta un paso con total fiabilidad **en el instante equivocado** si la zona, el festivo o la
> versión de tzdata están mal. Medido: `tzdata` 0, `IANA` 0, `ISO 8601` 0, `día hábil` 0, `cron` 0,
> `RFC 5545` 0, `day count` 0 en los nueve archivos antes de este pase.

### La fuente de verdad (2) — y su licencia depende de qué archivos copies

| Repo | Licencia (leída por bytes) | ★ | Último push | Nota |
|---|---|---|---|---|
| [eggert/tz](https://github.com/eggert/tz) | **Dominio público**, con excepción BSD-3-Clause | 1 938 | 2026-11-23 | `LICENSE` son **252 B**: «*Unless specified below, all files in the tz code and data (including this LICENSE file) are in the public domain. If the files `date.c`, `newstrftime.3`, and `strftime.c` are present, they contain material derived from BSD and use the BSD 3-clause license*». Es el repositorio **aguas arriba** del tzdb; `data.iana.org` está **bloqueado por el proxy (403)** desde esta sesión, y este repo es el mismo artefacto con igual autoridad. |
| [python/tzdata](https://github.com/python/tzdata) | **Apache-2.0** (insignia `NOASSERTION`) | 126 | 2026-11-01 | El tzdb empaquetado para PyPI. `LICENSE` (625 B) con copyright **2020 Paul Ganssle (Google)** y **2026 Stan Ulbrych**: el relevo de mantenimiento es visible en el archivo. Es la dependencia que decide la respuesta cuando el contenedor **no trae** `/usr/share/zoneinfo`. |

> **Dominio público no es estrictamente mejor que Apache-2.0** —sin concesión de patentes, sin
> renuncia de garantía—, regla que esta KB ya registró en el pase ocho con los artefactos de NIST.
> Aquí reaparece con una vuelta de tuerca: **la licencia de `eggert/tz` es condicional a la presencia
> de tres archivos**, así que un vendor-in parcial puede cambiar el régimen sin que nadie lo note.

### El formato y la localización (2, ya en la KB — aquí con la licencia leída y el papel corregido)

| Repo | Licencia | ★ | Push | Lo que hay que saber |
|---|---|---|---|---|
| [unicode-org/cldr](https://github.com/unicode-org/cldr) | **Unicode V3** para los datos; **UTS #35 restringido** | 1 172 | 2026-11-24 | Un repositorio, **dos regímenes**: ver abajo. |
| [unicode-org/icu](https://github.com/unicode-org/icu) | insignia `NOASSERTION` | 3 652 | 2026-11-24 | El consumidor de CLDR que llevan dentro Java, .NET, Node y los navegadores. **Es el eslabón que forzó el apaño de tzdb de 2026.** |

**La licencia de CLDR, por bytes (`LICENSE`, 3 193 B), y es el hallazgo de licencia nº 2 del pase.**
Sobre UTS #35 —el documento de la norma LDML— dice: «*permission must be obtained from Unicode, Inc.
prior to any reproduction, modification, or other use not permitted by the Unicode Terms of Use*» y
«*You may not make copies of or modifications to this publication for public distribution, or
incorporate it in whole or in part into any product or publication without the express written
permission of Unicode*», con una única salvedad para comentar y forkear **dentro del repositorio**.
Y después: «*All other content in this repo is released under UNICODE LICENSE V3*», que sí es una
concesión permisiva estilo MIT sobre «Data Files» y «Software».
**Traducción operativa: los datos de locale se pueden empaquetar y vender; el texto de la norma no se
puede pegar en un entregable de cliente.** Séptima aparición de la regla de esta KB —*el SPDX de un
repo describe su código, no lo que empaqueta*— y la segunda, tras el pase diecisiete, en que **lo
empaquetado es el producto**.

### Los datos de festivos (6) — donde la licencia del dato se separa de la del código

| Repo | Licencia (verificada) | ★ | Rama | Push | Nota |
|---|---|---|---|---|---|
| [vacanza/holidays](https://github.com/vacanza/holidays) | **MIT** | 1 997 | **`dev`** | 2026-11-24 | El sucesor de `dr-prodigy/python-holidays`. Push **el día de hoy**; es el más vivo de la capa. **Su rama por defecto es `dev`**: un clon ciego de `main` falla. |
| [commenthol/date-holidays](https://github.com/commenthol/date-holidays) | **`(ISC AND CC-BY-SA-4.0)`** — declarado en `package.json` | 1 122 | `master` | 2026-11-19 | **Los datos son share-alike.** Ver abajo. |
| [nager/Nager.Date](https://github.com/nager/Nager.Date) | **MIT** | 1 441 | `main` | 2026-11-18 | .NET. La biblioteca es MIT; **el servicio HTTP alojado tiene sus propias condiciones** y no se verificó en este pase — no lo cotice como si fuera lo mismo. |
| [focus-shift/jollyday](https://github.com/focus-shift/jollyday) | **Apache-2.0** | 144 | `main` | 2026-11-19 | El fork **mantenido** para Java. |
| [svendiedrichsen/jollyday](https://github.com/svendiedrichsen/jollyday) | insignia `NOASSERTION` | **197** | `master` | **2024-05-01** | El original. **Más estrellas que el fork vivo y 2,5 años sin push.** |
| [workalendar/workalendar](https://github.com/workalendar/workalendar) | **MIT** | 946 | `master` | **2024-04-12** | Cálculo de días laborables en Python. **No está archivado**, así que la forja lo muestra vivo. |

**El hallazgo de licencia nº 1 del pase, y es el contraejemplo limpio del pase diecisiete.**
`commenthol/date-holidays` **declara él mismo una expresión compuesta**: su `package.json` dice
`"license": "(ISC AND CC-BY-SA-4.0)"`, y su `LICENSE` (13 715 B) explica el porqué en la primera
línea: «*The data contained in `holidays.yaml` is available under CC BY-SA 4.0 … as the data obtained
relies on wikipedia articles. The required attribution can be found inside the file. All other code
is Copyright (c) 2015 commenthol and available under ISC*».
**El código es permisivo y los festivos son copyleft de datos.** El pase diecisiete escribió que
«ninguno de los de 200★+ de la capa publica una expresión compuesta»; **aquí uno de 1 122★ sí la
publica**, y por eso GitHub lo marca `NOASSERTION`. **Tercera dirección de resolución para
`NOASSERTION`: no es desidia ni es permisivo-oculto, es una expresión compuesta honesta.**
Consecuencia para Globant: **empaquetar `holidays.yaml` en un producto de cliente arrastra
CC BY-SA 4.0 sobre los datos.** Las alternativas verificadas sin esa carga son `vacanza/holidays`
(MIT) y `focus-shift/jollyday` (Apache-2.0).

> **Un calendario de festivos sin mantenimiento no es código viejo: es código incorrecto.** Los
> festivos los cambia un parlamento, no un commit. `workalendar` y `svendiedrichsen/jollyday` llevan
> más de dos años sin push y **ninguno está archivado**, así que ninguna señal automática lo avisa.
> Decimotercera y decimocuarta entrada en la lista de «recomendado pero no usable» de esta KB.

### La aritmética de fechas (9) — y la insignia que no dice de menos, dice nada

| Repo | Licencia (verificada) | ★ | Rama | Nota |
|---|---|---|---|---|
| [date-fns/date-fns](https://github.com/date-fns/date-fns) | insignia **`NONE`**; **MIT** en npm | **36 663** | `main` | El más grande de la capa. Ver abajo. |
| [moment/luxon](https://github.com/moment/luxon) | **MIT** | 16 457 | `master` | El sucesor recomendado de Moment. |
| [moment/moment-timezone](https://github.com/moment/moment-timezone) | **MIT** | 3 880 | **`develop`** | Empaqueta su **propia copia** de tzdata: **un eslabón más que versionar**. |
| [python-pendulum/pendulum](https://github.com/python-pendulum/pendulum) | **MIT** | 6 685 | `master` | Renombrado desde `sdispater/pendulum`. |
| [arrow-py/arrow](https://github.com/arrow-py/arrow) | **Apache-2.0** | 9 053 | `master` | Push 2026-06-22. |
| [dateutil/dateutil](https://github.com/dateutil/dateutil) | **Apache-2.0 *y* BSD-3-Clause** | 2 647 | `master` | Ver abajo. |
| [nodatime/nodatime](https://github.com/nodatime/nodatime) | **Apache-2.0** | 3 007 | `main` | .NET; el modelo de tipos más estricto de la capa. |
| [JodaOrg/joda-time](https://github.com/JodaOrg/joda-time) | **Apache-2.0** | 4 977 | `main` | Java pre-`java.time`; sigue con push (2026-10-28). |
| [HowardHinnant/date](https://github.com/HowardHinnant/date) | **MIT, por archivo** | 3 441 | `master` | Ver abajo. |

**`date-fns`: la insignia `NONE` es literalmente correcta sobre la raíz del repositorio.** Cinco
rutas probadas —`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `license.md`, `LICENCE`— devuelven **404**, y
el `package.json` de la raíz es `@date-fns/root`, `"version": "0.0.0"`, `"private": true`, **sin campo
`license`**: es el manifiesto de un monorepo, no del paquete. El artefacto publicado sí declara:
`https://registry.npmjs.org/date-fns/latest` → **`4.4.0`, `license: MIT`**. **Se resuelve en el
registro, no en la forja.** Esta KB ya usaba los clasificadores de PyPI como canal independiente de
la forja; **ahora queda probado en npm y en la dirección contraria: la forja no dice de menos, no
dice nada, y el registro es la autoridad.**

**`dateutil` es un *AND*, no un *OR*, y eso es lo inusual.** `LICENSE` (2 889 B) abre con Apache-2.0
y en la línea 54 remata: «*The above BSD License Applies to all code, even that also covered by
Apache 2.0*». La mayoría de los duales son disyuntivos («elija una»); **este es conjuntivo: ambas
aplican a la vez**. Permisivo por las dos vías, pero una auditoría que anote solo «Apache-2.0»
describe mal el archivo.

**`HowardHinnant/date`: licenciado archivo por archivo, sexta vía de resolución de esta KB.**
`LICENSE.txt` (1 637 B): «*The source code in this project is released using the MIT License. There
is no global license for the project because each file is licensed individually*». **No existe una
licencia del proyecto**; el vendor-in parcial debe leer la cabecera de cada archivo que copie. Es la
biblioteca de la que salió `std::chrono`, así que su semántica está dentro de todo C++20 moderno.

### La norma y la recurrencia (5)

| Repo | Licencia (verificada) | ★ | Rama | Nota |
|---|---|---|---|---|
| [tc39/proposal-temporal](https://github.com/tc39/proposal-temporal) | **BSD de Ecma International**, con **no-concesión** explícita de patentes de terceros | 3 703 | `main` | Ver abajo. |
| [js-temporal/temporal-polyfill](https://github.com/js-temporal/temporal-polyfill) | **ISC** | 798 | `main` | El polyfill con el que se usa hoy. |
| [jkbrzt/rrule](https://github.com/jkbrzt/rrule) | **BSD-3-Clause ×2** | 3 753 | `master` | Recurrencia **RFC 5545** en JS. Insignia `NOASSERTION` por el nombre `LICENCE` (ortografía británica) y por **dos avisos apilados**: el propio y el de `python-dateutil`, que cubre `./rrule.js` y `./test/tests.js`. Permisivo por ambas vías. |
| [ical4j/ical4j](https://github.com/ical4j/ical4j) | **BSD-3-Clause** | 844 | **`develop`** | iCalendar en Java. |
| [sabre-io/vobject](https://github.com/sabre-io/vobject) | **BSD-3-Clause** | 603 | `master` | iCalendar/vCard en PHP; la base de muchos servidores CalDAV. |

**Ojo con `temporal`: en esta KB la palabra nombra dos cosas que no tienen nada que ver.**
`temporalio/temporal` (MIT, 24 518★) es un **motor de ejecución durable**, y ya estaba en la KB.
`tc39/proposal-temporal` es la **API de fecha y hora de JavaScript**. Son capas distintas, problemas
distintos y dueños distintos. **Nunca las cite por el nombre corto en una propuesta.**

**Y la licencia de la norma JS retiene patentes a propósito.** El `LICENSE` de `tc39/proposal-temporal`
(Ecma International) concede «*the "BSD License"*» y acto seguido avisa: «*This Software may be
subject to third party rights (rights from parties other than Ecma International), including patent
rights, and no licenses under such third party rights are granted under this license even if the
third party concerned is a member of Ecma International*». **Es permisiva en copyright y
expresamente silenciosa —o peor— en patentes**, lo que la sitúa por debajo de Apache-2.0 en el mismo
eje que la KB midió en el pase ocho para el dominio público.

### El día hábil como convención financiera (1), y el planificador (2)

| Repo | Licencia | ★ | Rama | Por qué está aquí |
|---|---|---|---|---|
| [lballabio/QuantLib](https://github.com/lballabio/QuantLib) | **BSD-style** (insignia `NOASSERTION`) | 7 799 | `master` | `LICENSE.TXT` son **8 961 B**: ~200 líneas de titulares de copyright —hasta **2026**— antes del grant de redistribución estilo BSD de 3 cláusulas, y avisos de **código de terceros embebido** (el libro de Peter Jäckel, software de la University of Chicago como operador de Argonne, y un conjunto de números de Joe y Kuo «*under a BSD-style license*»). **Es la implementación de referencia de los calendarios de mercado y de las convenciones de día hábil y conteo de días**: ahí vive la diferencia entre *Following* y *Modified Following* y entre ACT/360 y 30/360. Si un agente calcula un vencimiento de pago, **esta es la semántica correcta**, no un `+30 días`. |
| [apache/airflow](https://github.com/apache/airflow) | **Apache-2.0** | 47 650 | `main` | El planificador con el que el cliente ya corre sus procesos por lotes. Push **hoy**. |
| [fullcalendar/fullcalendar](https://github.com/fullcalendar/fullcalendar) | **MIT** | 20 790 | `main` | La capa de presentación; **MIT y 20 790★ es la excepción permisiva en una esquina copyleft** (ver `verticals/solutions.md`). |

### El `NEWS` de tzdb leído byte a byte — por qué «la hora correcta» no es una propiedad de su código

`eggert/tz/NEWS` son **266 065 B** y documentan **seis releases en 2026**. Lo que importa:

| Release | Fecha | Cambio de calendario civil | Fecha **legal** | Fecha **modelada** |
|---|---|---|---|---|
| 2026a | 2026-03-01 | Moldavia usa horarios de transición de la UE desde 2022; los TZif «right» dejan de instalarse por defecto | — | — |
| 2026b | 2026-04-22 | **Columbia Británica** a **-07** permanente | **2026-03-09** | **2026-11-01 02:00** |
| 2026c | 2026-07-08 | **Alberta** a **-06** permanente · **Marruecos** a **+00** permanente el **2026-09-20** | **2026-06-18** | **2026-11-01 02:00** |
| 2026d | 2026-09-11 | **Territorios del Noroeste** a **-06** (solo `America/Inuvik`) | **2026-08-21** | **2026-11-01 02:00** |
| 2026e | 2026-09-29 | **Manitoba** a **-05** permanente | **2026-10-31** | **2026-11-01 02:00** |
| 2026f | 2026-10-27 | **Cuba no retrasa el reloj** y se queda en **-04 hasta el 2027-11-07** · **fin de los segundos intercalares** | 2026-11-01 | 2026-11-01 |
| *Unreleased* | — | Se **retiran** los apaños (fechas legales restituidas) · **Groenlandia** retrasa **dos horas** el **2027-10-31** | — | — |

**Las cuatro fechas modeladas son incorrectas a propósito**, y el `NEWS` dice por qué: «*This
temporary hack works around limitations in Unicode CLDR and ICU, and is planned to be removed after
CLDR and ICU are fixed*», contra **CLDR 48 (2025-10-29), 48.1 (2026-01-08), 48.2.1 (2026-07-08) y
48.2.2 (2026-09-21)** e **ICU 78 (2025-10-30), 78.2 y 78.3 (2026-03-17)**.

**El apaño se rompió a sí mismo, y el remedio es un flag de compilación.** `NOTE FOR 2026 TEMPORARY
HACK FOR CLDR AND CANADA`: el apaño «*causes zic in tzcode **2023d through 2026a**, in the default
**slim** mode, to generate a TZif file that does not conform to Internet RFC 9636 §3.3*», y ese
archivo «*causes some TZif readers, **including tzcode itself**, to ignore America/Vancouver's
2026-11-01 02:00 transition from PDT (tm_isdst=1) to MST (tm_isdst=0)*». Remedio documentado:
**`zic -b fat`**. Los mismos apaños esquivan además un fallo de `libstdc++ std::chrono` en **GCC
14.1-14.4, 15.1-15.2 y 16.1** (**GCC bug 124851**), corregido en **GCC 16.2**.

**El límite del daño, declarado por los mantenedores y por eso citable ante un cliente:** «*It does
not affect UT offsets, and affects abbreviations and tm_isdst flags only during the period starting
at the legal transition and ending on 2026-11-01 at 02:00*». **Aritmética de instantes: a salvo.
Abreviatura de zona o rama sobre `isdst`: no.**

**La salida tiene un suelo de versión de un mes.** El bloque `Unreleased` restituye las fechas legales
—`America/Vancouver` 03-09, `America/Edmonton` 06-18, `America/Inuvik` 08-21, `America/Winnipeg`
10-31— porque **CLDR 49 (2026-10-22)** corrigió la limitación, y añade: «*users need CLDR 49+ anyway
for timestamps starting on 11-01*».

**Fin de los segundos intercalares (2026f), que es un cambio de época y no un detalle.** «*No more
leap seconds, and leap second tables no longer expire*»: `zic` **ignora las líneas `Expires`** y
`localtime.c` «*no longer supports 49 leap seconds, as 27 now suffice*». Todo código que valide la
caducidad de una tabla de segundos intercalares **está validando algo que ya no caduca**.

> **Límite declarado de este pase.** `data.iana.org` está **bloqueado por el proxy (403)** y
> `www.rfc-editor.org` **no resuelve** en esta sesión, así que **RFC 9636 (TZif) y RFC 9557 (el
> formato de fecha con la zona entre corchetes) NO se leyeron en primario**: las referencias a
> §3.2 y §3.3 son **citas textuales del `NEWS` de tzdb**, que es primario para la cita y secundario
> para el contenido de la norma. **Pendiente para el próximo pase:** leer RFC 9557 y dejar escrito
> por qué un *offset* (`-03:00`) no es una zona (`[America/Santiago]`) con la fuente en la mano.

### Ramas por defecto de este pase — el `main` ciego habría fallado 19 de 34 veces

`dev`: `vacanza/holidays`. `develop`: `moment-timezone`, `ical4j`, `frappe/erpnext`. `trunk`:
`apache/ofbiz-framework`. **`20.0`**: `odoo/odoo`. `master`: `workalendar`, `date-holidays`, `luxon`,
`dateutil`, `QuantLib`, `rrule`, `vobject`, `python/tzdata`, `svendiedrichsen/jollyday`,
`HowardHinnant/date`, `pendulum`, `arrow`, `Kozea/Radicale`. Tercera vez que esta KB mide esto, y la
proporción empeora: **6/46** en el pase diecisiete, **19/34** aquí.

## Decimonoveno pase — 2026-11-24 — la capa del sistema de registro heredado: lo que el agente tiene que **leer** antes de poder escribir nada

Todo lo de abajo se verificó el 2026-11-24: existencia con `git ls-remote --exit-code`,
estrellas/licencia SPDX/último push/archivado con
`gh api -X GET search/repositories -f q='repo:owner/name ...'`, y **cada NOASSERTION
resuelto leyendo el archivo de licencia byte a byte** por `raw.githubusercontent.com`.

### 1. El hallazgo de licencia que invalida una fila que esta KB habría escrito sin mirar

**OpenRewrite no es "Apache-2.0" a secas, y la diferencia recae exactamente sobre el
modelo de negocio de Globant.**

| Módulo | Licencia (leída byte a byte) | ★ | Push |
|---|---|---|---|
| https://github.com/openrewrite/rewrite (motor) | **Apache-2.0** (`LICENSE` = Apache License 2.0) | 4011 | 2026-11-24 |
| https://github.com/openrewrite/rewrite-spring | **Moderne Source Available License** (`LICENSE.md` → `LICENSE/moderne-source-available-license.md`) | 407 | 2026-11-24 |
| https://github.com/openrewrite/rewrite-migrate-java | **Moderne Source Available License** (idem) | 168 | 2026-11-24 |

La MSAL concede "use, copy, **distribute internally**, and prepare derivative works", y
su cláusula *Limitations* dice textualmente que **no** se puede "make the functionality
of the Software or a Modified version available to third parties as a service", lo que
incluye "offering a product or service, **the value of which derives to any extent from
the value of the Software**". Nombra como ejemplos prohibidos a Sourcegraph Batch
Changes, Amazon Q Code Transformer y Broadcom Application Advisor. Además el Licensor
"reserves the right to update this Agreement from time to time", y la licencia termina
automáticamente ante una violación (con 30 días de cura la primera vez).

**Consecuencia operativa, y hay que decirla sin adornos:** el *motor* de OpenRewrite es
Apache-2.0 y Globant puede construir sobre él; el *catálogo de recetas que lo hace
valioso* para una modernización Java/Spring está bajo una licencia propietaria
source-available cuyo texto apunta a prohibir precisamente el uso en un servicio
facturado a un tercero. **Esto no es un dictamen legal — es la lectura del texto, y
exige revisión de Legales antes de incluir recetas `rewrite-spring` o
`rewrite-migrate-java` en una propuesta.** Nota de método: fuentes secundarias de 2026
afirman que "el motor y las recetas siempre serán open source"; **el archivo en el repo
dice otra cosa**, y el archivo gana. Cada módulo `rewrite-*` se lee por separado: la
licencia del motor **no** se hereda.

### 2. Motores de transformación determinística (la capa que sí es componible)

| Repo | Licencia | ★ | Push | Para qué, en esta capa |
|---|---|---|---|---|
| https://github.com/openrewrite/rewrite | Apache-2.0 | 4011 | 2026-11-24 | Refactor masivo sobre un árbol con tipos (LST), no sobre texto. Es la referencia de "transformación con prueba" — pero ver el carve-out de arriba antes de usar su catálogo |
| https://github.com/ast-grep/ast-grep | MIT | 16687 | 2026-11-24 | Búsqueda y rewrite estructural por patrones sobre tree-sitter, CLI en Rust. **La pieza MIT más grande de esta capa**, y la que acepta cualquier gramática tree-sitter — incluidas las de COBOL de la tabla 3 |
| https://github.com/biomejs/gritql | MIT | 4631 | 2026-11-20 | Lenguaje de consulta para buscar/modificar código. **Movido a la organización `biomejs`**: `getgrit/gritql` todavía resuelve (redirect), así que una propuesta que cite la URL vieja no falla, pero apunta a un hogar que ya no es el canónico |
| https://github.com/joernio/joern | Apache-2.0 | 3664 | 2026-11-24 | Code Property Graph para C/C++/Java/JS/Python/Kotlin/binario. **Límite medido: no tiene frontend COBOL.** No prometer CPG sobre código de mainframe |

### 3. Parseo y análisis de COBOL — y por qué aquí no hay una opción permisiva completa

| Repo | Licencia | ★ | Push | Nota |
|---|---|---|---|---|
| https://github.com/uwol/proleap-cobol-parser | MIT | 211 | 2026-03-01 | Parser ANTLR4 de COBOL. El parser COBOL permisivo más usado — **y lleva ~9 meses sin push**: usable, no vivo |
| https://github.com/yutaro-sakamoto/tree-sitter-cobol | MIT | 39 | 2026-10-29 | Gramática tree-sitter de COBOL mantenida. Es la que conecta COBOL con `ast-grep` |
| https://github.com/Spantree/tree-sitter-cobol-enterprise | **MIT** (badge NOASSERTION, leído byte a byte: "MIT License, Copyright (c) 2026 Spantree Technology Group") | 8 | 2026-04-24 | **IBM Enterprise COBOL con parseo completo de `EXEC CICS` / `EXEC SQL` y nodos AST tipados.** Es la única gramática encontrada que cubre el COBOL que de verdad corre en un banco (CICS+DB2 embebidos), y tiene 8★ |
| https://github.com/eclipse-che4z/che-che4z-lsp-for-cobol | **EPL-2.0** (badge NOASSERTION, leído en `master/LICENSE.md`) | 119 | 2026-11-19 | El servidor de lenguaje COBOL de grado producción (autocompletado, diagnósticos, copybooks). Vivo. **No permisivo** |
| https://github.com/OCamlPro/superbol-studio-oss | **AGPL-3.0 para `src/lsp`** (badge NOASSERTION; `LICENSE.md` licencia **por directorio**) | 49 | 2026-11-19 | La alternativa viva al LSP de che4z — y la parte que uno embebería es AGPL-3.0. Su repo hermano `OCamlPro/superbol-artefacts` es AGPL-3.0 entero |
| https://github.com/spgennard/vscode_cobol | MIT | 52 | 2026-11-23 | Extensión VS Code para COBOL, **JCL** y directivas MF. Vivo y MIT — pero es tooling de editor, no análisis semántico |
| https://github.com/OCamlPro/gnucobol | LGPL-3.0 | 72 | 2026-11-24 | El compilador GnuCOBOL. Imprescindible para **golden-master testing** del código migrado; copyleft débil, se enlaza, no se absorbe |

**La conclusión medida, que conviene decir antes que el cliente la descubra:** no existe
un servidor de lenguaje COBOL semántico de grado producción con licencia permisiva. Las
dos opciones vivas son **EPL-2.0** (che4z) y **AGPL-3.0** (superbol/src/lsp). MIT
aparece a nivel de gramática (`tree-sitter-cobol*`), de parser sin mantenimiento reciente
(ProLeap) y de extensión de editor (`vscode_cobol`). Una arquitectura permisiva de
análisis COBOL hay que **armarla** con `tree-sitter-cobol-enterprise` + `ast-grep`, no
comprarla hecha.

### 4. La plomería de z/OS — la capa sin la que no se puede ni leer el estate

| Repo | Licencia | ★ | Push | Por qué está acá |
|---|---|---|---|---|
| https://github.com/zopencommunity/meta | Apache-2.0 | 55 | 2026-11-24 | Gestor de paquetes `zopen` + sitio de la comunidad. La organización tiene **399 repos** de ports Apache-2.0 a z/OS: `bashport` (12★), `gitport` (12★, push 2026-11-23), `makeport` (8★), `zoslibport` (6★), `perlport` (6★). **Es la respuesta a "¿puede mi toolchain correr en la caja?"** y es la capa más barata de todo este pase |
| https://github.com/zowe/zowe-cli | EPL-2.0 | 139 | 2026-11-24 | CLI sobre las REST de z/OSMF: el canal por el que un agente toca datasets y jobs. Es la dependencia real de `zowe/zowe-mcp` |
| https://github.com/openmainframeproject/software-discovery-tool | Apache-2.0 | 42 | 2026-11-24 | Descubrimiento de software instalado. Inventario antes de inventar |
| https://github.com/openmainframeproject/tersedecompress | Apache-2.0 | 30 | 2026-11-15 | Descomprime archivos TERSE/AMATERSE de z/OS y z/VM. **Sin esto no se puede abrir el transfer que el cliente manda.** La pieza menos glamorosa y la primera que se necesita |
| https://github.com/galasa-dev/galasa | EPL-2.0 | 16 | 2026-11-23 | Framework de test automatizado híbrido cloud+mainframe. 16★ para la única opción abierta de test de integración de mainframe |

### 5. El estate SAP — la capa heredada con la mejor cobertura abierta del mundo

| Repo | Licencia | ★ | Push | Nota |
|---|---|---|---|---|
| https://github.com/abapGit/abapGit | MIT | 1984 | 2026-11-24 | Git dentro del sistema SAP. Es lo que convierte un estate ABAP en algo que un agente puede ver como texto versionado |
| https://github.com/SAP/abap-cleaner | Apache-2.0 | 697 | 2026-11-24 | Limpieza automática de estilo ABAP, de SAP. **Upstream real** — ver la trampa del fork abajo |
| https://github.com/SAP/code-pal-for-abap | Apache-2.0 | 444 | 2026-09-21 | Los Clean Code Checks ejecutables dentro de SAP (ATC) |
| https://github.com/marcellourbani/vscode_abap_remote_fs | MIT | 411 | 2026-11-24 | Monta el sistema ABAP como filesystem remoto en VS Code, vía ADT. Es el mismo canal que usan los MCP de `agents/top.md` |
| https://github.com/abap2UI5/abap2UI5 | MIT | 392 | 2026-11-24 | UI5 generado desde ABAP puro: la forma de darle interfaz a un agente **sin** sacar nada del sistema SAP |
| https://github.com/abaplint/abaplint | MIT | 323 | 2026-11-24 | Parser + linter de ABAP en TypeScript, **fuera** del sistema SAP. Es el componente clave de este pase: permite validar salida de modelo **antes** de escribirla en el sistema, y es el parser sobre el que se montan varios MCP de ABAP |
| https://github.com/SAP/abap-file-formats | MIT | 114 | 2026-11-24 | Los formatos de archivo oficiales de los objetos ABAP. Lo que hace determinístico el serializado |
| https://github.com/open-abap/open-abap-core | MIT | 67 | 2026-11-24 | Runtime ABAP fuera de SAP: permite correr lógica ABAP en CI sin un sistema SAP licenciado |
| https://github.com/SAP/styleguides | **CC BY 3.0** (badge NOASSERTION, leído en `main/LICENSE`) | 2055 | 2026-10-21 | El Clean ABAP Styleguide. **No es software: es prosa bajo licencia Creative Commons.** Se puede usar como contexto de un prompt; no es una dependencia de código, y 2055★ no lo convierten en una base |

### 6. IBM i / AS-400 — y una partición de licencia que hay que entender antes de desplegar

| Repo | Licencia | ★ | Push | Nota |
|---|---|---|---|---|
| https://github.com/codefori/vscode-ibmi | MIT | 430 | 2026-11-24 | El tooling IBM i de facto. La organización `codefori` es MIT en lo que importa: `vscode-db2i` (80★), `vscode-rpgle` (59★), `vscode-ibmi-fs` (19★), `ibm-i-development-pack` (14★) |
| https://github.com/Mapepire-IBMi/mapepire-server | **GPL-3.0** | 50 | 2026-11-17 | El servidor que da acceso SQL a Db2 for i |
| https://github.com/Mapepire-IBMi/mapepire-js · `-java` · `-python` · `-jdbc` | **Apache-2.0** (los cuatro) | 22 / 11 / 8 / 6 | 2026-11-18…24 | Los clientes |

**La partición:** el **servidor** es GPL-3.0 y los **clientes** son Apache-2.0. Se
despliega el servidor GPL en la máquina del cliente (sin distribución, sin obligación de
liberar nada) y se construye sobre clientes permisivos. Es una de las pocas
configuraciones donde una pieza copyleft no contamina nada — **pero depende de que
nadie empaquete el servidor en un producto que se entregue.**

### 7. Trampas verificadas de este pase

1. **`clean-core/abap-cleaner` es un fork, no un hogar nuevo.** Resuelve con
   `git ls-remote`, tiene un HEAD distinto (`952c680…` vs `d5d9c96…` del upstream) y su
   README es **idéntico byte a byte** al de `SAP/abap-cleaner`, **incluido el badge REUSE
   que apunta a `github.com/SAP/abap-cleaner`**. No apareció en la consulta `repo:` de
   GitHub search porque **ese endpoint excluye forks por defecto**: ese contraste
   (`ls-remote` OK + ausente de `repo:`) es ahora el instrumento de detección de forks de
   esta KB. Componer `SAP/abap-cleaner`.
2. **`openmainframeproject/cobol-check` (107★, Apache-2.0) está ARCHIVADO** desde
   2026-05-28. Es el framework de **unit testing de COBOL** — exactamente lo que se
   necesita para probar que una migración preserva el comportamiento. **Octavo caso de
   proyecto archivado-pero-recomendado** en esta KB, y el patrón sigue siendo el mismo:
   la documentación adyacente al proyecto lo sigue describiendo como vivo. Sustituto real
   para equivalencia: compilar con GnuCOBOL (LGPL-3.0) y comparar salidas (golden master),
   que es lo que hace `fabioalvesalmeida/cobol-modernization-agents`.
3. **El activo COBOL más estrellado del ecosistema no es software.**
   `openmainframeproject/cobol-programming-course` tiene **3673★** y licencia
   **CC-BY-4.0**: es un curso. Un ranking por estrellas en esta vertical pone material
   didáctico arriba de todo el tooling junto. Nunca ordenar esta capa por estrellas sin
   mirar la licencia: CC-BY = documento, no base.
4. **`BroadcomMFD/cobol-control-flow` (16★) no es open source.** Badge NOASSERTION, y su
   `LICENSE.md` es un "LICENSE AND DISCLAIMER — Copyright © 2020 Broadcom. All rights
   reserved." Vive en la misma familia de extensiones de VS Code que el LSP EPL-2.0 de
   che4z, lo que hace muy fácil asumir que comparte licencia. **No la comparte.**
5. **La familia GnuCOBOL es copyleft y una parte está muerta.** `OpenCobolIDE` (252★,
   GPL-3.0) **archivado desde 2017**; `Martinfx/Cobol` (108★, GPL-3.0) sin push desde
   2019; lo vivo es `OCamlPro/gnucobol` (LGPL-3.0, push 2026-11-24).
6. **Licencia por directorio: la causa de NOASSERTION que nadie espera.**
   `superbol-studio-oss` no declara una licencia de repo porque tiene licencias
   **distintas por carpeta**, y la de `src/lsp` es AGPL-3.0. El badge de GitHub no puede
   expresar eso. Confirma invertida la regla del octavo pase: **NOASSERTION es la
   ausencia de un veredicto; a veces esconde algo más permisivo (NIST, dominio público) y
   a veces algo mucho menos permisivo (AGPL, propietario de Broadcom). Resolver siempre
   por lectura, en los dos sentidos.**

### 8. Instrumentos nuevos y reutilizables por toda la flota (medidos hoy en este proxy)

- **`api.github.com/repos/...` devuelve 403** en esta sesión (confirmado otra vez).
  **Pero `gh api -X GET search/repositories -f q='repo:o/n repo:o2/n2 …'` funciona** y
  devuelve en **una sola llamada** `stargazers_count`, `license.spdx_id`, `pushed_at`,
  `archived` y `fork` para decenas de repos. El decimoctavo pase ya lo usó para
  `repos/trending.md`; este pase lo extiende a `agents/top.md` y a
  `repos/foundations.md` y lo combina con la lectura byte a byte de licencias, de modo
  que reemplaza por completo al probing de HTML de github.com (que sigue dando 403).
- **`search/repositories` excluye forks por defecto** → `ls-remote` OK + ausencia en
  `repo:` = **es un fork**.
- **`ungh.cc` e `img.shields.io` devuelven respuesta VACÍA** por este proxy: no sirven
  como fuente de estrellas. No volver a intentarlo.
- **`raw.githubusercontent.com/<repo>/<branch>/<LICENSE|LICENSE.md|LICENSE.txt>` sí
  funciona** y es la única vía de lectura byte a byte de licencias. `HEAD` está bloqueado
  (000/403): usar GET. Probar siempre `main` y `master`: che4z y superbol viven en
  `master`.

## Vigésimo pase — 2026-11-24 — el límite del ciclo de vida: la identidad del agente se crea, hereda, queda huérfana y hay que darla de baja — y el estado que deja atrás tiene su propio RPO

> Tema: **qué pasa con el agente cuando la persona que lo creó se va de la empresa, y qué
> pasa con lo que el agente recordaba.** Los pases 7 y 8 cubrieron *para quién* actúa el
> agente (authz: OpenFGA, Casbin, SpiceDB) y *qué puede cambiar* (el canal de escritura).
> Ninguno de los diecinueve pases anteriores buscó con el vocabulario del **alta y baja**.
> Medido antes de empezar, sobre los 8 archivos de esta KB:
>
> | Término | Apariciones previas en la KB |
> |---|---|
> | `SCIM` | **0** |
> | `IGA` | **0** |
> | `non-human identity` / `NHI` | **0** |
> | `offboarding` / `decommission` / `provisioning` | **0** |
> | `RPO` / `RTO` (como palabra) | **0** |
> | `backup` / `disaster recovery` | **0** |
> | `velero` / `restic` / `kopia` / `pgBackRest` | **0** |
> | `SailPoint` / `Saviynt` / `Active Directory` | **0** |
>
> Trece ceros en una fila. Esta capa no estaba infrarrepresentada: **no estaba.** Y es la
> primera pregunta del equipo de IAM del cliente, no la última.
>
> **Verificación de este pase.** Las estrellas y `pushed_at` vienen de
> `gh api -X GET search/repositories -f q='repo:<owner>/<name>'`. **Cada licencia de abajo
> se leyó byte a byte** por `raw.githubusercontent.com`, y en este pase eso cambió el
> veredicto **cuatro veces** (ver *Reglas de método* al final). `api.github.com/repos/...`
> y el HTML de `github.com` devuelven **403** por el proxy de esta sesión; `git ls-remote`,
> el clon `--bare --depth 1 --filter=blob:none` y `raw.githubusercontent.com` **sí** funcionan.

### A. Enumerar — no se puede dar de baja lo que no está en una lista

El primer paso del ciclo de vida no es la baja: es el **inventario**. El README del
componente de Microsoft lo dice en una línea que conviene citar tal cual en una propuesta:
*"The Agent Governance Toolkit governs agents that register with it — but **you can't
govern what you can't see.**"*

| Repo | Licencia (leída byte a byte) | ★ | pushed | Qué es / por qué está aquí |
|---|---|---|---|---|
| [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit) | MIT | 6,603 | 2026-11-24 | **La KB ya tenía este repo desde el pase 8 y nunca nombró el componente que importa.** El escáner de *shadow agents* vive en `agent-governance-python/agent-discovery/` (`src/agent_discovery/{inventory,reconciler,models}.py` + CLI). Escáneres: procesos, config y **organización de GitHub**. Salida JSON para CI. Reconcilia lo descubierto contra el registro de gobierno |
| [Defend-AI-Tech-Inc/agent-discover-scanner](https://github.com/Defend-AI-Tech-Inc/agent-discover-scanner) | MIT | 23 | 2026-07-28 | Escáner de identidad/inventario agéntico, 5 capas (análisis estático, red, eBPF/Kubernetes). **Se autodescribe "the industry-standard"** con 23 estrellas y **4 meses sin commits**: el marketing va muy por delante de la adopción. Útil como referencia de técnica (eBPF), no como dependencia |
| [cartography-cncf/cartography](https://github.com/cartography-cncf/cartography) | Apache-2.0 | 4,201 | 2026-11-24 | Vuelca activos de infraestructura **y sus relaciones** a un grafo Neo4j. Es la herramienta que responde "¿qué alcanza esta credencial?" en una consulta, no en una auditoría manual. **Nombre canónico: `cartography-cncf`, no `lyft/cartography`** (ver *Reglas de método*) |
| [prowler-cloud/prowler](https://github.com/prowler-cloud/prowler) | Apache-2.0 | 15,321 | 2026-11-24 | Evaluación de postura multi-cloud; es el que encuentra credenciales sin uso y claves de acceso viejas — el hallazgo **NHI1** de OWASP, automatizado |
| [cloud-custodian/cloud-custodian](https://github.com/cloud-custodian/cloud-custodian) | Apache-2.0 | 6,118 | 2026-11-24 | Motor de reglas en YAML sobre recursos cloud: expresa "toda identidad de máquina sin uso en 90 días se desactiva" como **política ejecutable**, no como procedimiento escrito. **Canónico: `cloud-custodian/`, no `capitalone/`** |

### B. Aprovisionar y desaprovisionar: SCIM e IGA

| Repo | Licencia (leída byte a byte) | ★ | pushed | Qué es / por qué está aquí |
|---|---|---|---|---|
| [apache/syncope](https://github.com/apache/syncope) | Apache-2.0 | 349 | 2026-11-24 | Gestión de identidades digitales de la ASF: aprovisionamiento, sincronización de directorios, conectores. **349 estrellas y un commit hoy**: en esta capa las estrellas no son la señal — la gobernanza ASF y la licencia sí |
| [Evolveum/midpoint](https://github.com/Evolveum/midpoint) | **EUPL-1.2 o posterior** (badge: `NOASSERTION`) — **docs en CC BY-NC-ND 4.0** | 556 | 2026-11-24 | La plataforma IGA completa (gobierno + certificación + aprovisionamiento), versión 4.12.0 en desarrollo. **No es Apache-2.0**, aunque el catálogo Joinup de la propia Comisión Europea lo liste así. Ver la advertencia de abajo antes de meterla en una propuesta |
| [goauthentik/authentik](https://github.com/goauthentik/authentik) | **MIT excepto `authentik/enterprise/`** (badge: `NOASSERTION`) | 26,448 | 2026-11-24 | IdP completo. El **proveedor SCIM de salida** (`authentik/providers/scim/`, incluido el comando `scim_sync`) y la **fuente SCIM de entrada** (`authentik/sources/scim/`, 41 archivos) están en la parte MIT. El modelo `Agent` y la caducidad por inactividad **no** |
| [python-scim/scim2-models](https://github.com/python-scim/scim2-models) | Apache-2.0 | 30 | 2026-11-23 | Serialización y validación de recursos SCIM con Pydantic |
| [python-scim/scim2-client](https://github.com/python-scim/scim2-client) | Apache-2.0 | 19 | 2026-11-23 | Construye peticiones SCIM y parsea respuestas |
| [python-scim/scim2-cli](https://github.com/python-scim/scim2-cli) | Apache-2.0 | 9 | 2026-11-23 | CLI para desarrollo contra un servidor SCIM |
| [python-scim/scim2-tester](https://github.com/python-scim/scim2-tester) | Apache-2.0 | 10 | 2026-11-23 | **Comprobador de conformidad de un servidor con los RFC de SCIM.** 10 estrellas y es la pieza que evita entregar un endpoint SCIM que el IdP del cliente rechaza en producción. **Organización canónica `python-scim`, no `yaal-coop`** |
| [elimity-com/scim](https://github.com/elimity-com/scim) | MIT | 255 | 2026-11-13 | Implementación en Go de la especificación SCIM v2: sirve para **exponer** un endpoint SCIM desde un servicio propio, el lado que casi nadie construye |

**Excluido, con el motivo medido:**

| Repo | Licencia | ★ | pushed | Por qué NO |
|---|---|---|---|---|
| [Captain-P-Goldfish/scim-for-keycloak](https://github.com/Captain-P-Goldfish/scim-for-keycloak) | BSD-3-Clause | 210 | **2024-03-10** | La respuesta obvia a "¿cómo le pongo SCIM a Keycloak?" está **muerta**: la primera línea de su README es `# End of Life` y redirige a un sitio comercial. **GitHub NO lo marca como archivado** y los metadatos de la API no lo delatan. Octavo proyecto recomendado-pero-muerto de esta KB, y el primero cuyo único indicador es el README |

> ⚠️ **midPoint: la licencia del código no es el problema; la de la documentación sí.**
> Su `LICENSE` (5 líneas, leído hoy) dice: *"MidPoint code and associated work is licensed
> under European Union Public License, Version 1.2 or later"*, y el `NOTICE` lo confirma:
> *"Licensed under the EUPL-1.2 or later."* La EUPL-1.2 es **copyleft con reciprocidad**,
> no permisiva. Y el mismo archivo añade: *"The documentation is licensed under the terms of
> Creative Commons Attribution-**NonCommercial-NoDerivatives** 4.0."* Para una consultora
> cuyo entregable es, muy a menudo, **documentación adaptada**, la licencia de los docs es
> más restrictiva que la del código: **CC BY-NC-ND prohíbe el uso comercial y las obras
> derivadas.** No se puede reempaquetar la documentación de midPoint en un entregable de
> cliente. El código se puede usar leyendo la EUPL con legal; los docs, no.

### C. Credenciales que caducan solas

| Repo | Licencia (leída byte a byte) | ★ | pushed | Qué es / por qué está aquí |
|---|---|---|---|---|
| [external-secrets/external-secrets](https://github.com/external-secrets/external-secrets) | Apache-2.0 | 6,961 | 2026-11-24 | Operador que lee de un almacén externo y materializa Secrets de Kubernetes: la credencial del agente deja de estar en el manifiesto y pasa a tener un emisor con rotación |
| [cert-manager/cert-manager](https://github.com/cert-manager/cert-manager) | Apache-2.0 | 14,173 | 2026-11-24 | Certificados TLS con renovación automática. Es la vía práctica a la identidad **de corta duración** que piden los tenets del NIST, y encaja con SPIFFE/SPIRE que la KB ya tiene |
| [Infisical/infisical](https://github.com/Infisical/infisical) | **MIT ("MIT Expat") excepto los directorios `ee/`** (badge: `NOASSERTION`) | 30,732 | 2026-11-24 | Plataforma de secretos, certificados y acceso — su propia descripción ya dice "and AI Agents". **Hallazgo medido: el ciclo de vida de las identidades de máquina está FUERA de `ee/`**, en la parte MIT (ver abajo) |

> ✅ **Infisical rompe el patrón de open-core de esta KB, y hay que decirlo.** El pase 7
> encontró que en `onyx-dot-app/onyx` el *permission sync* vivía solo en `ee/`. Este pase
> encuentra que en `authentik` el modelo `Agent` vive solo en `enterprise/`. La predicción
> obvia era que Infisical carvearía lo mismo. **No lo hace.** Listado hoy con
> `git ls-tree -r HEAD --name-only`, sus `ee/` contienen `clients`, `data-access`, `models`,
> `routes`, `services`, `testing` y `external-kms-module.ts` — y el ciclo de vida de las
> identidades de máquina **no está ahí**. Las pruebas e2e que lo demuestran, todas en la
> parte MIT:
>
> - `backend/e2e-test/remove-orphaned-identity-group-memberships-migration.spec.ts` → limpieza de pertenencias **huérfanas**
> - `backend/e2e-test/routes/v1/alert-identity-cleanup.spec.ts` → alerta de limpieza de identidades
> - `backend/e2e-test/routes/v1/identity-credential-expiry-alert.spec.ts` → alerta de **caducidad de credencial**
> - `backend/e2e-test/routes/v1/identity-org-membership-deactivation.spec.ts` → **desactivación** de pertenencia
> - `backend/e2e-test/routes/v1/identity-lockout-keystore.spec.ts`, `identity-auth-boundary.spec.ts`, `identity-tls-cert-auth.spec.ts`
>
> **La lección no es "la función siempre está carveada": es que la línea del carve-out
> cambia en cada producto, y se mide en un comando.** Tres productos, tres líneas distintas.
> El activo reutilizable es el procedimiento, no la predicción.

### D. El estado del agente tiene un RPO, y casi nadie lo ha fijado

La memoria del agente suele vivir en Postgres con pgvector — que esta KB ya tiene. Lo que no
tenía es la consecuencia: **su RPO es un problema de Postgres**, y tiene respuestas abiertas.

| Repo | Licencia (leída byte a byte) | ★ | pushed | Qué es / por qué está aquí |
|---|---|---|---|---|
| [cloudnative-pg/cloudnative-pg](https://github.com/cloudnative-pg/cloudnative-pg) | Apache-2.0 | 9,657 | 2026-11-24 | El operador de Postgres en Kubernetes: archivado de WAL y **PITR** para la base donde vive la memoria del agente. Leer las cuatro advertencias de abajo **antes** de prometer un RPO |
| [pgbackrest/pgbackrest](https://github.com/pgbackrest/pgbackrest) | **MIT** (badge: `NOASSERTION`) | 4,510 | 2026-11-23 | Backup y restore de Postgres, con repositorio, verificación y restore paralelo. Permisiva, y el badge no lo decía |
| [velero-io/velero](https://github.com/velero-io/velero) | Apache-2.0 | 10,386 | 2026-11-24 | Backup/restore y migración de aplicaciones Kubernetes **y sus volúmenes**. **Nombre canónico `velero-io/velero`: `vmware-tanzu/velero` es un redirect** — aunque los *plugins* (`vmware-tanzu/velero-plugin-for-csi`, `-for-vsphere`) siguen canónicamente en `vmware-tanzu`. El núcleo se movió y los plugins no |
| [restic/restic](https://github.com/restic/restic) | **BSD-2-Clause** | 37,429 | 2026-11-22 | Backup rápido, cifrado y deduplicado a almacenamiento de objetos. El más estrellado de toda esta capa |
| [kopia/kopia](https://github.com/kopia/kopia) | Apache-2.0 | 14,809 | 2026-11-23 | Backup incremental multiplataforma con cifrado en cliente; alternativa a restic con licencia Apache |

**Excluido, con el motivo:**

| Repo | Licencia | ★ | pushed | Por qué NO |
|---|---|---|---|---|
| [EnterpriseDB/barman](https://github.com/EnterpriseDB/barman) | **GPL-3.0** | 3,282 | 2026-11-18 | Vivo, mantenido y competente — pero **GPL-3.0**: no entra en algo que Globant distribuya. Para la misma función hay dos permisivas arriba (pgBackRest MIT, CloudNativePG Apache-2.0). Se registra para que nadie lo descubra a mitad de una entrega |

#### Las cuatro advertencias de CloudNativePG, leídas de sus propios docs (`docs/src/recovery.md`, hoy)

1. *"A valid WAL archive is required to perform PITR."* **Sin archivado de WAL no hay PITR**, solo
   restauración del backup completo. Un RPO prometido sin comprobar esto es ficción.
2. *"In CloudNativePG, recovery is **not performed in-place**... Instead, it is used to
   **bootstrap a new cluster**."* El RTO no es "restaurar la base": es **restaurar y conmutar**.
   Cualquier plan que asuma restauración en sitio está mal por diseño del operador.
3. *"If you added or removed a tablespace in your cluster since the last base backup, replaying
   the WAL will fail."* Un cambio de tablespace **invalida** el camino de recuperación hasta el
   siguiente base backup.
4. **La que importa para un agente, y es contraintuitiva:** *"PostgreSQL recovery will stop when
   it encounters the first transaction that occurs after the specified time. **If no such
   transaction exists after the target time, the recovery process will fail.**"* Es decir:
   **recuperar a un instante dentro de una ventana en la que el agente estuvo inactivo falla
   precisamente porque estuvo inactivo.** La identidad dormida y el dato dormido fallan por la
   misma razón, y esa frase une las dos mitades de este pase.

   (Y una quinta operativa: los timestamps deben llevar zona explícita — `2023-07-06T08:00:39Z` —
   porque `2023-07-06 08:00:39` es ambiguo; además, al crear réplicas tras recuperar de un
   `VolumeSnapshot`, el operador *"may fall back to using `pg_basebackup`"*, que en bases grandes
   es **mucho** más lento: eso es RTO, no una nota al pie.)

#### Las tres trampas de los hooks de Velero, leídas de `site/content/docs/main/backup-hooks.md`

1. *"Note that hooks are **not** executed within a shell on the containers."* Un hook escrito
   como one-liner de shell (`pg_dump ... > /backup/x`) **no se ejecuta**: hay que invocar
   `/bin/sh -c` explícitamente y pasar los argumentos como array JSON.
2. `pre.hook.backup.velero.io/timeout` **vale 30 s por defecto**, y `on-error` vale **`Fail`**.
   Un *quiesce* o un flush de un almacén vectorial grande pasa de 30 s: el resultado por defecto
   no es un backup inconsistente, es un **backup fallido**. Es el default correcto y aun así
   sorprende a todo el mundo la primera vez.
3. Desde Velero 1.15 los ítems que deben respaldarse juntos se agrupan en **ItemBlocks**: si un
   ItemBlock tiene varios pods (caso típico de un volumen RWX montado por varios workers del
   agente), se ejecutan **todos** los pre-hooks, luego el backup, luego **todos** los post-hooks.
   Un hook escrito asumiendo un pod por invocación se ejecuta N veces.

### Reglas de método nuevas de este pase (14 a 19)

Este pase trabajó con el plano de la API de repos **cerrado**, y eso produjo reglas que sirven
para toda la flota, no solo para enterprise.

**Regla 14 — `api.github.com/repos/<owner>/<name>` y el HTML de `github.com` devuelven 403 por
este proxy; `gh api -X GET search/repositories -f q='repo:<owner>/<name>'` **sí** funciona.**
Esa es la vía para estrellas, forks, `pushed_at`, `archived` y `fork`. Las otras tres vías
abiertas son `git ls-remote`, el clon `--bare --depth 1 --filter=blob:none` (que da la fecha del
último commit con `git log -1 --format=%cI` **y el árbol completo de archivos sin descargar un
solo blob**) y `raw.githubusercontent.com`. `img.shields.io` y `ungh.cc` siguen vacíos.

**Regla 15 — `search/repositories` es el detector de renombres.** El índice de búsqueda solo
conoce el nombre **canónico**: un `repo:viejo/nombre` que devuelve `total_count: 0` mientras
`git ls-remote` y `raw` sobre ese mismo nombre devuelven 200 **es exactamente la firma de un
redirect**. `git` y `raw` siguen los renombres en silencio y por eso no sirven para esto. Con esa
prueba, tres nombres de esta KB y de la prensa quedaron corregidos hoy:
`lyft/cartography` → **`cartography-cncf/cartography`**; `capitalone/cloud-custodian` →
**`cloud-custodian/cloud-custodian`**; `vmware-tanzu/velero` → **`velero-io/velero`** (con el
matiz de que los plugins de Velero **sí** siguen en `vmware-tanzu`, así que la regla "nunca
compongas owner/owner" se cumple aquí al revés: el núcleo migró y los plugins no). Confirmado por
una segunda vía independiente: las URL que el propio README se autorreferencia.

**Regla 16 — `NOASSERTION` se resolvió cuatro veces en este pase y dio cuatro respuestas
distintas.** El pase 8 dejó escrito que `NOASSERTION` es *la ausencia de un veredicto* y hay que
resolverlo leyendo bytes **en los dos sentidos**. Este pase es la demostración más limpia:
>
> | Repo | Badge | Realidad leída byte a byte | Dirección |
> |---|---|---|---|
> | `pgbackrest/pgbackrest` | NOASSERTION | **MIT** | más permisiva de lo que parecía |
> | `goauthentik/authentik` | NOASSERTION | **MIT con carve-out `enterprise/`** | permisiva **con condición** |
> | `OWASP/www-project-non-human-identities-top-10` | NOASSERTION | **CC-BY-SA-4.0** | licencia de **contenido**, no de código |
> | `Evolveum/midpoint` | NOASSERTION | **EUPL-1.2-or-later** + docs **CC BY-NC-ND** | **menos** permisiva: copyleft |
>
> Cuatro `NOASSERTION`, cuatro veredictos: permisiva, permisiva-con-carve-out, de contenido y
> copyleft. La regla no es "NOASSERTION suele ser permisiva" (pase 8) ni lo contrario: es que
> **el badge no contiene información** y el byte sí.

**Regla 17 — sondear nombres de archivo de licencia en minúscula, o mejor, listar el árbol
primero.** `Captain-P-Goldfish/scim-for-keycloak` dio un falso "sin licencia" en el primer
sondeo porque su archivo se llama **`license.txt` en minúscula**. La lista de candidatos
(`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`, `LICENCE`…) nunca es completa: con el clon
blobless ya se tiene `git ls-tree -r HEAD --name-only | grep -iE 'licen|copying'`, que es exacto.

**Regla 18 — el flag `archived` no es la señal de fin de vida; la primera línea del README sí.**
`scim-for-keycloak` está **vivo** para GitHub (no archivado, 210 estrellas, BSD-3-Clause) y
**muerto** para su autor: `# End of Life` es el primer encabezado de su README. Es el octavo
proyecto recomendado-pero-muerto de esta KB y el primero que ningún metadato delata. Añadir al
procedimiento: leer las **primeras 5 líneas del README** de todo repo cuyo `pushed_at` esté a más
de 12 meses.

**Regla 19 — la URL de repositorio que declara un índice de paquetes puede estar mal, y hay que
verificar la ruta, no solo el repo.** El paquete `agentmesh-discovery` 5.0.0 de PyPI declara
`Documentation: https://github.com/microsoft/agent-governance-toolkit/tree/main/agent-discovery`.
Ese directorio **no existe** en la raíz del repo. La ruta real es
`agent-governance-python/agent-discovery/`: le falta un segmento. El paquete es legítimo, MIT y
de Microsoft — pero su puntero publicado da 404, y eso es lo que hace que un ingeniero desconfíe
de un paquete real o confíe en uno falso. Es la **segunda** aparición de la regla del pase 8
("`camel-mcp-server`, no `camel-mcp` como dice el blog de Apache"), ahora desde un índice de
paquetes en vez de un blog: **el puntero publicado por el propio proyecto es una fuente
secundaria.** Y el mismo sondeo mostró el riesgo gemelo: buscar `scim2-models in:name` devuelve,
además del canónico, dos espejos automáticos con nombres mutilados
(`Eternity-gaga/python-scim__scim2-models.55bb0a4b`, `autocode07/…`), 0 estrellas y la misma
licencia. **Buscar por nombre devuelve señuelos; `repo:` devuelve el canónico.**

## La capa de voz — el canal que faltaba tras veinte pases (added twenty-first pass, 2026-11-24)

> **39 direcciones verificadas el 2026-11-24, las 39 nuevas para esta KB.** Instrumento:
> `raw.githubusercontent.com` para **leer el fichero `LICENSE` byte a byte** (`api.github.com`,
> `gh api` y `curl` a `github.com` están denegados por el alcance de sesión), `git ls-remote` para
> existencia y rama por defecto, `WebFetch` sobre el HTML de GitHub para estrellas y banner de
> archivado, y `pypi.org/pypi/<pkg>/json` para clasificadores de licencia independientes de la
> forja. **`huggingface.co` está rechazado por el proxy de egreso (403), así que ninguna licencia
> de *pesos* de esta sección es de primera mano** — están marcadas y no se afirman.

### La cadena de un agente de voz, y por qué tiene seis eslabones y no uno

Un agente de texto tiene un eslabón: el modelo. Un agente de voz tiene seis, y **cada uno lleva su
propia licencia**: transporte (WebRTC/SIP) → VAD y detección de turno → STT → el agente →
TTS → grabación y evidencia. La consecuencia comercial es que **la licencia más restrictiva de la
cadena gobierna el entregable**, y en voz casi nunca es la del framework de agentes.

### Transporte y borde telefónico

| Repo | Licencia | ★ | Papel en la pila |
|---|---|---|---|
| [livekit/livekit](https://github.com/livekit/livekit) | Apache-2.0 | 22,400 | SFU WebRTC de extremo a extremo. El transporte permisivo por defecto |
| [livekit/sip](https://github.com/livekit/sip) | Apache-2.0 | n/m | El puente SIP ↔ WebRTC de LiveKit. **Este es el componente que conecta el agente a la red telefónica pública sin tocar Asterisk** |
| [jambonz/jambonz-feature-server](https://github.com/jambonz/jambonz-feature-server) | **MIT** | n/m | CPaaS auto-alojable: el servidor de aplicaciones de voz. La opción **permisiva** del borde telefónico |
| [jambonz/jambonz-api-server](https://github.com/jambonz/jambonz-api-server) | **MIT** | n/m | API de provisión y control de jambonz |
| [drachtio/drachtio-server](https://github.com/drachtio/drachtio-server) | **MIT** | n/m | El servidor SIP sobre el que se construye jambonz. MIT hasta la capa de señalización |
| [signalwire/freeswitch](https://github.com/signalwire/freeswitch) | **MPL-1.1** | n/m | Conmutador de telefonía. MPL-1.1 (no 2.0): copyleft por fichero, 79,568 B de licencia |
| [kamailio/kamailio](https://github.com/kamailio/kamailio) | **GPL-2.0** | n/m | Proxy SIP de alto volumen. Se integra por protocolo, no por enlazado |
| [OpenSIPS/opensips](https://github.com/OpenSIPS/opensips) | **GPL-2.0** | n/m | Alternativa a Kamailio, misma postura de licencia |

### VAD y turno — el problema que decide si el agente suena humano

| Repo | Licencia | ★ | Papel en la pila |
|---|---|---|---|
| [snakers4/silero-vad](https://github.com/snakers4/silero-vad) | **MIT** | n/m | Detección de actividad de voz. El eslabón que decide cuándo el humano dejó de hablar |
| [pipecat-ai/smart-turn](https://github.com/pipecat-ai/smart-turn) | **BSD-2-Clause** | n/m | Detección de **fin de turno semántica**, no por silencio: distingue «mi número es...» (pausa, sigue hablando) de una frase terminada. Es el componente que elimina la interrupción grosera, y casi ningún listado lo menciona |
| [pipecat-ai/pipecat-flows](https://github.com/pipecat-ai/pipecat-flows) | **BSD-2-Clause** | n/m | Flujos conversacionales estructurados sobre Pipecat: la máquina de estados que un contact centre audita |

### STT — reconocimiento

| Repo | Licencia | ★ | Papel en la pila |
|---|---|---|---|
| [openai/whisper](https://github.com/openai/whisper) | **MIT** | n/m | La referencia multilingüe. Código MIT; **licencia de pesos no verificable en esta sesión** |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | **MIT** | n/m | Reimplementación con CTranslate2. El runtime de producción habitual |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | **MIT** | n/m | Whisper en C/C++: CPU, borde, sin GPU. La vía para el on-prem con restricción de hardware |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | **BSD-2-Clause** | n/m | Whisper con alineación a nivel de palabra y diarización. **La alineación temporal es lo que permite redactar PII de un audio**, no sólo del texto |
| [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | **Apache-2.0** | 16,200 | STT + TTS + diarización + VAD **en un solo runtime ONNX**, con servidor websocket y 12 lenguajes de programación. La pieza más subestimada de esta sección para despliegue embarcado |
| [alphacep/vosk-api](https://github.com/alphacep/vosk-api) | **Apache-2.0** | n/m | STT offline, modelos pequeños, muchos idiomas. Apache-2.0 real (10,172 B: cuerpo sin el apéndice) |
| [speechbrain/speechbrain](https://github.com/speechbrain/speechbrain) | Apache-2.0 | n/m | Toolkit de habla todo-en-uno (ASR, verificación de locutor, mejora) |
| [espnet/espnet](https://github.com/espnet/espnet) | Apache-2.0 | n/m | Toolkit de habla de extremo a extremo, orientado a investigación reproducible |
| [NVIDIA-NeMo/NeMo](https://github.com/NVIDIA-NeMo/NeMo) | Apache-2.0 | n/m | Donde viven los modelos Parakeet/Canary. **Ojo al renombrado: la organización es `NVIDIA-NeMo/`, no `NVIDIA/`** — esta KB ya tenía `NVIDIA-NeMo/Guardrails` y `NVIDIA/NeMo-Agent-Toolkit`, que son organizaciones distintas |

### TTS — síntesis, y la capa con más trampas de licencia de toda la KB

| Repo | Licencia (leída) | ★ | Veredicto |
|---|---|---|---|
| [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | **Apache-2.0** | 10,300 | **La opción permisiva por defecto.** El README afirma pesos Apache («With Apache-licensed weights, Kokoro can be deployed anywhere»); **afirmación del README, no verificada en el origen de pesos** (HF rechazado) |
| [remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI) | Apache-2.0 | n/m | Kokoro servido con API compatible OpenAI. El eslabón de integración |
| [rhasspy/piper](https://github.com/rhasspy/piper) | **MIT** | 11,300 | ⚠️ **ARCHIVADO por su dueño el 2025-10-06, de sólo lectura.** El README dice «Development has moved» y apunta al sucesor |
| [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | **GPL-3.0** (`COPYING`, 35,146 B) | n/m | El sucesor mantenido de Piper — **y relicenciado**. El nombre del repositorio lo dice y aun así los listados siguen llamando a Piper «open source TTS» sin más |
| [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | MPL-2.0 | 46,300 | **Sin banner de archivado y sin puntero a ningún fork**, con 46,3k estrellas, aunque la empresa que lo mantenía ya no existe |
| [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS) | MPL-2.0 | n/m | El fork mantenido (Idiap). Mismo texto de licencia, 16,724 B frente a 16,725 B del original |
| [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | MIT | 28,100 | ⚠️ **«As of August 2026, Chatterbox is retired research and is no longer maintained»** — en el README, **sin banner de archivado** |
| [nari-labs/dia](https://github.com/nari-labs/dia) | Apache-2.0 | n/m | TTS de diálogo (dos voces, turnos). Código Apache-2.0 verificado |
| [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) | **MIT** (código) | n/m | Código MIT verificado; **licencia de pesos no verificable aquí** y es el caso donde más importa, porque F5 clona voces |
| [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | ❌ **«FISH AUDIO COMMUNITY LICENSE AGREEMENT» v1.0, 2026-10-13** | n/m | **No es código abierto.** Uso comercial sólo por debajo de un umbral de ingresos; cualquier *Hosted Service* exige acuerdo escrito aparte. 19,684 B de licencia propia. Actualizada hace seis semanas: la trampa es **fresca** |

### Voz a voz (full-duplex) — y la primera vez que esta KB separa licencia de código de licencia de pesos en la misma fila

| Repo | Licencia de **código** (leída) | Licencia de **pesos** | ★ |
|---|---|---|---|
| [kyutai-labs/moshi](https://github.com/kyutai-labs/moshi) | **MIT + Apache-2.0** (`LICENSE-MIT` y `LICENSE-APACHE`, ambos presentes; GitHub rotula «Apache-2.0, MIT licenses found») | **CC-BY-4.0 según el README** — no verificable en esta sesión | 11,600 |
| [fixie-ai/ultravox](https://github.com/fixie-ai/ultravox) | **MIT** | no verificable aquí | n/m |
| [QwenLM/Qwen3-Omni](https://github.com/QwenLM/Qwen3-Omni) | **Apache-2.0** | no verificable aquí | n/m |

**Por qué esta columna doble es nueva y necesaria.** En texto, la licencia del código y la de los
pesos divergen y rara vez cambia la arquitectura. En voz **la voz es el entregable**: unos pesos
CC-BY-4.0 obligan a **atribuir** en el producto del cliente, lo cual es una obligación que el
cliente tiene que aceptar por contrato, no una nota de ingeniería. Y CC-BY no es Apache: **no hay
concesión de patentes** (la misma lección que el sexto pase aprendió con el dominio público del
NIST, ahora en la capa de pesos).

### Locutor, diarización y antisuplantación — «quién está en la llamada»

| Repo | Licencia | Papel |
|---|---|---|
| [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) | **MIT** | Diarización de locutores: separa agente de cliente en la grabación. Prerrequisito de cualquier redacción de PII por hablante |
| [resemble-ai/resemblyzer](https://github.com/resemble-ai/resemblyzer) | Apache-2.0 | Embeddings de voz (verificación de locutor) |
| [clovaai/aasist](https://github.com/clovaai/aasist) | **MIT** | Detección de *spoofing*/voz sintética. El lado defensivo del mismo problema: en 2026 el fraude por voz clonada entra por el mismo canal que el agente |

> **Advertencia de dos filas, no de una.** `pyannote-audio` y `resemblyzer` producen **plantillas
> de voz**. En Illinois eso es exactamente lo que está en litigio bajo BIPA ahora mismo
> (ver `intel/market.md` → North America). Un *embedding* de locutor creado «sólo para separar
> canales» puede ser un identificador biométrico según cómo lo lea el tribunal, y **la ley no
> define «voiceprint»**. La decisión de arquitectura es: diarizar **sin persistir** el embedding.

### Pegamento de servicio y plataforma on-prem

| Repo | Licencia | Papel |
|---|---|---|
| [speaches-ai/speaches](https://github.com/speaches-ai/speaches) | **MIT** | Servidor auto-alojado con API **compatible con OpenAI** para STT y TTS. El adaptador que permite cambiar de proveedor sin tocar el agente |
| [OHF-Voice/wyoming](https://github.com/OHF-Voice/wyoming) | **MIT** | Protocolo de servicios de voz por sockets: desacopla STT/TTS/VAD del orquestador |
| [OpenVoiceOS/ovos-core](https://github.com/OpenVoiceOS/ovos-core) | Apache-2.0 | Plataforma de asistente de voz on-prem (sucesor comunitario del linaje Mycroft) |
| [mozilla-ai/llamafile](https://github.com/mozilla-ai/llamafile) | Apache-2.0 | Empaquetado de un modelo como binario único. Relevante para el borde telefónico sin red |

### Evaluación de agentes de voz — la capa que casi no existe

| Repo | Licencia | Qué mide |
|---|---|---|
| [ServiceNow/eva](https://github.com/ServiceNow/eva) | **MIT** | Puntúa conversaciones **habladas multi-turno** en dimensiones de tarea *y* de audio; soporta agentes en cascada y voz-a-voz. Su métrica de audio depende de un modelo propietario (Gemini) — hay un conjunto sólo-texto para evitarlo |
| [sujitnoronha/voicecheck](https://github.com/sujitnoronha/voicecheck) | **MIT** (clasificador PyPI y `LICENSE` leído) | Pruebas E2E del bucle de audio: latencia al primer byte, degradación de audio, **barge-in** y carga. v0.2.1 en PyPI |

### Corpus

| Repo | Licencia | Nota |
|---|---|---|
| [common-voice/common-voice](https://github.com/common-voice/common-voice) | **MPL-2.0** | La plataforma del corpus multilingüe. `mozilla/common-voice` sirve el mismo texto de licencia (16,725 B): es el mismo proyecto re-alojado, no dos |

### Ceros medidos y direcciones que NO se escriben (porque un 404 no es un hallazgo)

- **VICIdial** — la fuente secundaria más citada lo da como el mejor contact centre de código
  abierto (>14.000 instalaciones). `vicidial/vicidial` **existe pero su `HEAD` apunta a
  `gh-pages`**: es el sitio web, no el producto. `VICIDIAL/astguiclient` **no existe**. El código
  vive en SVN fuera de GitHub. **Por eso no hay fila de VICIdial en esta KB con URL de GitHub.**
- **Dograh** — descrito por su propio post como voz-IA auto-alojable BSD-2-Clause. `dograh-ai/dograh`
  y `dograh/dograh` **no resuelven**. Sin slug, sin fila.
- **Issabel** y **GOautodial** — citados como contact centres sobre Asterisk; `issabel/issabelPBX`,
  `IssabelPBX/issabelPBX` y `GOautodial/GOautodial` **no resuelven**. Sin fila.
- **Redacción de PII en audio**: buscado explícitamente. **No existe una librería mantenida que
  encadene diarización + Presidio + silenciado por marca de tiempo.** Lo que hay es un prototipo
  académico (OST, 2026) y ejemplos de proveedor atados a una nube. **Es un hueco de producto real**,
  y la receta 42 de `compose/patterns.md` lo construye con piezas que sí existen y están verificadas.

## Vigesimosegundo pase — 2026-11-24 — el límite de la tenencia: de quién es la respuesta cuando un despliegue sirve a muchos clientes

> Tema: **el agente multi-inquilino.** El pase 7 resolvió *qué puede leer este empleado*
> (autorización por persona). Este pase resuelve la pregunta de la capa de arriba, que no es la
> misma: **¿de quién es el dato que el agente acaba de recuperar?** Es la pregunta que aparece en
> cuanto el cliente de Globant no es el usuario final, sino un ISV, un banco con filiales o un
> grupo retail con operaciones por país.
>
> **Hueco medido antes de empezar (la razón por la que 21 pases lo saltaron):** sobre los 8
> ficheros de esta KB, `tenancy` = **0 apariciones**, `BYOK` = **0**, `multi-tenant` = **1**,
> `tenant_id` = **0**, `row level security` = **0**, `Kafka` = **0**, `nats-io` = **0**,
> `automq` = **0**, `redpanda` = **0**, `pulsar` = **1**. La KB tenía Qdrant, Weaviate, Milvus,
> pgvector, Keycloak y LiteLLM desde hacía pases — **pero ninguno descrito como primitiva de
> aislamiento por inquilino.** No faltaban los componentes: faltaba la propiedad por la que se
> eligen.
>
> **Instrumentos de este pase** (los tres que funcionan en esta sesión): `git ls-remote` para
> existencia y rama por defecto; `raw.githubusercontent.com` para **leer `LICENSE` byte a byte**;
> y **nuevo y reutilizable por toda la flota: `gh api -X GET search/code -f q='…'`**, que prueba a
> nivel de fichero que una *feature* está dentro del repo permisivo y no en un `ee/` de pago.
> `api.github.com/repos` está **denegado** por el alcance de la sesión y el HTML de `github.com`
> devuelve **403** por `curl` — pero `WebFetch` sobre ese mismo HTML **sí** da estrellas y
> licencia. Tres canales, tres tipos de evidencia distintos.

### El backbone de eventos — la capa que no existía, con Debezium ya dentro 22 veces

**El hallazgo de inventario de este pase, y es vergonzoso en el buen sentido:** la KB citaba
**Debezium 22 veces** — que es un **plugin de Kafka Connect** — y la palabra `Kafka` aparecía
**cero veces**. Se había adoptado el conector sin nombrar nunca el bus al que conecta. Es
exactamente la clase de punto ciego del pase 16: *un vocabulario de consultas por problema tiene
un agujero con la forma de un producto*.

| Repo | Licencia (cómo se verificó) | ★ | Primitiva de tenencia, probada a nivel de fichero |
|---|---|---|---|
| [apache/kafka](https://github.com/apache/kafka) | Apache-2.0 — `LICENSE` leído byte a byte en `master` (11.358 B) | 34,3k | **Cuotas por principal** en el core: `server/src/main/java/org/apache/kafka/server/quota/ClientQuotaManager.java` + `QuotaFactory.java` (21 coincidencias). El control del vecino ruidoso **no** es de pago. |
| [apache/pulsar](https://github.com/apache/pulsar) | Apache-2.0 — byte a byte en `master` (13.300 B) | 15,4k | **`tenant` es entidad de primera clase**, no una convención: `pulsar-broker/.../admin/v2/Tenants.java`, `pulsar-client-tools/.../CmdTenants.java`, `pulsar-client-admin-api/.../Tenants.java`. El README lista «Multi-tenant» en *Main features*. |
| [nats-io/nats-server](https://github.com/nats-io/nats-server) | Apache-2.0 — byte a byte en `main` | 21,1k | **La `Account` es la unidad de aislamiento:** `server/accounts.go`, **5.055 líneas**, con `type Account struct` y `exports`/`imports` (15/25 coincidencias) como **única** forma de cruzar el límite. Proyecto de la **CNCF** (leído del README). |
| [AutoMQ/automq](https://github.com/AutoMQ/automq) | **Apache-2.0** — byte a byte; `LICENSE` **y** `NOTICE` con **cero** menciones a «Business Source»/«BSL» | 10,9k | «Diskless Kafka® on S3». API de Kafka **con licencia permisiva**. `NOTICE`: *Copyright 2023-2025, **AutoMQ HK Limited*** → **origen APAC**, y el `NOTICE` incluye el de Apache Kafka. |
| [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 — byte a byte en `master` | 35,7k | `is_tenant` = **25 coincidencias** de código, incluidas `lib/segment/src/types.rs` y `lib/edge/src/builders/{uuid,keyword}_index_params.rs`. El índice consciente del inquilino está **dentro** del repo permisivo. |
| [milvus-io/milvus](https://github.com/milvus-io/milvus) | Apache-2.0 — byte a byte en `master` | 46,7k | `partition_key` = **81 coincidencias** (`internal/util/exprutil/expr_checker.go`, `pkg/proto/index_cgo_msg.proto`…). La clave de partición es el límite. |
| [pgvector/pgvector](https://github.com/pgvector/pgvector) | **Licencia PostgreSQL** (permisiva, estilo BSD) — byte a byte: *«Portions Copyright (c) 1996-2026, PostgreSQL Global Development Group»*. **GitHub no muestra insignia de licencia** | 23,8k | No aporta tenencia por sí mismo: la aporta **Postgres** debajo (ver la regla de `FORCE` más abajo). Esa es la frase que hay que decirle al cliente. |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 — `LICENSE.txt` byte a byte | 38,0k | **Organizations está en el core**: `server-spi/src/main/java/org/keycloak/models/OrganizationModel.java` existe en el repo Apache-2.0. **No hace falta la extensión de pago** (ver trampa). |
| [openbao/openbao](https://github.com/openbao/openbao) | **MPL-2.0** — byte a byte | 9,2k | Claves por inquilino / *transit*. **MPL no es permisiva**: es copyleft débil por fichero. Usable, pero **no** es la misma conversación legal que Apache-2.0. |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) *(ya en la KB desde el pase 3, con una propiedad nueva)* | MIT | — | **Dato nuevo:** existe una **jerarquía de cliente** explícita — `litellm/types/proxy/auth/customer_hierarchy.py`, `litellm/proxy/auth/customer_hierarchy_auth.py`, `litellm/proxy/management_helpers/customer_hierarchy.py` (**95 coincidencias**) — y un **gateway en Rust** (`litellm/rust/crates/gateway/src/host/auth/mod.rs`). El presupuesto por inquilino ya está construido; esta KB lo tenía como «control plane» sin más. |

**Diez filas, diez repos reales, diez licencias leídas byte a byte.** Ninguna fila de ejemplo,
ningún encabezado como dato.

### Las dos trampas de licencia de este pase — y las dos se venden como «open source»

**1. `p2-inc/keycloak-orgs` es Elastic License 2.0, no Apache-2.0.** Es la extensión de
multi-tenencia para Keycloak que recomiendan los blogs del sector y el propio proveedor
(546 ★, *«Single realm, multi-tenancy for SaaS apps»*). Su fichero **`COPYING`, leído byte a
byte, es la Elastic License 2.0** (3.860 B), y su README lo dice con sus palabras: *«We've
changed the license of our core extensions from the AGPL v3 to the Elastic License v2»*. O sea:
**AGPL-3.0 → ELv2**, un camino que **nunca** pasa por permisivo, mientras el README sigue
hablando de *«making its core extensions open source»*. **Y no hace falta**: `OrganizationModel.java`
está en el core Apache-2.0 de Keycloak. La trampa no es sólo la licencia — es pagar un peaje
legal por algo que el upstream ya regala.

**2. `redpanda-data/redpanda` tiene tres nombres de licencia y ninguno es permisivo.** La rama
por defecto es **`dev`** (no `main` ni `master`), **no hay `LICENSE` en la raíz** y por eso
**GitHub no muestra ninguna insignia**. Lo que sí ship-ea el repo: `licenses/bsl.md` =
*«Redpanda Business Source License 1.1»* y `licenses/rcl.md` = *«Redpanda Community License
Agreement»*. Y el README apunta a un **tercer** nombre: *«Redpanda Community Edition is now
licensed under the Redpanda Community Edition License»* — **cuyo texto no está en el
repositorio**, sino en una página legal del sitio del proveedor. 12,7k ★ de motor compatible con
la API de Kafka que **Globant no puede tomar como base**. El contraste operativo es directo:
**AutoMQ da la API de Kafka bajo Apache-2.0 verificado**.

> **Regla de método 14 (nueva, y vale para toda la flota):** `grep -i` de un **acrónimo** fabrica
> cobertura inexistente. Buscando `RLS` sin límites de palabra salieron **13 coincidencias** en
> esta KB; con `grep -oE '\bRLS\b'` salen **0**. Las 13 eran **«URLs»**. Un hueco medido con un
> acrónimo hay que volver a medirlo con `\b…\b` antes de declararlo cubierto *o* vacío.

### Weaviate: una licencia partida dentro de un repo — y la parte de pago **no** es el aislamiento

Weaviate merece su propio apartado porque es el caso que el pase 7 habría leído mal. Su
`LICENSE` (789 B, leído byte a byte) dice literalmente que el código está *«variously licensed
under the BSD-3-Clause License, or the Weaviate License»*, y que **la licencia de cada fichero se
identifica por su ubicación**: todo lo que está **fuera** del directorio `wl/` es BSD-3-Clause;
todo lo que está **dentro** es *«Copyright Weaviate BV 2026-present, all rights reserved»*,
habilitado **por clave de licencia**, y *«The BSD license does not grant the right to use these
features or circumvent any license key»*. `wl/LICENSE-WEAVIATE` lleva fecha **«Date posted:
August 26, 2026»**: el corte es **reciente**. GitHub, entretanto, muestra la insignia
**«BSD-3-Clause»** a secas, y el README vende *«built-in multi-tenancy, replication, RBAC
authorization»* como ventaja de producción.

**Así que había que medirlo, no suponerlo.** Clonado el repo (`--depth 1 --filter=blob:none`) y
listado el árbol:

- **`wl/` tiene 29 ficheros** en cinco subdirectorios: `backupdedupe/` (planificador de
  deduplicación de backups), `dbusers/` (**expiración** de usuarios de BD), `namespaces/`
  (`handlers/`, `qualifier.go`, **`suspendsweep/`**), `rebalance/` (planificador de rebalanceo de
  shards) y `selfrecovery/` (orquestador de auto-recuperación).
- **Fuera de `wl/`: 84 ficheros con `tenant` en la ruta** — entre ellos
  `adapters/handlers/rest/operations/schema/tenants_create.go`, `tenant_exists.go`,
  `adapters/handlers/grpc/v1/tenants.go` y, llamativamente,
  **`adapters/handlers/mcp/read/tenants.go`** — y **147 con `namespace`**, incluidos los guardas
  de autorización `adapters/handlers/rest/authz/handlers_authz_namespaced_*`.

**La conclusión, dicha como decisión de arquitectura:** en Weaviate **el límite entre inquilinos
es BSD-3-Clause** — crear, comprobar y autorizar inquilinos, por REST, gRPC **y MCP**, es
gratis y permisivo. Lo que está detrás de la clave es **operar muchos inquilinos a escala**:
suspender los inactivos, rebalancear shards, deduplicar backups, auto-recuperarse y expirar
credenciales. **Es el inverso exacto del hallazgo de Onyx del pase 7**, donde lo cerrado *era* el
límite. Y para un presupuesto cambia todo: el aislamiento no se compra, **la operación sí** —
o se construye.

### La tenencia en SQL: `ENABLE` no alcanza, `FORCE` sí

El hueco más barato de cerrar de toda esta capa, y el que esta KB tenía literalmente en cero
(`row level security` = 0, `tenant_id` = 0). Con `pgvector` sobre Postgres, el aislamiento no lo
da la extensión: lo da el motor, y **sólo si se configura contra el propio dueño de la tabla**.
Las reglas que salieron repetidas en fuentes independientes (documentación de EDB/Supabase/AWS y
práctica publicada; **páginas no verificables en esta sesión**, ver la nota de canal):

1. **`FORCE ROW LEVEL SECURITY`, no sólo `ENABLE`** — `ENABLE` no aplica al dueño de la tabla, que
   suele ser el mismo usuario con el que se conecta la aplicación.
2. **El inquilino se fija por transacción**, no por conexión: `set_config('app.tenant_id', …, true)`
   y la política comparando contra eso. Si falta, **no hay fila que coincida: falla cerrado.**
3. **El pool de runtime corre con un rol restringido**, nunca con el de migraciones ni el admin, y
   **nunca con `BYPASSRLS`**.
4. **Lo que se salta RLS por diseño**: funciones `SECURITY DEFINER`, `TRUNCATE`, las
   `REFERENCES` de claves ajenas y `pg_dump` (que fuerza `row_security = off`, por lo que el rol
   de backup necesita `BYPASSRLS` — y ahí vuelve el riesgo por la puerta de atrás).
5. **RLS corrige la corrección, no el rendimiento**: en un índice ANN compartido, los *embeddings*
   de los inquilinos pequeños quedan dispersos entre los nodos del inquilino dominante, y la
   latencia y el *recall* varían por inquilino. La respuesta es **particionar por `tenant_id`** con
   índices por partición, o índices parciales.

> **La frase para la semana 1 de una venta, y es de Gravitee, no nuestra:** *«control planes
> frequently leak data through analytics rather than core CRUD paths»*. Las trazas, las métricas y
> los logs del agente **también** son datos del inquilino. Un pase anterior metió OpenTelemetry en
> esta KB como observabilidad; este pase dice que **el pipeline de telemetría es superficie de
> tenencia** y se aísla o se filtra por ahí.

## La capa del remitente — 28 direcciones verificadas el 2026-11-24, 28 nuevas para esta KB (added twenty-third pass, 2026-11-24)

> Instrumentos de este pase, en orden de autoridad: (1) `gh api -X GET search/repositories -f q='repo:…'`
> (SPDX, ★, `pushed_at`, `archived`, **rama por defecto**); (2) `raw.githubusercontent.com` con
> **lectura byte a byte del fichero de licencia**; (3) **`registry.npmjs.org/<pkg>/latest`** cuando el
> fichero del repo está roto. `api.github.com/repos/…` sigue **denegado por el alcance de la sesión**
> y `HEAD` sigue bloqueado por el proxy: la verificación se hace con **GET**.

### 1. Las implementaciones de referencia — y son el eslabón débil de todo el canal

| Repo | Licencia **resuelta** · ★ · último push · rama | Lo que hay que saber antes de proponerlo |
|---|---|---|
| [trusteddomainproject/OpenDKIM](https://github.com/trusteddomainproject/OpenDKIM) | `NOASSERTION` → **doble régimen, por FICHERO**: *Trusted Domain Project License* (estilo BSD-3) **+ Sendmail Open Source License** · 121 ★ · 2026-07-23 · `master` | El firmador DKIM de facto de Postfix. **Sigue en `2.11.0~beta2`** (*fuente secundaria*): beta como estado estable de facto. |
| [trusteddomainproject/OpenDMARC](https://github.com/trusteddomainproject/OpenDMARC) | `NOASSERTION` → **el mismo doble régimen**: su `LICENSE` es **byte a byte idéntico** al de OpenDKIM (**2.238 B**, `diff` vacío) · 139 ★ · 2026-08-22 · `master` | *Milter* de DMARC. Releases muy rezagadas (**1.4.2 desde 2021**, *secundario*), con un informe de **desbordamiento de pila** abierto (jul-2026) y una petición de release (sep-2026) en su propio tracker — *ambos secundarios*. |
| [trusteddomainproject/OpenARC](https://github.com/trusteddomainproject/OpenARC) | **BSD-2-Clause** (API, y el texto confirma **sólo dos cláusulas**: no lleva la de no-endoso) · **150 ★** · **último push 2024-04-19** · `master` | **El hallazgo más accionable del pase.** ARC es lo que hace que el correo **reenviado y las listas de distribución sobrevivan a DMARC**. Su implementación de referencia lleva **~2 años y medio sin un commit** y **no está archivada**, así que la forja la muestra viva. Es **el más estrellado de los tres hermanos y el más parado**. |

**Tres repos de la misma organización y DOS regímenes de licencia distintos.** OpenDKIM y OpenDMARC
comparten un `LICENSE` que dice, textualmente: los ficheros con el banner de Sendmail van bajo la
**Sendmail Open Source License** (`LICENSE.Sendmail`), los del Trusted Domain Project bajo la de
TDP, y *«Files bearing both banners are covered under both sets of license terms»*. **La licencia
depende de qué ficheros copiaste** — tercera aparición de ese patrón en esta KB (tras `eggert/tz` en
el pase dieciocho) y **clase de licencia nº 21 (`Sendmail Open Source License`, 0 apariciones en 22
pases)**. OpenARC, en cambio, es **BSD-2-Clause limpia**. Es el espejo exacto de la regla T87:
**la licencia es por repo-entregable, no por organización** — «está en el Trusted Domain Project» no
dice nada sobre la licencia del repo que vas a importar.

### 2. Las bibliotecas mantenidas y permisivas — aquí está el sustituto que ningún tutorial nombra

| Repo | Licencia · ★ · último push · rama | Para qué |
|---|---|---|
| [emersion/go-msgauth](https://github.com/emersion/go-msgauth) | **MIT** · 231 ★ · **2026-11-06** · `master` | DKIM, DMARC, `Authentication-Results` **y ARC** en Go. **Es el reemplazo vivo de OpenARC**: sella y verifica ARC con mantenimiento de este mes frente a abril de 2024. **Receta 47.** |
| [postalsys/mailauth](https://github.com/postalsys/mailauth) | `NOASSERTION` → **MIT** por registro (`registry.npmjs.org` → **v8.1.0, `license: "MIT"`**) · 151 ★ · 2026-11-17 · `master` | Verificación de **SPF, DKIM, DMARC, ARC y BIMI** en una sola biblioteca + CLI. El verificador que necesita el agente para *comprobar* lo que firma. |
| [emersion/go-smtp](https://github.com/emersion/go-smtp) | **MIT** · 2.066 ★ · 2026-11-14 · `master` | SMTP cliente y servidor en Go. |
| [nodemailer/nodemailer](https://github.com/nodemailer/nodemailer) | `NOASSERTION` → **MIT-0 por registro** (v10.6.1); el `LICENSE` del repo es un **MIT truncado sin condiciones** · 17.717 ★ · 2026-11-20 · `master` | El emisor de facto en Node. Ver la trampa en `agents/top.md`. **Mismo autor que `mailauth` y licencia distinta** — y ninguna de las dos es legible desde la forja. |
| [sdgathman/pyspf](https://github.com/sdgathman/pyspf) | `NOASSERTION` → **PYTHON SOFTWARE FOUNDATION LICENSE v2** (`LICENSE` 2.715 B, byte a byte) · 56 ★ · 2025-10-31 · `master` | SPF en Python. **Clase de licencia nº 20 (`PSF-2.0`)**: permisiva, pero **no es ninguna de las 18 que esta KB tenía registradas**, así que entra al catálogo en lugar de asumirse «MIT-like». |
| [ValiMail/authentication-headers](https://github.com/ValiMail/authentication-headers) | `NOASSERTION` · 19 ★ · **último push 2024-06-24** · `master` | Generación de cabeceras de autenticación. **Parado 2 años y medio, no archivado.** Se cataloga como *lo que no hay que elegir*, junto a OpenARC. |

### 3. Los servidores — del permisivo al recíproco, y la licencia que no existe

| Repo | Licencia **resuelta** · ★ · último push · rama | Nota |
|---|---|---|
| [mjl-/mox](https://github.com/mjl-/mox) | **MIT** · 5.962 ★ · 2026-10-27 · `main` | **La elección permisiva de este pase.** Servidor de correo en Go con **SPF, DKIM, DMARC, MTA-STS, DANE y TLS-RPT integrados de fábrica**, pensado para autohospedaje de bajo mantenimiento. Un solo binario cubre casi toda la columna de autenticación. |
| [apache/james-project](https://github.com/apache/james-project) | **Apache-2.0** · 1.054 ★ · **2026-11-24T21:27Z** (doce minutos antes de esta verificación) · `master` | El servidor **customizable** de la ASF, en Java, con API de *mailets* para insertar lógica en la ruta del mensaje. Es la opción cuando el entregable es «correo empresarial con reglas propias» y el cliente ya es una casa Java. |
| [haraka/Haraka](https://github.com/haraka/Haraka) | **MIT** · 5.642 ★ · 2026-11-23 · `master` | SMTP extensible por *plugins* en Node, dirigido por eventos. |
| [postalserver/postal](https://github.com/postalserver/postal) | **MIT** · 16.975 ★ · 2026-11-20 · `main` | Plataforma completa de entrega (entrante y saliente) — el equivalente autohospedado de un servicio de envío. |
| [albertito/chasquid](https://github.com/albertito/chasquid) | `NOASSERTION` → **Apache-2.0** (`LICENSE` 11.468 B) · 981 ★ · 2026-10-18 · `master` | SMTP en Go centrado en simplicidad y seguridad. **Su propia descripción dice `[mirror]`**: el repo primario vive fuera de GitHub. |
| [OpenSMTPD/OpenSMTPD](https://github.com/OpenSMTPD/OpenSMTPD) | `NOASSERTION` → **compuesto BSD/ISC**; el `LICENSE` (15.287 B) declara que las partes *«are under a BSD licence, or a licence more free than that»* · 590 ★ · 2026-11-22 · `master` | El MTA de OpenBSD, versión portable. Permisivo, pero **la licencia se declara por componente**, no en una línea SPDX. |
| [rspamd/rspamd](https://github.com/rspamd/rspamd) | `NOASSERTION` → **Apache-2.0** (`LICENSE.md` 9.334 B) · 2.577 ★ · 2026-11-24 · `master` | Filtrado y políticas de correo de alto rendimiento; hace también firma y verificación DKIM/ARC. |
| [apache/spamassassin](https://github.com/apache/spamassassin) | **Apache-2.0** · 345 ★ · 2026-11-24 · **`trunk`** | *«Read-only mirror»*: el primario es la infraestructura de la ASF. **Rama por defecto `trunk`.** |
| [foxcpp/maddy](https://github.com/foxcpp/maddy) | **GPL-3.0** · 6.142 ★ · 2026-11-21 · `master` | Servidor «todo en uno» en Go. **Copyleft**: queda fuera del filtro permisivo de esta KB, y se cataloga para poder justificar la exclusión. |
| [zone-eu/zone-mta](https://github.com/zone-eu/zone-mta) | **EUPL-1.2** · 673 ★ · 2026-11-20 · `master` | MTA **de salida** modular. EUPL-1.2 es **recíproca europea** — clase ya registrada en esta KB, y es la licencia que más sorprende a un comité legal que esperaba MIT. |
| [zone-eu/wildduck](https://github.com/zone-eu/wildduck) | **EUPL-1.2** · 2.114 ★ · 2026-11-24 · `master` | IMAP/buzón del mismo ecosistema. |
| [stalwartlabs/stalwart](https://github.com/stalwartlabs/stalwart) | **`license: null` en la API — y no es un fallo de la API: el repo NO TIENE FICHERO DE LICENCIA** · **16.280 ★** · 2026-11-24 · `main` | Ver el recuadro siguiente. El más estrellado de toda la capa. |

### Stalwart: 16.280 ★ y la licencia vive en una insignia del README

**Medido, no inferido.** Se probaron **ocho rutas canónicas** en `main` —`LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `LICENSE-AGPL`, `LICENSE-AGPL-3.0`, `COPYING`, `LICENSES/AGPL-3.0.txt`,
`licenses/AGPL-3.0.txt`— y **las ocho responden 404**. El `Cargo.toml` de la raíz **no tiene campo
`license`** (sólo `members` y `default-members`: es un *workspace*). Lo único que afirma la licencia
es **una insignia del README** que apunta a `gnu.org/licenses/agpl-3.0` y la frase del propio
README: *«Stalwart remains licensed under the AGPL-3.0»*.

**Y el reparto comercial está escrito por el proyecto, lo que lo hace citable:** *«About 85% of
Stalwart's features are free and open source under the AGPL-3.0»*, y el resto es la **edición
Enterprise**, con esta lista textual — ***multi-tenancy, SCIM provisioning, sharded storage and live
telemetry***. **Eso es, literalmente, el límite de la tenencia del pase veintidós, con precio.**
Tercera vez que esta KB encuentra el mismo reparto (Onyx: *permission sync* sólo en `ee/`; Weaviate:
licencia partida dentro del repo; Stalwart: multi-tenencia y SCIM en Enterprise): **lo que se
licencia no es la función, es el aislamiento y el aprovisionamiento entre clientes.**

### 4. El bucle de realimentación — sin esto no hay progresión de política ni evidencia

| Repo | Licencia · ★ · último push · rama | Para qué |
|---|---|---|
| [domainaware/parsedmarc](https://github.com/domainaware/parsedmarc) | **Apache-2.0** · 1.319 ★ · 2026-11-23 · `master` | Parseo de informes DMARC **agregados y forenses**, con CLI. **Es la pieza que convierte «publicamos DMARC» en evidencia medible**, y la base de la Receta 48. |
| [liuch/dmarc-srg](https://github.com/liuch/dmarc-srg) | **GPL-3.0** · 304 ★ · 2026-11-23 · `master` | Visor e informes de DMARC entrante. Copyleft: útil como herramienta interna, no como base de producto. |
| [axllent/mailpit](https://github.com/axllent/mailpit) | **MIT** · 11.024 ★ · 2026-11-23 · **`develop`** | Buzón de pruebas con **API**. **La puerta de preproducción del agente**: captura lo que el agente *habría* enviado y permite afirmarlo en un test. **Rama por defecto `develop`.** |
| [Snawoot/postfix-mta-sts-resolver](https://github.com/Snawoot/postfix-mta-sts-resolver) | **MIT** · 127 ★ · 2025-10-10 | Demonio que resuelve políticas **MTA-STS** para Postfix. **El nombre importa:** `Snawoot/mta-sts-daemon` —la forma en que lo nombran varias guías— **no existe**: la API responde **HTTP 422** *«repositories cannot be searched either because the resources do not exist»*. Se escribió la dirección correcta porque se verificó antes de escribirla. |

### 5. Plataformas de despliegue (detalle en `verticals/solutions.md`)

| Repo | Licencia · ★ · push |
|---|---|
| [docker-mailserver/docker-mailserver](https://github.com/docker-mailserver/docker-mailserver) | **MIT** · 19.776 ★ · 2026-11-24 |
| [Mailu/Mailu](https://github.com/Mailu/Mailu) | `NOASSERTION` → **MIT** (`LICENSE.md` 1.273 B) · 7.638 ★ · 2026-11-24 |
| [mail-in-a-box/mailinabox](https://github.com/mail-in-a-box/mailinabox) | **CC0-1.0** · 15.481 ★ · 2026-11-08 · `main` |

### Las cuatro reglas de método que deja este pase (T89–T92, reutilizables por toda la flota)

1. **T89 — `LICENSE.md` correlaciona con `NOASSERTION`, y la causa NO está probada.** En **2 de 2**
   casos de este pase (`rspamd` → Apache-2.0, `Mailu/Mailu` → MIT) el fichero se llamaba
   **`LICENSE.md`** y su texto era permisivo verbatim, y la API devolvió `NOASSERTION`. **Se registra
   la correlación, no el mecanismo**: puede ser la extensión, puede ser la línea de copyright
   modificada (`"All Mailu contributors at the date"`). La acción es la misma — **probar también
   `LICENSE.md` antes de concluir nada**— pero no se afirma la causa.
2. **T90 — el registro de paquetes gana cuando el fichero está ROTO, no sólo cuando falta.** El pase
   dieciocho estableció la regla con `date-fns`, donde el fichero **no estaba**. `nodemailer` es el
   caso peor: el fichero **está, se lee, y es un MIT sin condiciones**. Autoridad:
   `registry.npmjs.org/<pkg>/latest` → `MIT-0`. En Python, `pypi.org/pypi/<pkg>/json`.
3. **T91 — una licencia COMPUESTA derrota al detector, y el permiso real se localiza por número de
   línea.** `mautic/mautic` (11.103 ★, rama por defecto **`7.x`**) responde `NOASSERTION` porque su
   `LICENSE.txt` de **38.326 B** **abre con avisos de terceros** (Apache-2.0 de *Mousetrap* en la
   línea 54) y el texto de la **GPL-3.0** no empieza hasta la **línea 91**. Leer las primeras líneas
   de un fichero de licencia da el veredicto equivocado.
4. **T92 — una licencia afirmada sólo en una insignia del README no es un fichero de licencia.**
   Antes de registrarla, probar **ocho rutas canónicas y el manifiesto del paquete** (Stalwart:
   8/8 → 404 y `Cargo.toml` sin campo, con 16.280 ★). Y el corolario del pase: **`NOASSERTION` y
   `null` no son el mismo dato** — `NOASSERTION` es *«hay fichero y no lo reconozco»*, `null` es
   *«no hay fichero»*. Este pase resolvió **8 `NOASSERTION` con 6 veredictos distintos** (doble
   TDP+Sendmail ×2, Apache-2.0 ×2, MIT ×1, MIT-0 ×1, PSF-2.0 ×1, GPL-3.0 ×1) y **1 `null`** que era
   la ausencia real del fichero. Resolver por defecto, en cualquiera de las dos direcciones, sigue
   acertando la mitad de las veces.

> **Ramas por defecto, el contador que esta KB arrastra:** de las 28 direcciones, el `main` ciego
> habría fallado **18 veces** (`master` ×15, **`trunk`** en `spamassassin`, **`develop`** en
> `mailpit`, **`7.x`** en `mautic`), frente a 19/34 del pase dieciocho. **La rama por defecto se lee,
> no se asume**, y en esta capa se lee con `gh api search/repositories`, que la devuelve en la misma
> llamada que la licencia.

---

## La capa de la firma — 45 direcciones probadas el 2026-11-24, 44 existen, 44 nuevas para esta KB (added twenty-fourth pass, 2026-11-24)

> **Dedup medido antes de escribir**, no estimado: de las 45 direcciones de partida, **una sola
> tenía apariciones previas** en los nueve ficheros (`documenso/documenso`, 2). Las otras **44 son
> nuevas**. La ausencia era estructural, no un olvido: 23 pases construyeron el *qué* puede hacer
> el agente y ninguno el *qué lo prueba*.
>
> **Instrumento de este pase, y es nuevo y reutilizable por toda la flota.** `api.github.com` y
> `github.com` devuelven **403** en esta sesión (el acceso a la API está limitado a los repos
> adjuntos), así que **no hay estrellas ni bandera `archived` en ningún dato de abajo** y no se
> finge que los haya. Lo que **sí** funciona es el carril de lectura anónima de git:
> `git clone --bare --depth 1 --filter=blob:none` + `git log -1 --format=%cI` da la **fecha real
> del último commit** en ~0,5 s y 196 KB por repo, y `raw.githubusercontent.com` da el **fichero
> de licencia byte a byte**. La fecha del último commit es **mejor evidencia que `pushed_at`** de
> la API, porque `pushed_at` se mueve con cualquier rama y el commit no. **Todas las licencias y
> fechas de abajo son medidas; ninguna es de una insignia ni de un resumen.**

### 1. La biblioteca completa es copyleft y la permisiva se declara beta — y ésa es la decisión de presupuesto

| Repo | Licencia (byte a byte) · último commit · rama | Qué resuelve |
|---|---|---|
| [esig/dss](https://github.com/esig/dss) | **LGPL-2.1** (`LICENSE` **26.530 B**) · 2026-10-14 · `master` | **La biblioteca de la propia Comisión Europea**, y la **única** que cubre **PAdES + CAdES + XAdES + JAdES** con creación, *augmentation* y **validación contra las listas de confianza**. Java. **LGPL-2.1 se enlaza dinámicamente sin contaminar el producto**, así que es usable: lo que decide es el **empaquetado**, no el permiso. |
| [MatthiasValvekens/pyHanko](https://github.com/MatthiasValvekens/pyHanko) | **MIT** (`LICENSE` **1.080 B**) · **2026-11-23** · `master` | Firma y sellado de PDF (PAdES) con **PKCS#11** opcional, biblioteca y CLI. **La única ruta permisiva completa a PAdES.** Su README arrastra un aviso de *beta / not production-ready* **mientras recibía un commit anteayer**: el aviso es más viejo que el repo. **Se registra la contradicción, no se resuelve en su favor.** |
| [bcgit/bc-java](https://github.com/bcgit/bc-java) | **MIT** (Bouncy Castle License, `LICENSE.md` **1.171 B**) — adaptación de MIT · 2026-11-20 · `main` | El proveedor criptográfico sobre el que se apoya media capa JVM (DSS incluida). Permisivo de verdad. |
| [apache/pdfbox](https://github.com/apache/pdfbox) | **Apache-2.0** (`LICENSE.txt` **18.741 B**) · 2026-11-22 · `trunk` | Manipulación de PDF y firma básica. La pieza permisiva cuando no hace falta PAdES-LTA completo. |
| [OpenSC/OpenSC](https://github.com/OpenSC/OpenSC) | **LGPL-2.1** (`COPYING` **26.522 B**) · **2026-11-24** · `master` | **PKCS#11** hacia tarjetas y tokens: es el borde físico donde vive la clave del sello. Commit el mismo día de la verificación. |

### 2. El tramo PKI — donde se emite y se sella, y el tercer régimen de licencia de esta KB

| Repo | Licencia (byte a byte) · último commit | Qué resuelve |
|---|---|---|
| [Keyfactor/signserver-ce](https://github.com/Keyfactor/signserver-ce) | **LGPL-2.1** (`LICENSE` **26.436 B**) · 2026-08-26 · `main` | **La pieza exacta del sello automatizado**: firma en servidor, con la clave en HSM, sin un humano en el bucle. Es lo que un agente debe usar **en vez de** el certificado de una persona. Edición **community** — el reparto CE/EE otra vez. |
| [Keyfactor/ejbca-ce](https://github.com/Keyfactor/ejbca-ce) | **LGPL-2.1** (`LICENSE` **26.436 B**, byte-idéntico en tamaño al de SignServer) · 2026-08-31 · `main` | La CA empresarial. Emite los certificados de sello que SignServer usa. |
| [dogtagpki/pki](https://github.com/dogtagpki/pki) | **GPL-2.0** (`LICENSE` **18.092 B**, resuelto por la **primera línea de encabezado** — ver T93) · 2026-11-23 · `master` | CA alternativa, la de Red Hat. **Copyleft fuerte**: se despliega, no se enlaza. |
| [smallstep/certificates](https://github.com/smallstep/certificates) | **Apache-2.0** (`LICENSE` **11.351 B**) · 2026-11-23 · `master` | CA moderna con ACME. **Permisiva**, y la ruta corta cuando la PKI es interna y no tiene que ser *cualificada*. |
| [cloudflare/cfssl](https://github.com/cloudflare/cfssl) | **BSD-2-Clause** (`LICENSE` **1.266 B**) · 2026-11-18 · `master` | Caja de herramientas de PKI. La más permisiva de las cinco. |
| [kakwa/uts-server](https://github.com/kakwa/uts-server) | **MIT** (`LICENSE` **1.094 B**) · 2026-04-10 · `master` | **Autoridad de sellado de tiempo RFC 3161**, y la **única permisiva e independiente** que encontró este pase. Sin sello de tiempo no hay PAdES-LTA ni prueba de *cuándo*. **7 meses sin commit**: vivo pero quieto. |

### 3. El marcado de lo que el agente generó — y C2PA no sabe marcar texto

| Repo | Licencia (byte a byte) · último commit | Qué resuelve |
|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT** (`LICENSE-MIT` **1.083 B**; doble licencia MIT/Apache) · **2026-11-24** · `main` | El motor de **Content Credentials (C2PA)** en Rust. La base de todo lo demás. |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | **MIT** (`LICENSE-MIT` **1.083 B**) · **2026-11-24** · `main` | CLI: **la pieza que se mete en un pipeline** para firmar el manifiesto de una salida. |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | **MIT** · 2026-11-18 · `main` | Enlace Python, que es donde vive el agente. |
| [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | **MIT** (`LICENSE` **1.083 B**) · 2026-11-23 · `main` | Verificación en el navegador: el lado del que **lee** la credencial. |
| [google-deepmind/synthid-text](https://github.com/google-deepmind/synthid-text) | **Apache-2.0** (`LICENSE` **11.358 B**) · 2026-11-18 · `main` | **La respuesta al hueco de C2PA**: el manifiesto C2PA vive **en el fichero**, así que **el texto plano no se puede marcar así**. Para texto hace falta marca de agua en el muestreo, y ésta es la única implementación permisiva. |
| [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | **CC-BY-4.0** (`LICENSE` **18.650 B**) — **documento, no código** · 2026-11-16 · `main` | La especificación. **No es software**: no se «usa», se implementa. |

### 4. La identidad que el documento va a tener que aceptar a partir del 2026-12-24

> **Y aquí está el reparto que decide qué se puede vender cerrado.** `eu-digital-identity-wallet`
> publica **la aplicación de cartera bajo AGPL-3.0** y **las bibliotecas y el verificador bajo
> Apache-2.0**. Cuarta confirmación de que **la licencia es por repo-entregable y no por
> organización** (T87) — y la primera vez que esta KB mide el corte justo entre **producto** y
> **biblioteca** dentro de la misma organización.

| Repo | Licencia (byte a byte) · último commit | Lado del que está |
|---|---|---|
| [eu-digital-identity-wallet/eudi-lib-jvm-sdjwt-kt](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-sdjwt-kt) | **Apache-2.0** (`LICENSE` **9.425 B**) · 2026-11-18 · `main` | **Biblioteca** SD-JWT. **Embebible en producto cerrado.** |
| [eu-digital-identity-wallet/eudi-srv-web-verifier-endpoint-23220-4-kt](https://github.com/eu-digital-identity-wallet/eudi-srv-web-verifier-endpoint-23220-4-kt) | **Apache-2.0** (`LICENSE` **9.425 B**) · 2026-11-16 · `main` | **El verificador (ISO 18013-5 / 23220-4)**: el lado *relying party*, que es el lado en el que está una empresa cliente. **Permisivo.** |
| [eu-digital-identity-wallet/eudi-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui) | **AGPL-3.0** (`LICENSE.txt` **13.961 B**) · 2026-11-21 · `main` | **La cartera.** **No se forkea dentro de un producto cerrado.** |
| [eu-digital-identity-wallet/eudi-app-ios-wallet-ui](https://github.com/eu-digital-identity-wallet/eudi-app-ios-wallet-ui) | **AGPL-3.0** (`LICENSE.txt` **13.961 B**) · **2026-11-24** · `main` | Igual en iOS. |
| [eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework) | **CC-BY-4.0** (`LICENCE` —ortografía británica— **249 B**) · 2026-10-02 · `main` | El **ARF**. **Documento bajo CC-BY, no software.** El fichero de 249 B es el que delata que la sonda tiene que probar `LICENCE` y no sólo `LICENSE`. |
| [digital-credential-frameworks/credo-ts](https://github.com/digital-credential-frameworks/credo-ts) | **Apache-2.0** (`LICENSE` **11.606 B**) · 2026-11-23 · `main` | Pila de credenciales verificables en TypeScript. **La alternativa permisiva a la app AGPL.** |
| [openwallet-foundation/multipaz](https://github.com/openwallet-foundation/multipaz) | **Apache-2.0** (`LICENSE` **11.358 B**) · 2026-11-23 · `main` | mdoc/mDL (ISO 18013-5). Permisiva, y es la que permite construir cartera **propia**. |
| [openwallet-foundation-labs/sd-jwt-python](https://github.com/openwallet-foundation-labs/sd-jwt-python) | **Apache-2.0** (`LICENSE` **11.357 B**) · 2026-08-17 · `main` | SD-JWT en Python, para el lado del agente. |
| [italia/spid-cie-oidc-django](https://github.com/italia/spid-cie-oidc-django) | **Apache-2.0** (`LICENSE` **11.357 B**) · 2026-11-09 · `main` | Identidad nacional italiana (SPID/CIE) sobre OIDC. Permisiva. |
| [italia/eudi-wallet-it-docs](https://github.com/italia/eudi-wallet-it-docs) | **CC0-1.0** (`LICENSE` **6.555 B**) · 2026-11-12 · `versione-corrente` | El perfil italiano de la cartera. **CC0 frente al CC-BY del ARF europeo**: dos repos de especificación, dos licencias de documento distintas. |

### 5. Las implementaciones nacionales — y dos de ellas no tienen fichero de licencia donde se busca

| Repo | Licencia (byte a byte) · último commit | Nota |
|---|---|---|
| [open-eid/digidoc4j](https://github.com/open-eid/digidoc4j) | **LGPL-2.1** (`LICENSE.LGPL` **26.436 B**) · 2026-11-05 · `develop` | Biblioteca estonia (ASiC-E/BDOC). **13 rutas canónicas dieron 404**; el README nombra el fichero `LICENSE.LGPL`, y ahí está — ver **T94**. Y el README **llama a su propia licencia «GNU *Library* General Public License»**, que es el nombre antiguo de la **LGPL-2.0**, cuando el fichero es **2.1**. |
| [open-eid/libdigidocpp](https://github.com/open-eid/libdigidocpp) | **LGPL-2.1** (`LICENSE.LGPL` **26.436 B**) · 2026-11-20 · `master` | Igual, en C++. Mismo patrón, mismo tamaño de fichero. |
| [ctt-gob-es/clienteafirma](https://github.com/ctt-gob-es/clienteafirma) | **Sin fichero de licencia.** El README dice, en prosa: *«Es **software libre** con licencia **GPL 2+** y **EUPL 1.1**»* · 2026-10-19 · `master` | **AutoFirma**, el cliente de firma del Estado español. **Dual GPL-2.0+/EUPL-1.1 declarada sólo en prosa**: tercera aparición del patrón T92 en un pase. Para un estudio, la rama **EUPL-1.1** es la utilizable; **no se propone sin que lo mire un abogado**, porque el dual no está en un fichero. |

### 6. LATAM — el cero de los pases anteriores era del **idioma**, no del ecosistema

> Pases anteriores midieron **cero repos de origen latinoamericano** con «el instrumento corto en
> español». **Buscando en portugués aparece un corpus nacional entero.** El motivo es estructural:
> **Brasil es el único país de LATAM con una PKI nacional obligatoria lo bastante profunda para
> generar herramienta libre**, y una sonda sólo en español no puede verla. Ver **T97**.
>
> **Pero el no-cero es real y está casi todo muerto: 3 de 6 no reciben un commit desde 2018.**

| Repo | Licencia (byte a byte) · último commit | Veredicto |
|---|---|---|
| [demoiselle/signer](https://github.com/demoiselle/signer) | **LGPL-3.0** (`License.txt` **7.650 B**) · **2026-09-04** · `master` | **La implementación de referencia de ICP-Brasil**, del **SERPRO** (empresa pública federal). CAdES + XAdES + PAdES según las políticas del **ITI**. **Viva.** Es la autoridad de la capa en Brasil. |
| [junior9283/assinador-icp-brasil](https://github.com/junior9283/assinador-icp-brasil) | **MIT** (`LICENSE` **1.067 B**) · **2026-10-10** · `main` | **El único firmador ICP-Brasil permisivo y vivo que existe.** PAdES **AD-RB/AD-RT** con certificados A1, Linux y Windows. **Presupuestable** — con la advertencia de que es de **un solo mantenedor**. |
| [evandrojr/signer](https://github.com/evandrojr/signer) | **LGPL-3.0** (`License.txt` **7.650 B**, mismo tamaño que el de Demoiselle) · 2026-05-20 · `master` | **Fork de `demoiselle/signer`.** Se registra para **no componerlo**: la regla de esta KB es no mezclar *upstream* y fork; se usa Demoiselle. |
| [OpenICP-BR/libICP](https://github.com/OpenICP-BR/libICP) | **AGPL-3.0** (`LICENSE` **34.523 B**) · **2018-09-24** · `master` | CAdES en Go. **Muerta hace 8 años** y es primer resultado de búsqueda. |
| [OpenICP-BR/wxApp](https://github.com/OpenICP-BR/wxApp) | **AGPL-3.0** (`LICENSE` **34.523 B**) · **2018-07-11** · `master` | Escritorio multiplataforma. **Muerta hace 8 años.** |
| [OpenICP-BR/ktLib](https://github.com/OpenICP-BR/ktLib) | **Sin fichero de licencia** (13 rutas, 13 fallos; el README no nombra ninguno) · **2018-11-05** · `master` | **Sin licencia = todos los derechos reservados.** No se toca. Muerta y además inusable. |

### Las cinco reglas de método que deja este pase (T93–T97, reutilizables por toda la flota)

**T93 — El texto de la GPL-2.0 contiene la cadena «GNU Lesser General Public License», así que
clasificar por subcadena convierte GPL-2.0 en LGPL.** Probado, no supuesto: en el `LICENSE` de
`dogtagpki/pki` la cadena aparece en la **línea 18** (*«the GNU Lesser General Public License
instead.»*, dentro del apéndice «How to Apply»), mientras el encabezado de la **línea 1** dice
`GNU GENERAL PUBLIC LICENSE / Version 2, June 1991`. **Se clasifica por la primera línea de
encabezado, nunca por presencia de subcadena.** Este pase encontró el fallo **en su propio
instrumento** y corrigió el veredicto de `dogtagpki/pki` de «LGPL-?» a **GPL-2.0**.

**T94 — Si la sonda dice «sin licencia», leer el README para obtener el NOMBRE DEL FICHERO antes
de concluir que no hay licencia.** `open-eid/digidoc4j` y `open-eid/libdigidocpp` devolvieron 404
en **13 rutas canónicas**; el README nombra `LICENSE.LGPL` y ahí hay **26.436 B de LGPL-2.1**.
**Es el inverso exacto de T92**: T92 dice que *una insignia del README no es un fichero de
licencia*; T94 dice que *el README puede ser el **índice** del fichero de licencia*. Las dos a la
vez: el README **no sustituye** al fichero, pero **sí dice dónde está**.

**T95 — Dentro de una misma organización, el corte de licencia separa el PRODUCTO de la
BIBLIOTECA, y ése es el dato comercial.** `eu-digital-identity-wallet`: apps de cartera
**AGPL-3.0**, bibliotecas y verificador **Apache-2.0**. No es descuido ni inconsistencia: es una
decisión de reparto. **Antes de descartar una organización por una licencia, mirar repo a repo cuál
de los dos lados se necesita** — aquí el lado que una empresa cliente necesita (el verificador) es
justo el permisivo.

**T96 — La afirmación NEGATIVA de un resumen de búsqueda no es un cero medido.** El resumen de
búsqueda de este pase afirmó que *«none of these projects documents a human-approval gate»*. El
**README de `varops/signed-md`, leído en primario (12.754 B), dice lo contrario y en el lugar
arquitectónicamente correcto**: la puerta vive en el servidor y no en el *prompt*. **Un resumen
puede no haber visto; eso no es que no exista.** Es el riesgo que T88 ya describía en la otra
dirección —un hueco falso publicado como noticia— y aquí habría degradado al **único** proyecto de
la capa bien diseñado.

**T97 — Medir LATAM en PORTUGUÉS además de en español, o el cero es del instrumento.** La misma
pregunta, en español, dio cero repos de origen latinoamericano en varios pases; en portugués dio
**seis**, uno de ellos del SERPRO y otro el único permisivo de su tipo. **Cuando una capa depende
de una infraestructura estatal, el corpus está en el idioma del Estado que la impuso.**

---

## The counterparty boundary — the data layer that decides who the agent may transact with (added twenty-fifth pass, 2026-11-24)

> Twenty-six terms measured with word boundaries across 20,810 lines and 24 prior passes; **all
> twenty-six were zero.** Seven passes built *what the agent may read*, *change*, *prove* and
> *reach*. None had asked **who is on the other side of the transaction, and is that permitted**.
>
> **Method note before the rows: three of those twenty-six measured non-zero on a naive grep and
> all three were false.** `yente` matched **2** — both inside the Spanish word *contribu**yente***.
> `Aleph` matched **2** — both **Aleph Alpha**, the German model vendor, nothing to do with
> `alephdata/aleph`. `counterparty` matched **4** — all in the fifth pass's *interaction* sense
> (the human at the screen), not the commercial one. See `intel/trends.md` for the rule this
> produced; it is the inverse of the ten false-**zero** rules this KB already carries.

### The model layer — ownership is a graph, and this is the only permissive schema for it

| Repo | Licence (read from file) | ★ | What it is |
|---|---|---|---|
| [opensanctions/followthemoney](https://github.com/opensanctions/followthemoney) | MIT | 122 | The data model: people, companies, assets, payments, **ownership relations**, court cases. Ships validation, normalisation, tabular mapping and a CLI. Every other row in this section speaks it. |
| [opensanctions/nomenklatura](https://github.com/opensanctions/nomenklatura) | MIT | 274 | Entity resolution over FtM. `Resolver` edges carry **same / different / undecided**; connected components pick a canonical ID; transitive matches are inferred. |
| [opensanctions/rigour](https://github.com/opensanctions/rigour) | MIT | 74 | Cleaning and validation for business text: human and company names, language and country codes, **corporate and tax identifiers**. Has **absorbed** `fingerprints`, `languagecodes` and `pantomime` — depend on `rigour`, not on them. |
| [opensanctions/countrynames](https://github.com/opensanctions/countrynames) | MIT | — | Country name → ISO two-letter. Unglamorous and load-bearing: jurisdiction is a join key in this layer. |
| [opensanctions/datapatch](https://github.com/opensanctions/datapatch) | MIT | — | Rule-based overrides on messy data. This is where a client's manual "this match is wrong" decisions live without forking a crawler. |

**Why this and not a vector index.** The question "is this counterparty blocked?" is not a
similarity question. Under OFAC's **50 % Rule** an entity owned ≥50 % in aggregate by sanctioned
parties is itself blocked **while appearing on no list**, so the answer is computed by traversing
ownership, not by ranking neighbours. A RAG pipeline over sanctions PDFs answers a different
question and answers it unaccountably.

### The list layer — and the only row here with no commercial data owner

| Repo | Licence | ★ | Lists it ingests |
|---|---|---|---|
| [moov-io/watchman](https://github.com/moov-io/watchman) | Apache-2.0 | 527 | Downloads and parses **US CSL** (incl. BIS **Entity List**), **OFAC**, **EU CSL**, **UK CSL**, **FinCEN 311**. EU download expects your own `europa.eu` account/token. |

**Pin a tagged release.** The project's own documentation says the EU and UK lists were being
re-added after the **v0.50+ search-engine rewrite**, while the README and package docs list them
as supported. Those two statements are both current and they disagree; the release you deploy
decides which is true. Its own README tells you to use a tagged release in production.

### The ownership-register layer — and a licence boundary that runs *through the middle of one org*

`openownership/*` publishes the **Beneficial Ownership Data Standard (BODS)** and the pipelines
that produce it. The licence **splits by layer inside the single organisation**, and it splits the
useful way round:

| Repo | Licence (read from file) | ★ | Layer |
|---|---|---|---|
| [openownership/data-standard](https://github.com/openownership/data-standard) | **Apache-2.0 (schema) + GFDL-1.3 (documentation)** | 85 | The standard itself. **BODS v0.4, released May 2024; the schema is not in active development.** |
| [openownership/visualisation-tool](https://github.com/openownership/visualisation-tool) | Apache-2.0 | — | Ownership-structure rendering |
| [openownership/register-ingester-psc](https://github.com/openownership/register-ingester-psc) | Apache-2.0 | — | Ingests UK Companies House PSC data |
| [openownership/register-sources-psc](https://github.com/openownership/register-sources-psc) | Apache-2.0 | — | Library over the same source |
| [openownership/bodspipelines](https://github.com/openownership/bodspipelines) | **AGPL-3.0** | — | Shared library for building BODS pipelines |
| [openownership/bods-gleif-pipeline](https://github.com/openownership/bods-gleif-pipeline) | **AGPL-3.0** | — | **GLEIF → BODS.** The LEI-to-ownership bridge |
| [openownership/lib-cove-bods](https://github.com/openownership/lib-cove-bods) | **AGPL-3.0** | — | **The conformance validator** |

**The consequence, stated so it survives into a proposal:** the **specification and the UK register
ingesters are Apache-2.0**, so a Globant-built pipeline over them is Globant IP. But the
**official tool that checks whether your output conforms to the spec is AGPL-3.0** — a permissive
standard whose reference validator is copyleft. Run `lib-cove-bods` **as a separate validation
service the client deploys**, exactly as `verticals/solutions.md` says to treat a copyleft base
platform; do not link it into the pipeline you intend to own. (`lib-cove-bods`'s licence file also
carries an explicit carve-out: it does **not** cover the BODS theme and logo assets.)

### The identifier layer — and the one genuinely open counterparty identifier

**GLEIF / the Legal Entity Identifier** is the only global counterparty identifier in this
boundary with no licence problem at all:

- **Data licence: CC0.** Not CC-BY-NC, not "contact us" — public domain dedication.
- **API: `https://api.gleif.org/api/v1`, free, no authentication, no API key.** Search by entity
  name, LEI, BIC, ISIN, and **corporate relationship structures** — which is the ownership edge
  the 50 % Rule needs.
- Scale, from a third-party count against the live API on 2026-08-21 and therefore approximate:
  **~3.4 M entities across 235 jurisdictions**; refreshed about three times a day. Bulk mirrors
  exist on AWS Open Data.
- 2026 movement: GLEIF's **GODIN** open-data integration network was joined in **July 2026** by
  **Open Supply Hub, Wikimedia Deutschland and Wikirate**; a **Global Energy Monitor** mapping of
  energy-asset ownership began publishing in **June 2026**.

**No official GLEIF GitHub repository was found.** A third-party R client (`gleifr`, MIT, on CRAN)
exists. That absence is recorded as measured, not inferred: the integration surface here is an
HTTP API and a bulk file, not a library to vendor.

| Source | Licence | What it gives the agent |
|---|---|---|
| GLEIF LEI / Global LEI Index | **CC0** (data), free unauthenticated API | Legal entity identity + **relationship structure**, 235 jurisdictions |
| [opensupplyhub/open-supply-hub](https://github.com/opensupplyhub/open-supply-hub) | MIT | 23 ★. Facility-level identity — "every goods production facility worldwide". The **physical** counterparty, below the legal one |

### The retention side of the same boundary — and it is copyleft

Once an agent has screened a counterparty, **the decision is the record that has to survive**.
The reference open-source system for that is [artefactual/archivematica](https://github.com/artefactual/archivematica)
— **AGPL-3.0, 528 ★, active** (default branch `qa/1.x`, ~4,986 commits), a standards-based digital
preservation application. **It is not Apache, despite being the standard answer**, and it is a
preservation system, **not** an eDiscovery platform — nothing in it does legal hold or review.

### Traps found this pass

1. **Three-way licence in one repo.** `opensanctions/opensanctions` (MIT badge, 884 ★): code MIT /
   data **CC BY-NC 4.0** / vendored third-party under `datasets/` with **no licence granted and no
   per-file index of which files those are**. Commercial use of the data needs a paid licence.
2. **Sunset without an archive badge.** `alephdata/aleph` — 2,500 ★, MIT, "Public", **no archive
   notice** — README says `PROJECT STATUS: SUNSETTING`, maintenance **ended after December 2025**,
   rewritten as the commercial **Aleph Pro**. Successor: `openaleph/openaleph` (MIT, 167 ★, DARC).
3. **One licence file, two licences, split by artefact kind.** `openownership/data-standard`'s
   `LICENSE` declares **schema → Apache-2.0** (line 8) and **documentation → GNU Free
   Documentation License v1.3** (line 25) in the *same file*. GitHub shows only "Other". Reading
   the first 30 lines returns "Apache-2.0" and is **wrong about half the repository**.
4. **`zavod` is archived and its code is live.** [opensanctions/zavod](https://github.com/opensanctions/zavod)
   (MIT, 9 ★) was archived **19 Jul 2023** and folded into the monorepo. Verified: the code is at
   `opensanctions/opensanctions/tree/main/zavod` (`zavod/pyproject.toml` → HTTP 200). **Depend on
   the monorepo path, never on the archived repo.** Twelfth archived-but-live case in this KB.
5. **An archived repo whose forwarding pointer is good.** [opensanctions/bods-ftm](https://github.com/opensanctions/bods-ftm)
   — the obvious **BODS → FollowTheMoney bridge**, archived **5 Dec 2022**, 8 ★ — README points to
   `opensanctions/graph`, and that target **verifies live** (HTTP 200 on `main` and `master`). The
   natural composition exists; it is a redirect, not a repo.
6. **`openownership/register` is archived**, along with every `register-*-dk` repo — the
   demonstration transnational register and its Denmark source were both dropped. The UK (PSC),
   Slovakia and OpenCorporates ingesters are the live ones.

### Measured negative — recorded so silence is not read as coverage

**`trade-tariff/trade-tariff-backend` could not be verified and is therefore not a row.** The
UK's official Trade Tariff API is real and documented on `api.gov.uk`, and secondary sources name
that repository as its open-source backend. In this session it returned **404 on the repository
page and 404 on `raw.githubusercontent.com` for `README.md` on both `main` and `master`.** A
secondary source naming a repository is not the repository. **Customs/tariff classification
therefore has no verified permissive base in this KB** — stated as an open gap, not filled with a
plausible-looking row.

### Method note — a new instrument, and it overturns the previous pass's own constraint

The twenty-fourth pass recorded that `api.github.com` and `github.com` return **403** in this
session, and therefore that **"stars and the `archived` flag are not available and are not
invented."** That constraint is now **half wrong, and the correction is reusable by the whole
fleet**:

- **Still true:** `curl` to `api.github.com` and `github.com` returns **403** (API access is
  scoped to attached repositories only), and `curl -I` (HEAD) is blocked regardless.
- **Newly available:** **`raw.githubusercontent.com` serves licence files over plain GET** — this
  is the byte-read channel, and it is how every licence above was resolved.
- **Newly available:** **the `WebFetch` tool reaches `github.com` HTML** where `curl` gets 403,
  and its rendering **includes the star count, the sidebar licence, and the "Public archive"
  badge with its archival date.** Every star count and every archive verdict in this pass came
  from that channel. **Stars and `archived` *are* recoverable in this environment.**
- **Also available without the API:** the **organisation repository listing**
  (`github.com/orgs/<org>/repositories?type=source`) via `WebFetch`, which returns each repo's
  licence and archive state in one call. That single call is what surfaced traps 4, 5 and 6 — and
  it paginates at 30, so a 34-repo org needs page 2 before anyone claims a complete inventory.
- **And one that beats all of the above when present:** `opensanctions/opensanctions` ships a
  **`REUSE.toml`** (REUSE spec 3.3) at its root — **machine-readable, per-file licensing**. Where
  a repo carries one, the licence question is answerable by parsing instead of by reading prose.
  First occurrence of REUSE in this KB; worth probing for on every future pass.

## El plano del interruptor — evaluación de flags (vigesimosexto pase, 2026-11-25)

> **Por qué esta sección es la que faltaba.** Veinticinco pases construyeron lo que el agente lee,
> escribe, prueba, alcanza, firma, envía y con quién trata. Ninguno construyó **cómo se apaga**. Y
> es el único de esos límites que una norma nombra literalmente: **AI Act art. 14(4)(e)** exige que
> el supervisor humano pueda *«intervenir o interrumpir»* el sistema de alto riesgo mediante un
> **botón de parada o procedimiento similar**, deteniéndolo **en un estado seguro**.
>
> Verificación: **29 direcciones probadas una a una** (y 60 inventariadas por el listado de la
organización `open-feature`, que da licencia y bandera de archivo pero no es una prueba
individual). Por fila: existencia y rama por defecto con `git ls-remote --symref`,
> licencia **leída byte a byte** de `raw.githubusercontent.com` en la rama correcta, estrellas y
> bandera de archivo por `WebFetch` del HTML, y **fecha real del último commit** con
> `git clone --bare --depth 1 --filter=blob:none` + `git log -1`. Sin API de GitHub (403 en esta
> sesión). **Las estrellas calibran, no ordenan** — en esta capa, ordenar por estrellas da la lista
> de decisiones equivocadas.

### La cadena OpenFeature — permisiva de punta a punta, y MCP-nativa

Organización `open-feature`: **60 repositorios**, inventariados en dos páginas
(`orgs/open-feature/repositories?type=source`, **pagina a 30**). **Apache-2.0 salvo donde se
indica.**

| Repo | Licencia | ★ | Último commit | Papel en la cadena |
|------|----------|---|---------------|--------------------|
| [open-feature/spec](https://github.com/open-feature/spec) | Apache-2.0 | 1,3k | 2026-11-15 | La especificación. Proyecto **CNCF**. Define evaluación, contexto y *hooks* de forma neutral de proveedor: **es el desacople que impide que el interruptor quede atado a un SaaS.** |
| [open-feature/flagd](https://github.com/open-feature/flagd) | Apache-2.0 | 1k | 2026-11-23 | El demonio de evaluación de referencia, *«a feature flag daemon with a Unix philosophy»*. Corre como *sidecar* o servicio. **Sin núcleo de pago.** |
| [open-feature/protocol](https://github.com/open-feature/protocol) | Apache-2.0 | 58 | 2026-09-30 | **OFREP** — OpenFeature Remote Evaluation Protocol. El protocolo de cable: permite cambiar de motor de flags sin tocar la aplicación. |
| [open-feature/mcp](https://github.com/open-feature/mcp) | Apache-2.0 | **3** | **2026-11-24** | **Servidor MCP oficial.** Dos herramientas: `install_openfeature_sdk` y `ofrep_flag_eval`. **Expone evaluación y NO expone mutación** — un agente puede leer su interruptor y no puede accionarlo. Tres estrellas y commit de ayer. |
| [open-feature/open-feature-operator](https://github.com/open-feature/open-feature-operator) | Apache-2.0 | 319 | 2026-10-29 | Operador de Kubernetes. Lleva los flags a un **CRD** (`FeatureFlag`), con lo que el interruptor queda en GitOps y bajo RBAC del clúster. |
| [open-feature/cli](https://github.com/open-feature/cli) | Apache-2.0 | 67 | 2026-10-14 | CLI oficial. Genera código con tipos a partir de la definición de flags. |
| [open-feature/flagd-schemas](https://github.com/open-feature/flagd-schemas) | Apache-2.0 | 10 | — | Esquemas JSON de flagd. **Es la puerta de la validación en CI** del fichero de flags. |
| [open-feature/flagd-testbed](https://github.com/open-feature/flagd-testbed) | **sin fichero de licencia** (probado: ni `LICENSE`, ni `LICENSE.md`, ni `COPYING`) | 5 | — | Banco de pruebas Gherkin compartido por los SDKs. **Ausencia de licencia ≠ permisiva: no importar sin resolverla**, aunque esté en una organización CNCF cuyos otros 55 repos son Apache-2.0. Es el mismo error que T87 documentó para consorcios europeos: **la licencia es por repo, no por paraguas.** |
| [open-feature/community](https://github.com/open-feature/community) | Apache-2.0 | 104 | — | Gobernanza del proyecto. Vivo. |

**SDKs oficiales (Apache-2.0, todos):** `go-sdk` 257 ★ · `js-sdk` 290 ★ · `java-sdk` 131 ★ ·
`dotnet-sdk` 143 ★ · `python-sdk` 112 ★ · `rust-sdk` 52 ★ · `php-sdk` 43 ★ · `ruby-sdk` 43 ★ ·
`swift-sdk` 32 ★ · `kotlin-sdk` 27 ★ (Android) · `dart-sdk` 26 ★ (incl. Flutter) ·
`elixir-sdk` 25 ★ · `cpp-sdk` 6 ★. Más los `*-sdk-contrib` de proveedores y *hooks*
(`go` 83 ★, `js` 77 ★, `java` 51 ★, `dotnet` 53 ★, `python` 27 ★, `php` 17 ★, `rust` 15 ★,
`kotlin` 3 ★, `ruby` 5 ★, `cpp` 2 ★, `elixir` 1 ★).

> **Trece lenguajes con SDK oficial permisivo es el argumento real de esta cadena**: el interruptor
> de un sistema agéntico heterogéneo (Python para el modelo, Java para el *core* bancario,
> TypeScript para el front) **se acciona una vez y vale para todo**, sin escribir el adaptador.

**Archivados en la organización, y están todos en la página 2 del listado (5 de 60):**

| Repo | Licencia | ★ | Archivado | Lectura honesta |
|------|----------|---|-----------|-----------------|
| [open-feature/watchman](https://github.com/open-feature/watchman) | **MIT** | 14 | **2025-04-10** | *«A Kubernetes admission controller driven by open-feature».* **El único artefacto abierto que APLICA un flag en el borde** (un flag bloquea la admisión de *pods*). Su README se declara **proyecto de demostración**, no producción. **No venderlo como infraestructura.** Base MIT reutilizable. |
| [open-feature/ofep](https://github.com/open-feature/ofep) | **sin fichero de licencia** (probado) | 22 | sí | El cauce de propuestas/RFC. **Archivado el cauce, NO el proyecto:** los otros 55 repos están activos. |
| [open-feature/docs.openfeature.dev](https://github.com/open-feature/docs.openfeature.dev) | CC BY 4.0 | 6 | sí | Consolidado en `openfeature.dev` (CC BY 4.0, 68 ★, vivo). |
| `open-feature/open-feature.github.io` | Apache-2.0 | 3 | sí | Sitio antiguo. |
| `open-feature/kubecon-eu-2024-demo` | Apache-2.0 | 3 | sí | Demo de conferencia. |

> **HUECO DECLARADO, no rellenado:** **no existe componente abierto y mantenido que aplique un
> flag de OpenFeature en la frontera de admisión de Kubernetes.** La *evaluación* está resuelta
> (flagd + OFREP + 13 SDKs); la *aplicación en el borde* es trabajo de integración identificado,
> con una demo MIT archivada como punto de partida.

### Plataformas de gestión de flags, ordenadas por lo que se puede construir encima

**Leer la columna de licencia antes de cotizar.** Tres mecanismos distintos de puerta comercial
conviven en esta tabla y **sólo uno se detecta leyendo `LICENSE`**.

| Repo | Licencia real (leída) | ★ | Último commit | Veredicto para Globant |
|------|----------------------|---|---------------|------------------------|
| [Flagsmith/flagsmith](https://github.com/Flagsmith/flagsmith) | **BSD-3-Clause** (de `LICENSE.md`) | 9,5k | 2026-11-24 | **La opción permisiva más limpia de la capa.** Medido sobre el árbol: **cero directorios `ee/` o `enterprise/`**, un solo fichero de licencia. Lo de pago (*«Enterprise-level governance and management features»*) **no está en este repo**. README: *«Our core functionality stays open, always.»* **Primera recomendación cuando legal rechaza copyleft.** |
| [thomaspoignant/go-feature-flag](https://github.com/thomaspoignant/go-feature-flag) | **MIT** | 2,1k | 2026-11-24 | *«100% Open Source — built on OpenFeature.»* **Sin núcleo de pago en absoluto.** Ligero y autoalojado. **Medido, no supuesto: su README no menciona capacidades específicas de AI/LLM** (sí trae `AGENTS.md`, `CLAUDE.md` y `.claude/skills/audit-provider` en el árbol, sin documentar en el README). |
| [featbit/featbit](https://github.com/featbit/featbit) | **MIT** en `LICENSE`… **pero ver nota** | 2,0k | 2026-11-24 | **MIT limpio byte a byte y cero directorios propietarios** — y aun así el README dice *«Open Core»* y *«Certain features require a valid license key»*. La puerta es **una clave en tiempo de ejecución**: `LicenseVerifier.cs`, `LicenseFeatures.cs`, `LicenseRequirement{,Handler}.cs`, `GetLicenseQuota.cs`, `test_cp07_license_skip.py`. **MIT permite borrar ese verificador**, así que el riesgo es **de relación comercial, no de licencia**. Tiene un directorio `llm/` (eliminar flags con LLM) **no documentado en el README**. |
| [growthbook/growthbook](https://github.com/growthbook/growthbook) | **MIT Expat EXCEPTO 3 rutas** | 8,7k | 2026-11-24 | Flags + experimentación + analítica de producto. **289 de 7.020 ficheros (4,1%) son propietarios, y dentro está justo el agente:** `services/agent-handler.ts`, `services/aiStepPolicy.ts`, `services/ai-access.ts`, `services/ai-chat-to-model.ts`, `sandbox/sandbox-{core,eval,pool,worker}.ts`, `models/VectorsModel.ts`, *contextual bandits*, `api/visual-editor-ai/*`. Uso en producción exige **asientos pagados**. **Usable como motor de flags; NO como base de la capa agéntica.** |
| [Unleash/unleash](https://github.com/Unleash/unleash) | **AGPL-3.0-or-later** (2 oráculos: `LICENSE` + `package.json`) | 14,3k | 2026-11-24 | El más estrellado, y **copyleft de red uniforme, sin sótano propietario** — paradójicamente **el más honesto de la tabla: sabes dónde estás parado.** Integrar **sobre su API**, nunca forkear dentro de producto de cliente. **Su reparto de funciones es el dato comercial de la capa (abajo).** |
| [flipt-io/flipt](https://github.com/flipt-io/flipt) | **FCL-1.0 (MIT Future License)** — **NO es OSS hoy** | 5,0k | 2026-11-21 | **Rama por defecto `v2`, no `main`.** Servidor bajo Fair Core License: prohíbe uso competidor, convierte a **MIT a los 2 años**. **Pero `rpc/` y el SDK de Go son MIT**, así que se puede *hablar* con Flipt desde producto propio; **no se puede empotrar el servidor.** Git-native (flags versionados con el código), que es su mejor idea. |

> ### El dato que un comité de riesgos necesita, y está en el README del líder de la capa
> El README de **Unleash** pone en la edición abierta: **`kill switches`, *gradual rollouts* y
> *audit logs*** (más 2 entornos). Y nombra como **Enterprise**: **RBAC, *change requests*, SSO y
> SCIM.**
>
> **Traducido: el interruptor es gratis. QUIÉN puede accionarlo y la APROBACIÓN para accionarlo se
> pagan.** No es una opinión de analista; es el reparto declarado por el proyecto. Y es
> exactamente el mismo límite que el séptimo pase encontró en `onyx` y este pase en `growthbook` y
> `keep`: **la función se regala y el control de la función es el producto.**

### Entrega progresiva — el interruptor que se mueve solo

| Repo | Licencia | ★ | Último commit | Papel |
|------|----------|---|---------------|-------|
| [argoproj/argo-rollouts](https://github.com/argoproj/argo-rollouts) | Apache-2.0 | 3,6k | 2026-11-23 | *«Progressive Delivery for Kubernetes.»* Rama `master`. Sustituye el `Deployment` por un CRD `Rollout` con pasos ordenados y `AnalysisRun`: si el análisis falla, **aborta y devuelve el tráfico al ReplicaSet estable.** El camino natural si el cliente ya usa Argo CD. |
| [fluxcd/flagger](https://github.com/fluxcd/flagger) | Apache-2.0 | 5,4k | 2026-11-16 | *«Progressive delivery Kubernetes operator (Canary, A/B Testing and Blue/Green).»* **Proyecto CNCF graduado.** Añade un CRD `Canary` **al lado** del `Deployment` existente — **menos invasivo**, que es lo que importa cuando no se puede tocar el manifiesto del cliente. Tiene *webhooks* pre-rollout: **el punto de enganche para una compuerta de evaluación de modelo.** |

> **Por qué están aquí y no en una KB de DevOps:** desplegar un **modelo** nuevo tiene la misma
> forma que desplegar un binario nuevo —mover el 5% del tráfico, medir, promover o abortar— y
> **estos dos operadores ya implementan el abortar automático.** Para una capa agéntica, el
> `AnalysisRun` deja de medir latencia y pasa a medir **tasa de alucinación, coste por tarea o
> tasa de escalado a humano**. La mecánica es gratis y permisiva; lo que hay que construir es
> **la métrica**.

### Prueba de degradación — demostrar que el apagado funciona

| Repo | Licencia | ★ | Último commit | Papel |
|------|----------|---|---------------|-------|
| [chaos-mesh/chaos-mesh](https://github.com/chaos-mesh/chaos-mesh) | Apache-2.0 | 8,0k | 2026-11-22 | *«A Chaos Engineering Platform for Kubernetes.»* **CNCF incubando.** Rama `master`. Inyecta fallos de red, pod, IO y reloj por CRD. **El instrumento para probar qué hace el agente cuando el proveedor del modelo no responde** — no cuando responde mal, cuando no responde. |
| [litmuschaos/litmus](https://github.com/litmuschaos/litmus) | Apache-2.0 | 5,7k | 2026-10-27 | *«Litmus helps SREs and developers practice chaos engineering in a Cloud-native way.»* **Proyecto CNCF.** Rama `master`. Alternativa con catálogo de experimentos y flujo de *GameDay*. |
| [Netflix/chaosmonkey](https://github.com/Netflix/chaosmonkey) | Apache-2.0 | — | **2024-10-03** | El original, y **sin commit desde octubre de 2024**. Se cita por historia y para que nadie lo proponga como base: **dos años parado**. Estrellas no recuperadas en este pase, y por eso no se escriben. |

### Guardia y respuesta — la capa murió dos veces

| Repo | Licencia | ★ | Último commit | Estado |
|------|----------|---|---------------|--------|
| [keephq/keep](https://github.com/keephq/keep) | **MIT excepto `ee/`** | 12,6k | 2026-11-22 | *«The open-source AIOps and alert management platform.»* **El superviviente de la capa.** Medido: `ee/` son **13 ficheros de 2.755**, y son **sólo gestores de identidad** (Auth0, AzureAD, Keycloak). **La build MIT es funcional; lo que se pierde es SSO empresarial.** Su README anuncia *«Enterprise Ready: full authentication support (SSO, SAML, OIDC, LDAP)»* **sin decir que tres de esos proveedores viven en el directorio no-MIT.** |
| [robusta-dev/robusta](https://github.com/robusta-dev/robusta) | **MIT** | 3,1k | 2026-11-21 | *«Better Prometheus alerts for Kubernetes — smart grouping, AI enrichment, and automatic remediation.»* Rama `master`. Es **«Robusta Classic»**, el motor de **reglas**; la parte de AI está en **otro repo** (HolmesGPT). MIT íntegro. |
| [grafana-cold-storage/oncall](https://github.com/grafana-cold-storage/oncall) | **AGPL-3.0** | 3,9k | **2026-03-24** | **ARCHIVADO.** Rama por defecto `dev`. Dos fechas contradictorias en su propia página (banner **5-jun-2026**, README **24-mar-2026**); **el commit adjudica: 24-mar-2026.** Grafana remite a Cloud IRM. **No proponer como base.** |
| [Netflix/dispatch](https://github.com/Netflix/dispatch) | Apache-2.0 | 6,5k | **2025-09-02** | **ARCHIVADO.** Tres fechas: README anuncia 1-sep-2025, banner 3-sep-2025, commit 2-sep-2025. README invita explícitamente a **forkear** para continuar. Permisiva, así que un *fork* es viable — **pero es asumir mantenimiento, y hay que cotizarlo como tal.** |

> **Para una propuesta:** *self-hosted on-call* como respaldo humano del agente → **Keep**. Las dos
> respuestas que el cliente va a nombrar (OnCall de Grafana, Dispatch de Netflix) **son de sólo
> lectura**, y conviene llevar ese dato a la reunión en lugar de descubrirlo en ella.

### Resiliencia en la aplicación — el interruptor que nadie acciona

| Repo | Licencia | Último commit | Papel |
|------|----------|---------------|-------|
| [resilience4j/resilience4j](https://github.com/resilience4j/resilience4j) | Apache-2.0 (`LICENSE.txt`) | 2026-10-30 | *Circuit breaker*, *rate limiter*, *retry* y *bulkhead* para la JVM. Rama `master`. **El corte automático cuando el proveedor del modelo degrada**, dentro del proceso y sin red por medio. Estrellas no recuperadas; se cita la fecha, que es mejor evidencia. |
| [App-vNext/Polly](https://github.com/App-vNext/Polly) | **BSD-3-Clause** | 2026-11-21 | El equivalente para .NET: políticas de resiliencia componibles. Relevante porque **el núcleo empresarial de banca y seguros en LATAM y EMEA es .NET con frecuencia**, y aquí la licencia es permisiva. |

> **Por qué esta tabla cierra la sección:** flagd apaga lo que **alguien decidió** apagar;
> resilience4j y Polly apagan lo que **se está rompiendo ahora** y nadie ha mirado todavía. El
> art. 14(4)(e) pide lo primero. Un sistema que sólo tiene lo primero **se cae igual**, sólo que
> con un humano mirando.


## El límite del cambio — la fuente de verdad, el registro de aprobación y la prueba de deriva (añadido en el vigesimoséptimo pase, 2026-11-28)

**El hallazgo estructural del pase, y no es una impresión:** *la misma función —decir qué existe—
es permisiva cuando el activo inventariado es una **red** y copyleft cuando es el **negocio**.*

### Fuente de verdad de red — permisiva y a escala

| Repo | Licencia **leída byte a byte** | ★ | Rama | Último commit | Nota |
|---|---|---|---|---|---|
| [netbox-community/netbox](https://github.com/netbox-community/netbox) | **Apache-2.0** (10.174 B, `0d542e0c8804`) | **21.963** | `main` | 2026-11-26 | **El artefacto más estrellado de todo el plano**, y es permisivo. Su propia descripción dice *"Open source under Apache 2"*. |
| [nautobot/nautobot](https://github.com/nautobot/nautobot) | **Apache-2.0** (10.174 B, **`0d542e0c8804`** — hash idéntico a NetBox) | 1.651 | **`develop`** | 2026-11-28 | *Network Source of Truth & Network Automation Platform*. El hash idéntico delata el linaje: **Nautobot nace de NetBox y heredó el aviso literal**. |
| [opsmill/infrahub](https://github.com/opsmill/infrahub) | **Apache-2.0** (11.340 B, `ec640eee4c55`) | 555 | **`stable`** | 2026-11-28 | Plataforma **basada en grafo con control de versiones y flujos CI integrados**: es la única de las tres que trata el cambio como *commit*, no como edición. |
| [netbox-community/netbox-docker](https://github.com/netbox-community/netbox-docker) | Apache-2.0 | 2.834 | — | 2026-11-26 | Despliegue de referencia. |
| [netbox-community/pynetbox](https://github.com/netbox-community/pynetbox) | Apache-2.0 | 694 | — | 2026-11-24 | Cliente Python: **la superficie que llama el agente** si no se usa MCP. |

### Fuente de verdad de activos y servicios — copyleft, con **una** excepción permisiva a escala

| Repo | Licencia **leída byte a byte** | ★ | Rama | Nota comercial |
|---|---|---|---|---|
| [allegro/ralph](https://github.com/allegro/ralph) | **Apache-2.0** (11.351 B, `2109aae22860`) | 2.533 | **`ng`** | **La única CMDB permisiva a escala para el estado de negocio**, y es **de origen EMEA** (Allegro, Polonia). Último commit 2026-11-23. **Es la respuesta cuando el cliente no puede aceptar AGPL.** |
| [TencentBlueKing/bk-cmdb](https://github.com/TencentBlueKing/bk-cmdb) | **MIT** (34.497 B, `424306a7ac86`) — la API decía `NOASSERTION` | 5.772 | `master` | **La segunda permisiva, y estaba escondida.** MIT concedido en el **primer párrafo**; los ~34 KB restantes son avisos de terceros. Origen **APAC** (Tencent). |
| [grokability/snipe-it](https://github.com/grokability/snipe-it) | **AGPL-3.0** (34.519 B, `91b65277959e`) | **15.278** | `master` | El inventario de activos más usado del mundo abierto. **Integrar por API, nunca forkear dentro del producto del cliente.** |
| [openspug/spug](https://github.com/openspug/spug) | **AGPL-3.0** (SPDX; estrellas y fecha por API) | **11.122** | — | Plataforma de operación ligera con CMDB. Origen APAC. |
| [glpi-project/glpi](https://github.com/glpi-project/glpi) | GPL-3.0 | 6.680 | — | **Ya estaba en esta KB** como plataforma ITSM; aquí se reencuadra como **el registro de activos y contratos** del plano. |
| [veops/cmdb](https://github.com/veops/cmdb) | **AGPL-3.0** (34.502 B, `c685f13bb6c2`) | 2.283 | `master` | Origen APAC. **Cinco bytes de diferencia con el MIT de `bk-cmdb`** — ver la refutación de la longitud en `repos/trending.md`. |
| [Combodo/iTop](https://github.com/Combodo/iTop) | **AGPL-3.0** (34.520 B, `57c8ff33c9c0`, en **`license.txt` minúsculas**) | 1.226 | **`develop`** | CMDB + ITSM. **Estuvo a punto de publicarse como «sin licencia» por el nombre del fichero** (T105). |
| [edmozley/freeitsm](https://github.com/edmozley/freeitsm) | **MIT** (1.066 B, `324e25179826`) | 140 | `main` | Commit **2026-11-28**. ITSM permisivo, joven y activo: **vale como base de prototipo**, no como sustituto de GLPI/iTop. |
| [Happy-Technologies-LLC/happycmdb](https://github.com/Happy-Technologies-LLC/happycmdb) | Apache-2.0 (11.232 B, `e8409105f933`) | 7 | `main` | *"graph-based relationship modeling, AI-powered discovery, 43 integrations"*. **7 estrellas: se cita como señal de dirección, no como base de producción.** |

### Registro de aprobación y prueba de deriva

| Repo | Licencia **leída** | ★ | Último commit | Para qué |
|---|---|---|---|---|
| [runatlantis/atlantis](https://github.com/runatlantis/atlantis) | **Apache-2.0** (11.357 B, `c71d239df917`) | **9.373** | **2026-11-28** | **El anclaje del registro de aprobación**: la aprobación vive en el *pull request*, que ya es el rastro de auditoría del cliente y ya tiene identidad, revisores y sellos de tiempo. |
| [opentofu/opentofu](https://github.com/opentofu/opentofu) | **MPL-2.0** (16.048 B, `142b957651ba`) | **31.027** | 2026-11-27 | El motor declarativo. **MPL-2.0 = copyleft por fichero**; la clase **ya estaba en esta KB** (`a11y-mcp`, `coqui-ai/TTS`), es nueva sólo sobre un motor de infraestructura — se puede integrar y distribuir, pero **un fichero MPL modificado sigue siendo MPL**. |
| [nautobot/nautobot-app-golden-config](https://github.com/nautobot/nautobot-app-golden-config) | **Apache-2.0** (591 B, `108e86d3ebb3`, forma corta) | 129 | 2026-11-13 | **El estado pretendido.** Sin esto, «deriva» no tiene referencia contra la que medirse. |
| [nautobot/nautobot-app-ssot](https://github.com/nautobot/nautobot-app-ssot) | **Apache-2.0** (591 B, `108e86d3ebb3`) | 63 | 2026-11-20 | Reconcilia varias fuentes en una sola verdad. |
| [cresta/atlantis-drift-detection](https://github.com/cresta/atlantis-drift-detection) | Apache-2.0 (11.357 B, `c71d239df917`) | 116 | 2026-10-05 | Deriva de Terraform **dentro de Atlantis**: cierra el bucle sin añadir una herramienta nueva. |
| [annetutil/annet](https://github.com/annetutil/annet) | **MIT** (1.079 B, `c8fc65edd9e8`, titular **YANDEX LLC**) | 201 | 2026-11-27 | Genera, **diffea** y despliega configuración multi-vendor. **El diff es la evidencia.** |
| [snyk/driftctl](https://github.com/snyk/driftctl) | Apache-2.0 (11.345 B, `d606ffc5fffd`) | 2.663 | 2026-10-20 | **EN MODO MANTENIMIENTO por declaración de su propio README**, aunque `archived = false` y el commit sea reciente (**T104**). **No proponer como vivo**; un fork se cotiza como asumir mantenimiento. |

> **El hueco de esta capa, declarado y no rellenado:** por debajo de `driftctl` sólo hay
> microproyectos (`orchesterra/cloud-drift-report`, Apache-2.0, **4 ★**, autodenominado *"driftctl
> alternative"*). **La prueba de «nada más se movió» no tiene hoy anclaje abierto mantenido a
> escala.** Es la pieza que se construye, y el art. 12 la va a pedir con fecha.

## Vigesimoctavo pase — 2026-11-29 — el límite del empleado: la capa de medición existe, es permisiva y **ninguna de sus piezas conoce la regla que el cliente debe publicar**

Este pase inventarió **la capa que mide si una decisión sobre una persona es defendible**. Son dos
sub-capas y **no son la misma cosa**, aunque todas las listas de «herramientas de fairness» las
mezclan: (1) **bibliotecas de equidad y explicabilidad** —generales, maduras, muy estrelladas,
pensadas para *mejorar un modelo*—; (2) **artefactos regulatorios** —diminutos, de semanas de vida,
que calculan **exactamente lo que una norma obliga a publicar**—. Una no sustituye a la otra, y el
README de la mejor del grupo (2) lo dice sin rodeos: *«Use fairlearn to improve a model; use
`aedt-audit` to produce the specific artifacts U.S. hiring regulation asks you to publish»*.

### (1) Bibliotecas de equidad y explicabilidad — 12 verificadas el 2026-11-29, licencia byte a byte, 12/12 vivas

| Repo | Licencia (leída) | ★ | Último commit | Rama | Por qué está aquí |
|---|---|---|---|---|---|
| [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) | **MIT** (1 168 B) | 2 313 | 2026-11-26 | main | La opción por defecto en Python para **equidad de grupo**: métricas + mitigación (`ExponentiatedGradient`, `ThresholdOptimizer`) |
| [Trusted-AI/AIF360](https://github.com/Trusted-AI/AIF360) | **Apache-2.0** (11 372 B) | 2 886 | **2026-06-12** | main | El catálogo más amplio de métricas, incluido *disparate impact ratio*. **5,5 meses sin commit: el más lento del grupo** |
| [dssg/aequitas](https://github.com/dssg/aequitas) | **MIT** (1 083 B) | 780 | 2026-05-12 | **master** | *Bias audit toolkit* con informe por grupo; de la escuela de política pública de Chicago |
| [holistic-ai/holisticai](https://github.com/holistic-ai/holisticai) | **Apache-2.0** (11 357 B) | 114 | 2026-10-13 | main | Equidad + robustez + explicabilidad en un paquete; resuelve el conflicto MIT/Apache que reportan los blogs: **el fichero es Apache-2.0** |
| [interpretml/interpret](https://github.com/interpretml/interpret) | **MIT** (1 085 B) | 6 991 | 2026-11-08 | main | *Glassbox* (EBM): modelos **interpretables por construcción**, no explicados a posteriori |
| [shap/shap](https://github.com/shap/shap) | **MIT** (1 081 B) | 25 899 | 2026-11-24 | main | El estándar de facto de atribución por decisión. **La ruta permisiva para explicar una decisión individual** |
| [meta-pytorch/captum](https://github.com/meta-pytorch/captum) | **BSD-3-Clause** (1 512 B) | 5 727 | 2026-11-25 | **master** | Atribución para modelos PyTorch. **Estaba en `pytorch/captum`: el nombre cambió** (T107) |
| [Trusted-AI/AIX360](https://github.com/Trusted-AI/AIX360) | **Apache-2.0** (11 357 B) | 1 810 | 2026-09-05 | **master** | Explicabilidad hermana de AIF360 (directamente explicable + post-hoc) |
| [tensorflow/fairness-indicators](https://github.com/tensorflow/fairness-indicators) | **Apache-2.0** (14 103 B) | 358 | 2026-07-10 | **master** | Métricas de equidad **por corte de datos a escala**, para pipelines ya instrumentados |
| [microsoft/responsible-ai-toolbox](https://github.com/microsoft/responsible-ai-toolbox) | **MIT** (1 141 B) | 1 862 | 2026-11-25 | main | Panel que une error, equidad, interpretabilidad y contrafactuales |
| [evidentlyai/evidently](https://github.com/evidentlyai/evidently) | **Apache-2.0** (11 353 B) | 8 089 | 2026-09-11 | main | Deriva y calidad **en producción**: la pieza que convierte una auditoría anual en vigilancia continua |
| [linkedin/LiFT](https://github.com/linkedin/LiFT) | **BSD-2-Clause** (1 317 B) | 174 | **2025-12-19** | main | *LinkedIn Fairness Toolkit* para Spark. **La publica la empresa cuyo producto ES la contratación, y lleva 11 meses sin commit** |

### (2) Los artefactos regulatorios — existen, son de este trimestre y **son diminutos**

| Repo | Licencia (leída) | ★ | Último commit | Qué calcula |
|---|---|---|---|---|
| [tobiascanavesi/aedt-audit](https://github.com/tobiascanavesi/aedt-audit) | **Apache-2.0** (11 358 B) | **3** | 2026-10-02 | **La mejor pieza del plano.** Tasas de selección y de puntuación, *impact ratios* e interseccionalidad **citando la norma por sección** (6 RCNY § 5-301, 29 CFR § 1607.4(D)), test z con p-valor bilateral, exclusión de categorías <2 % **declarada y nunca silenciosa**, categoría `unknown` reportada sin servir de referencia, esquema JSON de trazabilidad por decisión, informe HTML publicable. **En PyPI** (`pip install aedt-audit`, v0.3.0) y con app web que corre **dentro del navegador** |
| [SafeerAhmad211/avs-framework](https://github.com/SafeerAhmad211/avs-framework) | **MIT** (1 091 B) | 1 | 2026-09-11 | *Adverse impact* contra el grupo más seleccionado + test Z de dos proporciones agrupado, pruebas de **permuta de nombres** y deriva |
| [MattJaxson/libra-check](https://github.com/MattJaxson/libra-check) | **Apache-2.0** (11 358 B) | 0 | 2026-11-02 | *Impact ratios* **con incertidumbre** y clasificación de tres estados; su autor sostiene que la regla de 4/5 como estimación puntual **sobre-marca** auditorías interseccionales (argumento propio, banco sintético propio) |
| [GeunwooH/complylens](https://github.com/GeunwooH/complylens) | **MIT** (1 067 B) | 0 | 2026-08-27 | Análisis LL144 **según las reglas finales del DCWP** más kits multi-estado. Orientación comercial declarada |

**LA PIEZA QUE JUSTIFICA LA PRIMERA FILA, Y ES EL PATRÓN DEL PASE 26 APLICADO AL AUDITOR.** El
`README` de `aedt-audit`, leído en primario, declara su propio alcance así: *«It contains **only
mathematics defined by statute, regulation, and federal guidance**. There is **no candidate ranking,
matching, similarity, or scoring logic here, and none will be added**»*. Es **quitar el verbo por
diseño declarado** —la herramienta que audita no puede puntuar— y por eso es la única del grupo que
se puede poner en manos de un **auditor independiente**, que es lo que la LL144 exige. Y su esquema
`score_traceability.schema.json` **rechaza campos extra**, de modo que **el PII no puede viajar de
polizón** en el registro de trazabilidad: es el control del pase 8 (frontera de escritura)
implementado como validación de esquema.

### Las dos trampas de licencia del pase, y las dos están en la pieza que uno querría usar

- **[`SeldonIO/alibi`](https://github.com/SeldonIO/alibi) NO ES CÓDIGO ABIERTO.** 2 648 ★, es la biblioteca de explicabilidad que una
  auditoría de empleo querría para explicar **una decisión individual** (lo que el art. 86 del AI
  Act llama derecho a explicación), y su `LICENSE` (4 435 B, leído byte a byte) es la **Business
  Source License 1.1**: *Licensor* Seldon Technologies Limited, *Licensed Work* «Alibi Explain»,
  **Additional Use Grant sólo para instituciones educativas sin ánimo de lucro** y expresamente
  **no** para incorporarlo a productos o servicios vendidos a terceros, *Change Date* **cuatro años
  por versión**, *Change License* Apache-2.0, y remite a `seldon.io/pricing`. El propio texto dice:
  *«The Business Source License … **is not an Open Source license**»*. **Último commit
  2025-10-10.** → **La ruta permisiva existe y hay que nombrarla: `shap` (MIT, 25 899 ★),
  `interpret` (MIT, 6 991 ★), `captum` (BSD-3-Clause).** El hallazgo es la trampa, no la ausencia.
- **[`workforce-data-initiative/skills-ml`](https://github.com/workforce-data-initiative/skills-ml) tiene licencia y prohíbe exactamente lo que hace
  Globant.** 178 ★, es **la única** biblioteca de ML de taxonomía de competencias de la capa, y su
  `LICENSE.md` (1 976 B) no es una licencia conocida: empieza con **«BY DOWNLOADING skills-ml
  PROGRAM YOU AGREE TO THE FOLLOWING TERMS OF USE»**, el permiso es sólo *«for educational and
  not-for-profit research purposes»* y aclara que eso **«excludes any service or part of selling a
  service that uses the Program»**, con licencia comercial a negociar con el Polsky Center de la
  Universidad de Chicago. **Último commit 2023-05-05.** Es un **cuarto mecanismo de puerta
  comercial** que se suma a los tres del pase 26: (1) licencia no-OSS de todo el repo, (2) permisiva
  salvo directorios nombrados, (3) clave de licencia en tiempo de ejecución dentro de código
  permisivo, **(4) un documento de condiciones de uso propio ocupando la ranura `LICENSE`** —y éste
  **sí** lo detecta leer el fichero, a diferencia del (3).

### Dos piezas de regulador, y una es de APAC

| Repo | Licencia (leída) | ★ | Último commit | Nota |
|---|---|---|---|---|
| [aiverify-foundation/aiverify](https://github.com/aiverify-foundation/aiverify) | **Apache-2.0** (11 350 B) | 112 | **2026-03-20** | **El único artefacto del plano respaldado por un regulador** (AI Verify Foundation, IMDA de Singapur): prueba equidad y robustez con plugins. `pushed_at` dice 2026-11-03 y el último commit de `main` es de marzo: **7,5 meses de diferencia** |
| [aiverify-foundation/aiverify-evals-toolkit](https://github.com/aiverify-foundation/aiverify-evals-toolkit) | **Apache-2.0** (11 357 B) | 15 | **2026-11-23** | **Aquí está la actividad.** El proyecto está vivo; el repo principal está quieto. No es lo mismo que «el proyecto está muerto» |
| [MinBZK/algoritmeregister](https://github.com/MinBZK/algoritmeregister) | **EUPL-1.2** (`LICENSE.md`, 13 829 B) | 22 | **2025-09-03** | El **registro público de algoritmos del Estado neerlandés**, como software. **EUPL-1.2 ya estaba en esta KB** (reglas de facturación electrónica, 13 871 B): 42 B de diferencia sobre el mismo texto canónico. 15 meses sin commit |

### Refutación medida: **el tamaño del fichero NO sirve de huella para Apache-2.0**

Esta KB usa con éxito el rango **1 059-1 176 B** como huella de MIT; este pase lo **reconfirma por
tercera vez** (**17 ficheros MIT** medidos, rango **1 065-1 168 B**, incluidos los de un solo autor
y los de proyectos de 25 000 ★). **Con Apache-2.0 no funciona:** **11 ficheros Apache** medidos aquí
dan **10 758-14 103 B**, un rango de **3 345 B** para el mismo texto, y los tres que se inspeccionaron
**terminan idénticos** (el apéndice *«How to apply»* está en los tres), así que la diferencia **no
es el apéndice**. Peor: el detector de GitHub declaró `NOASSERTION` sobre uno de **11 078 B**
(`agentic-recruitment-protocol`) y aceptó como `Apache-2.0` uno de **10 758 B** (`Workday`), de modo
que **el tamaño no predice ni la licencia ni el veredicto del detector**. Regla práctica: para MIT la
huella de tamaño es un buen pre-filtro; para Apache **hay que leer la primera línea y el
encabezado**.

### Recalibración de `NOASSERTION`, y corrige la lectura del pase 27 sin contradecirla

El pase 27 midió `NOASSERTION` **falso 3 de 4** (eran MIT y Apache canónicos con la línea de
copyright envuelta). **Este pase lo midió correcto 4 de 4**: `SeldonIO/alibi` (BSL 1.1 real),
`skills-ml` (condiciones de uso propias), `Sami123d/agent-recruiter` (**fichero de 1 byte**) y
`opencats/OpenCATS` (**doble licencia**). No es contradicción, es la regla verdadera y más pequeña:
**`NOASSERTION` significa «el fichero no es una licencia estándar reconocible», y eso es una orden
de leer, no un veredicto en ninguna dirección** (T108).

## Vigesimonoveno pase — 2026-11-29 — el motor de la decisión de dinero: **«permisivo Y mantenido» tiene UNA sola respuesta en todo el tier**

> Todas las licencias **leídas byte a byte** del fichero (no del badge, no del README, no del
> veredicto SPDX de la API). Toda fecha es **el último commit real con su autor** (`git clone --bare
> --depth 1 --filter=blob:none` + `git log -1 --format='%cI %an'`), **no `pushed_at`** — ver T111.
> 26/26 direcciones re-resueltas por `git ls-remote` **después** de escribirlas: **0 muertas.**

### El tier de motor de tarificación y facturación, ordenado por lo único que decide si se puede usar

| Repo | Licencia LEÍDA | Bytes | ★ | Último commit real (autor) | Rama | Veredicto |
|---|---|---|---|---|---|---|
| [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** | 11.357 | 5.873 | **2026-11-25 · Stéphane B. (HUMANO)** | `master` | 🟢 **LA ÚNICA RESPUESTA PERMISIVA Y VIVA DEL TIER.** Suscripción + pagos, Java, arquitectura de plugins |
| [devaccuracy/ledgerforge](https://github.com/devaccuracy/ledgerforge) | **Apache-2.0** | 10.749 | 212 | 2026-10-10 · humano | `main` | 🟢 **Libro mayor de partida doble para «movimiento de dinero AI-native».** El sustrato contable, permisivo |
| [uselotus/lotus](https://github.com/uselotus/lotus) | **MIT** | 1.071 | 1.843 | **2026-08-12 · `renovate[bot]`** | `main` | 🔴 **ABANDONADO. VER ABAJO — ES LA TRAMPA DEL PASE** |
| [getlago/lago](https://github.com/getlago/lago) | **AGPL-3.0** | 34.523 | **10.937** | 2026-11-29 | `main` | ⛔ El #1 del tier por estrellas y **copyleft de RED** |
| [flexprice/flexprice](https://github.com/flexprice/flexprice) | **AGPL-3.0** | 34.590 | 6.875 | 2026-11-29 | `main` | ⛔ Origen **India**; 67 B de copyright **antepuestos** al título de la licencia |
| [meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) | **AGPL-3.0** | 34.523 | 1.372 | 2026-11-29 | `main` | ⛔ Copyleft de red |
| [billabear/billabear](https://github.com/billabear/billabear) | 🔴 **Fair Core License 1.0 (FCL-1.0-ALv2)** | 4.236 | 760 | 2026-09-13 | `main` | ⛔ **NO ES OPEN SOURCE.** Clase de licencia **nueva, la 24ª de esta KB** |
| [tabloy/keygate](https://github.com/tabloy/keygate) | **AGPL-3.0** | 35.507 | 282 | 2026-11-23 | `main` | ⛔ Gestión de licencias y suscripciones |
| [dodopayments/billingsdk](https://github.com/dodopayments/billingsdk) | **GPL-3.0** | 35.149 | 513 | 2026-10-26 | `main` | ⛔ Componentes de UI de facturación |

🔴 **EL VEREDICTO DEL TIER, Y ES DECISIVO PARA UNA PROPUESTA: «PERMISIVO **Y** MANTENIDO» TIENE
EXACTAMENTE UNA RESPUESTA, Y ES KILL BILL.** Todo lo demás es **copyleft y vivo** (lago 10.937 ★,
flexprice 6.875 ★, meteroid 1.372 ★, los tres con commits del día del pase) **o permisivo y muerto**
(lotus). No es una preferencia de arquitectura: es **la única celda no vacía de la matriz
licencia × mantenimiento.**

### 🔴 LA TRAMPA DEL PASE: `uselotus/lotus` — el único motor de precios MIT a escala, y está MUERTO desde **febrero de 2024**

Tres oráculos independientes decían que estaba vivo y **los tres se equivocan en la misma dirección**:

| Oráculo | Dice | Realidad |
|---|---|---|
| `pushed_at` (API de búsqueda) | **2026-11-20** | Es actividad de **bot de dependencias** |
| `archived` / `disabled` | **`false` / `false`** | Nadie lo archivó; simplemente se abandonó |
| README | Sin aviso de cierre, *«PRs welcome»* | El README no se actualizó al morir |
| **`git log` con AUTOR** | **último commit 2026-08-12 `renovate[bot]`** | **Último commit HUMANO: un *drive-by* de un contribuidor externo el 2026-07-27** |
| **`git log -25`** | — | 🔴 **HUECO DE 29 MESES: el desarrollo real TERMINÓ EL 2024-02-19.** Antes de esa fecha, decenas de commits de los mantenedores (`mnida`, `Diego Escobedo`…); después, **nada durante 29 meses** y dos commits sueltos |

**El `LICENSE` lo delataba y no es prueba suficiente por sí solo:** *«Copyright (c) **2023** Lotus
Tech Co.»*. **La fecha del copyright es una PISTA de edad, nunca un veredicto de abandono** — un
proyecto vivo puede no actualizar su línea de copyright jamás.

### Medición del coste del modelo: estaba cubierto en FinOps y **no en la dirección del ingreso**

Permisivos y nuevos para esta KB (el coste del *token* como unidad económica):
[`AgentOps-AI/agentops`](https://github.com/AgentOps-AI/agentops) (**MIT** 1.068 B, 5.977 ★, último
commit **2026-06-25**) · [`ENTERPILOT/GoModel`](https://github.com/ENTERPILOT/GoModel) (**MIT**
1.067 B, 1.336 ★) · [`go-taas/go-taas`](https://github.com/go-taas/go-taas) (**Apache-2.0**, 108 ★)
· [`Han-1413141/dsh-cost-meter`](https://github.com/Han-1413141/dsh-cost-meter) (**MIT** 1.084 B,
769 ★, rama `master`) · [`zh667/TokenLedger`](https://github.com/zh667/TokenLedger) (**MIT** 1.081 B,
207 ★).
**Ya held y NO se re-tabulan:** `openmeterio/openmeter` (Apache-2.0, el medidor), `BerriAI/litellm`
(**MIT con carve-out de `litellm/enterprise/`** — ya correctamente registrado así en esta KB, con
*spend tracking* y presupuestos), `authzed/spicedb`, `openfga/openfga`, `cerbos/cerbos`.
**Excluido:** `QuantumNous/new-api` (**AGPL-3.0**, 52.708 ★ — el gateway de IA más estrellado del
barrido y copyleft de red).

**Corpus de conocimiento, con una clase de licencia poco vista:**
[`kdeldycke/awesome-billing`](https://github.com/kdeldycke/awesome-billing) — **CC0-1.0** (7.048 B),
1.388 ★, dominio público. ⚠️ **Y su fichero se llama `license` en MINÚSCULA SIN EXTENSIÓN**: mi
primera escalera de nombres (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license.txt`, `COPYING`,
`LICENCE`) **lo declaró «sin fichero de licencia» mientras la API respondía CC0** — refinamiento de
T105: **`license` a secas tiene que estar en la escalera.**

## Trigésimo pase — 2026-11-30 — el acuerdo como dato: **se puede construir permisivamente sobre la REPRESENTACIÓN del contrato y nada permisivamente sobre su EJECUCIÓN**

**La ley de este plano, medida y no supuesta.** Separé las piezas en dos capas y leí la licencia de
cada una byte a byte. El resultado es limpio y va en contra de lo que un estudio supondría:

- **Capa de MODELADO del acuerdo** (representar el contrato como dato tipado): **8 de 8 permisivas**,
  todas **Apache-2.0**, todas bajo la **Linux Foundation** (Accord Project), más **MIT** en
  OpenContracts y docassemble.
- **Capa de EJECUCIÓN del acuerdo** (firmar, redlinear, sellar): **0 de 6 permisivas.** Cinco
  **AGPL-3.0** y la más permisiva de todas es **LGPL-2.1 — y es de la propia Comisión Europea.**

**La asimetría en estrellas, que es la noticia comercial:** la capa de ejecución suma
**≈ 43.400 ★** (`docuseal` 19.198 + `documenso` 15.956 + `OpenSign` 7.364 + `libresign` 852) y
**ninguna es permisiva**; la capa de modelado permisiva suma **887 ★** (22 + 228 + 86 + 88 + 81 + 382).
**≈ 49 a 1 entre la herramienta que EJECUTA un contrato y la que lo MODELA como dato** — y la
que tiene el mercado es justamente la que Globant **no** puede convertir en producto alojado.

### Capa de modelado — el Accord Project, y **cuál de sus piezas está viva**

> ⚠️ **Leer esta columna antes de componer.** El consejo que circula («usa Cicero + Ergo») apunta a
> **dos nombres que ya no son el camino**: `cicero` fue **renombrado** a `template-archive` y `ergo`
> está **archivado desde 2023-04-09**. Las piezas vivas son las otras cinco.

| Repo | Licencia (leída) | ★ | Forks | Último commit | Estado | Qué aporta |
|---|---|---|---|---|---|---|
| [accordproject/concerto](https://github.com/accordproject/concerto) | **Apache-2.0** | 228 | 282 | **2026-11-15** | **Vivo** | Lenguaje de esquema y runtime para modelar conceptos de negocio: serialización JSON, validación y generación a JSON Schema y **TypeScript**. **La base del plano.** |
| [accordproject/template-engine](https://github.com/accordproject/template-engine) | **Apache-2.0** | 22 | **80** | **2026-11-14** | **Vivo** | El motor **actual**. Transformación JSON→JSON: TemplateMark JSON + datos del acuerdo → **AgreementMark JSON**, con expresiones **TypeScript** en la plantilla. |
| [accordproject/cicero-template-library](https://github.com/accordproject/cicero-template-library) | **Apache-2.0** | 88 | 137 | **2026-11-25** | **Vivo** | Corpus de plantillas de cláusula y contrato por dominio (cadena de suministro, préstamos, propiedad intelectual). **El único corpus libre de cláusulas del plano.** |
| [accordproject/template-playground](https://github.com/accordproject/template-playground) | **Apache-2.0** | 81 | **316** | **2026-11-22** | **Vivo** | Autoría y prueba de plantillas en el navegador: editar el texto y **ejecutar la lógica**. Más forks que estrellas ×4 → se usa como andamio. |
| [accordproject/markdown-transform](https://github.com/accordproject/markdown-transform) | **Apache-2.0** | 86 | 73 | 2026-10-11 | **Vivo** | Convierte plantillas markdown a TemplateMark JSON y AgreementMark JSON a **HTML, PDF y DOCX**. **El tramo de salida: sin esto el acuerdo no vuelve a ser documento.** |
| [accordproject/template-archive](https://github.com/accordproject/template-archive) | **Apache-2.0** | **382** | 199 | 2026-10-20 | **Vivo, renombrado** | Era `accordproject/cicero`. Maneja el **archivo de plantilla `.cta`**. El repo más estrellado del stack y el que la documentación de terceros sigue llamando «Cicero». |
| [accordproject/ergo](https://github.com/accordproject/ergo) | **Apache-2.0** | 171 | 56 | **2023-04-09** | 🔴 **ARCHIVADO** | DSL para la lógica ejecutable de las plantillas. **`archived=true`.** La lógica se expresa hoy en **TypeScript dentro de `template-engine`**. |
| [accordproject/concerto-ui](https://github.com/accordproject/concerto-ui) | **Apache-2.0** | — | — | — | Vivo | Generación de formularios desde un modelo Concerto. Útil para capturar los datos del acuerdo. |

### Capa de análisis y ensamblado — permisiva y **sustancial**

| Repo | Licencia (leída) | ★ | Último commit | Qué aporta |
|---|---|---|---|---|
| [JSv4/OpenContracts](https://github.com/JSv4/OpenContracts) | **MIT** | **1.6 k** | — (13.180 commits) | Plataforma documental con **grafos de citación**, anotación humana, extracción estructurada, agentes y **servidor MCP**. **La pieza central permisiva del plano.** ⚠️ *No está indexada por `gh api search/repositories`* — ver nota de instrumento. |
| [jhpyle/docassemble](https://github.com/jhpyle/docassemble) | **MIT** | **1.019** | **2026-11-25** | Entrevistas guiadas que **ensamblan documentos**. Vivo, 324 forks. **El único generador de documentos permisivo y mantenido del tier.** |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.150 | **2026-11-28** | ERP de la ASF que **ya modela `Agreement`, sus términos y sus ítems** como entidades de primera clase. **El sistema de registro permisivo que el plano necesita** (ver `verticals/solutions.md`). |

### Capa de ejecución — **ninguna permisiva**, y conviene saberlo antes de prometer un producto

| Repo | Licencia (leída) | ★ | Último commit | Por qué importa el matiz |
|---|---|---|---|---|
| [docusealco/docuseal](https://github.com/docusealco/docuseal) | **AGPL-3.0** | **19.198** | 2026-11-23 | El más estrellado del plano. ⚠️ **Una lista «awesome» muy citada lo etiqueta MIT: es falso.** El fichero dice AGPL-3.0. |
| [documenso/documenso](https://github.com/documenso/documenso) | **AGPL-3.0** | **15.956** | **2026-11-30** | «The Open Source DocuSign Alternative». 3.557 forks. Vivísimo y copyleft de red. |
| [OpenSignLabs/OpenSign](https://github.com/OpenSignLabs/OpenSign) | **AGPL-3.0 + excepción** (API: `NOASSERTION`) | 7.364 | 2026-11-28 | Licencia **compuesta**: un directorio con licencia propia, terceros con la suya, el resto AGPL. **Hay que leerla, no inferirla.** |
| [LibreSign/libresign](https://github.com/LibreSign/libresign) | **AGPL-3.0** | 852 | **2026-11-29** | Firma dentro de Nextcloud. Relevante donde el cliente ya tiene Nextcloud. |
| [esig/dss](https://github.com/esig/dss) | **LGPL-2.1** | **1.052** | 2026-11-04 | **Digital Signature Service de la Comisión Europea**, el building block oficial de eIDAS. **Lo más permisivo que existe en esta capa, y lo publica el propio regulador.** Crear *y validar* AdES. |
| [bytecrunch-io/openclm](https://github.com/bytecrunch-io/openclm) | **AGPL-3.0** | **4** | 2026-11-03 | CLM autoalojado con redlining y firma. **4 estrellas:** el único CLM «completo» libre es también casi inexistente. |

### Nota de instrumento — **la API de búsqueda tiene agujeros, y uno mide 1.600 estrellas**

`gh api -X GET search/repositories -f q='repo:JSv4/OpenContracts fork:true'` devuelve
**`total_count: 0`** para un repo que **existe** (`ls-remote` da SHA `f20e25ea`), es **MIT** y tiene
**1.6 k ★**. Los nombres alternativos (`JSv4/open-contracts`, `OpenContracts/OpenContracts`) son
**404**, así que no es un renombrado: es un **fallo de indexación**. El pase 29 ya había registrado
que `gh api repos/<owner>/<repo>` está **denegado por el scope de la sesión**; este pase añade que
**el oráculo de reemplazo tampoco es completo**. Con dos oráculos incompletos, la dirección sólo
queda firme cuando **`ls-remote` da SHA** y **`raw.githubusercontent.com` devuelve el fichero**.

---

## 🏭 Trigesimoprimer pase (2026-11-30) — los cimientos del activo físico: **la cabeza del plano es Business Source License, y la relicencia tiene suelo de versión**

**La hipótesis con la que empezó este pase era que la capa de telemetría es permisiva y enorme. LOS
FICHEROS DE LICENCIA LA REFUTARON EN LA CIMA**, y se escribe la refutación en lugar de borrarla: las
**dos plataformas IIoT más estrelladas del mundo son BSL 1.1**, que no es código abierto.

| Repo | ★ | Licencia **leída del fichero** | Commit real | Rama | Lo que la licencia permite de verdad |
|------|---|-------------------------------|-------------|------|--------------------------------------|
| [thingsboard/thingsboard](https://github.com/thingsboard/thingsboard) | 22.745 | 🔴 **BSL 1.1** (6.844 B, *texto (c) MariaDB Corporation Ab*) | 2026-11-30 | `master` | *Licensed Work* = **«ThingsBoard platform, version 4.4.0 or later»**. El *Additional Use Grant* limita el uso gratuito en producción a **≤100 dispositivos, UNA organización y UNA instalación**. *Change Date* **cuatro años**. |
| [emqx/emqx](https://github.com/emqx/emqx) | 16.966 | 🔴 **BSL 1.1** (3.557 B) | 2026-11-30 | `master` | *Licensed Work* = **«EMQX Version 5.9.0 or later»**. *Additional Use Grant* = **un solo nodo** en producción. *Change Date* cuatro años, *Change License* **Apache-2.0**. |

**39.711 ★ de la oferta más visible del plano no se pueden poner a escala en la planta de un cliente
sin licencia comercial.** Decirlo es el hallazgo: un pase que hubiera leído `topic:iiot` por
estrellas y confiado en la insignia habría propuesto las dos.

### 🟥 T114 — Una línea `Licensed Work` de BSL nombra un **SUELO DE VERSIÓN**, y por debajo del suelo gobierna la licencia anterior

Las dos fichas dicen **«version 4.4.0 or later»** y **«Version 5.9.0 or later»**. Ambos proyectos
fueron **Apache-2.0** antes de su suelo. Por tanto **«ThingsBoard es BSL» es tan incorrecto como
«ThingsBoard es Apache»**: existe un **punto de fork permisivo y tiene número de versión**.
**La regla: leer el SUELO, no el nombre.** Y el corolario honesto para una propuesta: ese fork es
legítimo pero **se cotiza como adopción de mantenimiento de un árbol congelado**, nunca como reuso
(misma disciplina que el fork de Dispatch del pase 26).

**Y afina el detector de la flota.** El pase 11 del KB de retail propuso «NOASSERTION a ~3,6 KB =
firma de BSL»: **emqx a 3.557 B cae exactamente ahí, pero thingsboard a 6.844 B no**. La firma es una
**familia de 3,5 a 6,9 KB**, no una banda estrecha.

### La cadena permisiva que SÍ queda, medida y con fecha

| Repo | ★ | Licencia (bytes leídos) | Commit real | Papel en la cadena |
|------|---|------------------------|-------------|--------------------|
| [questdb/questdb](https://github.com/questdb/questdb) | 17.561 | Apache-2.0 (11.357 B) | 2026-11-30 | Serie temporal: el almacén donde cae la telemetría. |
| [frangoteam/FUXA](https://github.com/frangoteam/FUXA) | 5.335 | MIT (1.092 B) | 2026-11-29 | **SCADA/HMI web completo bajo MIT** — la pieza que no se esperaba encontrar permisiva. Huso +01:00. |
| [nanomq/nanomq](https://github.com/nanomq/nanomq) | 2.671 | MIT (1.091 B) | 2026-11-28 | Broker MQTT de borde, MIT llano. **La salida permisiva de EMQX, y es del mismo ecosistema.** Huso +08:00. |
| [absmach/magistrala](https://github.com/absmach/magistrala) | 2.663 | Apache-2.0 (10.763 B) | 2026-11-09 | Plataforma IoT completa Apache-2.0: la alternativa estructural a ThingsBoard. |
| [node-opcua/node-opcua](https://github.com/node-opcua/node-opcua) | 1.676 | MIT (**1.188 B**) | 2026-11-29 | Pila OPC UA en TypeScript; el camino de lectura y escritura a la planta. |
| [Edgenesis/shifu](https://github.com/Edgenesis/shifu) | 1.436 | Apache-2.0 (11.357 B) | 2026-11-18 | Virtualización de dispositivos sobre Kubernetes. Huso +08:00. |
| [ReliaQualAssociates/ramstk](https://github.com/ReliaQualAssociates/ramstk) | 58 | **BSD-3-Clause** (1.558 B) | **2026-08-11** | **La única matemática de fiabilidad permisiva del plano**: FMEA/FMECA, RAMS. 58 ★ frente a los 22.745 del tope. Huso −04:00. |

### 🟧 T116 — `pushed_at` sobreestimó la vida por cuarta, quinta y sexta vez, y en este plano **el orden por estrellas es inverso al orden por mantenimiento**

`ramstk` declara `pushed_at` **2026-10-26** y su último commit real es **2026-08-11** (**2,5 meses**);
`SuperCMMS/Open-Source-CMMS` **2026-05-31** (6 meses); `zavora-ai/mcp-scada` **2026-08-13**
(3,5 meses). Y el dato que cambia una recomendación: **el MCP de OPC UA más estrellado (31 ★) lleva
trece meses parado mientras uno de 7 ★ tiene commit del mes pasado.**

### 🟥 T115 — **El apéndice de Apache servido como licencia**: las dos primeras líneas son idénticas a las del texto real, y sólo el tamaño lo delata

`zavora-ai/mcp-scada` sirve **738 B** en la ranura `LICENSE`. Sus dos primeras líneas son
**byte a byte las del Apache-2.0 auténtico** (`Apache License` / `Version 2.0, January 2004`), pero el
cuerpo es sólo el *boilerplate* de **«cómo aplicar la licencia»** —el que incorpora el texto **por
referencia** a `apache.org/licenses/LICENSE-2.0`— más una línea de copyright. **No hay concesión, ni
cláusula de patentes, ni términos.** Probablemente **sea** una concesión Apache-2.0 eficaz por
referencia; lo que no es, es la licencia.

**Y ESTO INVIERTE EXACTAMENTE LA REFUTACIÓN DEL PASE 29.** Allí se demostró que *el tamaño del
fichero no sirve de huella para Apache-2.0, hay que leer la cabecera* (11 ficheros entre 10.758 y
14.103 B). **Aquí la cabecera es idéntica y sólo el tamaño delata** (738 B frente a 10.758-14.103).
**Las dos reglas se necesitan juntas: la cabecera clasifica la familia, el tamaño dice si tienes el
texto.** `NOASSERTION` acertó.

### Notas de instrumento del pase

- **BANDA MIT, OCTAVA INDUSTRIA, Y SE ESTIRÓ 5 BYTES.** 14 ficheros MIT leídos: **1.064-1.188 B**.
  **`node-opcua` a 1.188 B queda por encima del rango 1.048-1.183 que esta KB confirmó tres veces.**
  La banda es empírica: **se informa el estiramiento en lugar de recortar el dato.**
- **AGPL-3.0 a UN BYTE de distancia desde dos dueños no relacionados**: `Grashjs/cmms` **34.522 B** y
  `AnabasaSoft/MantPro` **34.523 B**.
- **Apache-2.0: 11.357 B tres veces** (AssetOpsBench, questdb, shifu), 11.358 una (node-opcua modeler)
  y 10.763 una (magistrala).
- **UNA RAMA POR DEFECTO QUE ES UN NÚMERO DE VERSIÓN**: la de `codup/odoo-eam` es **`12.0`** — ni
  `main` ni `master`. Una petición ciega a `/main/LICENSE` habría devuelto 404 y registrado un repo
  vivo como sin licencia. **5 de 20 ramas por defecto no son `main`.**
- **El verificador se validó con control negativo deliberado**: un repo inexistente devolvió `DEAD`, y
  fue el único `DEAD` del conjunto.

## 🧾 Trigesimosegundo pase (2026-11-30) — los cimientos del siniestro: **la matemática de la pérdida es permisiva y real; el sistema de registro de la reclamación NO EXISTE**

> **Plano:** el límite del siniestro — *quién paga cuando el agente falla, y qué expediente lo prueba.*
> Trigésimo segundo límite de la serie. Los treinta y uno anteriores terminaban en un registro, un
> documento, una persona o una máquina. **Este es el primero que termina en un PAGADOR.**
>
> **Virgen medido ANTES de buscar**, sobre los 8 ficheros de contenido y **26.573 líneas**:
> `underwrit` **0**, `siniestro` **0**, `póliza`/`poliza` **0**, `indemniz` **0**, `actuari` **0**,
> `reinsur` **0**, `captive` **0**, `Solvency` **0**, `loss ratio` **0**, `E&O` **0**, `D&O` **0**,
> `NAIC` **0**, `cyber insurance` **0**, `escrow` **0**, `insolven` **0**, `perito` **0**,
> `2024/2853` **0**, `product liability` **0**, `responsabilidad del producto` **0**, `AILD` **0**,
> `liability directive` **0**, `openIMIS` **0**, `chainladder` **0**, `OpenQuake` **0**,
> `incident database` **0**, `AIID` **0**, `AVID` **0**, `chain of custody` **0**,
> `cadena de custodia` **0**, `burden of proof` **0**, `prueba judicial` **0**, `trillian` **0**.
>
> **Y EL CONTRASTE ES LA NOTICIA, porque está en el propio corpus:** `warranty` aparecía **4 veces y
> las cuatro son el *descargo* de la licencia** («no express patent grant and no warranty
> disclaimer»); `liability` **6 veces y ninguna es un régimen de responsabilidad** (son prosa de
> ingeniería: *liability* como riesgo operativo, *reliability engineering*). `in-toto` aparecía **47
> veces** y `sigstore` **49**. **Esta KB leyó 24 clases de licencia byte a byte para saber con
> exactitud cómo el proveedor SE EXIME de responder, y en 951 direcciones no preguntó NI UNA VEZ
> quién PAGA.** Sabía firmar el registro —47 menciones de atestación— y no sabía quién está obligado
> a **producirlo ante un juez**: `chain of custody` 0, `burden of proof` 0.
>
> **Cuatro trampas de subcadena cazadas antes de elegir**, y las cuatro vuelven a estar **en el
> instrumento, no en el corpus**: `seguro` 41 = *asegurar/aseguramiento*; `OMB` 323 aparentes → **0
> reales** porque `-i` lo encuentra dentro de **n-OMB-re**; `EAR` 816 → **0** (*y-EAR*, *s-EAR-ch*,
> *cl-EAR*); `ITAR` 67 → **0** (*ev-ITAR*, *lim-ITAR*, *mil-ITAR*). Las tres últimas sólo se
> desmontan con `-w`, y ésa es la lección reusable: **en un corpus bilingüe, un acrónimo de tres o
> cuatro letras NO se mide sin frontera de palabra.**

### Las 23 direcciones de este pase — probadas una a una, licencia leída del fichero

Método: `git ls-remote --symref` para existencia y rama por defecto; `LICENSE`/`LICENCE`/`COPYING`
descargado y clasificado **por la línea de título**, no por subcadena (ver T119); estrellas y última
escritura por `gh api search/repositories -f q=repo:<slug>`. **Más un control negativo deliberado**
(`gmilano/this-repo-does-not-exist-negative-control` → **DEAD**, el único del conjunto).
**23/23 vivas.**

#### Capa 1 — la matemática de la pérdida (existe, es real, y es casi toda copyleft)

| Repo | Licencia **leída del fichero** | Bytes | ★ | Última escritura | Qué resuelve de este plano |
|---|---|---|---|---|---|
| [casact/chainladder-python](https://github.com/casact/chainladder-python) | **MPL-2.0** | 16.724 | 293 | 2026-11-30 | Reserva actuarial, triángulos, *link ratios*, modelos IBNR. **La pieza que convierte un historial de incidentes en una cifra de provisión.** GitHub decía `MPL-2.0`; mi primer detector dijo AGPL-3.0 — ver **T119** |
| [lifelib-dev/lifelib](https://github.com/lifelib-dev/lifelib) | **MIT** | 1.074 | 230 | 2026-11-30 | Modelos actuariales listos. **La única cima permisiva de la capa.** Ojo: el *slug* canónico es `lifelib-dev/lifelib`; `fumitoh/lifelib` responde por redirección de GitHub |
| [fumitoh/modelx](https://github.com/fumitoh/modelx) | **LGPL-3.0** | 7.651 | 138 | 2026-10-29 | El motor bajo `lifelib`. **La cabeza es MIT y su motor es LGPL**: el reparto de licencias por capas, otra vez |
| [franciscogarate/pyliferisk](https://github.com/franciscogarate/pyliferisk) | **GPL-3.0** | 35.120 | 127 | 2026-11-11 | Cálculo actuarial de vida |
| [spedygiorgio/lifecontingencies](https://github.com/spedygiorgio/lifecontingencies) | **MIT** — y sólo se sabe leyendo DOS ficheros | 54 | 75 | 2026-11-29 | Matemática financiera y actuarial. **`LICENSE` tiene 54 BYTES** y no concede nada: dice `YEAR: 2021` y `COPYRIGHT HOLDER: …`. La concesión está en `DESCRIPTION`: `License: MIT + file LICENSE`. GitHub reporta `NOASSERTION`. **T118-a** |
| [MHaringa/insurancerating](https://github.com/MHaringa/insurancerating) | **GPL (≥ 2)** — y **NO HAY FICHERO DE LICENCIA** | 0 | 98 | 2026-11-25 | Tarificación y refinamiento de tarifa. `DESCRIPTION` dice `License: GPL (>= 2)`. **Un lector de ficheros la habría descartado como «sin licencia»: el error en la dirección contraria.** **T118-b** |
| [casact/cascsim](https://github.com/casact/cascsim) | **MPL-2.0** | 16.724 | 5 | **2022-11-09** | Simulador de siniestros individuales (R): abiertos, reabiertos, IBNR, futuros. **Cuatro años sin escritura — el único abandonado del conjunto.** Su `DESCRIPTION` dice `License: LICENSE`, **un puntero circular** que no nombra nada. **T118-c** |
| [casact/FASLR](https://github.com/casact/FASLR) | **GPL-3.0** | 35.130 | 60 | 2026-10-16 | *Free Actuarial System for Loss Reserving*: la interfaz sobre `chainladder` |
| [genedan/actuarial-foss](https://github.com/genedan/actuarial-foss) | **sin fichero de licencia** | — | 126 | **2025-03-21** | Lista curada de software actuarial libre. Útil como mapa, **no redistribuible**: una lista sin licencia es una lista que no se puede incorporar a un entregable |
| [actuarial-data-science/Tutorials](https://github.com/actuarial-data-science/Tutorials) | **sin licencia** | — | 217 | **2025-08-30** | Código de los tutoriales de *Actuarial Data Science*. **217 ★ y quince meses sin escritura** |

#### Capa 2 — la cuantificación del daño agregado (permisiva en la cabeza, por primera vez en el plano)

| Repo | Licencia **leída del fichero** | Bytes | ★ | Última escritura | Qué resuelve de este plano |
|---|---|---|---|---|---|
| [OasisLMF/OasisLMF](https://github.com/OasisLMF/OasisLMF) | **BSD-3-Clause** (sin línea de título) | 1.529 | 174 | 2026-11-30 | *Loss modelling framework* de catástrofe. **La única cabeza permisiva real de todo el plano**, y es la que agrega pérdidas, no la que registra la reclamación. **Homónimo declarado: `Oasis` ya aparecía 8 veces en esta KB y las 8 son OASIS el organismo de normas (UBL), no OasisLMF** |
| [gem/oq-engine](https://github.com/gem/oq-engine) | **AGPL-3.0** | 34.519 | 473 | 2026-11-30 | OpenQuake: peligrosidad y riesgo sísmico. El repo más estrellado de la capa de riesgo **y es copyleft de red** |

#### Capa 3 — el expediente del incidente (lo que el aseguramiento pide, y es lo más pequeño del plano)

| Repo | Licencia **leída del fichero** | Bytes | ★ | Última escritura | Qué resuelve de este plano |
|---|---|---|---|---|---|
| [responsible-ai-collaborative/aiid](https://github.com/responsible-ai-collaborative/aiid) | **Apache-2.0 POR REFERENCIA** | **668** | 282 | 2026-11-30 | La *AI Incident Database*: identifica, define y cataloga incidentes de IA. **La pieza más cercana que existe a un historial de siniestros de IA.** GitHub reporta `NOASSERTION`; el catálogo de **OECD.AI decía «Apache 2.0» y TENÍA RAZÓN** — ver T120 |
| [responsible-ai-collaborative/labs](https://github.com/responsible-ai-collaborative/labs) | **AGPL-3.0** (texto completo) | 34.522 | 0 | 2026-06-21 | Proyectos en desarrollo de la misma organización. **Y es la prueba de T120: el hermano NO comparte licencia con `aiid`** |
| [avidml/avid-db](https://github.com/avidml/avid-db) | **MIT** | 1.109 | 17 | 2026-03-26 | *AI Vulnerability Database*. **17 ★**: la taxonomía del fallo de IA, permisiva y diminuta |
| [pipeworx-io/mcp-ai-incident-db](https://github.com/pipeworx-io/mcp-ai-incident-db) | **MIT** | 1.069 | 0 | 2026-11-09 | La AIID expuesta por MCP. **0 ★ y escrito este mes**: el patrón de los pases 28 y 30 otra vez — *la capa que el plano necesita se está escribiendo en público a cero estrellas* |

#### Capa 4 — el registro que hay que PRODUCIR (y la cima es BSL, tercera vez en dos pases)

| Repo | Licencia **leída del fichero** | Bytes | ★ | Última escritura | Qué resuelve de este plano |
|---|---|---|---|---|---|
| [codenotary/immudb](https://github.com/codenotary/immudb) | **BSL 1.1** | 4.787 | **9.056** | 2026-11-28 | Base de datos inmutable, *zero trust*, SQL/KV. **El componente al que cualquiera iría a buscar el expediente inalterable — y no es permisivo.** GitHub reporta `NOASSERTION`. Ver **T121**: el suelo de versión aquí **no es semver** |
| [google/trillian](https://github.com/google/trillian) | **Apache-2.0** (texto completo) | 11.357 | **3.766** | 2026-11-18 | Log verificable, transparente y escalable. **La ruta limpia, y es la más estrellada de las permisivas** |
| [transparency-dev/tessera](https://github.com/transparency-dev/tessera) | **Apache-2.0** (texto completo) | 11.356 | 265 | 2026-11-26 | Librería Go para logs de transparencia por *tiles*. El sucesor operativo de la familia Trillian |
| [sigstore/rekor](https://github.com/sigstore/rekor) | **Apache-2.0** (texto completo) | 11.357 | 1.240 | 2026-11-27 | Log de transparencia de cadena de suministro. **Ya estaba en esta KB (8 menciones) y se re-verifica aquí porque en este plano cambia de papel: deja de ser procedencia de artefacto y pasa a ser PRUEBA PRODUCIBLE** |

#### Capa 5 — el sistema de registro del seguro (un solo proyecto, y su licencia nombra un TRIBUNAL)

| Repo | Licencia **leída del fichero** | Bytes | ★ | Última escritura | Qué resuelve de este plano |
|---|---|---|---|---|---|
| [openimis/openimis-be_py](https://github.com/openimis/openimis-be_py) | **AGPL-3.0 por referencia + descargo + limitación de responsabilidad + CLÁUSULA DE FORO** | 1.852 | 13 | 2026-11-30 | openIMIS: gestión de seguro de salud. **Rama por defecto `develop`, no `main` ni `master`.** El único sistema de registro de seguro abierto y creíble del conjunto, **a 13 ★**. Ver **T122** |

#### Capa 6 — la capa de agente, que en este plano es casi inexistente

| Repo | Licencia **leída del fichero** | Bytes | ★ | Última escritura | Qué resuelve de este plano |
|---|---|---|---|---|---|
| [kentaroajisaka/labor-law-mcp](https://github.com/kentaroajisaka/labor-law-mcp) | **MIT** | 1.071 | 67 | 2026-09-14 | MCP de derecho laboral y **seguro social japonés** sobre e-Gov. **El servidor MCP de seguros más estrellado que existe tiene 67 ★ y no trata de siniestros: trata de derecho laboral** |
| [chbhargavareddy/ClaimsProcessingAssistant-MCP](https://github.com/chbhargavareddy/ClaimsProcessingAssistant-MCP) | **MIT** | 1.071 | 5 | 2026-08-22 | MCP de tramitación de reclamaciones. **5 ★. Es, medido, la cabeza de su categoría** |

### La medida que decide la propuesta: **la oferta de este plano es un HOMÓNIMO**

No es una impresión, son dos consultas a la API de GitHub:

| Consulta (`search/repositories`) | Resultados | Qué son en realidad |
|---|---|---|
| `insurance in:name stars:>300` | **2 en todo GitHub** | `chatopera/insuranceqa-corpus-zh` (1.072 ★, 2025-05-26) y `shuzi/insuranceQA` (467 ★, **2017-01-16**): **dos CORPUS de preguntas y respuestas en chino, no dos sistemas** |
| `claims in:name stars:>100` | **4 en todo GitHub** | `supabase-community/supabase-custom-claims` (678 ★, *claims* de JWT), `alno/kaggle-allstate-claims-severity` (131 ★, una competición de 2016), `thexaero/open-parties-and-claims` (131 ★, **un mod de Minecraft** de parcelas), `dase/CLAIMS` (114 ★, una base de datos en memoria de 2017). **Ninguno es una reclamación de seguro** |
| `actuarial in:name,description stars:>50` | **14** | Matemática de reserva, tarificación y vida — **real, mantenida y casi toda copyleft** |

**A escala, en GitHub, «claims» significa *claims* de JWT, parcelas de Minecraft y reivindicaciones
de patente — nunca un siniestro.** El gradiente resultante, y es el que hay que decir en una
propuesta: **la matemática de la pérdida es permisiva, viva y medible; el sistema de registro de la
reclamación no existe.** Es la **cuarta confirmación consecutiva** de la estructura de los pases 26,
28 y 31 —*la capacidad se regala, la prueba se factura*— y la primera en que **lo que falta no es el
expediente de un regulador: es el expediente de un PAGADOR.**

### Cuatro defectos de instrumento, y todos cambian la respuesta comercial

- **T118 — la familia CRAN, tres formas y tres direcciones de error.** En el ecosistema R la
  concesión vive en `DESCRIPTION`, no en `LICENSE`, y hay tres variantes: **(a)** `License: MIT +
  file LICENSE` con un `LICENSE` de **54 bytes** que sólo aporta `YEAR` y `COPYRIGHT HOLDER`
  (`lifecontingencies`) — la licencia real es **MIT** y **ningún fichero por separado lo dice**:
  `DESCRIPTION` nombra la licencia y `LICENSE` nombra a las partes; **(b)** **sin fichero ninguno** y
  `License: GPL (>= 2)` en `DESCRIPTION` (`insurancerating`) — un lector de ficheros descarta un
  repo de 98 ★ como «sin licencia», **error en la dirección contraria al de T119**; **(c)**
  `License: LICENSE`, **un puntero circular** (`cascsim`). **Distinta de la licencia-por-convención
  REUSE del pase 31: allí la convención AÑADE metadatos; aquí la convención PARTE la concesión en dos
  ficheros, y leer uno solo da una respuesta falsa en cualquiera de los dos sentidos.**
- **T119 — «GNU Affero» NO es discriminante, y este pase se equivocó con ella antes de corregirse.**
  El texto de **MPL-2.0** define «Secondary License» nombrando literalmente *GNU Affero General
  Public License, Version 3.0*, y **GPL-3.0 tiene una sección 13 titulada «Use with the GNU Affero
  General Public License»**. Un detector por subcadena clasifica por tanto **MPL-2.0 → AGPL-3.0** y
  **GPL-3.0 → AGPL-3.0**. Pasó aquí con `chainladder-python` (MPL-2.0, 16.724 B) y con `FASLR`
  (GPL-3.0, 35.130 B) y **habría excluido comercialmente un repo de 293 ★ que sí es utilizable**:
  MPL-2.0 es copyleft **por fichero**, AGPL-3.0 es copyleft **de red**. El discriminante correcto es
  **la línea de título**, y el orden de las comprobaciones debe ir de la más específica a la más
  general. Duodécima forma registrada de equivocarse al detectar una licencia.
- **T120 — la licencia inferida del repo HERMANO, y el catálogo que acertó.** La búsqueda sostenía
  que `aiid` es AGPL-3.0 «de forma coherente con» `labs` y `bibliography` de la misma organización, y
  que el catálogo de **OECD.AI** se equivocaba al decir Apache 2.0. **El fichero dice lo contrario:**
  `aiid/LICENSE.txt` son **668 bytes** de *boilerplate* **Apache-2.0**, mientras `labs/LICENSE` son
  **34.522 bytes** de **AGPL-3.0** completo. **La organización NO tiene una licencia; tiene una por
  repo.** Y el resultado importa: Apache-2.0 hace de la AIID una pieza utilizable por Globant y
  AGPL-3.0 la habría excluido. **El catálogo le ganó al detector de GitHub y a la inferencia por
  hermandad.**
- **Y eso RESUELVE, en cuanto a detección, la pregunta que el pase 31 dejó abierta** sobre el
  *boilerplate* Apache de 738 B de `mcp-scada`: **el mecanismo es que GitHub devuelve `NOASSERTION`
  exactamente para la forma POR REFERENCIA.** Dos especímenes más, medidos aquí: `aiid` (668 B,
  Apache-2.0 por referencia → `NOASSERTION`) y `openimis-be_py` (1.852 B, AGPL-3.0 por referencia →
  `NOASSERTION`). Ya no es una conjetura sobre un repo: es una **clase con tres especímenes**.
  **Sigue abierto lo jurídico** —si la concesión por referencia es eficaz—, que es otra pregunta.

### T121 — el suelo de versión del pase 31 reaparece, y aquí **no es comparable**

`immudb` (**9.056 ★**) es **BSL 1.1**. El pase 31 registró en T114 que la línea `Licensed Work`
nombra un suelo de versión (`4.4.0 or later`, `5.9.0 or later`). Aquí dice:

```
Licensed Work:  immudb Version 1.9DOM.2 or later.
Change Date:    Four years from the date the Licensed Work is published.
Change License: Apache 2.0
```

**`1.9DOM.2` no es una versión semántica**, así que **ningún comparador puede responder
mecánicamente «¿estoy por debajo del suelo?»**: hay que resolverlo a mano, proyecto por proyecto.
Eso es peor que T114, donde el suelo al menos se podía ordenar.

**Pero la lectura completa invierte la conclusión del pase 31, y es la corrección más útil de este
pase.** El `Additional Use Grant` de `immudb` **sí permite el uso en producción**, y excluye sólo
ofrecer la obra a terceros de forma alojada o embebida **en competencia con la versión de pago de
Codenotary**; dice además que *hospedar o usar la obra para fines internos* está permitido, y que un
producto que no es competitivo cuando se publica **no se vuelve competitivo** porque Codenotary saque
después una versión con más capacidades. Es decir:

| Escenario de entrega | `immudb` BSL 1.1 | Comparar con `thingsboard`/`emqx` (pase 31) |
|---|---|---|
| Expediente interno del cliente, desplegado en su infraestructura | **Permitido por el *Additional Use Grant*** | Limitado a ≤100 dispositivos y **un solo nodo** |
| Producto multi-inquilino alojado por Globant que compite con el de pago | **No permitido** | No permitido |
| Horizonte | **Change Date a cuatro años → Apache 2.0** | Igual estructura, suelo ordenable |

**No todo BSL 1.1 es el mismo BSL 1.1**, y el pase 31 generalizó de dos especímenes. La clase de
licencia se mantiene (24 registradas, BSL ya estaba); lo que se corrige es la **regla de decisión**:
**en BSL hay que leer el `Additional Use Grant`, no sólo la clase** — porque decide entre «no se
puede desplegar» y «se puede desplegar si no lo revendes».

### T122 — la 25ª clase de licencia, y es la primera en 950 direcciones que **nombra un tribunal**

`openimis/openimis-be_py` → `LICENSE.md`, **1.852 bytes**. No es el texto de la AGPL: es AGPL-3.0
**por referencia**, y además lleva escritos tres bloques que una licencia OSI no suele llevar en el
mismo fichero:

1. **`Disclaimer of Warranty`** — «no hay garantía … el riesgo íntegro en cuanto a calidad y
   rendimiento es SUYO; si el programa resulta defectuoso, usted asume el coste de todo
   mantenimiento, reparación o corrección».
2. **`Limitation of Liability`** — ningún titular responderá por daños «generales, especiales,
   incidentales o consecuentes», **incluida la pérdida de datos**, ni aunque se le hubiera advertido.
3. **Y la novedad: una CLÁUSULA DE FORO.** *«In case of dispute arising out or in relation to the use
   of the program, it is subject to the public law of Switzerland. The place of jurisdiction is
   Berne.»*

**En un plano sobre quién paga el siniestro, el único sistema de registro de seguro abierto del
conjunto se exime de la pérdida Y ELIGE EL TRIBUNAL donde se discutirá.** Ninguna de las 24 clases
anteriores de esta KB fijaba jurisdicción. Para una propuesta importa dos veces: (a) no es una
licencia que el departamento legal de un cliente apruebe como «AGPL estándar» sin leerla; (b) **es la
confirmación más literal posible de la ley de los pases 26, 28 y 31** — la capacidad se regala, y
quien la regala se reserva dónde se litiga.

### T123 — **`curl -sI` sobre github.com NO VERIFICA NADA en este entorno**, y el encargo lo pide

Nota de instrumento **reusable por toda la flota de KBs**, porque afecta al método que la propia
tarea prescribe («verify every URL before writing it (`curl -sI`)»). Medido en este pase, dos veces,
por el mismo canal:

| Comprobación | `curl -sI` sobre `github.com` | `git ls-remote --symref` | `raw.githubusercontent.com` |
|---|---|---|---|
| Repo vivo (`google/trillian`) | **403** | **LIVE** (devuelve `ref: refs/heads/master`) | **200** |
| Control negativo inexistente (`gmilano/this-repo-does-not-exist-negative-control`) | **403** | **DEAD** | — |

**Las 23 direcciones de este pase devuelven `403` con `curl -sI`, y también lo devuelve un repo que no
existe.** El 403 lo pone el proxy de salida del entorno, no GitHub: **`curl -sI` tiene poder
discriminante CERO aquí**, y aplicar el método de la tarea al pie de la letra habría producido
**23 «enlaces muertos» falsos** — o, peor, habría validado un 404 real como «igual que los demás».

**Los dos carriles que sí discriminan, y son los que se usaron:** `git ls-remote --symref` (existencia
**y** rama por defecto en una sola llamada, con el control negativo demostrando que separa vivo de
muerto) y `raw.githubusercontent.com` (**200** y el contenido del fichero de licencia, que es lo que
permite leerla byte a byte). **Regla: en este entorno la existencia de un repo se prueba por el
protocolo git, nunca por un HEAD de HTTP a la página.** Es la misma clase de error que T107 del pase
31 —*un oráculo que responde con éxito o con fallo por razones ajenas a la pregunta*— pero aquí el
oráculo falla en **todos** los casos, lo que es más seguro de detectar y más fácil de no notar si no
se ejecuta un control negativo. **Decimotercera forma registrada de equivocarse al verificar una
dirección, y la única que invalida una instrucción explícita del encargo.**

## 🗣️ Trigesimotercer pase (2026-12-01) — los cimientos del canal: **copyleft 6 de 6, CERO permisivos, y la causa no es casualidad sino el deber que protegen**

Siete repos reales del plano, **todas las licencias leídas del fichero con sha256**, todas las URLs resueltas con `git ls-remote`.

| Repo | Licencia **leída del fichero** | ★ | Última escritura | Qué es, y qué aporta de cimiento |
|---|---|---|---|---|
| https://github.com/freedomofpress/securedrop | **AGPL-3.0** — 34.629 B `f89cc87755a0` (API: `NOASSERTION`, falso negativo) | 3.899 | 2026-11-28 | El más estrellado del plano. Sistema de buzón para fuentes, pensado para prensa y endurecido a lo largo de una década; su modelo de amenaza es **el único del plano que asume un adversario estatal**. Linaje Aaron Swartz / James Dolan / Freedom of the Press Foundation |
| https://github.com/globaleaks/globaleaks-whistleblowing-software | **AGPL-3.0 + términos adicionales §7(b) y §7(c)** — 41.172 B `0492c2f65ef0`, 778 líneas vs 661 canónicas | 1.530 | 2026-11-27 | **La zona de aterrizaje creíble para una empresa**, y la única que se presenta explícitamente como instrumento de cumplimiento de la 2019/1937 e ISO 37002. Figura en el catálogo de OSS de la Comisión Europea. **Sus términos del §7 deciden la forma del engagement — ver `verticals/solutions.md`** |
| https://github.com/freedomofpress/securedrop-workstation | **AGPL-3.0** — 34.520 B `57c8ff33c9c0` | 189 | 2026-11-30 | Entorno Qubes para el manejo de envíos por parte del receptor. Es la mitad que casi nadie presupuesta: **el puesto desde el que se LEE la denuncia** |
| https://github.com/scidsg/hushline | **AGPL-3.0** — 34.523 B `8486a10c4393` | 140 | 2026-11-14 | Líneas de aviso cifradas extremo a extremo, multi-inquilino y de despliegue ligero. Es el escalón realista para una organización que no puede operar Qubes |
| https://github.com/freedomofpress/securedrop-client | **AGPL-3.0** — 34.520 B `76a97c878c9c` | 59 | 2026-11-30 | GUI Electron para el periodista/gestor. **Mismo tamaño que `securedrop-workstation` y hash distinto** (ver nota de bytes) |
| https://github.com/openwhistle/OpenWhistle | **GPL-3.0** — 35.149 B `3972dc9744f6` | 11 | **2026-12-01** | El único repo del plano **escrito explícitamente contra la Directiva 2019/1937 y la HinSchG alemana**, con demo pública, Docker, i18n medida por badge y CI/seguridad/cobertura. 11 ★ y **escrito hoy**: es la capa joven que `sort=stars` entierra |
| https://github.com/onionshare/onionshare | **GPL-3.0** — 35.285 B `00209f6e6b6e` (API: `NOASSERTION`, falso negativo) | 7.249 | 2026-11-30 | No es software de denuncia, es **el transporte**: servicio onion efímero para entregar el adjunto sin infraestructura propia ni cuenta |

### Adyacentes permisivos (sirven al expediente, no al canal)

| Repo | Licencia leída | ★ | Última escritura | Nota |
|---|---|---|---|---|
| https://github.com/k-sandhu/vannor | **Apache-2.0** — 11.358 B `cfc7749b96f6` | 1 | 2026-07-24 | AML on-premise, cribado de sanciones con yente + OpenSanctions. Permisivo y joven |
| https://github.com/guiIhermevieira/sentinel | **SIN FICHERO DE LICENCIA** (probado en 3 ramas × 9 nombres) | 11 | 2026-09-22 | Monitorización de transacciones AML con motor de reglas agnóstico. **No entregable mientras no tenga concesión** |

### El hallazgo de licencia, dicho sin adornos

**La capa de canal de este plano es copyleft 6 de 6: cinco AGPL-3.0 y dos GPL-3.0. CERO permisivos.** No hay una sola opción MIT / Apache-2.0 / BSD en la capa que importa. Los únicos MIT localizados en todo el plano son (a) `ethicsportal/plugins`, 0 ★, cliente de un SaaS propietario, y (b) juguetes de blockchain de 0-4 ★.

**El mandato «centrarse en MIT / Apache 2.0 / BSD» es estructuralmente insatisfacible en este plano.** Se dice aquí explícitamente en vez de listar repos copyleft como si fueran *drop-in*, que es el modo en que una tabla de cimientos se convierte en una promesa falsa en una propuesta.

### Nota de bytes — **AGPL-3.0 apareció en CUATRO estados distintos y dos comparten tamaño**

| Estado | Bytes | sha256 (12) | Repo |
|---|---|---|---|
| Canónico | 34.520 | `76a97c878c9c` | `securedrop-client` |
| Canónico, **mismo tamaño / hash distinto** | 34.520 | `57c8ff33c9c0` | `securedrop-workstation` |
| Canónico con `https://fsf.org` | 34.523 | `8486a10c4393` | `hushline` |
| Encabezado antepuesto | 34.629 | `f89cc87755a0` | `securedrop` |
| **+117 líneas de términos §7** | 41.172 | `0492c2f65ef0` | `globaleaks` |

Y el pase 19 de automotive registró `OCA/fleet` en **34.523 B `0d96a4ff68ad`** — **mismo tamaño que `hushline` aquí, hash distinto**. → Reconfirmado, ahora con cinco estados de una sola etiqueta: **ni la etiqueta ni el conteo de bytes identifican una concesión.**

### Controles de cadena canónica — **la cadena cruza una TERCERA industria**

- **Apache-2.0 `11.358 B cfc7749b96f6`** → `k-sandhu/vannor` aquí. Automotive lo registró para `rucinpk/driver-hours`, `traccar/traccar` y `nadirnet/nadir-core`; education para `traccar` y `timefold`. → **3 industrias, 8 repos.**
- **GPL-3.0 `35.149 B 3972dc9744f6`** → `openwhistle/OpenWhistle` aquí. Automotive registró el **hash idéntico** para `mbolaric/esm-parser` (librería .DDD italiana) y `lfeabreu/cronotacografoAPI` (consulta INMETRO brasileña). → **3 industrias, 3 repos, 3 continentes.**
- **GPL-3.0 NO idéntico**: `onionshare` 35.285 B `00209f6e6b6e` frente a esos 35.149 B — misma etiqueta, **136 bytes de diferencia**, y los 136 son el encabezado antepuesto.

## Trigesimocuarto pase, 2026-12-01 — **el plano de la auditoría del fabricante: el formato es permisivo y de juguete, el descubrimiento es enorme y copyleft, y la reconciliación NO EXISTE**

Las tres capas del plano, medidas. La asimetría **es** el hallazgo:

### Capa 1 — EL FORMATO (ISO/IEC 19770-2 / SWID). Permisivo, real, y diminuto.

| Repo | Licencia | ★ | f | Escrito | Qué es |
|---|---|---|---|---|---|
| [usnistgov/swid-tools](https://github.com/usnistgov/swid-tools) | **Dominio público EEUU (17 USC §105) + CC0 1.0** — `main/LICENSE.md` 3.541 B `a92b54b42c44` (API: `NOASSERTION`) | 21 | 11 | 2026-11-30 | Constructor XML/CBOR, **validador `swidval`** contra 19770-2:2015 + NISTIR 8060, plugin Maven. La referencia del formato. |
| [veraison/swid](https://github.com/veraison/swid) | Apache-2.0 — 11.357 B `c71d239df917` | 10 | 4 | 2026-11-03 | Librería **Go** de manipulación SWID **y CoSWID**. La opción moderna y embebible. |
| [Labs64/swid-generator](https://github.com/Labs64/swid-generator) | Apache-2.0 — 11.327 B `995a9cf1b33a` | 19 | 11 | 2025-07-12 | Generación de tags XML 19770-2:2015 en **Java**. Sin CoSWID. |
| [Labs64/swid-maven-plugin](https://github.com/Labs64/swid-maven-plugin) | Apache-2.0 | 7 | 5 | 2023-08-15 | El mismo generador como paso de build Maven. **Latente desde 2023.** |
| [pgodowski/swidgen](https://github.com/pgodowski/swidgen) | Apache-2.0 | 3 | 2 | 2019-12-10 | Generador online. **Abandonado; se tabula por completitud del censo, no como opción.** |

→ **Cinco repos, cuatro Apache-2.0 + uno en dominio público, y el mayor tiene 21 ★.** Un sondeo `sort=updated` confirmó que **no hay capa viva por debajo** (0 resultados): no es que las estrellas la escondieran, es que no existe.

### Capa 2 — EL DESCUBRIMIENTO. Enorme, maduro… y ninguno permisivo-limpio.

| Repo | Licencia (verificada por bytes) | ★ | f | Escrito | Límite que hay que presupuestar |
|---|---|---|---|---|---|
| [osquery/osquery](https://github.com/osquery/osquery) | **Apache-2.0 O GPL-2.0-only, a elección del LICENCIATARIO** — raíz 373 B es un *puntero*; textos en `LICENSE-Apache-2.0` 11.358 B `c6596eb7be85` y `LICENSE-GPL-2.0` 18.093 B `640d90f6ee40` (API: `NOASSERTION`) | 23.818 | 2.659 | 2026-11-29 | **Se elige Apache-2.0 y se documenta la elección.** Es el único de la capa que admite entregable propietario. |
| [grokability/snipe-it](https://github.com/grokability/snipe-it) | **AGPL-3.0** (etiqueta API limpia) | 15.305 | 4.091 | 2026-12-01 | Copyleft de red. **Integrar por RPC, servicio separado.** ⚠️ Vive en `grokability/`, **no** en `snipe/`. |
| [fleetdm/fleet](https://github.com/fleetdm/fleet) | **MIT Expat EXCEPTO por directorio** — raíz 1.966 B `c52bf3a138a8`; `docs/` CC BY-SA 4.0; **`ee/` requiere suscripción EE** (`ee/LICENSE` 2.769 B `d9db62396fbf`) (API: `NOASSERTION`) | 7.292 | 1.181 | 2026-12-01 | **Vendorizar el árbol completo embarca un directorio de pago.** Excluir `ee/` explícitamente. |
| [glpi-project/glpi](https://github.com/glpi-project/glpi) | GPL-3.0 | 6.699 | 1.945 | 2026-12-01 | Activos + ITIL + **licencias y auditoría de software**. Fuerte implantación en LATAM/EMEA. |
| [Combodo/iTop](https://github.com/Combodo/iTop) | AGPL-3.0 | 1.228 | 308 | 2026-12-01 | CMDB/ITSM con repositorio de licencias. |
| [OCSInventory-NG/OCSInventory-Server](https://github.com/OCSInventory-NG/OCSInventory-Server) | GPL-2.0 | 406 | — | 2026-08-25 | Servidor de inventario; pareja histórica de GLPI. Consola: [OCSInventory-ocsreports](https://github.com/OCSInventory-NG/OCSInventory-ocsreports) (GPL-2.0, 256 ★). |

### Capa 3 — LA RECONCILIACIÓN (lo instalado → lo debido). **El vacío.**

| Repo | Licencia | ★ | Escrito | Estado real |
|---|---|---|---|---|
| [vamsipenmetsa9/sam-license-reconciler](https://github.com/vamsipenmetsa9/sam-license-reconciler) | MIT | 0 | 2026-10-07 | Posición por dispositivo/usuario/core, *shortfall* y gasto no usado — **sobre DATOS SINTÉTICOS**. Vale como lógica de referencia, **no** como herramienta. |
| [sherry-dolma/SAM-Data-Reconciliation-Model](https://github.com/sherry-dolma/SAM-Data-Reconciliation-Model) | NONE (sin fichero) | 0 | — | Clasificador compliant/no-compliant, también sintético. **Sin licencia = no entregable.** |

→ **`license entitlement reconciliation audit` ordenado por `updated` devuelve CERO repos.** Y `ISO/IEC 19770-3` —la parte del estándar que define el esquema de *entitlement*— aparecía **0 veces** en las 27.706 líneas de esta KB **y no tiene ecosistema desde 2016**, porque su diseño **delega el relleno al fabricante que cobra la factura**.

### Adyacente, y es el contraste que da sentido al plano

[aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit) (`NOASSERTION`, 2.686 ★, 2026-12-01) y [fossology/fossology](https://github.com/fossology/fossology) (GPL-2.0, 1.060 ★, 711 f, 2026-12-01) son maduros y vivos — **pero resuelven el problema inverso**: las licencias *del código propio del cliente*, no los *entitlements de software comercial que el cliente compró*. Esta KB tenía esa mitad saturada (`SPDX` 143, `SBOM` 92, `CycloneDX` 56) y esta otra en cero. **Son dos planos con el mismo vocabulario**, y confundirlos es el error de alcance más caro de este dominio. ⚠️ `nexB/scancode-toolkit` **ya no es la dirección vigente** (ver el defecto de `ls-remote` en `repos/trending.md`).

## Trigesimoquinto pase, 2026-12-02 — **el sustrato de la salida: SIETE repos, y es la capa MEJOR LICENCIADA que ha catalogado esta KB**

> **El contraste que define el pase.** En `agents/top.md` el instrumento de la obligación da **cuatro ceros**. Aquí abajo, el sustrato para *ejecutar* una salida es maduro, permisivo y masivo: 61.456 ★ en el primer repo, MIT. **Lo que falta no es capacidad técnica de mover datos; es el artefacto que acredita que se puede.**

| Repo | Para qué sirve en una salida | Licencia (leída por bytes) | ★ | Escrito |
|---|---|---|---|---|
| [rclone/rclone](https://github.com/rclone/rclone) | **El instrumento real del egreso.** Mueve objetos entre ~70 backends de almacenamiento. Es lo que de verdad ejecuta una salida de nube. | MIT **por texto** — raíz `COPYING`, 1.095 B `8cd2e9e750b9` | 61.456 | 2026-12-01 |
| [dtinit/data-transfer-project](https://github.com/dtinit/data-transfer-project) | Portabilidad **servicio a servicio** (no volcado a fichero): el único proyecto del plano que modela la transferencia como relación entre dos proveedores. | Apache-2.0 — 11.358 B `cfc7749b96f6` | 3.624 | 2026-11-30 |
| [apache/iceberg](https://github.com/apache/iceberg) | **Formato de tabla abierto = salida del almacén.** Los datos dejan de vivir dentro del motor de consulta; el motor se vuelve reemplazable. | Apache-2.0 — raíz `LICENSE` 16.961 B `59b547d9d916` (⚠️ ver abajo) | 9.462 | 2026-12-02 |
| [valkey-io/valkey](https://github.com/valkey-io/valkey) | **La salida ya ejecutada**, y esta KB no la tenía: el fork permisivo de Redis tras su relicencia. Prueba de que la bifurcación es un mecanismo de salida real y no teórico. | BSD-3-Clause — raíz `COPYING` 1.571 B `9a67d40ae907` | 27.955 | 2026-12-02 |
| [pgvector/pgvector](https://github.com/pgvector/pgvector) | **La salida del agente**: mantiene los embeddings como filas en una base que el cliente ya posee, en vez de en un almacén vectorial gestionado sin exportación masiva. | **PostgreSQL License** — 1.104 B `6bba9ebeb73e`. ⚠️ **La API dice `NOASSERTION`** | 23.901 | 2026-12-02 |
| [crossplane/crossplane](https://github.com/crossplane/crossplane) | Plano de control declarativo: la definición de la infraestructura sobrevive al proveedor que la ejecuta. | Apache-2.0 — 11.374 B `f2f9d4a90cfa` | 12.292 | 2026-12-02 |
| [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) | Segunda salida ya ejecutada del mismo mecanismo que Valkey, en búsqueda. | Apache-2.0 | 14.101 | 2026-12-02 |

### ⚠️ Defecto nuevo y es el MÁS CARO del pase: **el fichero `LICENSE` DE LA RAÍZ también está contaminado con licencias de dependencias**

Esta KB ya aprendió a **ignorar `deps/`** y a anclar en la raíz (`rclone` tiene cinco ficheros de licencia, cuatro en subdirectorios: Boost, Apache, los autores de Go; `valkey` tiene seis, cinco en `deps/`). **Esa mitigación FALLA en `apache/iceberg`**, y falla en el proyecto más canónicamente Apache que existe:

- Raíz `LICENSE` de `apache/iceberg` = **16.961 B / 346 líneas**, frente a **11.358 B / 202 líneas** del Apache-2.0 canónico.
- La línea 177 es `END OF TERMS AND CONDITIONS`; el apéndice acaba en la 202; **y en la 204 arranca una regla `---` seguida de 145 líneas de atribuciones de terceros embarcados** — el wrapper de Gradle, Apache Avro, Apache Parquet, Cloudera Kite…
- `aws-bundle/LICENSE` llega a **43.524 B**.

→ **La concesión es el texto ANTES de la regla `---`; todo lo posterior es atribución, no concesión.** Un verificador que compare el sha256 de la raíz contra una tabla de licencias canónicas **declara desconocido el repo Apache más canónico del ecosistema.** El ancla correcta no es «el fichero de la raíz», es **«el texto hasta `END OF TERMS AND CONDITIONS` más el apéndice»**.

### Apache-2.0 tiene CUATRO formas de bytes en este pase, y **dos difieren en UN BYTE**

| Repo | Bytes | sha256[0:12] | Líneas | Por qué difiere |
|---|---|---|---|---|
| [Vektor-Memory/Vex](https://github.com/Vektor-Memory/Vex) | **11.357** | `c71d239df917` | 201 | Canónico **sin** línea en blanco inicial |
| `dtinit/data-transfer-project` · `addlayer-io/dbine` | **11.358** | `cfc7749b96f6` | 202 | Canónico **con** línea en blanco inicial |
| `crossplane/crossplane` | **11.374** | `f2f9d4a90cfa` | 201 | Apéndice **rellenado** (`Copyright 2016 The Crossplane Authors`) y llaves `{}` en vez de `[]` |
| `apache/iceberg` | **16.961** | `59b547d9d916` | 346 | Canónico **+ 145 líneas de atribuciones embarcadas** |

**`cmp` entre Vex y DTP: `differ: char 1, line 1`. `diff`: `0a1 >` — una única línea vacía inicial.** Texto legal idéntico, sha256 distinto, **un byte de diferencia**. El pase 34 registró un «gemelo de mismo tamaño y contenido distinto»; **este pase da el caso inverso y extremo: contenido legalmente idéntico y tamaño distinto en un byte.** Queda reconfirmado por los dos lados: **el sha256 identifica el FICHERO, nunca la CONCESIÓN.** Quien deduplique por `(etiqueta, tamaño)` fusiona ficheros distintos; quien verifique por sha contra una tabla canónica produce falsos desconocidos.

### `NOASSERTION` falla hacia el lado PERMISIVO, y es la dirección peligrosa

`pgvector/pgvector` (23.901 ★) devuelve `NOASSERTION` y su fichero es **PostgreSQL License**, permisiva aprobada por la OSI — 1.104 B, primera línea `Portions Copyright (c) 1996-2026, PostgreSQL Global Development Group`, o sea **un encabezado de copyright antepuesto al título**, exactamente el mecanismo que el pase 33 de esta KB explicó para `securedrop` y `onionshare`. **Tercera instancia independiente del mismo defecto, ahora sobre una pieza de infraestructura de IA de primera línea.** En `energy` el mismo `NOASSERTION` escondía **BUSL-1.1, que no es open source**; aquí esconde una permisiva. **La etiqueta no es dato en ninguna de las dos direcciones, y el falso negativo cuesta el activo más valioso.**

### Y el instrumento de verificación, dicho para la flota

`curl -sI` **es inutilizable aquí y la tarea lo ordena**: devuelve **HTTP 403 para github.com tanto en direcciones reales como inventadas** (probado en el mismo turno sobre `rclone/rclone` → 403 y sobre `this-does-not-exist-zzz/nope` → 403). Un verificador que lea el código marcaría toda la KB como muerta; uno que trate 403 como «existe» aprobaría cualquier 404. **El instrumento que discrimina es `git ls-remote`:** aprobó las direcciones reales y rechazó la inventada, en la misma ejecución.

## Trigesimosexto pase, 2026-12-03 — **el sustrato del impuesto mínimo global: la implementación de referencia en abierto es la de la ADMINISTRACIÓN QUE COBRA, no la del grupo que paga**

El pase 35 dejó una regla («el formato publicado es el foso, y tiene que cubrir el lado del que depende el dinero»). Este plano la pone a prueba con el caso más duro disponible y el resultado es inequívoco: **el formato está publicado por la OCDE, y el único stack completo, permisivo, en producción y mantenido que lo implementa pertenece a HMRC, la administración tributaria del Reino Unido.**

### Once repos de sustrato, todos vivos por `git ls-remote`, licencia leída por bytes

| Repo | Licencia (bytes + sha256[0:12]) | ★ | `pushed_at` | Papel medido en el árbol |
|---|---|---|---|---|
| https://github.com/hmrc/pillar2 | **Apache-2.0** (11.357 B · `c71d239df917`) | 2 | 2026-11-23 | **El backend de presentación.** `SubmissionType.scala` define `GIR_CREATE`, `GIR_AMEND`, `GIR_DELETE`, `UKTR_CREATE`, `UKTR_AMEND`, `ORN_CREATE`, `ORN_AMEND` y `BTN`. Rutas reales: `POST /submit-uk-tax-return`, `POST /overseas-return-notification/submit`, `POST /below-threshold-notification/submit`. Scala, 278 ficheros |
| https://github.com/hmrc/pillar2-submission-api | **Apache-2.0** (11.357 B · `c71d239df917`) | 3 | 2026-11-26 | La API pública de presentación, 393 ficheros. El repo con más estrellas de los diez: **tres** |
| https://github.com/hmrc/pillar2-frontend | **Apache-2.0** | 1 | **2026-12-03** | El frontend del servicio. **Actualizado el mismo día de este pase** |
| https://github.com/hmrc/pillar2-stubs | **Apache-2.0** | 1 | 2026-11-12 | Stubs de dependencias para desarrollo local |
| https://github.com/hmrc/pillar2-external-test-stub | **Apache-2.0** | 0 | 2026-11-06 | Stub para que **terceros** prueben contra el servicio sin tocar producción |
| https://github.com/hmrc/pillar2-acceptance-tests | **Apache-2.0** | 1 | 2026-11-17 | Suite de aceptación |
| https://github.com/hmrc/pillar2-api-tests | **Apache-2.0** | 0 | 2026-07-30 | Pruebas de la API |
| https://github.com/hmrc/pillar2-service-guide | **Apache-2.0** | 2 | 2026-11-23 | Guía de servicio para integradores |
| https://github.com/hmrc/pillar-two-service-guide | **Apache-2.0** | 0 | 2026-11-08 | Segunda guía, con slug distinto (`pillar-two` en vez de `pillar2`) |
| https://github.com/hmrc/pillar2-roadmap | **Apache-2.0** | 1 | 2026-11-23 | Hoja de ruta pública del servicio |
| https://github.com/Skatteetaten/suppleringsskatt | **SIN FICHERO DE LICENCIA EN LA RAÍZ** | 0 | 2025-10-30 | La administración tributaria **noruega**. Sólo DOS ficheros: `README.md` y `testfile_gir_v1.xml` (**54.589 B**, declara `GLOBEXML_V1.0.xsd`) |

**Es la capa mejor licenciada que ha catalogado esta KB después de la del pase 35: diez de once Apache-2.0, y las dos muestras leídas son byte-idénticas al canónico `c71d239df917`.** Y la que no tiene licencia es la que contiene **el único fichero GIR de muestra de origen oficial** que localizó este pase.

### El dato operativo más valioso del pase, y lo publica el regulador, no un proveedor

El `README.md` de `Skatteetaten/suppleringsskatt` dice tres cosas que ningún resumen de mercado dice:

1. **Desde el 15/01/2025 es obligatorio un esquema XML concreto**, y enlaza la página de materiales de soporte de la OCDE (`globe-information-return-pillar-two-xml-schema`).
2. **«XSD validation is a prerequisite for delivering the file.»**
3. Y el detalle que explica el plano entero: **si no pasa, el fichero se rechaza SIN NINGÚN CÓDIGO DE ERROR ESPECÍFICO, sólo `'XSD validation failed'`.**

Ese punto 3 es la razón económica de que existan validadores y de que valgan dinero: **la administración rechaza con un único error indiferenciado, así que el obligado tiene que localizar el defecto por su cuenta, sobre un fichero de decenas de miles de bytes, contra un plazo.** Noruega además publica un servicio de validación propio (`validering.globalskatt.skatt.skatteetaten.no`). Y como el repo **no tiene licencia**, el fichero de muestra **no se puede redistribuir con seguridad**: se usa como referencia, no se empaqueta.

### El esquema de la OCDE tiene ERRATAS, y hay un repo cuya tesis entera es aplicarlas

`baxsm/globe` (ver `agents/top.md` de este pase) no es un validador más: su árbol contiene `engine/src/errata/rules.test.ts` y tipos `ErrataApplication` / `errataApplied` / `errataApplications`, con 104 apariciones de `errata`. Su README describe una vista de exportación XML en la que **«30 lines carry an errata correction rather than the filer's own value»**, con anotaciones al margen sobre elementos concretos (`globe:AdjCoveredTaxDifference`, `AdjustedIncomeTax Total`). **Consecuencia que hay que decir a un cliente: un fichero GIR conforme puede tener que llevar valores CORREGIDOS que NO son los que el obligado calculó.** Es un requisito de conformidad que no aparece en ningún resumen comercial del plano. El repo **no tiene licencia**, así que la *idea* es reutilizable y el *código* no.

### Lección de censo, tercera consecutiva en la flota sobre el término clave del propio plano

Una búsqueda de código `GloBE repo:odoo/odoo` devuelve **244 resultados**. **Las 244 son la palabra «globe»**: ficheros `addons/website_blog/i18n/*.po` (traducciones) y `addons/web/icons.py` (el icono). Comprobado por muestreo, no por confianza en el contador. Las consultas que importan, sobre el mismo repo:

| Consulta sobre `odoo/odoo` | Resultados |
|---|---|
| `GloBE` (insensible a mayúsculas) | **244 — todas el icono o traducciones** |
| `QDMTT` | **0** |
| `"pillar two"` | **0** |
| `"GloBE Information Return"` | **0** |
| `"minimum tax"` | 4 |

**Un censo ingenuo por `GloBE` habría declarado CUBIERTO el ERP de código abierto más implantado del mundo, estando en CERO.** Es la tercera vez consecutiva que la flota cae en esto sobre el término central del plano: `retail` pase 23 (`tenan` → 15 aciertos, todos «multi-tenant»), `enterprise` pase 35 (`egress` → 64 aciertos, todos egreso de **red**), y ahora `GloBE` → el icono del globo terráqueo. **YA NO ES UNA ANÉCDOTA: ES UNA PROPIEDAD DEL MÉTODO.** La misma cadena es dos dominios; hay que leer el contexto de los aciertos y usar el término *no ambiguo* del plano (`QDMTT` aquí) como sonda de control.

### Divergencia `pushed_at` vs. último commit de la rama por defecto (regla del pase 8, reproducida)

| Repo | `pushed_at` | Último commit de la rama por defecto | Divergencia |
|---|---|---|---|
| marchof/gir.tax | 2026-12-01 | 2026-10-27 | **~5 semanas** |
| hmrc/pillar2 | 2026-11-23 | 2026-11-12 | ~11 días |
| eakarsu/ai-pillar-two-global-minimum-tax | 2026-10-23 | 2026-10-23 | 0 |
| amarallr/oecd_p2 | 2026-10-24 | 2026-10-23 | 1 día |

`gir.tax` es el caso que importa: es **el único validador GIR vivo**, su `pushed_at` dice 1 de diciembre y su rama por defecto llevaba quieta desde el 27 de octubre. Si se vende como «mantenido esta semana», es falso. Cuarta reproducción de la regla en la flota y segunda en esta KB.

## Trigesimoséptimo pase, 2026-12-04 — **el sustrato del arrendamiento: el único ERP abierto que lo implementa está VIVO HOY y es AGPL, y el ERP más implantado del mundo sólo trae la CUENTA CONTABLE VACÍA**

Siete repos de sustrato, verificados en el árbol con `git clone` y `git ls-tree` (no por descripción: ver en `agents/top.md` por qué la descripción de este plano miente de dos maneras distintas). Todas las URL re-resueltas con `git ls-remote` al publicar: **20/20 vivas, 0 muertas.**

| Repo | Licencia | ★ | Último commit | Por qué es sustrato de este plano |
|---|---|---|---|---|
| [crbnos/carbon](https://github.com/crbnos/carbon) | **AGPL-3.0** + reserva propietaria por predicado `.ee.` (defecto nº 14) | **2.879** | **2026-12-04** | El único ERP abierto con arrendamiento de arrendatario **y** arrendador implementado: `packages/utils/src/lease-math.ts`, `packages/database/src/lease-months.ts`, `lessor-lease.ts`, módulo `purchasing/ui/Leases/` con 10+ componentes y tres suites de prueba. 12.635 ficheros. **El arrendamiento cae íntegro en la zona AGPL (medido).** |
| [hanzili/asc842-ifrs16-lease-cli](https://github.com/hanzili/asc842-ifrs16-lease-cli) | **MIT** | 0 | 2026-12-02 | Biblioteca ESM + CLI **sin ninguna dependencia**: clasificación por los 5 criterios de ASC 842-10-25-2 con cita de apartado, valor presente con convención de pago al inicio o al final, y el **cuadro de vencimientos no descontados con puerta de conciliación a 0,00**. Es el *kernel* citable del plano. |
| [sarvesh172000/lease-desk](https://github.com/sarvesh172000/lease-desk) | **MIT** | 0 | 2026-10-25 | 797 ficheros, FastAPI + Postgres, `engine/asc842.py` + `engine/remeasurement.py` + `jobs/lease_versions.py` (37.327 B) y **119 ficheros de prueba** que prueban la economía del cierre. Trae arnés de caos (`ops/chaos/harness.py`, 26.917 B) y `deploy/`. **El único sustrato permisivo con versionado de contratos y remedición.** |
| [ramyatrouny/ifrs-skill](https://github.com/ramyatrouny/ifrs-skill) | **MIT** | 32 | 2026-08-29 | Sustrato **de conocimiento**, no de cálculo: `ifrs/standards-reference.md` cubre norma por norma, y **la prosa se verifica en CI** (`scripts/check_journal_entries.py`, `check_citations.py`). Útil como corpus de referencia y como patrón de «documentación con puerta». |
| [openaccountants/openaccountants](https://github.com/openaccountants/openaccountants) | **AGPL-3.0** | **533** | **2026-12-04** | Ya catalogado por el pase 36 en el plano fiscal; **reaparece aquí** con `skills/financial-reporting/leases/us-gaap-asc842-leases.md`. Sigue siendo Markdown: sustrato de conocimiento, no motor. |
| [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** | — | — | **Sustrato NEGATIVO, y es el hallazgo de capa del pase: ver abajo.** Aporta la cuenta contable, no el cálculo. |
| [salmanrazzaq-94/document-llm-lab](https://github.com/salmanrazzaq-94/document-llm-lab) | **Apache-2.0** | 0 | 2026-10-24 | Único sustrato **permisivo** de la capa de extracción: experimentos reproducibles de *fine-tuning* local sobre extracción de PDF de arrendamiento. Es laboratorio, no producto, y se dice. |

### ★★★ LA TRAMPA DE ÁMBITO: EL TÉRMINO CORRECTO EN LA CAPA EQUIVOCADA (y es MÁS peligrosa que un homónimo)

El pase 36 midió que **ningún ERP abierto produce datos GloBE** (Odoo 0/0/0 en `QDMTT`/`pillar two`/`GIR`). En este plano el censo ingenuo sobre el **mismo repo** parecía decir lo contrario:

| Consulta sobre `repo:odoo/odoo` | Aciertos | Qué son **al muestrearlos** |
|---|---|---|
| `"IFRS 16"` | **14** | **Los 14 son plantillas de plan de cuentas localizado**: `addons/l10n_sa/models/template_sa.py`, `l10n_ae`, `l10n_eg`, y CSV `account.account-{qa,kw,bh,iq,om,jo,bd,ge}.csv` |
| `"right-of-use"` | **11** | **Los 11 son lo mismo**: `account.account-{uz,my,pe,sg,kz,hk,cn,ae,eg,ge}.csv` y `l10n_uz/data/account.account.tag.csv` |
| `"ASC 842"` | **0** | — |

**Odoo envía una CUENTA DE MAYOR ETIQUETADA «activo por derecho de uso» en dieciocho localizaciones, y ninguna forma de calcular lo que va dentro.** Es decir: **da el sitio donde poner el número y no el número.**

**Y ESTO ES ESTRICTAMENTE MÁS PELIGROSO QUE UN HOMÓNIMO, porque TODAS las mitigaciones del pase 36 FALLAN aquí:** `right-of-use` **no** es ambiguo, los aciertos **no** son falsos, están correctamente escritos y están en tema. `-w` no ayuda; usar «el término no ambiguo del plano» no ayuda, porque *es* el término no ambiguo. **Sólo lo revela LEER LA RUTA.** Un censo que contara aciertos en tema habría declarado **CUBIERTO el ERP abierto más implantado del mundo**, y la conclusión del pase 36 («el ERP no produce el artefacto») **se habría dado por refutada cuando en realidad SE SOSTIENE**. ⇒ **REGLA NUEVA PARA LA FLOTA: TODO CENSO DEBE CLASIFICAR LOS ACIERTOS POR CAPA DEL ÁRBOL — código de motor / prueba / i18n / plantilla de datos / documentación — Y NO SÓLO POR TÉRMINO. El recuento por término es una métrica de superficie.**

Resto de la capa de plataforma, medido y en cero: **`frappe/erpnext`** (GPL-3.0) `IFRS 16` **0**, `ASC 842` **0**, `right-of-use` **1**; **`dolibarr/dolibarr`** 0/0/0; **`apache/ofbiz-framework`** 0/0/0 — **y OFBiz y Dolibarr eran precisamente los dos huecos de cobertura que el pase 36 declaró no haber buscado a fondo: queda cerrado, en cero.** ⇒ **De cinco ERP abiertos, UNO implementa el plano, y es el más joven y el único AGPL con reserva propietaria.**

## Trigesimoctavo pase, 2026-12-04 — **el sustrato de la retribución: el método que la Directiva necesita existe, es permisivo y tiene cuarenta años — pero vive en la caja de herramientas del ECONOMISTA, no en la del sistema de RR. HH.**

El art. 10 de la Directiva (UE) 2023/970 no pide una brecha: pide la parte **injustificada** de la brecha, y abre la evaluación conjunta si supera el 5 %. Separar «explicado» de «no explicado» es exactamente la **descomposición de Oaxaca-Blinder** (1973). El sustrato, por tanto, ya estaba escrito antes de que existiera la norma — y está en el idioma equivocado.

### El método (6 filas verificadas por bytes el 2026-12-04)

| Repo | ★ | Licencia **leída del árbol** | Rama real | Papel |
|---|---|---|---|---|
| `github.com/benjann/oaxaca` | 6 | **MIT** (1.065 B) | `main` | El módulo **Stata** canónico de la descomposición Blinder-Oaxaca. Es la referencia que citan los peritos |
| `github.com/sinanpl/OaxacaBlinder` | 1 | **MIT** (1.072 B) | ⚠️ **`master`** | Implementación en **R**. Una sonda fijada a `main` lo habría dado por inexistente |
| `github.com/david-deji/oaxaca-blinder-rs` | 3 | **MIT OR Apache-2.0** (dual; `LICENSE-MIT` 1.075 B + `LICENSE-APACHE` 9.723 B) | `main` | **Rust: biblioteca + CLI + servidor MCP.** El único puente entre el método y un agente. Commit del 2026-12-03 |
| `github.com/cran/oaxaca` | 3 | ⚠️ **sin fichero de licencia** (espejo de sólo lectura de CRAN; ausencia confirmada con 14 variantes de nombre) | ⚠️ `master` | Espejo del paquete R. La concesión real está en los metadatos de CRAN, **no en el repo** |
| `github.com/mikolajkuna/GAMBA` | 1 | ⚠️ **sin fichero de licencia** | `main` | Equidad retributiva con **modelos aditivos generalizados (REML)**: la alternativa moderna a Oaxaca-Blinder, y sin concesión |
| `github.com/mikolajkuna/slm-payequity` | 0 | ⚠️ **sin fichero de licencia** | `main` | QLoRA sobre Llama 3.1 8B / Mistral 7B / Phi-3.5 Mini. **Es la arquitectura correcta** (SLM on-prem para nómina), sin concesión |

### El registro y el dato (5 filas)

| Repo | ★ | Licencia | Rama | Papel |
|---|---|---|---|---|
| `github.com/cabinetoffice/gender-pay-gap` | 5 | ⚠️ **SIN FICHERO DE LICENCIA** | `main` | **El servicio de brecha salarial del Gobierno del Reino Unido**, el registro público que realmente funciona en Europa — y **no está licenciado** 🔴 **DIRECCIÓN MUERTA, medida 2026-12-17 (pase 56): `git ls-remote` `rc=128` y `raw` `404`. La fila se conserva por honestidad del historial; NO la uses en una propuesta.** |
| `github.com/urbanodx/eu-pay-transparency-data` | 0 | **CC-BY-4.0** (18.659 B) | ⚠️ **`pro`** | Dataset semanal de divulgación salarial en ofertas de los 27. **Commit de HOY (2026-12-04).** Segunda rama no-`main` del pase |
| `github.com/zenbuffy/irishGenderPayGap` | 9 | **CC0-1.0** (7.048 B) | `main` | Brecha irlandesa **tal como la reportan las empresas**, recopilada por la sociedad civil porque el Estado no centralizaba el registro. Commit 2026-11-30 |
| `github.com/hiring-lab/pay-transparency` | 1 | **CC-BY-4.0** (18.658 B) | `main` | Indeed Hiring Lab: proporción de ofertas con salario explícito. La única serie temporal del art. 5 que existe |
| `github.com/manuelstepp-crypto/eu-pay-transparency-tracker` | 0 | ⚠️ **sin licencia** | `main` | Panel de transposición. **El dato que mide el fallo del legislador lo mantiene un particular** |

### La asimetría del sustrato, que es el hallazgo

**El método está mejor licenciado que la aplicación: 3 de 3 implementaciones de Oaxaca-Blinder usables son MIT.** El registro está mejor licenciado que el método en los datos (CC-BY/CC0) **y peor en el código** (el servicio británico, que es la única implementación de registro con usuarios reales, no tiene concesión). Y **el órgano que publica la norma no publica implementación de referencia**: es la primera diferencia con el pase 36, donde HMRC publicó diez repos Apache-2.0 del impuesto mínimo, y con `energy` 31, donde el regulador alemán indujo una familia de siete. **Aquí la Comisión publicó la obligación y ningún código.**

⚠️ **Lo que el sustrato NO tiene, dicho como cero:** no existe **ningún** esquema de intercambio para el expediente del art. 7 (el comparador desagregado por sexo que el empleado puede exigir). Censo `HR Open Standards` en esta KB = **0 menciones antes de este pase**; no se localizó ningún perfil abierto, ni XML ni JSON, para esa respuesta. **Es el hueco de formato más limpio del plano** y es exactamente donde el pase 34 situó el foso («el formato publicado es el foso»): aquí **no hay formato, ni publicado ni propietario**.

### Constantes de licencia: la MIT replica a la primera en una TERCERA industria, y la APACHE queda RESUELTA — el misterio del pase 31 era la receta, no el texto

**MIT — 1.020 B / `fe2a9817987f`, SIETE DE SIETE, desde SIETE tamaños crudos distintos** (1.063, 1.067, 1.071, 1.072, 1.075, 1.078 y 1.093 B: `G10hdz/FairHire`, `davidmreed/paytransparency.work`, `ChickenOnBoard/pay-transparency-tool`, `manea/payfaireu`, `david-deji/oaxaca-blinder-rs`, `SVamseekar/workforceguardai`, `drzeynepacuner/pt-directive-detectors`). La receta publicada por `energy` 31 —(a) quitar la línea `Copyright`; (b) **quitar también la línea de título `MIT License`**; (c) colapsar todo el espacio en blanco— **funcionó al primer intento, sin ajuste**. Tras `automotive` 24 y `energy` 31, **tercera industria consecutiva**. ⇒ **La moraleja de publicar la constante CON sus tres pasos queda validada: es lo que la hizo reproducible por otra sesión.**

**APACHE-2.0 — 9.007 B / `f87b9863f290`, CUATRO DE CUATRO, y el pase 31 tenía razón en el fondo y se equivocaba en un paso.** `energy` 31 declaró que no pudo reproducir su constante «con tres recetas» y dejó el caso abierto. **Aquí se cierra.** Controles externos: `kubernetes/kubernetes` (crudo 11.358 B), `apache/kafka` (11.358 B) y `grpc/grpc` (**30.191 B**, el `LICENSE` de raíz contaminado con dependencias que describió el pase 35) → **los tres dan 9.007 B / `f87b9863f290`**. Y la pieza del plano, `david-deji/oaxaca-blinder-rs`, cuyo `LICENSE-APACHE` son 9.723 B, **daba 8.979 B / `4fc45b200587`: veintiocho bytes de menos.**

**El diagnóstico, y es el instrumento que esta KB aporta a la flota:** el `LICENSE-APACHE` de la convención dual de Rust **NO CONTIENE LA SECCIÓN `APPENDIX`** (`grep -c APPENDIX` = 0). La receta dice «cortar en `APPENDIX`», y al no encontrar el ancla `sed -n '1,/APPENDIX/p'` devuelve **el fichero entero**, tras lo cual el `$d` de la receta **se come la última línea real, que es `END OF TERMS AND CONDITIONS`: exactamente 28 bytes.** Omitido ese paso, el mismo fichero da **9.007 B / `f87b9863f290`, idéntico a los tres controles.**

⇒ **Receta APACHE-2.0 corregida, y es CONDICIONAL — publíquese siempre así:** (a) **si** el fichero contiene `APPENDIX`, cortar ahí y descartar esa línea; **si no, conservar el fichero íntegro**; (b) quitar las líneas `Copyright`; (c) colapsar el espacio en blanco. → **9.007 B / `f87b9863f290`**.

⇒ **Y la constante se convierte en DETECTOR, que es un uso nuevo: `zavora-ai/mcp-hris` declara Apache-2.0 y su `LICENSE` son 738 B** — el aviso de encabezado («*Licensed under the Apache License… You may obtain a copy of the License at…*») más `Copyright 2026 Zavora AI`, **y nada más**. **El texto de la concesión no está en el repositorio: hay un PUNTERO a la licencia, no una licencia.** 738 B frente a 9.007 B lo dice sin ambigüedad. **Toda afirmación «Apache-2.0» cuyo cuerpo normalizado no sea 9.007 B / `f87b9863f290` es una licencia POR REFERENCIA, y debe tratarse como concesión no acreditada.**

⚠️ **Y el tamaño NO distingue familias de copyleft:** en este pase, `afkzonagroup/evenkeel` (**AGPL-3.0-only** + términos adicionales + oferta comercial) = **35.127 B**, `sparkexp/app-hr-role-value` (**GPL-3.0**) = **35.149 B** y `minthcm/minthcm` (**AGPL-3.0**) = **35.182 B**: **tres ficheros, DOS familias de licencia distintas, 55 bytes de dispersión total.** `cmp` los separa en el carácter 1; el tamaño no los separa en absoluto. **Refina el hallazgo del gemelo de mismo tamaño del pase 34: no basta comparar tamaños ni siquiera para decidir si algo es GPL o AGPL, que es la diferencia que decide si un portal del art. 7 obliga a liberar el código.**

## Trigesimonoveno pase, 2026-12-05 — **el sustrato del aviso de licitación: el estándar VOLUNTARIO tiene la cadena de herramientas entera y el OBLIGATORIO tiene un SDK con licencia de contenido**

**El sustrato de este plano son dos esquemas competidores, y lo que los separa no es la calidad técnica: es la licencia y el número de repos vivos.** Diez de los quince repos de `open-contracting` son `BSD-3-Clause`, nueve tenían commit el propio **2026-12-05**, y la cadena cubre descarga → almacenamiento → fusión de *releases* → conversión tabular → indicadores. El lado obligatorio tiene **un** SDK de 96 ★ con `CC-BY-4.0` y una cola de parsers de 0 ★.

| Repo | Licencia (leída por bytes) | Capa del sustrato | ★ |
|---|---|---|---|
| [OP-TED/eForms-SDK](https://github.com/OP-TED/eForms-SDK) | ⚠️ **`CC-BY-4.0`** (18.657 B `9ba9550ad484`) | **El esquema de notificación OBLIGATORIO en la UE** desde el 25-oct-2023. Licencia **de contenido sobre un SDK** | 96 |
| [OP-TED/ted-xml-data-converter](https://github.com/OP-TED/ted-xml-data-converter) | **`EUPL-1.2`** (13.826 B `469bc06528d4`) | Conversión del XML histórico de TED a eForms. **Misma organización, OTRA familia de licencia** | 14 |
| [open-contracting/standard](https://github.com/open-contracting/standard) | ⚠️ **Apache-2.0 modificado** (10.284 B `121f2d55df06`) | **El esquema OCDS.** `APPENDIX` **suprimido** y **exclusión antepuesta** del logotipo de `org-id.guide` | 159 |
| [open-contracting/ocdskit](https://github.com/open-contracting/ocdskit) | **BSD-3-Clause** (1.528 B `1a205af4cd61` → **1.479 B** `565e9cba2ddb`) | La navaja suiza de línea de comandos del estándar. Commit del 2026-12-05 | 19 |
| [open-contracting/kingfisher-collect](https://github.com/open-contracting/kingfisher-collect) | **BSD-3-Clause** (1.528 B `c5837dd2d033` → **1.479 B** `565e9cba2ddb`) | **La capa de ingesta**: descarga OCDS de los publicadores del mundo y lo deja en disco | 23 |
| [open-contracting/kingfisher-process](https://github.com/open-contracting/kingfisher-process) | **BSD-3-Clause** | Almacena y pre-procesa OCDS en SQL. **Con `kingfisher-summarize`, el único pipeline abierto de serie histórica multi-país del plano** | 5 |
| [open-contracting/ocds-merge](https://github.com/open-contracting/ocds-merge) | **BSD-3-Clause** (1.528 B `8f7ef168fe2a` → **1.479 B** `565e9cba2ddb`) | **Implementación de referencia de la FUSIÓN de *releases***: convierte el flujo de hechos en el estado actual del expediente. Pieza no sustituible | 9 |
| [open-contracting/cardinal-rs](https://github.com/open-contracting/cardinal-rs) | **MIT** (1.095 B → **1.020 B** `fe2a9817987f`) | **Indicadores y banderas rojas sobre OCDS**, en Rust. **La única pieza analítica del plano, permisiva, y sin ninguna capa agéntica encima** | 14 |
| [open-contracting/spoonbill](https://github.com/open-contracting/spoonbill) | **BSD-3-Clause** (1.528 B `6fbcd9d6c81a` → **1.479 B** `565e9cba2ddb`) | JSON → Excel/CSV. Es la pieza que hace el dato utilizable por el analista del cliente | 7 |
| [open-contracting/european-union-support](https://github.com/open-contracting/european-union-support) | **BSD-3-Clause** | **El puente entre los dos esquemas**: scripts de mapeo TED→OCDS. Commit del 2026-12-05 | 10 |
| [fontem-eu/eforms-parser](https://github.com/fontem-eu/eforms-parser) | **Apache-2.0** (11.337 B `8fc73414754f`) | Parser de XML eForms de TED. Cuarta talla cruda Apache del pase | 0 |
| [OpenDataServices/cove](https://github.com/OpenDataServices/cove) | ⚠️ **SIN FICHERO** (17/17) | **El validador de conformidad.** 46 ★ y sin concesión acreditada | 46 |

### El registro de licencias de este pase, y resuelve más de lo que añade

**(1) ✅ MIT = 1.020 B / `fe2a9817987f`, CINCO DE CINCO, desde CINCO tallas crudas distintas** (1.067, 1.070, 1.078, 1.079 y 1.095 B: `leeheggan-droid/tender-response`, `pipeworx-io/mcp-ted-eu`, `AVIDS2/BidPilot`, `joychin/tender-writing-suite`, `open-contracting/cardinal-rs`). **Con las 7 del pase 38 y las 17 de `energy` 31-32, la constante va por VEINTINUEVE observaciones en dos KBs y tres industrias. Es el instrumento más sólido que tiene esta flota.**

**(2) ⚠️ APACHE-2.0 = la constante de ESTA KB NO SE REPRODUCE DESDE SU RECETA PUBLICADA, y lo declaro NO REPRODUCIBLE, no refutado.** El pase 38 publicó **9.007 B / `f87b9863f290`**; su receta, implementada al pie de la letra y aplicada al control positivo canónico que la propia KB cita (**11.357 B `c71d239df917`**, que verifiqué exacto), da **9.129 B / `59d8f0ba87ad`**. **Ocho lecturas distintas de la receta y ninguna llega a 9.007; dos la encierran sin tocarla (8.995 y 9.056).** Publico mi filtro **como código** en `repos/trending.md` de este pase para que sea comparable. ⇒ **La lección es la de `automotive` 25 y `energy` 32 y aquí se cobra dentro de la MISMA KB: una receta en prosa con una condicional no es un instrumento. El filtro de MIT, cuatro pasos sin condicionales, cruzó dos industrias intacto; el de Apache no sobrevivió a un pase de distancia.**

**(3) ✅ EL GEMELO DE UN BYTE, CERRADO CON PRUEBA TRAS TRES INDUSTRIAS DE OBSERVARLO.** `11.358 B / cfc7749b96f6` **es** `b"\n" + ` el canónico `11.357 B / c71d239df917`, verificado con una igualdad de bytes en Python (`True`). **Es la firma de un copiar-pegar sin editar.** Y `11.342 B` es ese mismo fichero con el titular rellenado, con el delta exacto de 16 B que predice la aritmética (42 − 26). ⇒ **Instrumento: `11.357` = plantilla limpia · `11.358` = pegada sin editar · `< 11.357` = alguien rellenó el titular, y la resta dice cuánto.**

**(4) 🆕 CONSTANTE NUEVA: BSD-3-Clause = 1.479 B / `565e9cba2ddb`**, filtro de **un solo paso** (quitar la línea `Copyright`), **cuatro de cuatro**. Y con ella la demostración de por qué el tamaño crudo falla: **los cuatro ficheros pesan 1.528 B EXACTOS con cuatro SHA distintos, y lo único que varía es el año — un campo de anchura fija.** ⇒ **No es que el tamaño «no sea fiable»: en una familia cuyo único campo variable tiene anchura fija, el tamaño es ESTRUCTURALMENTE incapaz de distinguir. Eso predice CUÁNDO fallará, que es más de lo que decía la regla anterior.**

**(5) ⚠️ DOS LICENCIAS CON EXCLUSIÓN ANTEPUESTA AL GRANT, forma que esta KB no tenía catalogada.** `open-contracting/standard` («*no se aplica al logotipo `org-id-logo-full.png`*») y `open-contracting/infrastructure` («*los logotipos de CoST y OCDS quedan excluidos: `cost.png`, `diagram-ppp.png`*»). **No es copyleft oculto, ni etiqueta falsa, ni puntero: es una concesión REAL con un recorte de objeto declarado antes del texto.** Para un entregable que reproduzca la documentación del estándar **con su identidad visual**, el recorte es exactamente lo que importa, y `NOASSERTION` no lo dice.

**(6) EL PUNTERO SALTA DE FAMILIA — primera confirmación cruzada del detector del pase 38.** `open-contracting/software-development-handbook` tiene `LICENSE.md` de **190 B**: el título, el copyright y **la URL de CC-BY-4.0**. El detector que el pase 38 construyó sobre Apache (738 B frente a 9.007 B) **dispara igual sobre Creative Commons y en la talla más pequeña vista.** ⇒ **Generalícese: si el cuerpo no cabe, no hay concesión acreditada, cualquiera que sea la familia.**

**(7) LA SONDA DE 17 NOMBRES, SIN CAMBIOS Y SUFICIENTE.** Este pase no necesitó ningún nombre nuevo: los cuatro «sin licencia» del lado oferente y los dos del lado comprador lo están **bajo los diecisiete**. `LICENSE.md` fue necesario una vez (el puntero de 190 B) y `LICENSE.txt` dos (los dos OpenProcurement) — **sin esos dos nombres, el toolkit de contratación más importante en abierto del mundo se publicaría aquí como «sin licencia».**

## Cuadragésimo pase, 2026-12-06 — **el sustrato de la declaración de deforestación: aquí SÍ hay un stack abierto maduro y permisivo, y por primera vez en esta KB el problema no es que falte código sino que el DATO está en otro continente que el DEBER**

**Lo que cambia respecto de los treinta y nueve pases anteriores.** Esta KB ha cerrado pase tras pase con «no hay sustrato abierto del artefacto». **Aquí lo hay, y es grande**: la FAO, a través de `openforis`, publica una plataforma geoespacial de **238 ★** y una cadena de recolección de datos de campo de 22 a 60 ★, todo MIT; el **Forest Data Partnership** publica **Whisp**, el motor de cribado de riesgo por parcela, **MIT, 44 ★, 26 forks**; y **AgStack** (Linux Foundation) publica el par de captura y validación del lado exportador. **El hueco no está en el motor: está en el libro mayor del obligado y en la licencia de las piezas que acuñan identidad.**

### Capa 1 — Motor de cribado por parcela (el núcleo del plano)

| Repo | Licencia (bytes leídos) | Por qué está en el sustrato | ★ |
|---|---|---|---|
| [forestdatapartnership/whisp](https://github.com/forestdatapartnership/whisp) | **MIT** (1.064 B `466c206a8aa2`) | **La pieza central del plano.** Entra la geometría, sale el análisis por parcela contra las capas globales de bosque. ⚠️ **El concedente es `Copyright (c) 2023 lecrabe`** — un alias personal de GitHub, no la FAO ni el Partnership | 44 |
| [forestdatapartnership/whisp-app](https://github.com/forestdatapartnership/whisp-app) | **MIT** (1.069 B `d53a76b7e8d9`) | La aplicación sobre el motor. **Concedente: *Open Foris*** — la institución, a diferencia del repo anterior | 10 |
| [forestdatapartnership/whisp-plugin](https://github.com/forestdatapartnership/whisp-plugin) | **MIT** (1.064 B `7396efb10da1`) | Plugin de QGIS: envía las geometrías seleccionadas a la API. **Concedente: `jo-spek`** — un TERCER concedente dentro del mismo producto | 2 |
| [forestdatapartnership/whisp-dashboards](https://github.com/forestdatapartnership/whisp-dashboards) | ⚠️ **SIN LICENCIA** en los 17 nombres | Los cuadros de mando del mismo producto, **sin concesión acreditada**, 25 MB de código | 8 |

⇒ ⚠️ **CUATRO REPOS DE UN SOLO PRODUCTO, CUATRO ESTADOS DE CONCESIÓN: dos alias personales, una institución y nada.** Para un entregable que incorpore Whisp, la pregunta «¿a quién le pido permiso?» tiene **tres respuestas distintas y una laguna**, y el perfil del propietario lo confirma: **`forestdatapartnership` = 6 repos → 3 MIT, 1 Apache-2.0, 2 SIN LICENCIA (33 % sin concesión usable)**.

### Capa 2 — Recolección de datos de campo (FAO / Open Foris)

| Repo | Licencia (bytes leídos) | Por qué está en el sustrato | ★ |
|---|---|---|---|
| [openforis/sepal](https://github.com/openforis/sepal) | **MIT** (`license.txt`, 1.077 B `fabe2f4f9c9e`) | **El repo más estrellado de todo el plano.** Plataforma en la nube para procesar imagen satelital sin infraestructura propia: es donde se ejecuta el análisis que sostiene una DDS | 238 |
| [openforis/collect-earth-online](https://github.com/openforis/collect-earth-online) | **MIT** (1.065 B `31f54c7b589b`, concedente **FAO**, 2016-2021) | Interpretación visual de imagen en navegador, multiusuario. La pieza de **verificación humana** del dato de parcela | 60 |
| [openforis/collect-earth](https://github.com/openforis/collect-earth) | **MIT** (1.067 B `14682852b747`) | El equivalente de escritorio, para trabajo sin conectividad estable | 51 |
| [openforis/arena](https://github.com/openforis/arena) | **MIT** (1.067 B `0d48b586a09f`) | Gestión de inventarios y cuestionarios de campo. **Commit del propio 2026-12-05** | 28 |
| [openforis/collect-mobile](https://github.com/openforis/collect-mobile) | **MIT** (`LICENSE.txt`, 1.076 B `68399a5ec05c`) | Captura en Android **sin conexión**, que es la condición real de la parcela de pequeño productor | 22 |
| [openforis/collect](https://github.com/openforis/collect) | 🔴 **LA API DICE `MIT`. NO HAY FICHERO.** | Véase **T84**: el *badge* de GitHub informa `spdx_id=MIT`, `key=mit`, y **ninguno de 27 nombres de fichero probados en la raíz de `master` devuelve 200**, mientras `README.md` sí resuelve. La **única** concesión escrita es una frase del README: *«Collect and the rest of the Open Foris tools follow the MIT License»* | 59 |

### Capa 3 — Captura y validación del lado exportador (AgStack / TechnoServe / EFI)

| Repo | Licencia (bytes leídos) | Por qué está en el sustrato | ★ |
|---|---|---|---|
| [agstack/inatrace-backend](https://github.com/agstack/inatrace-backend) | **MPL-2.0** (16.726 B `3f3d9e0024b1`) | Seguimiento y trazabilidad de cadenas agrícolas, el componente con licencia real de INATrace. **Commit del 2026-12-04.** MPL-2.0 es copyleft débil por fichero: **aísla bien, pero no es permisivo** | 12 |
| [agstack/tracefoodchain](https://github.com/agstack/tracefoodchain) | **Apache-2.0 canónico** (11.357 B `c71d239df917`, **byte a byte igual al control**) | App/webapp Flutter para trazar bienes a lo largo de cadenas de producción alimentaria. **La pieza mejor licenciada de la capa** | 4 |
| [EuropeanForestInstitute/whimo-backend](https://github.com/EuropeanForestInstitute/whimo-backend) | **MIT** (1.077 B `1ee16d03782f`, concedente **EFI**) | El backend de WHIMO, la app de seguimiento origen-destino del European Forest Institute. Acompañan [`whimo`](https://github.com/EuropeanForestInstitute/whimo) (**MIT**, `LICENCE`, 1.076 B `207e67110b13`) y [`whimo-android`](https://github.com/EuropeanForestInstitute/whimo-android) (**MIT**, 1.079 B `2d3881c935c6`) | 2 |
| [GEOS-EUDR-RepoHub/Metadatabase-Geodata-EUDR](https://github.com/GEOS-EUDR-RepoHub/Metadatabase-Geodata-EUDR) | **MIT** (1.128 B `f91d6ba75f8e`, concedentes **Thünen-Institute**, Freitas Beyer, Köthke) | Catálogo con metadatos de los conjuntos geoespaciales de bosque y materias primas relevantes para el EUDR. **Es el índice de insumos del plano, y lo publica un instituto federal alemán** | 2 |

### Los ceros del sustrato, medidos y dichos como ceros

- 🔴 **`openforis/opensarkit` (55 ★): el fichero `LICENSE` existe, responde HTTP 200 y tiene CERO BYTES** — `sha256` = `e3b0c44298fc…`, que es **exactamente el hash de la cadena vacía**, comprobado contra `printf '' | sha256sum`. Véase **T84**.
- 🔴 **`agstack/asset-registry` (10 ★): SIN LICENCIA.** Es el registro que, según su propia descripción, recibe un polígono y devuelve **un identificador único alfanumérico de 16 caracteres**. **Es la única pieza del mundo abierto que podría impedir que la misma parcela de pequeño productor se declare dos veces a dos clientes distintos** (Receta 105) — y no tiene concesión. Su frontal [`asset-registry-fe`](https://github.com/agstack/asset-registry-fe) tampoco.
- 🔴 **`openforis/geoid` (2 ★) y `openforis/geoid-ui` (1 ★): el primero SIN LICENCIA** en los 17 nombres. ⚠️ **Conflicto resuelto por medición:** una fuente secundaria afirmaba que *«el código de `openforis/geoid` está bajo licencia Apache»*. **No hay fichero de licencia. La fuente estaba equivocada**, y el `geoid-ui` sí es MIT: **dos mitades, dos estados.**
- 🔴 **`agstack/inatrace` (4 ★): el meta-repo que enlaza backend, frontend, móvil y blockchain NO tiene licencia**, mientras sus tres componentes (`-backend`, `-frontend`, `-mobile`) son **MPL-2.0**. **El índice del producto no está concedido; las partes sí.**
- 🔴 **`initiative-online-print/eudr-iop-standard-exchange-format` (9 ★): SIN LICENCIA.** Es la especificación y los ejemplos del **formato de intercambio EUDR-X** que un sector industrial se dio a sí mismo. ⇒ **Replica T169 de `energy` 32 y T79 del pase 39 en una tercera variante: aquí el esquema no lo publica el regulador sin licencia, lo publica el SECTOR sin licencia.**
- **`openforis/accuracy-assessment` (22 ★): SIN LICENCIA** en los 17 nombres — el módulo de evaluación de exactitud, que es justo lo que hace defendible una cifra ante un inspector.

### El perfil de concesión de las tres organizaciones, medido entero (una llamada cada una)

- **`openforis` = 53 repos → 26 MIT · 20 SIN LICENCIA · 4 `NOASSERTION` · 1 GPL-3.0 · 1 CC-BY-SA-4.0 · 1 Apache-2.0.** ⇒ **24 de 53 (45 %) sin concesión acreditada**, y entre ellos los de **55 ★ y 22 ★**.
- **`agstack` = 45 repos → 15 Apache-2.0 · 11 SIN LICENCIA · 7 EUPL-1.2 · 4 MPL-2.0 · 4 MIT · 1 `NOASSERTION` · 1 GPL-3.0 · 1 CC-BY-SA-4.0 · 1 CC-BY-4.0.** ⇒ **sólo 19 de 45 (42 %) son permisivos**, 11 no tienen concesión y **7 son EUPL-1.2, copyleft europeo fuera del conjunto permisivo**.
- **`forestdatapartnership` = 6 repos → 3 MIT · 2 SIN LICENCIA · 1 Apache-2.0.**

⇒ **ESTO EXTIENDE T176 DE `energy` 33 A UN TERCER TIPO DE PATROCINADOR Y EL RESULTADO NO MEJORA.** Aquel pase midió un consorcio **Horizon** (59 % sin concesión usable) y concluyó que *«el código de un proyecto Horizon no es sustrato componible por defecto»*. Aquí los patrocinadores son **la FAO** (45 % sin concesión) y **la Linux Foundation** (58 % no permisivo). ⇒ **CORRÍJASE LA REGLA HACIA ARRIBA: EL PRESTIGIO DEL PATROCINADOR NO PREDICE LA HIGIENE DE LA CONCESIÓN, EN NINGÚN TIPO DE PATROCINADOR. MÍDASE LA ORGANIZACIÓN COMPLETA SIEMPRE QUE SE CITEN DOS REPOS DE LA MISMA CUENTA — cuesta una llamada con `user:ORG` y `--jq` sobre `license.spdx_id`, y OJO: hay que tratar el `null` explícitamente, porque un `// "SIN-LICENCIA"` ingenuo descarta en silencio justo las filas que importan** (error cometido y corregido en este pase: la primera suma dio 33 de 53).

## Cuadragesimoprimer pase, 2026-12-06 — **el sustrato del ajuste en frontera por carbono: el esquema máquina-legible que la Comisión publica describe el artefacto SUPERADO, y por eso el sustrato del plano es un cálculo y no un canal**

### La anatomía del canal, y es la causa de todo lo demás

| Pieza del canal | Lo medido (fuente nombrada, **ningún texto primario descargado**) |
|---|---|
| **Artefacto del régimen definitivo** | **Declaración CBAM anual**, por año civil, presentada en el **registro CBAM**. Primera: **30-09-2027** por las importaciones de **2026** |
| **Credencial** | **UUM&DS** (*Uniform User Management & Digital Signature*), fijado por la **Decisión C(2024)9104** de la Comisión. El importador puede delegar el acceso de declarante a un prestador de servicios, con los perfiles configurados por el Estado miembro |
| **Interfaz humana** | **Portal del Declarante CBAM**, manual de usuario **v1.4.1.1** |
| **Interfaz máquina** | **Subida de un ZIP/XML validado contra un XSD** — **y el XSD publicado es el del INFORME TRIMESTRAL del registro TRANSITORIO** (`stypes.xsd` dentro del ZIP), que la propia página de archivo de la Comisión declara **superado** |
| **API sistema-a-sistema** | **NO LOCALIZADA.** Seis consultas y ningún resultado documenta una especificación de API para el portal del declarante. **Lo declaro como NO HALLADA, no como inexistente** |
| **Certificados** | A la venta desde el **1-02-2027**; requisito de tenencia trimestral rebajado del **80 % al 50 %** por el paquete Ómnibus |

⇒ ***!!! EL SUSTRATO QUE FALTA NO ES UN MOTOR DE CÁLCULO: ES UN CLIENTE DE PRESENTACIÓN, Y NO SE PUEDE ESCRIBIR PORQUE EL ESQUEMA DE LO QUE HAY QUE PRESENTAR NO ESTÁ PUBLICADO (o no es localizable) MIENTRAS EL ESQUEMA DE LO QUE YA NO EXISTE SÍ LO ESTÁ. ESO EXPLICA, SIN NECESIDAD DE NINGUNA TEORÍA SOBRE INCENTIVOS, POR QUÉ TRES DE LAS OCHO PIEZAS PERMISIVAS DEL PLANO IMPLEMENTAN EL INFORME TRIMESTRAL: ES EL ÚNICO ARTEFACTO CON ESPECIFICACIÓN MÁQUINA-LEGIBLE PÚBLICA !!!***

### La capa fundacional realmente disponible, por función

| Función | Pieza | Concesión | Estado |
|---|---|---|---|
| **Libro mayor por envío + línea de 50 t** | [kaimeter/kaimeter](https://github.com/kaimeter/kaimeter) | **Apache-2.0** 11.343 B `5f8fde5f1552` | **6 ★**, Rust, 1.192 KB, push 2026-09-29. **El único del lado obligado** |
| **Fórmula de emisiones implícitas** | [greencalculus/greencalculus-calculator-demo](https://github.com/greencalculus/greencalculus-calculator-demo) | **MIT** 1.070 B `187aa8962b05` | 13 ★ / **10 forks**. Demo comercial, sin dependencias |
| **Modelo de datos CBAM en código** | [jndunlap/cbam-api](https://github.com/jndunlap/cbam-api) | **MIT** 1.071 B `b8b907273523` | 38.212 KB de Go, **sin README**, push 2025-11-24 |
| **Juego de datos de prueba** | [StanzaAPI/cbam-test-data](https://github.com/StanzaAPI/cbam-test-data) | **CC0-1.0** 7.088 B `897defc5cb80` | Filas sintéticas con código NC y emisiones implícitas |
| **Calidad del dato (real vs. defecto)** | [Pchambet/clearborder-cbam](https://github.com/Pchambet/clearborder-cbam) | **SIN LICENCIA** (0/10 probado, `README` 200) | 576 KB, Python, push **2026-11-20**. **Su hallazgo es la especificación: el tope del 20 % de estimación se mide sobre EMISIONES, no sobre MASA** |
| **Estimación de impacto** | [ilhanselahattin/stochastic-cbam-engine](https://github.com/ilhanselahattin/stochastic-cbam-engine) | **AGPL-3.0** 34.523 B | MRIO estocástico, push 2026-11-29 |
| **Expediente del exportador** | [phahim1/CarbonPass](https://github.com/phahim1/CarbonPass) | **SIN LICENCIA** (0/10 probado, `README` 200) | 81 KB, Python; la aritmética es Python puro y el LLM no calcula. Lista de 20 puntos de preparación |

### Lo que hay que construir, y por qué es un hueco limpio

**Nadie en abierto lleva:** el expediente por **instalación** del proveedor extranjero (que es la unidad de la declaración, no el proveedor ni el envío), la cadena de custodia del dato verificado, el devengo del pasivo de certificados contra la tenencia trimestral del **50 %**, la decisión documentada entre **valor real y valor por defecto con recargo**, ni el cruce con el despacho aduanero. **Lo único permisivo que roza el primer punto es `kaimeter`, con 6 ★ y tres meses de vida.**

🔵 **Y una consecuencia de licencia que decide la arquitectura:** el único motor que modela el impacto es **AGPL-3.0**, y el único libro mayor es **Apache-2.0**. **Un entregable que los enlace en un mismo proceso arrastra la AGPL al conjunto.** Se separan por proceso o se reimplementa la parte de estimación — **que es exactamente la parte pública (la fórmula y los valores por defecto están publicados), así que reimplementarla es barato.**

### Las cuentas, medidas enteras (instrucción 8)

- **`kaimeter` = 1 repo** (Apache-2.0 ×1; suma = `total_count`). **El libro mayor del obligado de todo el código abierto del mundo es una cuenta de un solo repositorio.**
- **`greencalculus` = 17 repos** → **MIT ×8 · CC-BY-4.0 ×8 · SIN LICENCIA ×1** (suma = `total_count`). **Ocho de diecisiete bajo licencia de CONTENIDO.**
- **`StanzaAPI` = 66 repos** → **SIN LICENCIA ×49 (74 %)** · CC0 ×12 · MIT ×4 · `NOASSERTION` ×1 (suma = `total_count`). ⇒ **El 74 % sin concesión es la peor higiene que esta KB ha medido; el pase 40 traía FAO 45 % y Linux Foundation 58 %.**

## Cuadragesimosegundo pase, 2026-12-07 — **el sustrato del pasaporte digital de producto: el GRADIENTE de la Puerta 16 — el contenedor SIN semántica de rol tiene 139★ y commits de HOY; el artefacto DEL DEBER tiene 50★ y lleva QUINCE MESES congelado**

**La medición que ordena todo este pase.** Censé el plano por capas, de la más lejana al deber a la más cercana, y el techo de estrellas **baja monótonamente al acercarse a la obligación legal**, mientras la frescura hace lo mismo. Todas las cifras de `search/repositories` de hoy; todas las direcciones verificadas por `repo:owner/name`; todos los cuerpos de licencia leídos con `sha256`.

| Capa | Consulta | Repos | Techo | Semántica de ROL que debe cargar | Licencia del techo | Frescura del techo |
|---|---|---|---|---|---|---|
| **Contenedor** (AAS/IDTA) | `asset administration shell` | **198** | **139★** | **NINGUNA** — es un sobre, le da igual quién lea | `NOASSERTION` ⚠️ | 🔴 2024-04-16 (muerto) |
| **Contenedor, vivo** | `basyx` | 138 | **108★** | ninguna | **MIT** | 🟢 **2026-12-03** |
| **Portador / identificador** | `gs1 digital link` | 101 | 69★ | sólo identidad | **Apache-2.0** (las 5 primeras) | 2024-06-18 / live 2026-11-02 |
| **Evento de trazabilidad** | `EPCIS` | 271 | 51★ | sólo identidad + tiempo | **Apache-2.0** | 2026-01-15 |
| **EL ARTEFACTO DEL DEBER** | `"digital product passport" in:name,description` | **429** | **50★** | **público / operador / autoridad** | **Apache-2.0** | 🔴 **2025-09-18 (15 meses)** |
| **Administrador de permisos** | `digital product passport authority` | **0** | — | sólo rol | — | — |
| **Capa agéntica** | `digital product passport agent LLM` | **0** | — | — | — | — |

***!!! EL TITULAR DEL PASE Y ES DATABLE, NO INTERPRETATIVO: el buque insignia del deber —[`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass), la implementación de referencia de Eclipse/Catena-X, el artefacto DPP abierto más autorizado del mundo, 50★, Apache-2.0— NO RECIBE UN PUSH DESDE EL 2025-09-18. Mientras tanto, la fontanería genérica que tiene DEBAJO recibió commits HOY MISMO: `eclipse-basyx/basyx-java-server-sdk` (84★) y `FraunhoferIOSB/FAAAST-Service` (94★), ambos 2026-12-07. LA CAPA ESPECÍFICA DEL DEBER SE CONGELÓ MIENTRAS SU PROPIO SUSTRATO ACELERABA !!!***

**Las piezas, con el cuerpo de licencia leído byte a byte (12 artefactos, 12/12 verificados):**

| Artefacto del plano | Licencia (bytes / `sha256`) | ★ | Push | Papel en el plano |
|---|---|---|---|---|
| [`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass) | **Apache-2.0** (**11.505 B** / `45d14a408b9d`, `APPENDIX`=1 ⇒ entera + 148 B) | **50** | 🔴 2025-09-18 | **La referencia del deber, y está congelada.** Visor de DPP de Catena-X. |
| [`open-dpp/open-dpp`](https://github.com/open-dpp/open-dpp) | 🟠 **AGPL-3.0** (**34.523 B** / `8486a10c4393`) | 36 | 🟢 **2026-12-07** | **La ÚNICA plataforma DPP completa VIVA, y es copyleft de red.** 19 forks. Creada 2025-09-15. |
| [`eclipse-basyx/basyx-python-sdk`](https://github.com/eclipse-basyx/basyx-python-sdk) | **MIT entera** (**1.087 B** / `44b523c99a9f`, 5 marcadores + `Copyright`) | **108** | 🟢 2026-12-03 | El contenedor AAS en Python. **Control limpio de `T97`.** |
| [`FraunhoferIOSB/FAAAST-Service`](https://github.com/FraunhoferIOSB/FAAAST-Service) | **Apache-2.0** (**11.357 B** / `c71d239df917` = **hash canónico**) | 94 | 🟢 **2026-12-07** | Servidor AAS de Fraunhofer, explícitamente «for Digital Twins». |
| [`eclipse-basyx/basyx-java-server-sdk`](https://github.com/eclipse-basyx/basyx-java-server-sdk) | 🔴 **MIT TRUNCADA POR ARRIBA** (**1.025 B** / `63b46105f769`) — ver `T97` | 84 | 🟢 **2026-12-07** | Servidor AAS en Java. **El fichero de licencia no tiene línea de copyright.** |
| [`admin-shell-io/aas-specs-metamodel`](https://github.com/admin-shell-io/aas-specs-metamodel) | 🔴 **CC-BY-4.0** (**18.651 B** / `0caef66f639a`) | 78 | 2026-12-01 | **El metamodelo AAS (IDTA-01001) bajo licencia de CONTENIDO**, y de él se generan esquemas. |
| [`admin-shell-io/aasx-package-explorer`](https://github.com/admin-shell-io/aasx-package-explorer) | ⚠️ **NOASSERTION** — leer el cuerpo, no la categoría | **139** | 🔴 2024-04-16 | **El techo de todo el plano, y está muerto.** Editor/visor AAS en C#. |
| [`gs1/GS1_DigitalLink_Resolver_CE`](https://github.com/gs1/GS1_DigitalLink_Resolver_CE) | **Apache-2.0** (**11.357 B** / `c71d239df917` = **hash canónico**) | 66 | 2026-11-02 | **El resolutor de identificadores: la pieza de PORTADOR más importante.** Community Edition de GS1. |
| [`gs1/GS1DigitalLinkToolkit.js`](https://github.com/gs1/GS1DigitalLinkToolkit.js) | 🔴 **SIN FICHERO DE LICENCIA** (0/10 sondas; la API declara Apache-2.0) | 20 | 2025-05-01 | Traductor entre cadenas de elementos GS1 y URIs Digital Link. |
| [`openepcis/openepcis-dpp-ready`](https://github.com/openepcis/openepcis-dpp-ready) | ⚠️ **Apache-2.0 TRUNCADA** (**10.758 B** / `517c707d9703`, `APPENDIX`=**0**) | 15 | 🟢 2026-12-01 | **Vocabulario semántico que armoniza GS1 + ESPR**: la única pieza que une las dos capas. **Y 10.758 B es una longitud ya catalogada por `T85`.** |
| [`uncefact/spec-untp`](https://github.com/uncefact/spec-untp) | 🟠 **GPL-3.0** (**35.149 B** / `3972dc9744f6`) | 33 | 2025-11-14 | **UN Transparency Protocol de UN/CEFACT, y un estándar de la ONU publicado bajo GPL.** ⚠️ «Moved to GitLab». |
| [`uncefact/tests-untp`](https://github.com/uncefact/tests-untp) | 🟠 **GPL-3.0** (**35.149 B** / `3972dc9744f6`, mismo cuerpo) | 10 | 🟢 2026-12-02 | Implementaciones simuladas y casos de prueba del UNTP. **La parte viva del UNTP es la de PRUEBAS.** |
| [`batterypass/BatteryPassDataModel`](https://github.com/batterypass/BatteryPassDataModel) | 🔴🔴 **SIN FICHERO DE LICENCIA** (0/10 sondas) | **71** | 2026-09-14 | **El modelo de datos del Battery Pass Project: el artefacto MÁS PUNTUADO del único deber DPP CON FECHA FIRME (18-02-2027), y no tiene licencia.** Ver `T99`. |

⇒ 🟢 **LA REGLA DE COMPRA DE ESTE PLANO, Y ES NUEVA EN ESTA KB: COMPRA EL SOBRE, NO EL PASAPORTE.** La capa permisiva, viva y mantenida por instituciones es el **contenedor AAS** (`basyx-python-sdk` MIT 108★ · `FAAAST-Service` Apache 94★, ambos con push de esta semana) y el **portador GS1** (Apache-2.0 en las cinco primeras filas). **La capa del pasaporte en sí ofrece exactamente dos opciones y ninguna es permisiva-y-viva: Apache-2.0 congelada quince meses, o AGPL-3.0 viva.** Para un cliente institucional eso significa: el DPP se CONSTRUYE sobre sustrato permisivo y se EVITA heredar el artefacto del deber.

## Puerta 17 — los cimientos de la REVOCACIÓN (pase 43, 2026-12-07)

**Por qué entra esta capa.** La KB tenía **1.161 repos** y había censado a fondo cómo se **concede** el acceso (`SCIM` 106 menciones, `entitlement` 68). Nunca había censado cómo se **quita**: `deprovision`, `access review`, `recertification`, `token revocation`, `session termination`, `CAEP`, `shared signals`, `orphan account`, `identity governance` → **0 cada uno** (y los no-nulos aparentes `IGA` 709, `SSF` 31, `RISC` 4 son artefactos de subcadena: `obligación`, `ossf`/`successfactors`, `asteriscos`).

**La pila completa, por capa, con licencia leída del sidebar el 2026-12-07.** Doce filas reales:

### Capa 1 — La norma (se implementa, NO se copia)

| Repo | Licencia | ★ | Qué aporta |
|---|---|---|---|
| [`openid/sharedsignals`](https://github.com/openid/sharedsignals) | 🔴 **SIN FICHERO DE LICENCIA** | 82 | Textos de **SSF 1.0/1.1, CAEP 1.0/1.1, RISC 1.0**. El listado de raíz no trae `LICENSE`/`NOTICE`/`COPYING` |
| [`openid/authzen`](https://github.com/openid/authzen) | 🔴 **SIN FICHERO DE LICENCIA** | 176 | «Proposed standard for an Authorization API» — el lado de la **decisión**, no de la revocación |

⇒ **Regla de uso, dicha claro:** son repos de **especificación** bajo IPR de la OpenID Foundation. **Se leen y se implementan; no se vendorizan.** Un escáner de SBOM los marcará «sin licencia» **y tendrá razón** — no es un falso positivo que haya que silenciar.

### Capa 2 — Receptores y transmisores SSF/CAEP (lo que de verdad revoca)

| Repo | Licencia | ★ | Último push | Rol |
|---|---|---|---|---|
| [`easyssf/easyssf-java`](https://github.com/easyssf/easyssf-java) | **Apache-2.0** | 14 | **2026-12-07** | **Receptor más completo del plano.** Verifica SETs, de-duplica por `jti`, PUSH+POLL, gestión de *streams*, y **reacciones hechas**: `SsfTokenRevocationEventHandler` + `SsfSessionTerminationEventHandler`. Trae **transmisor de PRUEBA** (`easyssf-test`, loopback, firma SETs) |
| [`easyssf/easyssf-go`](https://github.com/easyssf/easyssf-go) | **Apache-2.0** | 0 | **2026-12-07** | Mismo diseño en Go |
| [`easyssf/easyssf-dotnet`](https://github.com/easyssf/easyssf-dotnet) | **Apache-2.0** | 0 | **2026-12-07** | Mismo diseño en .NET |
| [`easyssf/easyssf-python`](https://github.com/easyssf/easyssf-python) | **Apache-2.0** | 0 | 2026-12-05 | Mismo diseño en Python |
| [`easyssf/easyssf-rust`](https://github.com/easyssf/easyssf-rust) | **Apache-2.0** | 0 | 2026-12-05 | Mismo diseño en Rust |
| [`SGNL-ai/caep.dev`](https://github.com/SGNL-ai/caep.dev) | **MIT** | **19** | 2026-07-27 | Receptor SSF en Go. **Techo de estrellas de todo el plano** |
| [`nevzatcirak/sharedsignals`](https://github.com/nevzatcirak/sharedsignals) | **Apache-2.0** | 4 | — | **Implementación de referencia de TRANSMISOR**, CAEP 1.0 + RISC 1.0 |
| [`SGNL-ai/set-transmitter-js`](https://github.com/SGNL-ai/set-transmitter-js) | **MIT** | 1 | 2026-08-17 | Transmisión HTTP de SETs, **cero dependencias** |
| [`SGNL-ai/secevent-js`](https://github.com/SGNL-ai/secevent-js) | **MIT** | 0 | **2026-12-07** | SET (**RFC 8417**) con CAEP/SSF en TS |

🔴 **Agujero estructural de la capa 2, y es el hallazgo que hay que llevar a una propuesta: NO HAY TRANSMISOR DE PRODUCCIÓN EN ABIERTO.** `easyssf` lo admite en su propio README (*«Not included (yet)»*: el transmisor de producción no está; el que trae es de prueba, en loopback). Lo único que se declara transmisor es `nevzatcirak/sharedsignals`, una **implementación de referencia con 4★**. ⇒ **Toda la capa abierta sabe RECIBIR una revocación y ninguna sabe EMITIRLA en serio.** Quien quiera ser *transmitter* hoy lo escribe.

⚠️ **Y una pieza de esa familia ya está ARCHIVADA:** [`easyssf/quarkus-ssf-receiver`](https://github.com/easyssf/quarkus-ssf-receiver) (Apache-2.0, 0★) aparece como **«Public archive»** con fecha 2026-11-03, **mientras el núcleo se empuja en diciembre**. En la misma línea, en SGNL: `pushpull` (MIT, 2★) y `caep-interop` (sin licencia) **archivados**.

### Capa 3 — Reducir y caducar (el sustituto que el mercado eligió de verdad)

| Repo | Licencia | ★ | Qué aporta |
|---|---|---|---|
| [`iann0036/iamlive`](https://github.com/iann0036/iamlive) | **MIT** | **3.4k** | Genera política IAM a partir de llamadas observadas en **AWS, Azure y GCP** (CSM o proxy embebido) |
| [`salesforce/cloudsplaining`](https://github.com/salesforce/cloudsplaining) | 🟡 **BSD-3-Clause** | **2.3k** | Detecta violaciones de mínimo privilegio y emite informe priorizado por riesgo |
| [`salesforce/policy_sentry`](https://github.com/salesforce/policy_sentry) | **MIT** | **2.2k** | «IAM Least Privilege Policy Generator» |
| [`fwdcloudsec/granted`](https://github.com/fwdcloudsec/granted) | **MIT** | **1.8k** | Credenciales AWS de vida corta: **revocación por caducidad** |

### Capa 4 — Donde la revocación aterriza (sesión y proxy)

| Repo | Licencia | ★ | Nota |
|---|---|---|---|
| [`authelia/authelia`](https://github.com/authelia/authelia) | **Apache-2.0** | **29.9k** | «The Single Sign-On Multi-Factor portal for web apps. OpenID Certified™ and Post-Quantum Cryptography Ready». **El punto donde una señal `session-revoked` tiene a quién matar** |
| [`pomerium/pomerium`](https://github.com/pomerium/pomerium) | 🟡 **Apache-2.0 el código / «modified Apache 2.0» las builds oficiales** | 5.1k | Proxy de acceso consciente de identidad y contexto. **Compila desde fuente si la licencia importa** |

🔴 **Lo que queda FUERA del conjunto sobre el que Globant construye, por licencia y no por calidad:** [`gravitational/teleport`](https://github.com/gravitational/teleport) (21.2k★) es **AGPL-3.0** (sólo `/api` es Apache-2.0) y [`nccgroup/PMapper`](https://github.com/nccgroup/PMapper) (1.6k★) es **AGPL-3.0**. **Son las dos piezas más maduras del plano y las dos están cerradas para empotrar.** Dicho explícitamente para que nadie las meta en una propuesta por estrellas.

**Reutilización desde la KB, sin duplicar filas:** en el lado de **gobierno** del ciclo de vida la KB ya traía [`evolveum/midpoint`](https://github.com/evolveum/midpoint) y [`apache/syncope`](https://github.com/apache/syncope) (aprovisionamiento/IGA) y [`keycloak/keycloak`](https://github.com/keycloak/keycloak), [`zitadel/zitadel`](https://github.com/zitadel/zitadel), [`ory/hydra`](https://github.com/ory/hydra) en el lado IdP/OAuth; y [`spiffe/spire`](https://github.com/spiffe/spire) y [`smallstep/certificates`](https://github.com/smallstep/certificates) en el de **caducidad** (SVID/certificados de vida corta). **Lo que ninguna de ellas hacía, y es lo que esta capa añade, es PROPAGAR la revocación a las credenciales ya emitidas.**

## Puerta 18 — los repos fundacionales del DEBER QUE OBLIGA AL PRODUCTOR (pase 44, 2026-12-07) — **DIECISIETE filas reales, el techo del plano es 507★, y la pieza más madura de cada una de las tres jurisdicciones europeas está cerrada para empotrar**

**La capa FUNCIÓN de este plano es la más rica que esta KB ha censado en veinte pases** — y eso es exactamente lo que predice la Puerta 18: lo que la norma *especifica* se implementa, y se implementa bien. Las 17 filas tienen existencia verificada con `repo:owner/name` (**17/17**) y cuerpo de licencia leído por `sha256`.

### Capa 1 — Encadenado, huella y remisión (ES: VERI\*FACTU / TicketBAI)

| Repo | Licencia (cuerpo leído) | ★ | Push | Qué aporta |
|---|---|---|---|---|
| [`mdiago/VeriFactu`](https://github.com/mdiago/VeriFactu) | 🔴 **AGPL-3.0** (**34.523 B** / `8486a10c4393`) | **341** | 2026-11-04 | **La implementación de referencia del plano y la más completa: envío de registros de facturación a la AEAT.** Y está **cerrada para empotrar en producto**. |
| [`josemmo/Verifactu-PHP`](https://github.com/josemmo/Verifactu-PHP) | ✅ **MIT** (**1.125 B** / `f5c59094976d`) | **112** | 2026-12-06 | ★★★ **LA FILA A COMPRAR. La mayor implementación PERMISIVA del deber español, viva (push de ayer), y el MIT más largo leído este pase.** |
| [`Eseperio/verifactu-php`](https://github.com/Eseperio/verifactu-php) | ⚠️ **SIN LICENCIA** (GitHub `NONE`) | 52 | 2026-08-22 | Segunda por estrellas entre las PHP **y sin licencia alguna** ⇒ inutilizable, no por calidad sino por ausencia. |
| [`Barnetik/tbai-php-lib`](https://github.com/Barnetik/tbai-php-lib) | 🔴 **GPL-3.0** (**35.149 B** / `3972dc9744f6`) | 42 | 2026-10-07 | Genera, **firma** y envía facturas TicketBAI. La pieza más madura del País Vasco, copyleft fuerte. |
| [`squareetlabs/LaravelVerifactu`](https://github.com/squareetlabs/LaravelVerifactu) | ✅ **MIT** (`LICENSE.md` **1.107 B** / `2de043796d9f`) | 23 | 2026-06-23 | Paquete Laravel. **La licencia está en `LICENSE.md`, no en `LICENSE`** — ver `1078-R3`. |
| [`emiliopm/verifactu`](https://github.com/emiliopm/verifactu) | ✅ **Apache-2.0** (**11.357 B** / `c71d239df917`) | 15 | ⚠️ **2025-06-11** | Único Apache del deber español **y el único con concesión de patente**. ⚠️ **18 meses sin push: anterior a la Orden HAC/1177/2024 en vigor.** |
| [`invopop/gobl.es.verifactu`](https://github.com/invopop/gobl.es.verifactu) | 🔴 **AGPL-3.0** (**34.523 B** / `8486a10c4393`) | 15 | 2026-11-26 | Convierte GOBL a VERI\*FACTU. Cuerpo de licencia **idéntico byte a byte** al de `mdiago`. |
| [`mybooking-es/verifactu-rb`](https://github.com/mybooking-es/verifactu-rb) | ✅ **MIT** (`LICENSE.txt` **1.088 B** / `3c300e67869f`) | 12 | 2026-10-19 | La única implementación **Ruby** del plano. |
| [`NemonInvocash/verifactu-php`](https://github.com/NemonInvocash/verifactu-php) | ✅ **MIT** (**1.083 B** / `b4b214b7cca8`) | 9 | 2026-07-09 | ★ **La única que cubre VERI\*FACTU *y* TicketBAI en una sola librería** — vale más de lo que dicen sus 9★. |
| [`ecommerce-ventures/ticketbai`](https://github.com/ecommerce-ventures/ticketbai) | ✅ **MIT** (`LICENSE.txt` **1.075 B** / `fcf2d9ea9fc5`) | 7 | ⚠️ **2023-06-22** | TicketBAI permisivo, **3,5 años sin push**. |

### Capa 2 — El formato europeo compartido (FR/DE: Factur-X / ZUGFeRD / XRechnung, EN 16931)

| Repo | Licencia (cuerpo leído) | ★ | Push | Qué aporta |
|---|---|---|---|---|
| [`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject) | ✅ **Apache-2.0** (**18.096 B** / `ba98dd76bda1` — canónico **+ bloque `EXTERNAL COMPONENTS` de PDFBox**) | **507** | 2026-12-04 | ★★★ **Techo del plano. Librería Java, VALIDADOR y herramienta de factura electrónica.** El **validador** es lo que lo distingue: es la única pieza del plano que dice *sí o no* contra EN 16931. |
| [`horstoeko/zugferd`](https://github.com/horstoeko/zugferd) | ✅ **MIT** (**1.066 B** / `abae7cb87036`) | **449** | 2026-11-29 | **La mayor pieza MIT de todo el plano.** ZUGFeRD / XRechnung / Factur-X en PHP. |
| [`gflohr/e-invoice-eu`](https://github.com/gflohr/e-invoice-eu) | 🔴 **WTFPL v2** (**654 B** / `f38cd98c1bf7`) — GitHub informa `NOASSERTION` | 394 | 2026-12-06 | Genera facturas conformes a EN 16931. **Tercer repo del plano por estrellas y el caso de licencia más instructivo: concede MÁS que MIT y es INUTILIZABLE en compras.** Ver abajo. |
| [`akretion/factur-x`](https://github.com/akretion/factur-x) | ⚠️ **NOASSERTION**, cuerpo leído: `LICENSE.txt` **1.508 B** / `cd6f2a43e652`, texto de permiso tipo MIT/BSD | 318 | 2026-11-19 | Librería Python de Factur-X. **1.508 B no es ningún canónico: es un cuerpo propio.** |
| [`atgp/factur-x`](https://github.com/atgp/factur-x) | ✅ **MIT** (**1.047 B** / `33c0793af8b5` — **el MIT más corto de este pase**) | 155 | 2026-11-24 | Factur-X / ZUGFeRD 2.0 en PHP sobre el PDF. |

### Capa 3 — México y Austria

| Repo | Licencia (cuerpo leído) | ★ | Push | Qué aporta |
|---|---|---|---|---|
| [`phpcfdi/sat-ws-descarga-masiva`](https://github.com/phpcfdi/sat-ws-descarga-masiva) | ✅ **MIT** (**1.106 B** / `9bc6e4034dc7`) | **200** | 2026-09-20 | Servicio web de **Descarga Masiva** del SAT. La puerta de entrada al estado fiscal mexicano. |
| [`SAT-CFDI/python-satcfdi`](https://github.com/SAT-CFDI/python-satcfdi) | ✅ **MIT** (`license` **en minúsculas**, **1.056 B** / `a5e6ddb3af78`) | 175 | 2026-12-02 | Genera **y** procesa CFDI del SAT en Python. Vivo. |
| [`eclipxe13/CfdiUtils`](https://github.com/eclipxe13/CfdiUtils) | ✅ **MIT** (**1.111 B** / `b98470879ec4`) | 148 | 2026-11-15 | Utilidades CFDI 3.2 / 3.3 / **4.0** en PHP. |
| [`A-Trust/RKSV`](https://github.com/A-Trust/RKSV) | ✅ **MIT** (**1.064 B** / `c72b11e254d9`) | 25 | 2026-11-04 | ★★ **Documentos y ejemplos de la RKSV austríaca publicados por A-Trust, que es un PRESTADOR ACREDITADO.** El caso raro: el que tiene el estatuto publica el código en MIT — pero publica **la interfaz**, no el estatuto. |
| [`andre-djsystem/ModelagemRTC`](https://github.com/andre-djsystem/ModelagemRTC) | ⚠️ **NOASSERTION**, cuerpo leído **1.696 B** / `b43dbe9980a2` (texto tipo MIT con cláusulas añadidas) | 35 | ⚠️ 2025-10-22 | **Cómo determinar el `cClassTrib` de la reforma tributaria brasileña.** Techo del subplano brasileño y **sin push en 13 meses**, con la obligación ya viva. |

### 🔴 Lo que queda FUERA del conjunto sobre el que Globant construye, por licencia y no por calidad

En **las tres jurisdicciones europeas la pieza más completa está cerrada para empotrar en un producto**: ES → `mdiago/VeriFactu` 341★ **AGPL-3.0**; ES/PV → `Barnetik/tbai-php-lib` 42★ **GPL-3.0**; y en el lado ERP, `garacil/verifactu` 23★ **GPL-3.0** (ver `verticals/solutions.md`). **El patrón es el de `T212` de `energy-kb` y se repite exacto: lo que tiene USUARIOS es lo que se licencia contra el comercio; lo que tiene valor técnico y ningún producto alrededor (los parseadores, los validadores, los generadores de huella) es MIT.** Aquí la frontera cae con precisión quirúrgica entre **remitir a la AEAT** (AGPL, porque es el producto) y **calcular la huella y validar el XML** (MIT, porque no lo es).

🟢 **Y la consecuencia de compra, que es la misma receta que `energy-kb` llamó «tomar del medio de la distribución»: el conjunto permisivo del plano es `horstoeko/zugferd` (449★ MIT) + `josemmo/Verifactu-PHP` (112★ MIT) + `atgp/factur-x` (155★ MIT) + `phpcfdi/sat-ws-descarga-masiva` (200★ MIT) + `SAT-CFDI/python-satcfdi` (175★ MIT) = 1.091★ de cobertura MIT en tres jurisdicciones, sin tocar un solo copyleft.** La única pérdida real es el **validador** de `mustangproject` — que es Apache-2.0 y por tanto **sí** se puede empotrar: es la pieza que no hay que reescribir.

**Reutilización desde la KB, sin duplicar filas:** el pase 17 («el límite del documento fiscal») ya trajo el documento transaccional (CFDI, NF-e, localizaciones fiscales de Odoo) y el pase 36 la declaración consolidada del impuesto mínimo global. **Lo que ninguno de los dos tocaba, y es lo que esta capa añade, es el DEBER SOBRE EL PROGRAMA: el encadenado inalterable, la huella, el registro de eventos y la declaración responsable de quien lo escribió.**

### 🔴 EL ESCÁNER SE EQUIVOCA EN LOS DOS SENTIDOS, Y LOS DOS ERRORES TIENEN SIGNO OPUESTO

[`gflohr/e-invoice-eu`](https://github.com/gflohr/e-invoice-eu) (394★, tercero del plano) se publica bajo la **WTFPL v2** (*Do What The Fuck You Want To Public License*, 654 B / `f38cd98c1bf7`). Es, en intención, **más permisiva que MIT**: concede todo sin condición alguna. Y es, en la práctica, **inutilizable en una propuesta a cliente**:

- **no está aprobada por la OSI**, de modo que falla la mayoría de las políticas corporativas de software libre;
- **no tiene cláusula de exclusión de garantía** — a diferencia de MIT, no excluye la responsabilidad del autor, lo que es precisamente lo que el departamento legal del cliente busca en un `LICENSE`;
- **no tiene concesión de patente**;
- GitHub la informa como **`NOASSERTION`**, es decir, el escáner la cuenta como *«sin licencia»* y el build **se detiene**.

★★★ **Y aquí está el par que cierra la regla `1075-R1` de esta flota.** `1075-R1` decía: *una licencia Creative Commons sobre código es PEOR que ninguna, porque el escáner la registra como «con licencia» y el build PASA.* La WTFPL es su **imagen especular exacta**: el escáner la registra como «sin licencia» y el build **FALLA**, aunque conceda más derechos que cualquier licencia de la lista. ⇒ 🟢 **REGLA NUEVA, `1078-R5`: el campo `license.spdx_id` se equivoca en AMBAS direcciones y los dos errores tienen signo opuesto — un falso PERMISO (CC-BY-NC, Fair Source) y un falso RECHAZO (WTFPL, Unlicense en algunas políticas). Ninguna auditoría de licencias que sólo mire el badge es válida, ni para aceptar ni para descartar.** El coste práctico: **394★ de código conforme a EN 16931 que nadie puede meter en una propuesta, y no por un defecto de derechos sino por un defecto de REDACCIÓN.** Si se necesita esa funcionalidad, la ruta es `ZUGFeRD/mustangproject` (Apache-2.0, con patente) o `horstoeko/zugferd` (MIT).

## Puerta 19 — los repos fundacionales del DEBER CON RELOJ (pase 45, 2026-12-08) — **DIECISIETE filas reales, el sustrato está COMPLETO y es PERMISIVO porque lo pagó un gobierno, y aun así ninguna de sus 57.152 líneas de esquema sabe decir CUÁNDO SE ENTERÓ EL OBLIGADO**

El sustrato de este plano tiene una forma que no se había medido en los dieciocho anteriores: **está entero, está bien licenciado y no le falta una integración — le falta un CAMPO.**

### 🅰 El estándar y su utillaje — el BSI alemán pagó la capa permisiva del plano

| Repo | Licencia (leída en bytes) | ★ | Empuje | Qué aporta |
|---|---|---|---|---|
| [oasis-tcs/csaf](https://github.com/oasis-tcs/csaf) | **ninguna de software**: `LICENSE.md` 1.372 B / `12619b43b0c1` es HTML y remite al **modo de No-Asserción de OASIS** | 231 | 2026-12-03 | **El estándar CSAF 2.0 y su esquema JSON.** El artefacto que la norma europea quiere. |
| [gocsaf/csaf](https://github.com/gocsaf/csaf) | **Apache-2.0** en `LICENSES/Apache-2.0.txt` 10.280 B / `074e6e32c86a` (API dice `NONE`) | 73 | 2026-12-06 | **Implementación de referencia del BSI**: descargador, proveedor, validador, comprobador de conformidad. |
| [BSI-Bund/secvisogram](https://github.com/BSI-Bund/secvisogram) | **Apache-2.0** 11.401 B / `1743a32fa500` (1.585 palabras) | 34 | 2026-12-05 | **Editor web de avisos CSAF.** Lo que un humano usa para redactar el documento. |
| [secvisogram/csaf-validator-lib](https://github.com/secvisogram/csaf-validator-lib) | **Apache-2.0** 11.397 B / `d50c013501db` | 5 | 2026-12-07 | Biblioteca de validación: pruebas obligatorias, opcionales e informativas. |
| [secvisogram/csaf-validator-service](https://github.com/secvisogram/csaf-validator-service) | **Apache-2.0** | 3 | 2026-12-04 | La misma validación como servicio HTTP. |
| [secvisogram/csaf-cms-backend](https://github.com/secvisogram/csaf-cms-backend) | **MIT** 1.133 B / `f7a449f78c6a` (176 palabras) | 12 | 2026-12-07 | Gestor de contenidos de avisos: **flujo de aprobación con estados**. |
| [csaf-tools/CVRF-CSAF-Converter](https://github.com/csaf-tools/CVRF-CSAF-Converter) | **MIT** 1.123 B / `7d0166493cd0` | 9 | 2026-12-07 | Convierte el formato anterior (CVRF) a CSAF. La puerta de la migración. |

⇒ 🟢 **La capa mejor licenciada del plano suma 367★ y está pagada por el BSI (Oficina Federal Alemana de Seguridad de la Información): seis de siete piezas son Apache-2.0 o MIT, con concesión de patente en las cinco Apache.** **Segundo plano consecutivo de esta KB en que el utillaje permisivo del deber europeo lo financia un Estado y no un fabricante** (el pase 44 lo midió en la factura electrónica). **Para una propuesta esto es la mejor noticia posible: no hay que negociar con nadie y no hay cláusula comercial que revisar.**

### 🅱 El formato de la excepción (VEX) y el esquema del dato

| Repo | Licencia | ★ | Qué aporta |
|---|---|---|---|
| [openvex/vexctl](https://github.com/openvex/vexctl) | **Apache-2.0** 11.357 B / `c71d239df917` (**re-confirmación**, 47 menciones ya en la KB) | 220 | Crea, transforma y **atesta** metadatos VEX. |
| [openvex/spec](https://github.com/openvex/spec) | **CC0-1.0** 7.048 B / `a2010f343487` | 202 | La especificación OpenVEX. **CC0 sobre una ESPECIFICACIÓN: sin concesión de patente.** |
| [openvex/go-vex](https://github.com/openvex/go-vex) | **Apache-2.0** | 75 | Módulo Go para generar y transformar documentos VEX. |
| [ossf/osv-schema](https://github.com/ossf/osv-schema) | **Apache-2.0** 11.357 B / `c71d239df917` (re-confirmación) | 280 | Esquema OSV: el formato de vulnerabilidad de la OpenSSF. |
| [CERTCC/vultron](https://github.com/CERTCC/vultron) | **MIT (SEI)** 3.971 B / `91ed9a879678` | 22 | **El único artefacto del plano con una MÁQUINA DE ESTADOS de divulgación coordinada.** Carnegie Mellon. |

🆕 **Forma de licencia nueva para la taxonomía: *MIT con bloque de terceros y de patrocinio público*.** El `LICENSE.md` de `vultron` son **3.971 B** donde el MIT canónico ronda los 1.060-1.130: lleva la concesión MIT íntegra, firmada **«Copyright © 2026 Carnegie Mellon University and Contributors»**, y después un bloque **`ACKNOWLEDGEMENTS AND DISCLAIMERS`** que (a) traslada al usuario el cumplimiento de las licencias del *Third Party Software*, (b) declara a los licenciantes terceros **beneficiarios terceros intencionados** del contrato, y (c) remite a `third_party/` con una licencia por fichero. ⇒ **Es el inverso del exceso de bytes que el pase 44 leyó en `mustangproject` (allí el exceso era el aviso de los componentes empotrados): aquí el exceso es una CESIÓN DE RESPONSABILIDAD más una ESTIPULACIÓN A FAVOR DE TERCERO. El MIT de 1.065 B concede; este, además, OBLIGA. Léase antes de empotrarlo.**

### 🅲 La recolección y la correlación — y el único que mide tiempo

| Repo | Licencia | ★ | Qué aporta |
|---|---|---|---|
| [anchore/grype](https://github.com/anchore/grype) | **Apache-2.0** | 13.427 | Escáner de vulnerabilidades de imágenes y sistemas de ficheros. El techo permisivo del sustrato. |
| [vulnerability-lookup/vulnerability-lookup](https://github.com/vulnerability-lookup/vulnerability-lookup) | AGPL-3.0 | 629 | Correlación rápida de vulnerabilidades entre fuentes. |
| [chainloop-dev/chainloop](https://github.com/chainloop-dev/chainloop) | **Apache-2.0** | 623 | Recoge señales del ciclo de vida y **firma atestaciones**. La cadena de custodia. |
| [google/timesketch](https://github.com/google/timesketch) | **Apache-2.0** | 3.474 | **Análisis forense colaborativo de LÍNEAS DE TIEMPO. Lo más cercano a un reloj que hay en abierto, y es forense retrospectivo, no de plazo.** |
| [Velocidex/velociraptor](https://github.com/Velocidex/velociraptor) | **AGPL-3.0 TRUNCADO** 26.863 B / `7ac06516da1f` — 12 de 18 secciones, **§13 *Remote Network Interaction* AUSENTE** | 4.585 | Recolección y caza en flota. Ver el aviso de licencia abajo. |

### 🥇🥇🥇 EL HALLAZGO QUE ESTRUCTURA EL PLANO, MEDIDO SOBRE EL ESQUEMA Y NO SUPUESTO: CSAF NO TIENE CAMPO PARA «CUÁNDO ME ENTERÉ»

Descargué el esquema JSON de CSAF 2.0 (`csaf_2.0/json_schema/csaf_json_schema.json`, **57.152 B**) y lo leí campo a campo.

**`document.tracking` — campos OBLIGATORIOS:** `current_release_date`, `id`, `initial_release_date`, `revision_history`, `status`, `version`.

**Censo de términos sobre los 57.152 B del esquema completo:**

| Término | Apariciones |
|---|---|
| `aware` / `awareness` | **0** / **0** |
| `detect` | **0** |
| `notif` | **0** |
| `deadline` | **0** |
| `incident` | **0** |
| `regulat` | **0** |
| `exploit` | 1 |
| `report` | 1 |
| `discover` | **5** |

⚠️ **Y los 5 de `discover`, atribuidos uno por uno:** **2** son el valor `"discoverer"` del enumerado de **ROLES** de parte implicada, y **3** son el campo `vulnerabilities[].discovery_date`, cuya descripción literal en el esquema es *«Holds the date and time the vulnerability was originally **discovered**»*.

⇒ ***!!! **ESE CAMPO NO SIRVE, Y LA RAZÓN ES PRECISA: (1) ES OPCIONAL — no está en ninguna lista `required`; (2) CUELGA DE LA VULNERABILIDAD, NO DEL DOCUMENTO NI DEL FABRICANTE; y (3) SU SEMÁNTICA ES *«DESCUBIERTA ORIGINALMENTE»*, es decir **cuándo el mundo supo de ella** — mientras TODOS los relojes de este plano corren desde que **ESTE obligado tuvo CONSCIENCIA de la EXPLOTACIÓN ACTIVA**. Son dos acontecimientos distintos y pueden separarse años. LAS ÚNICAS FECHAS OBLIGATORIAS DE CSAF SON FECHAS DE **PUBLICACIÓN** (`initial_release_date`, `current_release_date`), QUE ES EL INSTANTE QUE EL OBLIGADO CONTROLA — justo el que no prueba nada ante el regulador.*** !!!***

🟢 **Y aquí está la segunda mitad, que es la que convierte el hallazgo en vendible en vez de en queja:** es **exactamente la pregunta de diligencia que `energy` 37 formuló como *«¿el vertical tiene la MAGNITUD o sólo la ENTIDAD?»*** — allí NetBox modelaba vatios de placa y el deber pedía kilovatios-hora medidos (W contra Wh). **Aquí CSAF modela el instante de PUBLICACIÓN y el deber pide el instante de CONSCIENCIA.** ⇒ **No hay que sustituir el estándar ni esperar a CSAF 2.1: hay que poner la marca de tiempo de consciencia AL LADO, atestada e inmutable, y referenciar el documento CSAF desde ella** (`Receta 125`). **Tercera vez que esta flota resuelve un hueco de esquema SIN tocar el esquema ajeno, y la razón es siempre la misma: así el upstream nunca rompe el expediente.**

### 🔴 AVISO DE LICENCIA QUE HAY QUE LEER ANTES DE PROPONER `velociraptor` A UN CLIENTE

El `LICENSE` de [`Velocidex/velociraptor`](https://github.com/Velocidex/velociraptor) (4.585★, empuje del día) tiene **26.863 B** contra los **34.020 B / `d8a6cc31abc1`** del AGPL-3.0 canónico de SPDX, y **no es un reajuste de márgenes**: tiene **12 secciones numeradas (0–11) frente a 18**, y las cadenas `Remote Network Interaction` (§13), `No Surrender of Others' Freedom` (§12), `Disclaimer of Warranty` (§15) y `Limitation of Liability` (§16) aparecen **0 veces**. Salta de `11. Patents` a `END OF TERMS AND CONDITIONS`.

**Qué significa en la práctica, sin exagerar:** la licencia que el proyecto *declara* es AGPL-3.0 y el preámbulo Affero está íntegro (11 apariciones de `Affero`), de modo que la **intención** no está en duda. Lo que falta es el **TEXTO OPERATIVO** de la obligación de red y de las dos exclusiones. ⇒ **Para un cliente: no es utilizable como prueba de los términos. Si se propone velociraptor, se cita el AGPL-3.0 canónico por su identificador SPDX y se deja constancia de que el fichero del repo está incompleto; y si el despliegue es como servicio, el §13 se analiza sobre el texto canónico, porque el del repo no lo contiene.** Alternativas permisivas para la misma función: `google/timesketch` (Apache-2.0, 3.474★) para la línea de tiempo y `chainloop-dev/chainloop` (Apache-2.0, 623★) para la atestación.

### ⚠️ Límites de este bloque

- **El esquema leído es CSAF 2.0.** No medí **CSAF 2.1**, que el comité tiene en curso; **es posible que incorpore semántica de consciencia y eso cambiaría el hallazgo central.** Es el ítem más barato y de mayor valor que dejo abierto (`1079-G1`).
- Leí **el esquema JSON**, no la especificación en prosa ni los perfiles. Un perfil podría exigir `discovery_date`; no lo comprobé.
- `grype`, `chainloop`, `timesketch`, `vulnerability-lookup`, `go-vex` y `csaf-validator-service` **no tienen su cuerpo de licencia leído en bytes** en este pase: la fila reporta el badge de la API, marcado como tal.

## Puerta 20 — los repos fundacionales del DEBER DE DEJAR MARCHAR AL CLIENTE (pase 46, 2026-12-08) — **DIEZ filas reales y 387.572★: el sustrato de la portabilidad es el más maduro y más permisivo que esta KB ha medido en 46 pases, y por eso el cuello de botella del plano NO ES TÉCNICO**

**El sustrato que el art. 30 necesita por debajo ya existe, está mantenido y es casi todo permisivo.** Todas las cifras son de la API de GitHub del **2026-12-08**, y las diez URL se verificaron **vivas por `git ls-remote --exit-code`**.

| Capa | Repo | ★ | forks | Licencia | Último push | Para qué sirve en este plano |
|---|---|---|---|---|---|---|
| Orquestación portátil | [`kubernetes/kubernetes`](https://github.com/kubernetes/kubernetes) | **129.005** | 45.078 | **Apache-2.0** | 2026-12-08 | El único contrato de despliegue que las cuatro nubes implementan. Es **la** respuesta práctica a «equivalencia funcional» sin depender de que la dé el proveedor. |
| Movimiento de datos | [`rclone/rclone`](https://github.com/rclone/rclone) | **61.637** | 5.828 | **MIT** | 2026-12-08 | Copia objeto a objeto entre S3 y todo lo compatible. **Es el ejecutor real del art. 25(2)(g)** (recuperación en ≥30 días naturales). |
| Almacén de destino | [`minio/minio`](https://github.com/minio/minio) | **61.310** | 8.412 | **AGPL-3.0** | **2026-04-24** | Destino S3-compatible auto-alojado. ⚠️ **SIN PUSH DESDE HACE SIETE MESES Y MEDIO — la fila más estrellada y la más estancada del sustrato; no la propongas sin decirlo.** |
| Motor analítico | [`duckdb/duckdb`](https://github.com/duckdb/duckdb) | **43.882** | 4.277 | **MIT** | 2026-12-08 | Consulta local sobre Parquet/Iceberg: rompe la dependencia del almacén analítico del proveedor. |
| Infraestructura como código | [`opentofu/opentofu`](https://github.com/opentofu/opentofu) | **31.127** | 1.466 | **MPL-2.0** | 2026-12-08 | La definición de la infraestructura **fuera** del proveedor. Fork de Terraform tras el cambio a BSL. |
| Formato de intercambio | [`apache/arrow`](https://github.com/apache/arrow) | **17.493** | 4.533 | **Apache-2.0** | 2026-12-08 | «Formato legible por máquina» del art. 30 con semántica, no sólo CSV. |
| Plano de control multinube | [`crossplane/crossplane`](https://github.com/crossplane/crossplane) | **12.307** | 1.315 | **Apache-2.0** | 2026-12-08 | Declarar «una base de datos» y que la plataforma elija el proveedor: la pieza que convierte la portabilidad en diseño y no en proyecto. |
| Colocación de cargas | [`skypilot-org/skypilot`](https://github.com/skypilot-org/skypilot) | **10.943** | 1.395 | **Apache-2.0** | 2026-12-08 | Ejecuta la misma carga en la nube que salga mejor. El caso del art. 34(2) (uso **en paralelo**). |
| Respaldo y traslado | [`velero-io/velero`](https://github.com/velero-io/velero) | **10.403** | 1.660 | **Apache-2.0** | 2026-12-08 | Copia y restauración de recursos y volúmenes de Kubernetes entre clústeres. Movimiento **periódico**, no portabilidad viva. |
| Tabla abierta | [`apache/iceberg`](https://github.com/apache/iceberg) | **9.474** | 3.742 | **Apache-2.0** | 2026-12-08 | Que el *data lake* siga siendo legible después del cambio. |

**Suma: 387.572★ · 9 de 10 permisivas o débilmente copyleft (sólo MinIO es AGPL) · 9 de 10 con push de HOY.**

⇒ ***!!! **PRIMERA VEZ EN 46 PASES QUE EL SUSTRATO DE UN DEBER ESTÁ COMPLETO, PERMISIVO Y VIVO. Y la conclusión comercial es la contraria a la habitual: el plano NO necesita que Globant escriba infraestructura. Todo lo que hace falta para MOVER los datos existe y es gratis. Lo que no existe es el EXPEDIENTE que prueba que el movimiento cumplió los plazos del art. 25 — y eso son 5★ en el mundo.*** !!!*** 📌 **Regla de encuadre: cuando el sustrato está completo, el entregable no es una plataforma, es la PRUEBA.**

### 🥇🥇🥇 Metrología de licencias del pase 46 — **la constante AGPL-3.0 queda ANCLADA, y `NOASSERTION` gana sus causas QUINTA y SEXTA, con consecuencias comerciales OPUESTAS**

Nueve cuerpos de licencia leídos byte a byte de `raw.githubusercontent.com`, con `wc -c`, `wc -w` y `sha256` del texto **colapsado** (`tr -d '[:space:]'`), según exige `1079-R1`.

| Repo | Fichero | B crudos | Palabras | `sha256` colapsado | Lectura |
|---|---|---|---|---|---|
| [`oliverschmidtprietz/EU-Data-Act`](https://github.com/oliverschmidtprietz/EU-Data-Act) | `LICENSE.txt` | 34.523 | 5.535 | `a3693c3e84ec` | AGPL canónica |
| [`escapecloud/cloudexit`](https://github.com/escapecloud/cloudexit) | `LICENSE` | 34.523 | 5.535 | `a3693c3e84ec` | AGPL canónica |
| [`cloudogu/ces-importer`](https://github.com/cloudogu/ces-importer) | `LICENSE` | 34.523 | 5.535 | `a3693c3e84ec` | AGPL canónica |
| [`afkzonagroup/offramp`](https://github.com/afkzonagroup/offramp) | `LICENSE` | **35.126** | **5.616** | `d86759b8835c` | **AGPL + 603 B por REFERENCIA** |
| [`counselos/eu-data-act`](https://github.com/counselos/eu-data-act) | `LICENSE` | **37.596** | **5.946** | `2c1df1afd073` | **AGPL + 3.073 B de DESCARGO** |
| [`jabrena/plinth`](https://github.com/jabrena/plinth) | `LICENSE` | 11.357 | 1.581 | `ddacef491153` | Apache canónica |
| [`moveinfra/cloud-exit-cost-analyzer`](https://github.com/moveinfra/cloud-exit-cost-analyzer) | `LICENSE` | **11.358** | 1.581 | `ddacef491153` | Apache canónica, variante de formato |
| [`manea/dataactkit`](https://github.com/manea/dataactkit) | `LICENSE` | 1.072 | 169 | `0a475389ceae` | MIT |
| [`dragonincjp-droid/...auditor`](https://github.com/dragonincjp-droid/eu-data-act-saas-switching-auditor) | `LICENSE` | 1.082 | 170 | `28fe6ec50847` | MIT |

🟢 **`2046-R1` — AGPL-3.0 ANCLADA: `34.523 B` crudos / `5.535` palabras / colapsado `a3693c3e84ec`, desde TRES DUEÑOS INDEPENDIENTES.** Dos comparten incluso el `sha256` **crudo** (`8486a10c4393`); el tercero difiere en crudo (`0d96a4ff68ad`) y **colapsa idéntico** ⇒ la diferencia es **sólo espacios en blanco**. `Remote Network Interaction` (§13) presente **×1 en los cuatro** cuerpos AGPL del pase.

⚠️ **REFINAMIENTO —NO refutación— DE UNA CONSTANTE HEREDADA.** El pase 45 citó **34.020 B** como «AGPL-3.0 canónica de SPDX». Yo mido **34.523 B** en tres dueños reales: **503 B de diferencia**. Las dos cifras pueden convivir, porque las plantillas de SPDX y el texto que la FSF publica **trazan la frontera del apéndice «*How to Apply These Terms*» en sitios distintos**. 🟢 **Y la conclusión del pase 45 sobre `Velocidex/velociraptor` SE SOSTIENE IGUAL O MÁS FUERTE: sus 26.863 B están muy por debajo de AMBAS referencias**, y su recuento de secciones (12 de 18) es la prueba que no depende de bytes. 📌 **Regla: antes de llamar «canónica» a una longitud, di de QUÉ EDITOR la tomaste; la de SPDX y la de la FSF no son el mismo fichero.**

🟢 **`1079-R2` REPRODUCIDA EN DOS TESTIGOS FRESCOS DEL MISMO PASE:** `plinth` **11.357 B / `c71d239df917`** y `moveinfra` **11.358 B / `cfc7749b96f6`**, **las dos con 1.581 palabras y las dos colapsando a `ddacef491153`** ⇒ **una sola identidad Apache con dos variantes de formato**, tal como dejó escrito el pase 45. 🟢 **`1079-R5` confirmada en MIT:** 1.072 B/169 palabras contra 1.082 B/170 ⇒ hashes colapsados **distintos**, porque MIT **empotra la línea de titular**.

### 🔴🔴 `2046-R2` — LA QUINTA CAUSA DE `NOASSERTION` ES LA PEOR DE TODAS: **LA RESTRICCIÓN NO ESTÁ EN EL FICHERO QUE MIDES**

`afkzonagroup/offramp` tiene el cuerpo AGPL **íntegro** (las 18 secciones, §13 incluido). Los **603 B** de más son **un preámbulo que incorpora términos adicionales del §7(b) DESDE OTRO FICHERO**:

> *«…under the terms of the GNU Affero General Public License version 3 … (AGPL-3.0-only), **with the additional terms under section 7 of that licence set out in LICENSE-ADDITIONAL-TERMS.md**. A commercial licence without the AGPL obligations is available from MB AFKzona Group; see COMMERCIAL.md.»*

Leí los dos ficheros citados (**`LICENSE-ADDITIONAL-TERMS.md` 1.843 B** y **`COMMERCIAL.md` 1.621 B**, ambos HTTP 200). El término adicional **no restringe el código: restringe EL ENTREGABLE.**

⇒ ***!!! **`2046-R2`: UN CUERPO DE LICENCIA PUEDE SER CANÓNICO AL BYTE Y AUN ASÍ ESTAR RESTRINGIDO, PORQUE EL §7 DE LA AGPL PERMITE INCORPORAR TÉRMINOS POR REFERENCIA. La sonda de bytes contra la constante de la familia —el mejor instrumento que tiene esta flota— ve 603 B de preámbulo y los descarta como cabecera de copyright. HAY QUE LISTAR EL ÁRBOL Y BUSCAR `LICENSE-*`, `COMMERCIAL*` y `TRADEMARKS*`, NO SÓLO LEER `LICENSE`.*** !!!***

🔵 **`2046-R3` — y la sexta causa es inocua, lo que hace el badge aún menos informativo.** `counselos/eu-data-act` también sale `NOASSERTION`, y sus **3.073 B** de más son un **DESCARGO DE RESPONSABILIDAD PROFESIONAL** («*this Skill is not a substitute for legal advice…*»), que **no restringe nada**. ⇒ **El mismo `NOASSERTION` cubre una PUERTA DE PAGO y un AVISO DE MALA PRAXIS, y el badge no los distingue. Las causas conocidas suben a SEIS** (puntero, metadato sin bytes, no-asserción real, cuerpo truncado, **incorporación por referencia**, **nota ajena a la licencia**).

### ⚠️ `2046-R4` — UNA REGLA DE MÉTODO QUE ESTE PASE SE AHORRÓ PUBLICAR UN 404 POR APLICARLA

Iba a escribir `vmware-tanzu/velero` de memoria. **`search/repositories` no devuelve NADA para ese `repo:`** — la organización se renombró y el proyecto vive en **[`velero-io/velero`](https://github.com/velero-io/velero)**. 📌 **Ningún slug se escribe de memoria: todos se resuelven. Un repo famoso es MÁS propenso a este fallo, no menos, porque lleva más años para haberse movido.** ⚠️ **Nota de alcance del canal:** en esta sesión `repos/{owner}/{repo}` está **fuera del ámbito de GitHub concedido** y responde con error de acceso para repos de terceros; **todos los hechos por repo de este pase salen de `search/repositories` con el cualificador `repo:owner/name`**, que sí funciona, y las licencias de `raw.githubusercontent.com`.

## Puerta 21 — el sustrato del informe estructurado al regulador (pase 47, 2026-12-10)

> Metadatos por `search/repositories` el **2026-12-10**; vivacidad por **código de salida** de `git ls-remote`
> (todas las filas **LIVE**); licencias `NOASSERTION` **resueltas leyendo bytes**. La columna de empuje está
> porque en este plano **la pieza con más estrellas de APAC está abandonada desde 2020** y eso decide la arquitectura.

| Capa | Repo | ★ | forks | Licencia **real** | Empuje | Qué aporta a la Puerta 21 |
|---|---|---|---|---|---|---|
| **Motor de referencia** | [`Arelle/Arelle`](https://github.com/Arelle/Arelle) | **266** | **361** | 🟢 **Apache-2.0 POR REFERENCIA** (`LICENSE.md` 3.990 B / `0ab43a73de0e`; la insignia dice `NOASSERTION`) | 2026-12-09 | El validador XBRL/iXBRL del que deriva el ecosistema — **más forks que estrellas**. Valida ESEF **y** SEC. **Lee `2047-R1` antes de empotrarlo.** |
| **EDGAR, lectura** | [`dgunning/edgartools`](https://github.com/dgunning/edgartools) | **2.938** | 547 | 🟢 **MIT** (en **`LICENSE.txt`**, 1.100 B / `249fb5021f07`) | **2026-12-10** | 10-K, 8-K, XBRL, formularios 3/4/5. **El techo de todo el plano, y es permisivo y vivo hoy.** |
| **EDGAR, descarga masiva** | [`sec-edgar/sec-edgar`](https://github.com/sec-edgar/sec-edgar) | **1.426** | 327 | 🟢 **Apache-2.0** | 2025-12-09 | Descarga **todos** los expedientes periódicos de EDGAR. **Es la cuarta puerta hecha código.** |
| **Parseo XBRL** | [`greedo/python-xbrl`](https://github.com/greedo/python-xbrl) | **235** | 74 | 🟢 **Apache-2.0** | 2026-04-21 | Parser XBRL en Python, veterano. ⚠️ Su control positivo es `README.rst`, no `README.md`. |
| **EDINET (Japón)** | [`BuffettCode/edinet_xbrl`](https://github.com/BuffettCode/edinet_xbrl) | **140** | 33 | 🟢 **Apache-2.0** | 🔴 **2020-10-30** | Descargador/parser XBRL de EDINET. **Techo de APAC y ABANDONADO HACE SEIS AÑOS: no lo pongas en una propuesta como si estuviera vivo.** |
| **EDINET, la pieza viva** | [`matthelmer/edinet-tools`](https://github.com/matthelmer/edinet-tools) | **61** | 9 | 🟢 **MIT** (1.071 B / `382c3b345f55`) | **2026-10-13** | 42 tipos de documento japoneses tipados. **Ésta es la que se usa, no la de 140★.** |
| **Banco de pruebas APAC** | [`SakanaAI/EDINET-Bench`](https://github.com/SakanaAI/EDINET-Bench) | **37** | 6 | 🟢 **Apache-2.0** | 2026-03-06 | **ICLR 2026**: evalúa LLM sobre tareas financieras japonesas difíciles. **La prueba de que un corpus en bloque produce investigación.** |
| **Corpus APAC** | [`SakanaAI/edinet2dataset`](https://github.com/SakanaAI/edinet2dataset) | **41** | 8 | 🟢 **Apache-2.0** | 2026-03-06 | Construye el *dataset* financiero desde EDINET. El par del anterior. |
| **XBRL multiuso** | [`dgm9704/Xoxo`](https://github.com/dgm9704/Xoxo) | **31** | 14 | ⚠️ **LGPL-3.0** | 2026-05-29 | Lee, escribe, **compara** y convierte informes XBRL. **El único que ESCRIBE**, y es copyleft débil. |
| **ESEF, extracción** | [`ggravlingen/pyesef`](https://github.com/ggravlingen/pyesef) | **13** | 8 | 🟢 **MIT** (1.073 B / `4fa9d3223475`) | 2026-01-03 | Extrae información de ficheros XBRL en formato ESEF. **Techo mundial del ESEF dedicado: trece estrellas.** |
| **ESEF, el regulador** | [`European-Securities-Markets-Authority/esef_toolkit`](https://github.com/European-Securities-Markets-Authority/esef_toolkit) | **9** | **0** | ⚠️ **EUPL-1.2** | 2025-09-25 | **ESMA publica su propia herramienta en abierto.** 🔴 **0 forks**, y **EUPL-1.2 es copyleft con compatibilidad por lista** — no es «permisiva» por ser europea. |
| **ESEF, manejo general** | [`reeyarn/openesef`](https://github.com/reeyarn/openesef) | **11** | 1 | 🔴 **GPL-3.0** | 2026-07-12 | Manejo de expedientes XBRL que siguen ESEF. Copyleft fuerte. |
| **LATAM, corpus** | [`robertoecf/OpenFinData`](https://github.com/robertoecf/OpenFinData) | **14** | 3 | 🟢 **MIT** | **2026-12-07** | Infraestructura abierta sobre los datos financieros públicos de la **CVM** brasileña. **Supera a `pyesef` por una estrella: la sexta falsificación de «LATAM va detrás».** |
| **ERP de partida** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **1.178** | 775 | 🟢 **Apache-2.0** (+ `NOTICE` de 166 B, **que no restringe nada**) | 2026-12-08 | ERP/CRM de la ASF. **El único de 12 repos sondeados con fichero hermano de licencia** (`2047-R4`). |

⇒ ***EL SUSTRATO DEL LADO DESCARGABLE ESTÁ COMPLETO Y ES PERMISIVO (2.938★ + 1.426★ + 235★, MIT y Apache). EL DEL LADO NO PUBLICADO NO EXISTE.*** 🔵 **Y el reparto por licencia va contra la intuición: lo americano y lo japonés es MIT/Apache; lo europeo de este plano es EUPL-1.2, GPL-3.0 y LGPL-3.0 — las tres con condiciones. En este plano, *el código europeo es el que menos se puede empotrar.***

### ⚠️ Lo que este sustrato NO tiene, y es el encargo

**No existe, en ningún repositorio abierto medido, un serializador del `REMITTable`-equivalente de DORA: el art. 28 exige xBRL-CSV contra la taxonomía de la EBA y NO HAY NI UN VALIDADOR ABIERTO QUE LO COMPRUEBE** (el techo de `DORA register of information` es **1★** y ninguna de las 29 filas valida contra taxonomía). ⇒ **Receta 136.**

## Puerta 22 — el sustrato del deber de tener licencia por cada asiento (pase 48, 2026-12-10) — **QUINCE filas reales y 61.912★, pero repartidos al revés: el sustrato del DESCUBRIMIENTO está completo y maduro, el del DERECHO A USAR no existe, y los 3 repos que lo intentan suman 0★**

El plano se parte en **tres capas** y la asimetría entre ellas **es** el hallazgo. Todo verificado hoy, 2026-12-10: existencia por `search/repositories`, liveness por `git ls-remote --exit-code`, y **licencia leída por bytes desde `raw.githubusercontent.com` exigiendo un *token* de contenido positivo antes de aceptarla** (`2048-R5` explica por qué el HTTP 200 no basta).

### Capa A — descubrimiento e inventario: COMPLETA, MADURA y en su mayoría COPYLEFT

| Repo | Licencia | ★ | Tamaño | Qué aporta |
|---|---|---|---|---|
| [`netbox-community/netbox`](https://github.com/netbox-community/netbox) | **Apache-2.0** (10.174 B `0d542e0c8804`) | 22.062 | 243.414 KB | fuente de verdad de infraestructura; **la única pieza grande y PERMISIVA de la capa** |
| [`grokability/snipe-it`](https://github.com/grokability/snipe-it) | **AGPL-3.0** (34.519 B `91b65277959e`) | 15.359 | — | gestión de activos con asientos, consumo y renovaciones ⚠️ handle antiguo `snipe/snipe-it` |
| [`glpi-project/glpi`](https://github.com/glpi-project/glpi) | **GPL-3.0** | 6.729 | 1.270.679 KB | activos + ITIL; el que el cliente europeo ya tiene instalado |
| [`allegro/ralph`](https://github.com/allegro/ralph) | **Apache-2.0** (11.351 B `2109aae22860`) | 2.532 | 40.395 KB | CMDB de centro de datos y *back office*; **permisiva** |
| [`OCSInventory-NG/OCSInventory-ocsreports`](https://github.com/OCSInventory-NG/OCSInventory-ocsreports) | **GPL-2.0** | 256 | 101.416 KB | inventario de software instalado por agente |

🔵 **Lectura de encargo: el descubrimiento es un problema resuelto y lo resolvió el copyleft.** Si necesitas una base permisiva para empotrar y revender, **solo `netbox` (22.062★) y `ralph` (2.532★) te sirven**; `snipe-it` es AGPL-3.0 y `glpi` GPL-3.0, lo que decide la arquitectura antes que cualquier criterio técnico.

### Capa B — conformidad de licencias OPEN SOURCE: GRUESA, PERMISIVA y 14.972★ — pero **resuelve el deber equivocado**

| Repo | Licencia | ★ | Qué aporta |
|---|---|---|---|
| [`anchore/syft`](https://github.com/anchore/syft) | **Apache-2.0** (11.357 B `c71d239df917`) | 10.043 | genera SBOM desde imágenes y ficheros |
| [`aboutcode-org/scancode-toolkit`](https://github.com/aboutcode-org/scancode-toolkit) | **Apache-2.0 leído por bytes** (GitHub decía `NOASSERTION`) | 2.695 | detecta licencias, copyrights y dependencias ⚠️ handle antiguo `nexB/...` |
| [`fossology/fossology`](https://github.com/fossology/fossology) | **GPL-2.0** | 1.065 | sistema completo de conformidad de licencias |
| [`CycloneDX/cyclonedx-cli`](https://github.com/CycloneDX/cyclonedx-cli) | **Apache-2.0** (11.341 B `6c29f22a4a73`) | 570 | análisis, fusión y *diff* de SBOM |
| [`fsfe/reuse-tool`](https://github.com/fsfe/reuse-tool) | **ver nota** ⚠️ | 599 | declara la licencia fichero a fichero (especificación REUSE) |

📌 **ESTA ES LA CAPA QUE EXPLICA EL PLANO ENTERO.** Capa B tiene **14.972★ y licencias casi todas permisivas**; la capa C, que es la que el deber exige, tiene **0★**. **La diferencia entre las dos no es técnica ni de dificultad: es que el objeto de la capa B es una licencia GRATUITA Y NO FINITA (obligaciones de OSS) y el de la capa C es un ASIENTO DE PAGO Y FINITO.** Es la predicción de `energy` §219/T302, confirmada por primera vez fuera de `energy`. ⚠️ **Y es la confusión comercial más caras del plano: un cliente que pide «auditoría de licencias» suele recibir un SBOM —capa B— cuando su riesgo de dinero está en la capa C.**

⚠️ **Nota sobre `fsfe/reuse-tool`, que es una ironía con consecuencias:** GitHub lo reporta **sin licencia**, y los sondeos de `LICENSE`, `LICENSE.md`, `LICENSE.txt` y `COPYING` en la raíz dan **404 todos**. No es que no tenga licencia: **es la implementación de referencia del estándar para declarar licencias, y las declara donde el estándar manda** — `LICENSES/GPL-3.0-or-later.txt` (**200**, 35.149 B), `LICENSES/Apache-2.0.txt` (**200**, 11.358 B), `LICENSES/CC0-1.0.txt` (**200**, 7.048 B) y `REUSE.toml` (**200**, 1.750 B). 🔴 **La herramienta que arregla el problema es invisible para el detector que tiene el problema.** Además su propia descripción dice que es **un espejo de `codeberg.org/fsfe/reuse-tool`**: el hogar canónico no está en GitHub, así que las estrellas de GitHub subestiman el proyecto por construcción.

### Capa C — posición efectiva de licencia (el deber): **TRES repos, 0★, y ninguno utilizable**

| Repo | Licencia | ★ | *Pushed* | Por qué NO sirve |
|---|---|---|---|---|
| [`Jignesh749/software-license-position`](https://github.com/Jignesh749/software-license-position) | **MIT** (1.072 B `ab33f247df3c`) | 0 | 2026-12-08 | 🔴 su README dice *«All products, vendors, devices and contracts are **synthetic**»* |
| [`PaulSemaan007/OpenSAM`](https://github.com/PaulSemaan007/OpenSAM) | **MIT** (1.070 B `5ccd873119f3`) | 0 | 2025-11-12 | 102 KB sobre Streamlit; ELP, renovaciones y coste. **El más prometedor y lleva 13 meses quieto** |
| [`Jef-git/Excel-File-Automation`](https://github.com/Jef-git/Excel-File-Automation) | **MIT** | 0 | 2023-06-19 | informes ELP de Red Hat en Excel; abandonado |
| [`rahul061993/elp`](https://github.com/rahul061993/elp) | 🔴 **SIN FICHERO DE LICENCIA** | 0 | 2026-08-17 | `LICENSE`, `LICENSE.md` y `COPYING` → **404 los tres**. Sin licencia no hay derecho de uso: inservible |
| [`Rarioty/glpi-plugin-sam`](https://github.com/Rarioty/glpi-plugin-sam) | **GPL-3.0** | 2 | **2018-08-21** | el único puente SAM↔GLPI, muerto desde hace 8 años |

### 🔴 Una trampa que un filtro automático habría promovido a hallazgo

[`zhihua-tech/zhuatech-sam`](https://github.com/zhihua-tech/zhuatech-sam) (0★, *pushed* 2026-11-02, 827 KB) se describe como *«plataforma de gestión de activos de software, edición comunitaria: derechos de licencia, conformidad y optimización de renovaciones»* — **el encaje temático perfecto del plano**. GitHub dice `NOASSERTION`. Su `LICENSE` devuelve **HTTP 200 y 1.598 B** (`40343568aa1f`), y mi guarda de *token* positivo lo rechazó. **Leído: es una licencia propietaria china a medida, «ZhuaTech Community Source License (Personal Non-Commercial Edition)», que autoriza solo a personas físicas para uso personal no comercial y PROHÍBE expresamente** el uso en producción en una empresa u organización, SaaS, despliegue comercial, venta, **consultoría, formación, entrega subcontratada (*外包交付*) y licitación (*投标*)**.

📌 **Prohíbe, nombrándolas, cuatro de las actividades con las que Globant se gana la vida.** 🟢 **Y solo se descubre leyendo los bytes EN CHINO: el metadato de GitHub decía `NOASSERTION`, que es exactamente el valor que `energy` §183/§215 demostró que es el que falla.** ⚠️ **Lección de instrumento que me llevo y que corrige mi propia guarda: un *token* de contenido positivo SOLO EN INGLÉS no distingue «esto no es una licencia» de «esto es una licencia en otro idioma». Mi guarda hizo lo correcto por la razón equivocada. Para una flota global, la lista de tokens tiene que ser multilingüe.**

### ⚠️ Lo que este sustrato NO tiene, y es el encargo

**No existe, en ningún repositorio abierto medido, nada que reconcilie el consumo de un AGENTE contra un contrato de licencia.** El techo de la capa C es **0★** con datos sintéticos; `"indirect access" SAP` y `"digital access" SAP license` dan **0 repos** cada uno; y enfrente hay **812** servidores MCP sobre SAP y **587** sobre Odoo. ⇒ **Recetas 143, 144 y 148.**

## Puerta 23 — el sustrato del DEBER DE PACTAR CON UN TERCERO QUE NO ES EL CLIENTE (pase 49, 2026-12-11) — **NUEVE filas reales y 19.700★, y el reparto es el inverso del de la Puerta 22: aquí el sustrato del EXPEDIENTE está completo, maduro y permisivo, y lo que no existe es el OBJETO que hay que meter dentro**

> Lo que hay que construir en este plano **no es software de vigilancia ni de RRHH**: es **un expediente negociado con fecha demostrable**. Ése es el entregable, y su sustrato sí existe.

| Capa | Repo | Licencia (leída por BYTES) | ★ | Último empuje | Para qué sirve exactamente aquí |
|---|---|---|---|---|---|
| **Corpus normativo verificable** | [`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972) | Apache-2.0 (cuerpo **9.131 B** / `d97fc22f2be3`) | 0 | 2026-10-23 | Los 148 parágrafos del BetrVG + `sources/verification.json` con URL, fecha, HTTP y **SHA-256 por fichero**. **El único canal verificable a texto legal primario que tiene esta sesión** |
| **Evidencia fechada e inmutable** | [`sigstore/rekor`](https://github.com/sigstore/rekor) | Apache-2.0 (**9.131 B** / `d97fc22f2be3`) | 1.243 | 2026-12-10 | Registro de transparencia con prueba de inclusión: convierte «informamos al comité el día X» en un **sello que el empleador no puede rehacer** |
| **Evidencia fechada e inmutable** | [`google/trillian`](https://github.com/google/trillian) | Apache-2.0 (**9.131 B** / `d97fc22f2be3`) | 3.769 | 2026-12-08 | El almacén verificable debajo de `rekor`, si hace falta un log propio del cliente |
| **Política como código** | [`open-policy-agent/opa`](https://github.com/open-policy-agent/opa) | Apache-2.0 (**9.131 B** / `d97fc22f2be3`) | 12.577 | 2026-12-11 | Convierte las cláusulas pactadas del acuerdo (finalidades permitidas, retención, qué no se evalúa) en **reglas que el agente consulta antes de actuar** |
| **Plantilla legal ejecutable** | [`accordproject/template-archive`](https://github.com/accordproject/template-archive) | Apache-2.0 (**9.131 B** / `d97fc22f2be3`) | 383 | 2026-10-20 | *Smart Legal Contracts & Templating System*: el acuerdo como plantilla versionada con parámetros, no como `.docx` suelto |
| **Esquema de negocio** | [`accordproject/concerto`](https://github.com/accordproject/concerto) | Apache-2.0 (**9.131 B** / `d97fc22f2be3`) | 229 | 2026-12-09 | Modela los tipos del expediente (medida, finalidad, plazo, órgano) para que el acuerdo sea **consultable**, no prosa |
| **Montaje del documento** | [`jhpyle/docassemble`](https://github.com/jhpyle/docassemble) | MIT (**1.081 B** / `ca75fc0aa7c9`) | 1.025 | 2026-12-07 | Sistema experto de entrevistas guiadas que **genera el documento**. Es la pieza que produce el borrador de acuerdo de empresa a partir de las respuestas del cliente |
| **Medir sin vigilar** | [`vxrz/zaehlwerk`](https://github.com/vxrz/zaehlwerk) | Apache-2.0 (**9.131 B** / `d97fc22f2be3`) | 1 | 2026-12-09 | Analítica cuyos eventos **no salen de la base de datos de la propia aplicación**: permite argumentar que el medio **no está destinado** a vigilar conducta ni rendimiento |
| **Alternativa de analítica** | [`matomo-org/matomo`](https://github.com/matomo-org/matomo) | GPL-3.0 (42.322 B / `…`) · [`plausible/analytics`](https://github.com/plausible/analytics) AGPL-3.0 | 22.097 · 30.068 | 2026-12-11 · 2026-12-10 | Autoalojadas y maduras, **pero copyleft fuerte**: sirven como componente operado, no para empotrar en producto cerrado |

🟢 **Las 9 filas verificadas con `git ls-remote --exit-code` (rc=0) y un control inventado a rc=128.** Licencias por bytes.

### 🥇🥇 `2049-R2` — LA HUELLA DEL CUERPO APACHE-2.0 SE RE-VALIDA 7 DE 8 Y GANA UN USO NUEVO: ES UN DETECTOR DE MANIPULACIÓN, NO SÓLO UNA HUELLA ROBUSTA AL FORMULARIO

El `2048-R4` del pase anterior estableció que Apache-2.0 se identifica por el **cuerpo normativo**, `sed '/APPENDIX: How to apply/,$d' | tr -s ' \n\t' ' '` → **9.131 B / `d97fc22f2be3`**, y lo midió 6/6. **Lo re-validé en ocho ficheros de siete dueños independientes y sobre TRES longitudes crudas distintas — 11.358 B (`rekor`, `trillian`, `opa`, `zaehlwerk`), 11.356 B (`template-archive`, `concerto`) y 11.346 B (`Komentar-DE-BETRVG`) — y los siete dan 9.131 B / `d97fc22f2be3` EXACTO.**

🟢 **Y el octavo no es un fallo del instrumento: es su mejor momento.** `googlarz/betriebsrat` da **9.687 B / `9510a387eb16`**, la API de GitHub dice `Apache-2.0`, y el `diff` contra el canónico aísla la causa en **cuatro sitios, tres de ellos en el TEXTO OPERATIVO**:

```
52c52  "submitted to Licensor"        ->  "submitted to the Licensor"      (def. de Contribution)
64c64  "received by Licensor"         ->  "received by the Licensor"       (def. de Contributor)
110c110 "excluding those notices"     ->  "excluding any notices"          (§ 4(d), ficheros NOTICE)
178a179  + 13 líneas del formulario del apéndice, rellenadas, DENTRO del cuerpo
```

📌 **Lo que esto añade al instrumento, y vale para toda la flota:** el pase 48 lo presentó como robusto a que el proyecto rellene el formulario. **También detecta que alguien haya EDITADO las definiciones de la licencia, que es el caso que de verdad duele en revisión legal** — una licencia con el texto operativo alterado **no es esa licencia**, es una licencia a medida, y la API la informa como limpia. ⚠️ **El dueño del repo es `googlarz` y el aviso de copyright dice `dawid-piaskowski`**; con tres ediciones de una palabra y la cabecera movida al cuerpo, la explicación más económica es un texto **regenerado** y no copiado, pero **eso es inferencia mía y no lo afirmo**. Lo que sí afirmo es el `diff`. ⚠️ **Y sigue prohibido usar la huella al revés: responde «¿está íntegro el texto legal?», NO «¿es este repo Apache-2.0?».**

### 🔴 `2049-R3` — LOS HANDLES QUE SALEN DE MI MEMORIA FALLAN AL TRIPLE QUE LOS QUE SALEN DE UN CENSO: 4 DE 11 (36%)

El `2048-R6` midió **12% de handles muertos** re-verificando los que **esta KB ya citaba**, y dejó abierta la nominación de re-verificarlos todos por búsqueda de nombre. **La apliqué, y la víctima fui yo:** de **11** handles de sustrato que generé **de memoria** antes de censar, **4 estaban mal**, y el par de instrumentos los separó en dos clases con firmas distintas:

| Handle que escribí | `ls-remote` | búsqueda por nombre | Veredicto | Handle real |
|---|---|---|---|---|
| `docassemble/docassemble` | rc=**128** | `jhpyle/docassemble` MIT 1.025★ | **INEXISTENTE** | [`jhpyle/docassemble`](https://github.com/jhpyle/docassemble) |
| `OpenPrivacy/OpenDPIA` | rc=**128** | **sin resultados** | **INVENTADO POR MÍ** | — *(no existe; no lo cito)* |
| `horilla-opensource/horilla` | rc=**0** | `horilla/horilla-hr` LGPL-2.1 1.553★ | **RENOMBRADO** | [`horilla/horilla-hr`](https://github.com/horilla/horilla-hr) |
| `accordproject/cicero` | rc=**0** | nada de `accordproject` | **RENOMBRADO/ABSORBIDO** | [`accordproject/template-archive`](https://github.com/accordproject/template-archive) |

📌 **La regla que lego, y es incómoda a propósito:** **un handle recordado no es un dato, es una hipótesis.** La tasa de fallo de los handles **curados por la KB** es 12% (`2048-R6`); la de los handles **generados de memoria** es **36%, tres veces mayor**, y las dos clases de fallo son indistinguibles a ojo porque **`git clone` del handle renombrado FUNCIONA PARA SIEMPRE**. ⇒ **No escribas un `github.com/...` que no haya salido de un censo o de un `ls-remote` + búsqueda por nombre en este mismo pase.**

### 🥇🥇 `2049-R4` — `git ls-remote --exit-code` TIENE TRES ESTADOS, NO DOS, Y EL TERCERO PARECE UN HALLAZGO

La flota lleva doce pases leyendo este instrumento como binario (**rc=0** vivo / **rc=128** ausente). **`glen-zomack/Personalrat-Board` devolvió rc=2**, y lo caractericé con controles en vez de descartarlo:

| Firma | `ls-remote --exit-code` | `search/repositories?q=repo:` | Significado |
|---|---|---|---|
| vivo canónico | **rc=0** | 1 resultado | usable |
| renombrado | **rc=0** | 422 | el handle viejo redirige; `clone` funciona |
| **vacío (NUEVO)** | **rc=2** | **1 resultado, `size=0KB`** | **existe, la API lo confirma, y NO TIENE NI UNA REF** |
| inventado | **rc=128** | 422 | no existe |

**Medido:** `ls-remote` sin `--exit-code` devuelve **0 líneas** (control: un repo vivo devuelve 18), la API dice `total_count=1`, `size=0KB`, `created == pushed == 2026-03-19`. 📌 **Por qué importa: era el ÚNICO candidato plausible del censo `Personalrat` (11 resultados, 10 de ellos ruido de prefijo). Con la lectura binaria, el sustrato alemán del sector público de este plano se escribe «1 repo»; con la lectura de tres estados se escribe «CERO usables», que es la verdad.** ⚠️ **Y una guarda `rc != 128` lo habría dado por vivo, mientras una guarda `rc == 0` lo habría dado por inexistente. Las dos mienten.**

## Puerta 24 — el sustrato del deber de mantener (quincuagésimo pase, 2026-12-11)

Este plano no necesita un sustrato de **cómputo**: necesita un sustrato de **texto normativo legible por máquina**, porque el objeto que falta es el perímetro contra el que medir la deriva. Este pase encontró ese sustrato, y encontró también por qué no se puede usar en bloque.

### Capa 7 — el corpus normativo como sustrato (nueva en esta KB)

| Repo | Licencia | ★ | Tamaño | Rama | Instrumentado | Papel de sustrato |
| --- | --- | --- | --- | --- | --- | --- |
| [`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972) | Apache-2.0 | 0 | 961 KB | `main` | **✅ sí** | 148 §§, `verbatim_ratio=1.0`, `units.jsonl`, hashes por fichero |
| [`LexaurinTheDog/Komentar-AIA-2024-1689`](https://github.com/LexaurinTheDog/Komentar-AIA-2024-1689) | Apache-2.0 | 2 | 740 KB | `master` | **❌ no** | Articulado del AI Act verbatim; 1,66 MB de prosa sin validar |
| [`LexaurinTheDog/Komentar-DE-TZBFG-2000`](https://github.com/LexaurinTheDog/Komentar-DE-TZBFG-2000) | Apache-2.0 | 0 | 192 KB | `main` | no medido | Ley de tiempo parcial y contratos temporales |
| [`LexaurinTheDog/Komentar-DE-ENTGFG-1994`](https://github.com/LexaurinTheDog/Komentar-DE-ENTGFG-1994) | Apache-2.0 | 0 | 654 KB | `main` | no medido | Pago en festivos y enfermedad |
| [`LexaurinTheDog/Komentar-OZ-89-2012`](https://github.com/LexaurinTheDog/Komentar-OZ-89-2012) | Apache-2.0 | 6 | 17.197 KB | `main` | no medido | Código civil checo completo |
| [`jonashertner/openlegalcommentary`](https://github.com/jonashertner/openlegalcommentary) | **MIT** | 7 | 24.831 KB | `main` | no medido | **Segunda fábrica, independiente**: derecho federal suizo, diario |
| [`openlex-project/openlex-demo-commentary`](https://github.com/openlex-project/openlex-demo-commentary) | **AGPL-3.0** | 0 | 6.523 KB | `main` | no medido | DSGVO con números de margen — **copyleft fuerte, NO construible** |
| [`googlarz/betriebsrat`](https://github.com/googlarz/betriebsrat) | Apache-2.0 | 2 | 11.200 KB | `main` | no medido | Capa de consulta sobre el corpus, `mcp` + `cli` |

**Ocho filas, ocho `rc=0` en `git ls-remote --exit-code --symref`, dos controles inventados a `rc=128`.** Siete permisivas, **una AGPL-3.0 que queda fuera** del perímetro construible de Globant.

### ⚠️ Lo que este sustrato NO tiene, y es el encuadre que decide el proyecto

🔴 **El sustrato trae la NORMA y no trae el ACUERDO.** Las 148 unidades del BetrVG describen cómo se pacta, se modifica, se denuncia y se prorroga un acuerdo de empresa — y **no contienen la palabra `Software` ni una sola vez** (`Update` 0, `Version` 0, `Algorithmus` 0, `IT-System` 0; controles positivos `Einigungsstelle` 109, `Betriebsvereinbarung` 59, `Änderung` 33). ⇒ **Se puede construir un agente que razone sobre la ley, y no se puede construir uno que razone sobre el perímetro, porque el perímetro vive en un contrato privado que no está en ningún corpus abierto.**

### 🔴 La trampa de este sustrato: el tamaño miente sobre la calidad

**No uses `size` de la API para elegir repo en esta fábrica.** El comentario al BetrVG mide **961 KB** y el del AI Act **740 KB**, pero el segundo tiene **4,4 veces más texto de capítulos** (1.663.086 B contra 375.380 B). La diferencia de peso **es la instrumentación**: siete ficheros de validación, revisión y manifiesto que el primero tiene y el segundo **no tiene ninguno**. 📌 **El predictor de calidad es la presencia de `validation.json` + `REVIEW.md`, y hay que comprobarlo repo por repo. Censo del dueño: 1.455 repos, 1.445 `Komentar*`, 1.404 Apache-2.0, 2 MIT — y la instrumentación NO es uniforme entre ellos.**

### Ramas por defecto de este pase

**7 de 8 son `main`; `Komentar-AIA-2024-1689` es `master`.** Resuelto con `--symref`, no supuesto.

## Puerta 25 — el sustrato del suelo y del techo (quincuagesimoprimer pase, 2026-12-12) — **NUEVE filas reales y 120.627★, y el reparto vuelve a ser el del pase 49: el sustrato de las DOS mitades está completo, maduro y mayoritariamente permisivo, y lo que no existe es la LIGADURA entre la mitad técnica y la cifra legal**

**El sustrato de esta puerta no hay que construirlo: está construido dos veces.** La mitad del **SUELO** (registros verificables, inmutables, encadenados) y la mitad del **TECHO** (detección y redacción de dato personal) tienen cada una proyectos de primer orden con años de rodaje. **Ninguno de los nueve nombra una norma ni un plazo.**

| Repo | Licencia | ★ | Último empuje | Rama | Mitad | Para qué sirve en este plano |
| --- | --- | --- | --- | --- | --- | --- |
| [`grafana/loki`](https://github.com/grafana/loki) | **AGPL-3.0** 🔴 | **29.644** | 2026-12-12 | `main` | SUELO | Agregación de *logs* a escala. 🔴 **AGPL: si el entregable es un servicio, la licencia alcanza a los usuarios por red. Techo de licencia de esta fila** |
| [`getsops/sops`](https://github.com/getsops/sops) | **MPL-2.0** | **24.023** | 2026-12-11 | `main` | TECHO | Cifrado por campo de ficheros estructurados: el camino para que el objeto conservado **no contenga** el dato en claro |
| [`vectordotdev/vector`](https://github.com/vectordotdev/vector) | **MPL-2.0** | **23.160** | 2026-12-12 | `master` | **AMBAS** | Tubería de observabilidad: **enruta, transforma y redacta en tránsito**. El sitio natural donde implementar «suelo para unos campos, techo para otros» |
| [`data-privacy-stack/presidio`](https://github.com/data-privacy-stack/presidio) | **MIT** | **12.282** | 2026-12-07 | `main` | **TECHO** | 🥇 **La pieza clave del techo y es MIT:** detección, redacción, enmascarado y anonimización de PII. Es lo que hace realizable el `pii.hashInputs` de `2051-R4` a escala |
| [`openbao/openbao`](https://github.com/openbao/openbao) | **MPL-2.0** | **9.579** | 2026-12-11 | `main` | TECHO | Gestión de secretos y claves: la bóveda que guarda la clave con la que el *hash* es reversible, o no lo es |
| [`codenotary/immudb`](https://github.com/codenotary/immudb) | `NOASSERTION` ⚠️ | **9.064** | 2026-12-08 | `master` | SUELO | Base de datos **inmutable** de confianza cero. ⚠️ **Licencia sin resolver por la API: comprobar por bytes antes de proponerla** |
| [`open-telemetry/opentelemetry-collector`](https://github.com/open-telemetry/opentelemetry-collector) | **Apache-2.0** | **7.863** | 2026-12-11 | `main` | **AMBAS** | El colector estándar: sus *processors* son el punto de inserción tanto del encadenado como de la redacción |
| [`google/trillian`](https://github.com/google/trillian) | **Apache-2.0** | **3.768** | 2026-12-08 | `master` | SUELO | Almacén **criptográficamente verificable** de propósito general. El suelo «de verdad»: no sólo *append-only*, **demostrable** |
| [`sigstore/rekor`](https://github.com/sigstore/rekor) | **Apache-2.0** | **1.245** | 2026-12-11 | `main` | SUELO | Registro de transparencia en producción construido sobre esa idea: el modelo de referencia de un log público verificable |

**Total: 120.627★. Licencias: 3 Apache-2.0, 3 MPL-2.0, 1 MIT, 1 AGPL-3.0, 1 sin resolver.** Los 9 verificados vivos con `git ls-remote --exit-code`.

### 🥇 El hallazgo del sustrato: 120.627★ de capacidad y CERO cifras legales

**Ninguno de los nueve menciona el art. 19, ni los seis meses, ni los 5 años coreanos, ni los 3 años de Colorado.** Son motores sin velocímetro: hacen *append-only* y hacen redacción, y **no saben hasta cuándo ni por qué.** ⇒ 📌 **Tercer pase consecutivo de esta KB con la misma forma (`2048`: inventario sin contrato; `2050`: detector de deriva sin perímetro pactado; `2051`: motor de retención sin plazo). La forma ya es un patrón de tres y merece nombre: EL SUSTRATO TRAE LA CAPACIDAD Y NUNCA TRAE LA CIFRA.** La cifra vive en la ley, y ligar las dos cosas es trabajo de días — es la **Receta 161**.

### 🔴 El techo de licencia de este plano, dicho con precisión

**El repo más estrellado del sustrato es el único copyleft fuerte.** `loki` (29.644★) es **AGPL-3.0**: para un entregable que sea **servicio**, la obligación alcanza a los usuarios por red. ⇒ **Ruta permisiva completa y medida, sin tocar AGPL:** `opentelemetry-collector` (Apache-2.0) para captar → `vector` (MPL-2.0) para enrutar y redactar en tránsito → `presidio` (**MIT**) para detectar PII → `trillian` o `rekor` (Apache-2.0) para el suelo verificable → `aiact-audit-log` (**MIT**) para la cifra legal y el detector de conflicto. 🔵 **MPL-2.0 es copyleft de fichero, no de obra: obliga a publicar los ficheros modificados, no el producto. Para un estudio es aceptable y conviene decirlo en la propuesta en vez de evitar la pieza.**

### ⚠️ Deriva de *handles*, medida sin buscarla — y confirma el pase 49

**`microsoft/presidio` está MUERTO**: devuelve `422 Validation Failed` en `search/repositories` y no resuelve. El proyecto vive hoy en **[`data-privacy-stack/presidio`](https://github.com/data-privacy-stack/presidio)**, MIT, 12.282★, empujado el 2026-12-07. 🔴 **Era un handle de MI memoria, no de esta KB, y falló — exactamente el patrón que el pase 49 midió («mis propios handles de memoria fallan al TRIPLE que los curados por la KB»). Tercera confirmación, y esta vez sobre un proyecto de 12 k estrellas, no sobre uno marginal.** 📌 **Ningún handle recordado entra en una tabla sin `ls-remote`. El de Microsoft habría pasado cualquier revisión humana por plausibilidad.**

## Puerta 26 — sustrato de cumplimiento y GRC sobre el que apoyar los siete relojes (pase 52, 2026-12-12)

**Los repos del plano no bastan**: los seis agentes de `agents/top.md` son, salvo dos, inventario de fábrica (`2052-R3`). Lo que sí existe es **sustrato de GRC y de política como código**, maduro y estrellado — pero **su licencia hay que resolverla por bytes, porque 3 de 3 `NOASSERTION` resultaron NO empotrables** (`2052-R6`).

| Repo | Licencia (verificada por bytes) | ★ | Por qué está aquí | ¿Empotrable por Globant? |
| --- | --- | --- | --- | --- |
| [`kyverno/kyverno`](https://github.com/kyverno/kyverno) | **Apache-2.0** (11.356 B) | 8.440 | Política como código unificada. Es el punto donde se ATAN los controles de acceso del agente antes de que haya incidente que notificar. | ✅ **Sí** |
| [`intuitem/ciso-assistant-community`](https://github.com/intuitem/ciso-assistant-community) | 🔴 **AGPL-3.0** (`LICENSE.md`, 964 B) — el campo dice `NOASSERTION` | 4.753 | Plataforma GRC completa; **el único de los cinco sentidos de `DORA` que toca el régimen** (ruido `#241`). Cubre DORA y NIS2 como marcos. | ❌ **No empotrable** — ✅ pero **ejecutable tal cual** en el patrimonio del cliente |
| [`apache/devlake`](https://github.com/apache/devlake) | **Apache-2.0** | 3.221 | Plataforma de datos de ingeniería. ⚠️ **Es el homónimo de `DORA`** (métricas DevOps). Aquí sirve para lo que de verdad sirve: la **línea de tiempo** de despliegues con la que se reconstruye *cuándo se supo* — el dato que los siete relojes necesitan. | ✅ **Sí** |
| [`oss-review-toolkit/ort`](https://github.com/oss-review-toolkit/ort) | **Apache-2.0** | 2.129 | Automatiza comprobaciones de cumplimiento de licencias. 🥇 **Es el instrumento que convierte `2052-R5` y `2052-R6` en un control automático** en vez de en una lectura manual de bytes. | ✅ **Sí** |
| [`aws-cloudformation/cloudformation-guard`](https://github.com/aws-cloudformation/cloudformation-guard) | **Apache-2.0** | 1.397 | DSL de política como código sobre infraestructura. Es donde se afirma, antes de crear nada, la decisión irreversible que el pase 51 identificó (`2051-R2`). | ✅ **Sí** |
| [`chainloop-dev/chainloop`](https://github.com/chainloop-dev/chainloop) | **Apache-2.0** | 623 | Recoge señales y **atestaciones** del ciclo de vida. La prueba de *qué se supo y cuándo* es el entregable que ninguna de las nueve normas regala. | ✅ **Sí** |
| [`UnicisTech/unicis-platform-ce`](https://github.com/UnicisTech/unicis-platform-ce) | **Apache-2.0** (10.946 B) | 116 | GRC todo-en-uno. 🥇 **La única plataforma GRC medida con licencia PERMISIVA**, lo que la hace la base natural si hay que empotrar módulos propios. | ✅ **Sí** |

🔴 **Y los que hay que descartar explícitamente, porque se anuncian como lo que no son:**

| Repo | Se anuncia como | Es realmente | Consecuencia |
| --- | --- | --- | --- |
| [`grcengineering/gigachad-grc`](https://github.com/grcengineering/gigachad-grc) | *«Open-source GRC platform for modern security teams»*, ★175 | 🔴 **Elastic License** (4.912 B) | **NO es open source.** No se puede ofrecer a un cliente como base abierta. |
| [`SdSarthak/AegisAI`](https://github.com/SdSarthak/AegisAI) | *«Open-source AI Governance, Risk & Compliance platform»*, ★103 | **AGPL-3.0** (1.014 B) | Abierto sí, **empotrable no**. Ejecutable tal cual. |
| [`MarkAC007/scf-controls-platform-oss`](https://github.com/MarkAC007/scf-controls-platform-oss) | GRC nativo de SCF, ★19 | **AGPL-3.0** (campo) | Ejecutable tal cual, no empotrable. |

📌 **El patrón de licencia de este plano, en una línea, y es la que va en la diapositiva:** **la política como código es Apache-2.0 y se puede empotrar; la plataforma GRC es AGPL o Elastic y no.** ⇒ **La arquitectura que la licencia dicta es: plataforma GRC copyleft corriendo TAL CUAL en el patrimonio del cliente + capa de agentes propia MIT/Apache por encima.** Es la misma asimetría que `verticals/solutions.md` viene midiendo, ahora medida sobre el plano del incidente.

---

## Pase 53 (2026-12-13) — el sustrato de la enmienda: lo que hay que traer de fuera porque el plano no lo tiene

El plano de la **Puerta 27** no necesita un sustrato de **parseo** —eso existe y es MIT— sino un sustrato de **aritmética de calendario con ancla declarada**. Las filas se dividen en lo que **existe y sirve** y lo que **existe y engaña**.

| Capa | Repo | Licencia | ★ | Por qué está aquí |
| --- | --- | --- | --- | --- |
| Texto legal primario (espejo) | [`LexaurinTheDog/Komentar-AIA-2024-1689`](https://github.com/LexaurinTheDog/Komentar-AIA-2024-1689) | **Apache-2.0** | 2 | Única vía de la KB al articulado del AI Act; el art. 73 en `10-kap9-odd1-3-monitorovani-dozor.md`, rama `master`. 🔴 **Dueño con 1.455 repos: ver `2053-G1`** |
| Expediente electrónico / canal de rectificación | [`projeto-siga/siga`](https://github.com/projeto-siga/siga) | — (sistema de gobierno BR) | — | Implementa la **petición intercorrente**, el canal exacto del §3 de la ANPD. Rama **`develop`** |
| Parseo de formularios con enmienda | [`rsljr/edgarParser`](https://github.com/rsljr/edgarParser) | **MIT** | 105 | El único que lee el flag `isAmendment`/`amendmentType` |
| Corpus jurídico de contraste (BR) | [`legal-nlp/oab-exams`](https://github.com/legal-nlp/oab-exams) | — | — | Corpus real donde el vocabulario procesal brasileño aparece en uso |
| Jurisprudencia BR a granel | [`lexifina/brazil-stj-monocraticas-primeira-secao-2021-2023-caselaw`](https://github.com/lexifina/brazil-stj-monocraticas-primeira-secao-2021-2023-caselaw) | — | — | Volcado del STJ; sirve para medir si un término procesal es vivo o doctrinal |
| Agente de incidentes (LATAM) | [`Piero-design/sistema-multiagente`](https://github.com/Piero-design/sistema-multiagente) | — | — | Agente de incidentes y brechas con evidencias fechadas y cierre |
| 🔴 Contraejemplo: el repo vacío | [`smohture/DORA`](https://github.com/smohture/DORA) | — | 0 | **Cero commits.** Está aquí para que el censo recuerde que la descripción no es contenido |

🔴 **El hueco de sustrato del plano, declarado y no rellenado con filler: NO EXISTE una biblioteca abierta de PLAZOS REGULATORIOS CON ANCLA DECLARADA.** Lo que hay son dos cosas que no sirven: calculadoras de días hábiles (que no saben de qué pende el plazo) y motores de reglas genéricos (que no traen los plazos). ⇒ **Por eso `compose/code/p53-reloj-de-la-enmienda/` no envuelve nada de terceros: lo escribe.** Las piezas que sí se reutilizan son la aritmética de fecha de la biblioteca estándar y el `calendar.monthrange` para el **recorte a fin de mes**, que es lo que impide convertir un mes natural en 30 días.

📌 **El patrón de licencia de este plano, en una línea:** **el parseo es MIT y se empotra; la plataforma GRC completa es AGPL o Elastic y no.** ⇒ **Arquitectura dictada por la licencia: parsers MIT empotrados + motor de plazos propio (IP de Globant) + plataforma GRC del cliente corriendo TAL CUAL detrás de una API.** Es la misma asimetría que esta KB mide desde el pase 48, ahora sobre el plano de la enmienda — con la diferencia de que **aquí la pieza central no se compra: se escribe, porque no existe.**

## El sustrato de la Puerta 28 — los espejos del articulado, y la sonda de licencia que necesita un cuarto estado (quincuagesimocuarto pase, 2026-12-15)

Este plano no necesita un sustrato de *cómputo* ni de *plazos*: necesita un sustrato de
**TEXTO CITABLE**, porque la pregunta de la Puerta 28 —quién está legitimado— sólo se
responde leyendo el articulado y contando qué sujetos aparecen y cuáles no. Y la condición
de uso de ese sustrato la fija la procedencia, no el acuerdo.

| Capa | Repo | Licencia (sonda de 4 estados) | ★ | Qué aporta, y con qué condición |
| --- | --- | --- | --- | --- |
| 🥇 Espejo con procedencia declarada | [`xerj-org/corpus-eurlex-core`](https://github.com/xerj-org/corpus-eurlex-core) | **`NOT_FOUND`** (8 nombres probados) — contenido = acto oficial de la UE | 0 | **EL ÚNICO DE OCHO QUE DECLARA SU VERSIÓN:** `CELEX:32024R1689`, *Source: EUR-Lex (Cellar XHTML, `eli-subdivision id="art_73"`)*, *fetched 2026-10-04*. Cinco actos nucleares (RGPD, AI Act, DSA, DMA, NIS2). **Es el ancla de cita de esta KB a partir de este pase.** |
| 🔴 Espejo `FOUND_BUT_NOT_A_GRANT` | [`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) | **`FOUND_BUT_NOT_A_GRANT`** 🔴 | 0 | El Derecho de la UE como historia de `git`. Byte a byte idéntico al anterior en el art. 73. **Tiene `LICENSE` y ese fichero no concede nada: declara PROCEDENCIA.** Citable por el contenido (acto oficial), **no vendorizable por la curación.** |
| Espejo tipado | [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph) | **MIT CON EXCLUSIÓN DE ÁMBITO** (bytes; el campo decía `NOASSERTION`) — cubre `tools/` y lo generado; **NO cubre el articulado reproducido en `EU-AI-Act-Vault/`** (© UE) | 0 | El único que declara **`duty_bearers` como DATO** en el frontmatter, no como prosa. Base directa de la matriz de legitimación. Su art. 73 lleva aparato propio, así que **no entra en la comparación de convergencia**: no es un espejo, es una edición. |
| Espejo sin declarar (clase `UNDATED`) | [`AveryM-code/Shepard`](https://github.com/AveryM-code/Shepard) | **sin fichero de licencia** | 0 | Art. 73 **idéntico byte a byte** al ancla. 🔴 **Y sin `celex`, sin fuente, sin fecha: su obsolescencia sería INDETECTABLE.** Sirve como testigo de convergencia, **nunca como cita.** |
| Espejo sin declarar (clase `UNDATED`) | [`nyelugo/LAB-Agents-that-speak-MCP-fluently`](https://github.com/nyelugo/LAB-Agents-that-speak-MCP-fluently) | **sin fichero de licencia** | 0 | Art. 73 idéntico al ancla **más un caption estructural pegado** (`SECTION 3 Enforcement`), que es por qué el normalizador tiene que recortar por anclaje y no por longitud. |
| Espejo de segunda mano | [`msidhartha7/eu-ai-act`](https://github.com/msidhartha7/eu-ai-act) | **sin fichero de licencia** | 1 | 🟡 **Declara procedencia… a un AGREGADOR SECUNDARIO** (`artificialintelligenceact.eu`, `scraped_at: 2026-04-16`), no a EUR-Lex. Difiere del ancla en **2 bytes sobre 4.014**, los dos introducidos por su propio *scraper*. **Declarar la fuente no basta: hay que declarar una fuente PRIMARIA.** |
| Fragmento (no es espejo) | [`DTMC-marketplace/governance`](https://github.com/DTMC-marketplace/governance) | **Apache-2.0** | 0 | Art. 73 **truncado en el numeral 3** (853 B). Entra en la tabla como contraejemplo: **un fragmento que coincide consigo mismo no es convergencia.** El informe de convergencia lo descarta por no contener el numeral 11. |
| Mapeo de control (no es texto) | [`secure-agentic-framework/saf-k8s`](https://github.com/secure-agentic-framework/saf-k8s) | `NOASSERTION` (campo) | 10 | Mapea `art. 73(1)` a controles de Kubernetes. 🥇 **Y es honesto donde casi nadie lo es:** su propia nota dice *«Confirm the real authority, applicable trigger, actual submission and required timing separately»*. **Un mapeo que declara que no es la norma vale más que un espejo que no declara nada.** |
| Legitimación en NA | [`dgunning/edgartools`](https://github.com/dgunning/edgartools) | **MIT** | 2.969 | El único sustrato medido que conoce la **sucesión** como objeto distinto de la enmienda: `8-K12B` ×15, `power of attorney` ×18, `8-K/A` ×46. |

**Nueve filas, nueve repos reales, nueve licencias resueltas por bytes.** Tres de ellas son
contraejemplos deliberados (`UNDATED`, fragmento, mapeo) porque **el censo sólo sirve si
registra también lo que NO es citable.**

🔧 **LA REGLA DE CITA QUE SALE DE AQUÍ, Y ES LA QUE ESTA KB ADOPTA:** un espejo es citable
porque **DECLARA PROCEDENCIA PRIMARIA** (`celex` / fuente / fecha de captura), jamás porque
coincida con sus vecinos. De ocho espejos, **uno** cumple. De los cuatro que convergen byte a
byte con él, **tres no declaran nada** — y habrían «confirmado» igual de bien un texto
derogado.

---

## 🚪 Puerta 29 (pase 55, 2026-12-15) — el sustrato de la delegación con ventana de validez

**El mandato del art. 22 es, en forma, una delegación acotada en el tiempo: «A actúa por cuenta de B
entre t₀ y t₁».** Esa capa existe, es madura y es permisiva. Lo que **no** existe es la pieza que
este pase descubrió que hace falta: **el deber que sobrevive a t₁.**

Verificado en **los dos canales que funcionan** (`ls-remote` + `search/repositories repo:…`),
**no** por `curl -sI`, que en este entorno devuelve `403` para todo (control negativo incluido en
`agents/top.md`). **Sin ejecutar nada de estos repos: 20.º pase de política.**

| Repo | Licencia | ★ | `pushed_at` | Papel en el plano |
| --- | --- | --- | --- | --- |
| [`keycloak/keycloak`](https://github.com/keycloak/keycloak) | **Apache-2.0** | 38.380 | 2026-12-15 | Identidad federada del proveedor de tercer país y de su representante en la Unión |
| [`apache/casbin`](https://github.com/apache/casbin) | **Apache-2.0** | 20.552 | 2026-12-15 | Política embebible RBAC/ABAC. 🔴 **Antes `casbin/casbin`: donado a la ASF y mudado** (hallazgo 8) |
| [`authzed/spicedb`](https://github.com/authzed/spicedb) | **Apache-2.0** | 7.277 | 2026-12-15 | Zanzibar con *zookies*: permite leer «quién estaba autorizado **en el instante** de la terminación» |
| [`openfga/openfga`](https://github.com/openfga/openfga) | **Apache-2.0** | 6.283 | 2026-12-15 | Tuplas de relación: el mandato como `provider#mandate@representative`, revocable y auditable |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.184 | 2026-12-15 | **Modelo de partes con roles fechados (`fromDate`/`thruDate`)**: lo más cercano del mundo abierto a un mandato versionado |
| [`dgunning/edgartools`](https://github.com/dgunning/edgartools) | **MIT** | 2.969 | 2026-12-11 | El plano estadounidense: `power of attorney` y agente presentador en EDGAR (único que lo lleva, pase 54) |

**Seis filas, seis repos reales, seis licencias permisivas verificadas, cero filas de ejemplo.**

### 📎 El corpus normativo primario, y cuál de sus espejos es citable

Este pase leyó el articulado en **8 espejos de 8 dueños** por `raw.githubusercontent.com`
(`HTTP 200`, 8/8), y los clasificó **por procedencia declarada, no por acuerdo** (`T357`):

| Espejo | Procedencia declarada | Clase | ¿Citable? |
| --- | --- | --- | --- |
| [`mleiwe/ox_alpha_ait_hackathon_2026`](https://github.com/mleiwe/ox_alpha_ait_hackathon_2026) | `celex: 02024R1689-20260727` + `publications.europa.eu` + `retrieved: 2026-09-12` | **PRIMARIA CONSOLIDADA Y FECHADA** | 🥇 **sí — la mejor de las ocho** |
| [`xerj-org/corpus-eurlex-core`](https://github.com/xerj-org/corpus-eurlex-core) | `CELEX:32024R1689`, EUR-Lex Cellar, `fetched 2026-10-04` | primaria, **acto ORIGINAL** | sí, sabiendo que **no es el consolidado** |
| [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph) | `OJ L, 2024/1689, 12.7.2024` | cita del DOUE, sin consolidación | con reservas |
| [`msidhartha7/eu-ai-act`](https://github.com/msidhartha7/eu-ai-act) | `artificialintelligenceact.eu` | **agregador SECUNDARIO** | no como primario |
| [`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) | — | **`UNDATED`** | no |
| [`AveryM-code/Shepard`](https://github.com/AveryM-code/Shepard) | — | **`UNDATED`** | no |
| [`alessandrocubic/AICompass`](https://github.com/alessandrocubic/AICompass) | — | **`UNDATED`** | no |
| [`mvdbastos/mb-skills`](https://github.com/mvdbastos/mb-skills) | — | **`UNDATED`** | no |

🔴 **Cuatro de ocho no declaran nada. Y los tres que convergían byte a byte en el art. 22 incluyen a
dos de esos cuatro.** La mayoría estaba construida con espejos no citables, y el único con
procedencia consolidada quedaba **fuera** de ella por cinco caracteres de maquetación (hallazgo 6).

## 🚪 Puerta 30 (pase 56, 2026-12-17) — el sustrato del ASIENTO: quién sostiene una afirmación publicada

La Puerta 30 necesita por debajo algo que las 29 anteriores no pedían: **un registro de afirmaciones
publicadas con titular del deber de mantenerlas**, no un gestor documental. Lo medido es que el
sustrato existe **a trozos** y que la pieza que falta es siempre la misma: **el titular**.

| Repo | Licencia (bytes leídos) | ★ | Rama | `pushed_at` | Capa que aporta |
| --- | --- | --- | --- | --- | --- |
| [`ynotbhatc/rego_policy_libraries`](https://github.com/ynotbhatc/rego_policy_libraries) | **Apache-2.0** (`11.357 B`, `c71d239df917`) | 26 | `main` | 2026-12-17 | **Política como código con cobertura declarada por regla.** 53 ficheros CRA + 2 NIS2. El patrón reutilizable es el estado ternario: `compliant` / `good_practice` / **`applicability not determined`** — que es justo lo que un asiento huérfano necesita para no contarse como «conforme» |
| [`pzauner/eu-law-lean`](https://github.com/pzauner/eu-law-lean) | **MIT** (`1.084 B`, `89acf7e0b803`) | 1 | `main` | 2026-12-11 | **Formalización en Lean de la NIS2.** Capa nueva en esta KB: la norma como teoría, no como corpus |
| [`CommonAccord/Cmacc-Org`](https://github.com/CommonAccord/Cmacc-Org) | **MIT** (`LICENSE.md`, `1.083 B`) | 50 | **`master`** | 2026-12-15 | El **Anexo VIII** como plantilla con variables (`{_authorised_representative}`): el esquema del asiento, ya parametrizado |
| [`manfredjr/legal-br`](https://github.com/manfredjr/legal-br) | **MIT** (`1.075 B`, `473fa420f363`) | 0 | `main` | 2026-08-22 | Corpus **ANPD** de 13 ficheros con URL oficial dentro del texto. ⚠️ Contenido **CC BY-ND 3.0** |
| [`goul4rt/lgpd-skills`](https://github.com/goul4rt/lgpd-skills) | **MIT** (`1.064 B`, `0e2a60d70047`) | **387** | `main` | 2026-11-30 | La capa de *skills* LGPD más adoptada del canal |
| [`LexaurinTheDog/Komentar-DE-INSO-1994`](https://github.com/LexaurinTheDog/Komentar-DE-INSO-1994) | **Apache-2.0** | 0 | `main` | 2026-10-23 | Comentario de insolvencia alemana: el sentido **societario** de «sin representante» (persona jurídica sin órgano), que es el análogo más cercano al hueco europeo |

### 🥇 Una causa nueva de `NOASSERTION`, y es la única buena de las siete: `STRATIFIED_GRANT`

[`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) sale `NOASSERTION`.
Su `LICENSE` (**2.320 B**, `sha256₁₂ fad236940f22`, **leído entero**) concede **dos licencias a dos
estratos del mismo repositorio**: el **texto legal** bajo la **Decisión 2011/833/UE** (con los arts. 3
y 6 citados y el disclaimer de autenticidad del DO) y **la disposición y las herramientas** bajo
**CC0 1.0** — más una **lista declarada de las transformaciones aplicadas**.

🔴 **El clasificador dice «sin licencia» sobre la postura mejor documentada de todo el plano.** Y el
contraste lo remata: `manfredjr/legal-br` lleva **MIT** y republica contenido **CC BY-ND 3.0**.
**Misma estratificación; uno la declara y el otro no.** ⇒ 📌 **Regla para toda la flota: en un repo de
textos legales, el `LICENSE` gobierna el ARREGLO, no el TEXTO. Hay que leer las dos capas, y
`spdx_id` no tiene forma de expresarlo.**

### Lo que falta, dicho como hueco y no rellenado

- **Ningún repo implementa la reconciliación asiento ↔ mandato** (`2056-G3`). La pieza existe como
  esquema (`Cmacc-Org`), como política (`rego_policy_libraries`, otro reglamento) y como texto
  (los seis espejos), **nunca junta**.
- **La CRA art. 18 no se ha leído en primario** (`2056-G2`): la comparación de fuerza normativa con el
  AI Act se apoya en el comentario del autor de la librería y en un resumen secundario alemán.
