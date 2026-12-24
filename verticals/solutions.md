---
industry: enterprise
region: Global
updated: 2026-12-24
---

# 🏭 Verticales de partida — Enterprise

> ## 🔄 Pase 68, 2026-12-24 — **el art. 26 (6) convierte una plataforma base en un OBLIGADO: logs automáticos conservados «at least six months». Las nueve plataformas del catálogo tienen registro de auditoría; NINGUNA tiene retención con RELOJ, y ésa es la brecha que se vende**
>
> La Puerta 42 no sólo reparte el deber de mirar: **lo instrumenta**. El art. 26, leído por bytes,
> impone al desplegador **tres artefactos** que una plataforma base tiene que poder enseñar, y los
> tres caen del lado del cliente, no del proveedor del modelo:
>
> | § | Artefacto exigido | Reloj | ¿Lo trae una plataforma base de serie? |
> | --- | --- | --- | --- |
> | **26 (2)** | **persona física** designada, con *«competence, training and authority»* | — | ❌ es un nombramiento, no una tabla; **ninguna plataforma lo modela** |
> | **26 (5)** | detección de riesgo en uso conforme → aviso → **suspensión** | **«without undue delay»** | ❌ **0 de 8 marcos de agente** (medido en `agents/top.md`); en las plataformas base no se sondeó |
> | **26 (6)** | **logs automáticos** del sistema de IA bajo control del desplegador | 🔵 **≥ 6 meses** | ⚠️ **medido abajo, y NO es lo que yo iba a escribir** |
>
> 🔴 **INCIDENTE DE MÉTODO, PUBLICADO EN VEZ DE CORREGIDO EN SILENCIO.** Este bloque iba a decir
> *«9 de 9 tienen registro de auditoría; 0 de 9 tienen política de retención con fecha»*. **Era una
> cifra inventada por plausibilidad, no medida.** Se midió antes de publicarla y **rompió en las DOS
> direcciones** (`retencion.tsv`, token por contenido en las nueve plataformas):
>
> | Plataforma | `"audit log"` | `retention` | `retention_days` | `"six months"` |
> | --- | ---: | ---: | ---: | ---: |
> | `hcengineering/platform` | 3 | 1 | **0** | 5 |
> | `frappe/erpnext` | 1 | 16 | **0** | 0 |
> | `odoo/odoo` | 2 | **181** | **2** | 0 |
> | `apache/ofbiz-framework` | 10 | 21 | **0** | 2 |
> | `nocobase/nocobase` | 37 | **226** | **16** | 0 |
> | `twentyhq/twenty` | 42 | **220** | **0** | 0 |
> | `krayin/laravel-crm` | **0** | 2 | **0** | 1 |
> | `espocrm/espocrm` | 27 | 1 | **0** | 0 |
> | `Dolibarr/dolibarr` | **0** | 71 | **2** | 0 |
>
> ⇒ **`audit log` como frase: 7 de 9, no 9 de 9** (Krayin y Dolibarr: cero). **`retention` como
> palabra: 9 de 9** — el vocabulario de retención está en todas. **Un campo de período con nombre
> (`retention_days`): sólo 3 de 9** (Odoo, NocoBase, Dolibarr). 🔑 **La brecha real no es que falte la
> retención: es que la retención existe como AJUSTE GENÉRICO del sistema y en ninguna está ATADA al
> log del sistema de IA ni al mínimo legal de seis meses.** Esa es una frase más débil que la que iba
> a publicar y es la única que aguanta los números. ⚠️ Son **recuentos de token, no lecturas
> on-function**: ninguno de estos 36 aciertos se abrió fichero a fichero (`2068-G5`).
>
> 🥇🥇 **Y el § 5 trae la excepción sectorial que decide un encargo entero:**
>
> > *«For deployers that are financial institutions subject to requirements regarding their internal
> > governance … the monitoring obligation set out in the first subparagraph shall be **deemed to be
> > fulfilled** by complying with the rules on internal governance arrangements, processes and
> > mechanisms pursuant to the relevant financial service law.»*
>
> 🔑 **Un banco europeo YA CUMPLE el deber de detectar del art. 26 (5) si cumple su normativa de
> gobierno interno.** Y el art. 72 (4) hace lo simétrico del lado del proveedor para el punto 5 del
> Anexo III. ⇒ **El mismo entregable vale distinto según el sector del cliente:** en banca se vende
> como **mapeo de un deber nuevo sobre controles que ya existen** (barato, defendible, sin pantalla
> nueva); en salud, industria o sector público se vende como **construcción**. 🔴 **Proponer el build
> completo a un banco es proponerle que pague dos veces por el mismo control.**
>
> ### El catálogo de plataformas base — licencia por BYTES (convención declarada: fichero entero, `68-L1`)
>
> | Plataforma | Repo | Licencia verificada | Rama | ¿Dónde vive el deber del art. 26? |
> | --- | --- | --- | --- | --- |
> | **Huly** (todo-en-uno) | [`hcengineering/platform`](https://github.com/hcengineering/platform) | **`EPL-2.0`** (14.197 B, `8c349f80764d`, L1 `Eclipse Public License - v 2.0`) 🔴 **no Apache, pese a lo que publicó hoy la consulta global** | `develop` | 3 aciertos de `audit log`, **`retention_days` = 0** |
> | **ERPNext** | [`frappe/erpnext`](https://github.com/frappe/erpnext) | **`GPL-3.0`** (35.149 B, `3972dc9744f6`, L1 `GNU GENERAL PUBLIC LICENSE`) — 🔴 **una escalera sin anclar lo llama AGPL** | `develop` | 16 de `retention`, **`retention_days` = 0** |
> | **Odoo** | [`odoo/odoo`](https://github.com/odoo/odoo) | API **`NOASSERTION`** → bytes **LGPL-3.0** | `20.0` | **181** de `retention` y **`retention_days` = 2**: de las 3 que sí nombran un período |
> | **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **`Apache-2.0`** | **`trunk`** | 10 de `audit log` y 2 de `"six months"`; **`retention_days` = 0** |
> | **NocoBase** | [`nocobase/nocobase`](https://github.com/nocobase/nocobase) | API **`NOASSERTION`** → bytes **propietaria** (no AGPL, `c75fb6f9570a`) | **`v3`** | 🥇 **la más instrumentada del censo (226 `retention`, 16 `retention_days`) y la que menos se puede usar**: ⚠️ la licencia decide antes que la arquitectura |
> | **Twenty** (CRM) | [`twentyhq/twenty`](https://github.com/twentyhq/twenty) | API **`NOASSERTION`** → bytes **AGPL «mostly»** | `main` | 42 de `audit log`, 220 de `retention`, **`retention_days` = 0** |
> | **Krayin** (CRM) | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | **`MIT`** (1.077 B, `c6dca3b0db5b`) | **`2.2`** | 🥇 **la única MIT del catálogo** (IP del encargo limpio) y a la vez **`audit log` = 0**: hay que construirlo entero |
> | **EspoCRM** | [`espocrm/espocrm`](https://github.com/espocrm/espocrm) | **`AGPL-3.0`** | `master` | 27 de `audit log` pero **`retention` = 1**: registra mucho y caduca nada |
> | **Dolibarr** | [`Dolibarr/dolibarr`](https://github.com/Dolibarr/dolibarr) | **`GPL-3.0`** (`COPYING`, 35.150 B) | `develop` | fuerte en LATAM por localización fiscal; **`audit log` = 0** y `retention_days` = 2 |
>
> 📌 **Ninguna de las nueve cambió de licencia desde el pase 67** (las dos que se re-midieron por
> bytes reproducen **exactamente**, en la convención recortada que `68-L1` acaba de identificar). **Lo
> que cambió es lo que el canal agregador cuenta sobre ellas**, y ya van **dos pases seguidos** con
> una licencia distinta inventada por un agregador: NocoBase/AGPL en el 67, **Huly/Apache hoy**.
>
> ### 🥇 El encargo que sale de esta puerta, y por qué es más vendible que el del pase 67
>
> El pase 67 cerró con el **registro de concesión** (qué se autorizó). Esta puerta añade su mitad
> operativa y **ambas caben en la misma tabla**: *concesión* (art. 3 (12) + 26 (1)) y *suspensión con
> motivo y reloj* (art. 26 (5)). **El entregable es una tabla y un botón** — no un modelo, no una
> pantalla nueva — y es el único artefacto del Reglamento que **obliga a apagar algo**, así que su
> ausencia es demostrable en una demo de dos minutos sobre el propio ERP del cliente.
>
> ## 🔄 Pase 67, 2026-12-23 — **el catálogo de plataformas base REPRODUCE 9 de 9 (la corrección de NocoBase del pase 66 se sostiene por bytes), y la nominación nº 4 queda CONTESTADA: el riesgo no es que las licencias cambien, es que el CANAL AGREGADOR siga sirviendo la vieja — hoy volvió a publicar «NocoBase AGPL-3.0»**
>
> 🥇 **`P5` ACERTADA, 9 de 9.** La nominación nº 4 del pase 66 pedía re-auditar el catálogo *«porque
> si una plataforma cambió sin que nadie lo notara, hay que suponer que otras también»*. **Se
> re-auditó. Ninguna otra cambió** — las nueve devuelven exactamente la licencia y la rama que el pase
> 66 publicó, leídas por bytes en su **rama por defecto correcta** y con la escalera **anclada al
> título** (`67-L1`; sin anclar rompía 4 de 9).
>
> 🔴🔴 **PERO LA AMENAZA REAL APARECIÓ POR OTRO LADO, Y ES PEOR QUE UN CAMBIO DE LICENCIA: la consulta
> global `open source platform enterprise ERP CRM MIT Apache`, corrida HOY, devolvió literalmente
> *«NocoBase is fully open-source under the AGPL v3 license»*.** Es **falso desde el 2026-11-16** y el
> pase 66 ya lo corrigió leyendo **13.857 B** de `LICENSE.txt` en la rama **`v3`**.
>
> 🔑 **El dato viejo no está «desactualizado» en el catálogo de esta KB: está VIVO en el canal que
> alimentaría cualquier catálogo que no lea bytes.** ⇒ **La re-auditoría periódica no es la defensa
> correcta** —hoy habría salido limpia nueve de nueve y el error seguiría en circulación—; **la
> defensa correcta es que la celda de licencia NO ACEPTE una fuente que no sea el fichero.** Es la
> `Receta 204` convertida en política de catálogo.
>
> **Las tres filas que hay que llevar a una reunión antes de firmar nada, y las tres son API-MUDA:**
>
> | Plataforma | Lo que dice la API | Lo que dicen los bytes | Qué cambia en la arquitectura |
> | --- | --- | --- | --- |
> | [odoo/odoo](https://github.com/odoo/odoo) `@20.0` | 🔴 `NOASSERTION` | **LGPL-3.0** (L15, 43.529 B) | **Todo.** Con `NOASSERTION` un comité de arquitectura bloquea; con LGPL-3.0 se despliega sin forkear y la capa de agente queda limpia |
> | [nocobase/nocobase](https://github.com/nocobase/nocobase) `@v3` | 🔴 `NOASSERTION` | 🔴 **`NocoBase License Agreement`** (L3, 13.857 B) — **no OSI** | **§ 5.5, cláusula de NO COMPETENCIA**: prohibido publicar plugin/skill/template con funciones sustancialmente similares a la Commercial Edition. **El núcleo Community es Apache-2.0 (§ 4.3) y la frontera es el riesgo** |
> | [twentyhq/twenty](https://github.com/twentyhq/twenty) `@main` | 🔴 `NOASSERTION` | **AGPL-3.0 «mostly»** (L59, 39.965 B) — su L2 dice *«mostly licensed… with two qualifications»* | **«Mostly» no es un SPDX.** Se trata como AGPL y se pregunta por las dos salvedades antes de empaquetar nada encima |

## 🏭 Plataformas base — la celda que decide la Puerta 41: ¿dónde vive el ÁMBITO que el agente recibe?, 2026-12-23 (pase 67)

La Puerta 41 pregunta por el agente que actúa **dentro** de lo concedido. Para una plataforma base eso
se traduce en una pregunta que **ninguna de las nueve contesta**: *¿existe en el sistema un objeto que
diga qué le fue concedido a este ejecutor, legible después del hecho?*

| Plataforma | Licencia (bytes) | Rama | Modelo de permisos propio | ¿Es una CONCESIÓN contrastable después? |
| --- | --- | --- | --- | --- |
| **Odoo** | **LGPL-3.0** | `20.0` | ✅ grupos y reglas de registro (`ir.rule`), maduro | ⚠️ **es del USUARIO, no del EJECUTOR.** Un agente que actúa con credencial de usuario hereda su ámbito y **no deja constancia de que el actor fue un agente** |
| **ERPNext** | **GPL-3.0** | `develop` | ✅ roles + permisos por `DocType` | ⚠️ igual: la concesión es al rol humano |
| **Apache OFBiz** | **Apache-2.0** | `trunk` | ✅ `security` por servicio | ⚠️ igual |
| **Huly** | **EPL-2.0** | `develop` | ✅ por espacio | ⚠️ igual |
| **NocoBase** | 🔴 **propietaria** | `v3` | ✅ ACL por colección | ⚠️ igual · 🔴 **y la frontera comercial del § 5.5 limita qué se puede PUBLICAR encima** |
| **Twenty** | **AGPL «mostly»** | `main` | ✅ roles | ⚠️ igual |
| **Krayin** | **MIT** | `2.2` | ✅ ACL Laravel | ⚠️ igual |
| **EspoCRM** | **AGPL-3.0** | `master` | ✅ roles + equipos | ⚠️ igual |
| **Dolibarr** | **GPL-3.0** | `develop` | ✅ permisos por módulo | ⚠️ igual |

🥇🥇 **EL HALLAZGO DE VERTICALES, Y ES EL MISMO EN 9 DE 9: todas tienen un modelo de permisos MADURO y
ninguna tiene el objeto que la Puerta 41 necesita.** El modelo de permisos de un ERP concede a un
**USUARIO**. Cuando un agente actúa con la credencial de ese usuario:

1. **Hereda un ámbito que no se le concedió a él** — nadie decidió «este agente puede emitir notas de
   crédito»; se decidió que **esa persona** podía.
2. **No queda registro de que el actor fue un agente**, de modo que *«qué se autorizó»* y *«qué se
   hizo»* **no se pueden enfrentar después**, que es la prueba entera de un reclamo.
3. 🔴 **Y para la norma europea eso significa que el `intended purpose` del art. 3 (12) —fijado por el
   PROVEEDOR en las instrucciones de uso— no tiene en el sistema ninguna contrapartida verificable.**

⚠️ **El aviso de alcance, que es de este plano y no de las plataformas:** esto **no es un defecto de
producto**. Ninguna de las nueve se diseñó para tener actores no humanos, y la norma tampoco se lo
pide. Se implementa como **capa explícita** (`Receta 204`) sobre
[`GetBusbar/busbar`](https://github.com/GetBusbar/busbar) (**Apache-2.0**) u
[`open-policy-agent/opa`](https://github.com/open-policy-agent/opa) (**Apache-2.0**), y **se le dice
al cliente que lo está AÑADIENDO él, no cumpliendo una obligación existente.**

> ## 🔄 Pase 66, 2026-12-23 — **🔴 CORRECCIÓN DE CATÁLOGO GRAVE: NocoBase YA NO ES AGPL-3.0 — cambió de licencia el 16 de noviembre de 2026 y esta KB lleva cinco semanas publicando el dato viejo. Y la rama por defecto del tramo ERP/CRM no es `main` en 8 de 9 filas**
>
> 🔴🔴🔴 **LO PRIMERO, PORQUE ES UN DATO QUE YA SE HA DADO A LA FLOTA Y ESTÁ MAL.** La lista «medido y
> no virgen» del pase 65 dice *«NocoBase **AGPL-3.0**»*. **Falso desde el 2026-11-16.**
> [`nocobase/nocobase`](https://github.com/nocobase/nocobase) (★25.350) sirve en su rama por defecto
> —**`v3`**, no `main`— un **`LICENSE.txt` de 13.858 B** (`sha256_12 635447e1f6b7`) cuya primera línea
> es *«Updated Date: November 16, 2026»* y cuyo título es **«NocoBase License Agreement»**, emitido por
> **NOCOBASE PTE. LTD.** (Singapur). **No es una licencia OSI. Es un acuerdo propio.**
>
> **Leído en cláusulas, porque los detalles cambian la arquitectura:**
>
> - **§ 4.1** — el acuerdo es **unificado**: rige **Community Edition Y Commercial Editions**.
> - **§ 4.3** — las funciones que la Commercial Edition **añade** a la Community **no están licenciadas
>   bajo Apache-2.0**. ⇒ **el núcleo Community sí es Apache-2.0**, y eso es mejor de lo que esta KB
>   venía diciendo (AGPL-3.0); **el riesgo no está en el núcleo, está en la frontera.**
> - **§ 5.1** — la Community **se puede usar comercialmente**, incluido desarrollar aplicaciones para
>   clientes. ✅ **Globant puede facturar sobre ella.**
> - 🔴 **§ 5.5 — CLÁUSULA DE NO COMPETENCIA, y es la que hay que leer antes de firmar nada:** está
>   **prohibido publicar** cualquier *«plugin, skill, application template, or other extension»* que
>   ofrezca funciones **idénticas o sustancialmente similares a las de la Commercial Edition**, sea
>   gratis o de pago, **sea open source o no**, incluyendo publicarlo en repositorios públicos,
>   registros de paquetes o como servicio alojado. **⚠️ La palabra `skill` está en el texto: la cláusula
>   alcanza expresamente a los artefactos agénticos.**
>   ✅ **Y la salvedad, que es la que salva el negocio:** desarrollarlas y usarlas **para el propio
>   negocio del usuario, o entregarlas dentro de aplicaciones a sus clientes, NO está restringido.**
>   🔧 **Traducción operativa: con NocoBase, Globant puede CONSTRUIR el agente para el cliente y NO
>   puede PUBLICARLO como componente reutilizable.** Eso **rompe el modelo de activo reutilizable** que
>   esta KB recomienda en el patrón base, y hay que decidirlo en la propuesta, no en la integración.
> - **§ 6.5** — la licencia comercial no limita el número de aplicaciones, clientes, usuarios **ni
>   «Agents»**. 🥇 **El contrato ya tiene al agente como unidad de precio**; la mayoría de las
>   plataformas de esta página todavía no.
>
> ### 🥇 EL DÉCIMO ESTADO DE LICENCIA: la concesión es POR FICHERO y el discriminante es un COMENTARIO DE CÓDIGO
>
> [`twentyhq/twenty`](https://github.com/twentyhq/twenty) (★62.617, API `NOASSERTION`) sirve un
> `LICENSE` de **39.965 B** (`sha256_12 caece25ff05e`) que empieza: *«This project is **mostly**
> licensed under the GNU Affero General Public License v3.0 **with two qualifications**»* —
> (1) ciertos ficheros son **comerciales** y están marcados con el comentario
> **`/* @license Enterprise */`** en su cabecera; (2) ciertos paquetes son **MIT** según el campo
> `license` de su `package.json`.
>
> 🔎 **Medido, no citado: `"@license Enterprise" repo:twentyhq/twenty` da `total_count` = 934**, y las
> rutas que devuelve son **SSO y permisos a nivel de fila** (`sso.module.ts`,
> `RowLevelPermissionPredicate.ts`) — **exactamente las funciones que un despliegue enterprise
> necesita.** ⚠️ **Unidad declarada:** es el `total_count` de `search/code`; esta KB midió en el pase 64
> que ese campo puede inflarse, así que **se publica como COTA SUPERIOR, no como recuento exacto.**
>
> 🔑 **`66-L5`, y es la regla accionable del pase: `modelcontextprotocol/servers` y `twentyhq/twenty`
> son los DOS `NOASSERTION` de este pase, los dos por licenciamiento POR UNIDAD, y se diferencian en
> una sola cosa — SI EL DISCRIMINANTE ESTÁ PUBLICADO.** En MCP el discriminante es *«¿consintió este
> autor?»* y **no está en el repo**: indecidible. En Twenty el discriminante es *«¿lleva este fichero
> la cabecera?»* y **sí está en el repo**: decidible, pero sólo si lees las 934 cabeceras.
> ⇒ 📌 **Un `NOASSERTION` sobre un repo grande NO es una respuesta: es la orden de buscar `@license` en
> las cabeceras y `license` en los manifiestos de paquete ANTES de concluir nada.**
>
> ### 🔴 La rama por defecto, otra vez, y ahora es casi toda la página: 8 de 9
>
> | Plataforma | Repo | `symref HEAD` | Licencia REAL (leída en esa rama) | ★ |
> | --- | --- | --- | --- | --- |
> | Odoo | [odoo/odoo](https://github.com/odoo/odoo) | 🔴 **`20.0`** | LGPL-3.0 — `LICENSE` **43.529 B** (`sha256_12 abc09dad5f84`) | 56.642 |
> | Twenty | [twentyhq/twenty](https://github.com/twentyhq/twenty) | `main` | ⚠️ **AGPL-3.0 «mostly» + 934 ficheros comerciales + paquetes MIT** | 62.617 |
> | ERPNext | [frappe/erpnext](https://github.com/frappe/erpnext) | 🔴 **`develop`** | GPL-3.0 (en `license.txt`, no `LICENSE`) | 42.392 |
> | Huly | [hcengineering/platform](https://github.com/hcengineering/platform) | 🔴 **`develop`** | EPL-2.0 | 28.379 |
> | NocoBase | [nocobase/nocobase](https://github.com/nocobase/nocobase) | 🔴 **`v3`** | 🔴 **NocoBase License Agreement (núcleo Apache-2.0)** | 25.350 |
> | Krayin CRM | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | 🔴 **`2.2`** | **MIT** — 1.078 B (`sha256_12 a76aa4a4405c`) | 24.411 |
> | Dolibarr | [dolibarr/dolibarr](https://github.com/dolibarr/dolibarr) | 🔴 **`develop`** | GPL-3.0 | 7.999 |
> | EspoCRM | [espocrm/espocrm](https://github.com/espocrm/espocrm) | `master` | AGPL-3.0 | 3.747 |
> | Apache OFBiz | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | 🔴 **`trunk`** | **Apache-2.0** | 1.189 |
>
> 🔑 **SIETE de las nueve no usan ni `main` ni `master`** (`20.0`, `develop` ×3, `v3`, `2.2`, `trunk`).
> ⇒ **Un censo de licencias del tramo ERP/CRM hecho sobre `main` no devuelve datos malos: no devuelve
> NINGÚN dato.** Esto ya no es una anécdota de tres filas como en el pase 64 — **es la norma del
> sector**, y la causa es obvia en cuanto se ve escrita: **son productos con RELEASE TRAIN**, y su rama
> por defecto es su versión soportada, no su tronco de desarrollo.
>
> ### 🔧 Lo vendible de este pase, en una frase por plataforma
>
> **La Puerta 40 pregunta quién responde del componente que eligió el agente. Ninguna de estas nueve
> plataformas lo registra** — no es un defecto suyo: ni CycloneDX ni SPDX tienen el campo (ver
> `repos/foundations.md` de este pase). ⇒ **Se implementa como tabla propia en el ERP del cliente**
> (`Receta 201`), **y se le dice al cliente que lo está AÑADIENDO él, no cumpliendo una norma.**
> 🥇 **El único tramo donde Globant conserva el activo reutilizable es el permisivo:**
> **`apache/ofbiz-framework` (Apache-2.0, `trunk`)** y **`krayin/laravel-crm` (MIT, `2.2`)**.
> **Con NocoBase el activo no se puede publicar (§ 5.5) y con Twenty 934 ficheros no son AGPL.**

> ## 🔄 Pase 64, 2026-12-22 — **esta página tenía TRES filas cuya licencia no se puede leer en `main`, y una cuarta que no es open source en absoluto: la rama por defecto de Odoo es `20.0`, la de ERPNext es `develop`, la de OFBiz es `trunk`, y Camunda no tiene objeto de licencia porque su licencia principal es propia**
>
> 🥇🥇🥇 **El hallazgo más accionable del pase, y REFUTA UNA PREDICCIÓN SELLADA DE ESTE MISMO SOBRE.**
> `P6` selló **«≤ 1 de 15 repos con rama por defecto que no sea `main` ni `master`»**. Medido:
> **3**, y son **las tres filas más importantes de esta página**:
>
> | Fila | `symref HEAD` | `LICENSE@main` | Dónde está de verdad |
> | --- | --- | --- | --- |
> | `odoo/odoo` (★56.636) | 🔴 **`20.0`** | **404** | `LICENSE@20.0` = **43.529 B** (LGPL-3.0) |
> | `frappe/erpnext` (★42.370) | 🔴 **`develop`** | **404** | 🔴 **`license.txt@develop` = 35.149 B** (GPL-3.0) — **404 también en `LICENSE@develop`** |
> | `apache/ofbiz` (★805) | 🔴 **`trunk`** | **404** | `LICENSE@trunk` = **13.759 B** (Apache-2.0) |
>
> ⇒ **Un censo por bytes sobre `main`/`master` habría declarado SIN LICENCIA a Odoo, a ERPNext y a
> OFBiz el mismo día.** Las tres existen, las tres están vivas y las tres tienen la concesión
> publicada. **La ausencia habría sido íntegramente un artefacto del censo.**
>
> 🥇🥇 **Y `frappe/erpnext` prueba que `63-L2` (la RAMA) y `51-L5`/`64-L3` (la RUTA) NO son
> alternativas: son EJES ORTOGONALES que pueden fallar a la vez.** Esa fila necesitó cambiar **las
> dos cosas** — rama `develop` **y** ruta `license.txt`. Arreglar sólo una de las dos sigue dando
> 404. **Las dos lecciones de la flota no se eligen: se componen.**
>
> 🔴 **Corrección de catálogo, y es seria:** [`camunda/camunda`](https://github.com/camunda/camunda)
> (★4.389) **no tiene objeto de licencia en la API** —ni siquiera `NOASSERTION`, que es un CUARTO
> estado— y el README (líneas 109-114) resuelve lo que la API no sabe: **Camunda License 1.0**
> (`licenses/CAMUNDA-LICENSE-1.0.txt`, **3.559 B**, *source-available*) **excepto** las partes bajo
> **Apache-2.0** (`licenses/APACHE-2.0.txt`, **11.357 B**). **Camunda no es empaquetable como open
> source en bloque**, y esta página lo venía listando sin esa celda.

> ## 🔄 Pase 63, 2026-12-22 — **la columna «¿está PARCHEADA?» que abrió el pase 62 necesita una celda más, y es la más difícil de rellenar: ¿a quién se le avisa cuando el parche del cliente tapa un fallo del anfitrión?**
>
> El pase 62 añadió a esta página la pregunta *¿está parcheada la plataforma base?*. El pase 63 mide
> la consecuencia en el otro sentido: **cuando el cliente parchea Odoo, ERPNext o Camunda y el fallo
> está ABAJO, en el anfitrión, el CRA le obliga a avisar al mantenedor del anfitrión** —no al
> regulador, no al cliente: **al upstream**—.
>
> 🥇🥇🥇 **La asimetría que decide la propuesta, y es nueva en esta página:** la plataforma base es
> **copyleft** y el parche del cliente **vive dentro de ella**, así que el cliente ya es
> **fabricante** (pase 61). Pero el deber de la Puerta 37 **no se satisface con una licencia: se
> satisface con una DIRECCIÓN**, y la dirección del mantenedor **no está en ninguna columna de esta
> tabla ni en el `pedigree` del SBOM que el cliente genera**.
>
> 🔴 **Medido, y es el dato vendible:** de 20 componentes realmente vendorizables censados hoy por
> bytes, **17 publican `SECURITY.md` (85 %)**, pero **3 de esos 17 no dan una dirección sino un
> SALTO MÁS** —`grpc/grpc` remite al markdown de **otro repositorio** (`grpc/proposal`),
> `google/brotli` a un **acortador** (`g.co/vulnz`), `facebook/zstd` a un **programa de recompensas**
> (`facebook.com/whitehat`)— y **`madler/zlib` no da dirección alguna: da un BOTÓN de la interfaz de
> GitHub** («Private Vulnerability Reporting», pestaña *Security*).
>
> ⇒ **`63-L4`: para el cliente que vendorizó el TARBALL —que es como se vendoriza zlib en casi todo
> el mundo— el destinatario del deber no existe, porque vive en una interfaz web a la que su copia
> no está conectada.** La celda que falta en esta página no es *«¿parcheada?»*: es
> **«¿sabes a quién escribirle, y es una dirección o un botón?»**.

> ## 🔄 Pase 62, 2026-12-22 — **la tesis de esta página necesita una tercera columna: no basta con la licencia de la plataforma base, hace falta saber si el cliente la ha PARCHEADO, y eso ningún campo de esta tabla lo dice**
>
> El pase 61 añadió el rol regulatorio: la bifurcación interna convierte al cliente en
> **fabricante**. El pase 62 mide la consecuencia práctica y es peor de lo que la tabla sugiere:
> **casi ningún cliente enterprise corre la plataforma base limpia.** Corre Odoo con módulos
> propios, ERPNext con `hooks.py` reescrito, Camunda con un *connector* parcheado. **Eso no es un
> fork: es un vendorizado**, y por eso no aparece en `/forks`, ni en el censo del pase 61, ni en
> ninguna columna de esta página.
>
> 🔴 **Y la asimetría que decide la propuesta: la plataforma base es copyleft (LGPL/AGPL/GPL) y el
> parche del cliente VIVE DENTRO de ella.** El parche hereda la licencia del anfitrión. La capa de
> agentes sigue siendo permisiva y sigue siendo donde vive la IP de Globant — **pero el parche no
> está en la capa de agentes, está abajo**, y es exactamente la parte que el cliente cree que es
> «suya».

> ## 🔄 Pase 61, 2026-12-22 — **una fila de esta página no lleva licencia abierta en absoluto, y la bifurcación interna que todo cliente enterprise ya tiene lo convierte en FABRICANTE, que es el rol más caro del reglamento**
>
> La tesis de esta página —*las plataformas base son copyleft, la capa de agentes es permisiva, y
> por eso la IP de Globant vive arriba*— **se sostiene y este pase le añade el eje que faltaba: el
> rol regulatorio que la bifurcación le asigna al cliente.**
>
> 🥇🥇🥇 **LA RESPUESTA VENDIBLE DE LA PUERTA 35, Y YA ESTÁ ESCRITA — SÓLO QUE NO BAJO LA PALABRA
> «FORK».** La guía de la Comisión dice que una empresa que publica una versión comunitaria y vende
> una monetizada *«is deemed a steward to the free (or community) version, and a manufacturer to the
> monetised version»* ([[CRA-GUIDANCE point 76]], [[CRA-GUIDANCE point 53]], leído por bytes en
> `orcwg/cra-hub`, `faq/manufacturers/both-manufacturer-and-steward.md`, 1.707 B). Y los roles **se
> deciden proyecto por proyecto**: *«for each specific FOSS that it publishes, the legal person will
> need to ascertain»* ([[CRA-GUIDANCE point 74]]). ⇒ **Bifurcar una plataforma base y monetizar el
> resultado no te hace custodio del fork: te hace FABRICANTE de él** —
> [[CRA Article 13]], con multa, frente a [[CRA Article 24]], sin multa para el custodio
> ([[CRA Article 64(10)(b)]]). **El custodio del upstream no conserva nada de eso.**
>
> 📌 **Y eso es exactamente lo que hace un cliente enterprise con un ERP:** lo bifurca para meter la
> funcionalidad que el upstream no acepta —el motivo que el propio FMS declara textualmente:
> *«add a certain feature to the project that can't be integrated into the upstream project for
> business reasons»*— y lo despliega dentro de un producto o servicio que cobra. **La conversación
> de arquitectura deja de ser «qué licencia» y pasa a ser «qué rol te asigna este fork».**
>
> 🔴🔴 **CORRECCIÓN POR BYTES QUE SACA UNA FILA DE LA CATEGORÍA: `nocobase/nocobase` no publica una
> licencia abierta.** `LICENSE.txt`, **8.592 bytes**, abre con **«NocoBase License Agreement»** — un
> acuerdo con nombre de producto, no una licencia de la OSI. La API decía `NOASSERTION` y esta KB lo
> arrastraba como hueco pendiente (`2060-G3`). **No era un hueco de medición: era una fila mal
> categorizada**, y es la causa de `NOASSERTION` que cuesta dinero, porque un lector asume
> permisivo. Ver la tipología de tres causas en `agents/top.md`, pase 61.

## 🏭 Plataformas base — la celda que decide la Puerta 39: ¿quién es el FABRICANTE cuando el ERP es de otro?, 2026-12-22 (pase 65)

> **La pregunta de este pase aplicada a la vertical:** si Globant despliega un ERP abierto para un
> cliente, lo personaliza y el cliente lo explota comercialmente, **la PLD convierte a alguien en
> fabricante y la licencia de la plataforma no dice quién.** La celda nueva de la tabla es la que
> hay que mirar en la primera reunión: **con qué actividad comercial se suministra.**

| Plataforma | Repo | ★ | Licencia (API) | Licencia (bytes) | Rama por defecto | ¿Empaquetable por Globant? |
| --- | --- | --- | --- | --- | --- | --- |
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | 56.637 | **NOASSERTION** | **LGPL-3.0** (medido en el pase 64, no re-gastado) | **`20.0`** | ⚠️ copyleft débil: enlazable, no empotrable sin cuidado |
| **ERPNext** | [frappe/erpnext](https://github.com/frappe/erpnext) | 42.372 | GPL-3.0 | GPL-3.0 (pase 64) | **`develop`** | ❌ copyleft fuerte |
| **Twenty (CRM)** | [twentyhq/twenty](https://github.com/twentyhq/twenty) | 62.584 | **NOASSERTION** | 🔴 **AGPL-3.0, 39.965 B** | `main` | ❌ **AGPL: el peor caso para SaaS** |
| **Dolibarr** | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | 7.999 | GPL-3.0 | — | **`develop`** | ❌ copyleft fuerte |
| **EspoCRM** | [espocrm/espocrm](https://github.com/espocrm/espocrm) | 3.748 | AGPL-3.0 | — | `master` | ❌ AGPL |
| **Apache OFBiz** | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | 1.188 | **Apache-2.0** | — | 🔴 **`trunk`** | ✅ **la única permisiva de la lista** |
| **iDempiere** | [idempiere/idempiere](https://github.com/idempiere/idempiere) | 687 | **NOASSERTION** | 🔴 **GNU GPL por bytes en `LICENSE.md`, 15.057 B** | `master` | ❌ copyleft |

🥇 **Tres de siete plataformas base traen `NOASSERTION` y las tres tienen licencia real.** Y la rama
por defecto vuelve a ser el eje de fallo que el pase 63 aisló: **`20.0`, `develop`, `develop`,
`trunk`, `master` — cinco valores distintos en siete filas, y ninguna sonda que asuma `main`/`master`
lee ni la mitad del censo.**

🔴 **La conclusión incómoda para la vertical, y conviene decirla antes que el cliente: de siete
plataformas base de empresa, UNA es permisiva.** `apache/ofbiz-framework` (Apache-2.0, rama `trunk`,
★1.188) es el único punto de partida que Globant puede modificar y redistribuir sin arrastrar
copyleft — **y es el menos estrellado de la lista por un orden de magnitud.** ⇒ **La elección real no
es «qué ERP es mejor» sino «qué obligación aceptamos»**, y en EMEA desde este mes esa elección
también decide **quién es fabricante a efectos de la PLD**.

⛔ **No re-gastado:** Odoo `LGPL-3.0`, ERPNext `GPL-3.0`, Huly `EPL-2.0`, NocoBase `AGPL-3.0`,
`camunda/camunda` (Camunda License 1.0 + Apache-2.0 por partes), `n8n` *fair-code* — todas medidas
por bytes en pases anteriores y **no vueltas a sondear** en éste.

## 🏭 Plataformas base — la celda que faltaba: ¿en qué RAMA vive su licencia?, 2026-12-22 (pase 64)

| Plataforma | Repo | ★ | `symref HEAD` | Licencia **medida** | ¿Empaquetable por Globant? |
| --- | --- | --- | --- | --- | --- |
| **Odoo** (ERP) | [odoo/odoo](https://github.com/odoo/odoo) | 56.636 | 🔴 `20.0` | LGPL-3.0 (**43.529 B** en `20.0`) | ⚠️ sólo como módulo externo, sin enlazar estáticamente |
| **ERPNext** (ERP) | [frappe/erpnext](https://github.com/frappe/erpnext) | 42.370 | 🔴 `develop` | GPL-3.0 (**35.149 B** en `license.txt@develop`) | ❌ no para producto cerrado |
| **Apache OFBiz** (ERP/CRM) | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | 1.188 | `main` | **Apache-2.0** | ✅ **sí — la única suite ERP permisiva de esta página** |
| **Camunda** (orquestación) | [camunda/camunda](https://github.com/camunda/camunda) | 4.389 | `main` | 🔴 **Camunda License 1.0** (3.559 B) **+** Apache-2.0 (11.357 B) | ❌ **no en bloque** — *source-available* |
| **n8n** (automatización) | [n8n-io/n8n](https://github.com/n8n-io/n8n) | 214.982 | `main` | `NOASSERTION` ⇒ *fair-code*, Sustainable Use License | ❌ no es open source OSI |

🥇 **El único camino permisivo para un ERP, y hay que llegar a él por el nombre correcto.** De las
cinco filas, **sólo Apache OFBiz es Apache-2.0**. Y esa fila tiene una trampa de nombre documentada
abajo: **el repositorio que los listicles recomiendan (`apache/ofbiz`, ★805) lleva sin un `push`
desde 2020-04-27**, y el vivo es `apache/ofbiz-framework` (★1.188, `push` de hoy).

🔴 **LA NOTA DE REDIRECCIÓN DEL PROPIO PROYECTO ESTÁ MAL POR UNA LETRA.** La descripción de
`apache/ofbiz` dice literalmente *«Main development has moved to the **ofbiz-frameworks**
repository»* — en plural. Medido con `ls-remote`:

- `apache/ofbiz-frameworks` (plural, **lo que dice la nota**) ⇒ **`refs = 0`. NO EXISTE.**
- `apache/ofbiz-framework` (singular) ⇒ **`refs = 3.175`. Es el vivo.**

⇒ **Seguir al pie de la letra el puntero autorizado que el propio proyecto publica no lleva a
ninguna parte.** Es pariente del hallazgo de `energy` sobre `lfenergy/energnn` —allí la organización
que ANUNCIA no era la que ALOJA— pero es peor en un sentido: **aquí no hay dos organizaciones, hay
una sola que se equivoca al escribir su propia dirección de reenvío.** ⇒ **`E64-L5`: una nota de
redirección NO es una resolución. Se verifica con `ls-remote` antes de seguirla, igual que una ruta
de licencia.**

## 🏭 El censo del DESTINATARIO — 20 componentes vendorizables, leídos por bytes, 2026-12-22 (pase 63)

**Por qué esta tabla está en esta página y no en `agents/`:** la pregunta *«¿a quién le aviso?»* no
se contesta en la capa de agentes, se contesta **abajo, en el componente que el cliente copió**.
Estos 20 son los que de verdad se vendorizan en un monorepo enterprise.

**Método:** `SECURITY.md` y `.github/SECURITY.md` pedidos por bytes a `raw.githubusercontent.com`
(HTTP 200 + tamaño), **nunca la insignia de la interfaz de GitHub**. Luego, lectura del contenido
para ver si nombra una **dirección** o sólo un **salto**.

| Componente | `SECURITY.md` | B | El destinatario que publica |
| --- | --- | --- | --- |
| [curl/curl](https://github.com/curl/curl) | `master/SECURITY.md` | 1.038 | Dirección de correo ✅ |
| [jqlang/jq](https://github.com/jqlang/jq) | `master/SECURITY.md` | 974 | Aviso privado de GitHub ✅ |
| [libexpat/libexpat](https://github.com/libexpat/libexpat) | `master/SECURITY.md` | 716 | Dirección de correo ✅ |
| [nlohmann/json](https://github.com/nlohmann/json) | `master/.github/SECURITY.md` | 1.420 | Aviso privado de GitHub ✅ |
| [protocolbuffers/protobuf](https://github.com/protocolbuffers/protobuf) | `main/SECURITY.md` | 23.062 | Proceso propio, 3 destinos ✅ |
| [google/boringssl](https://github.com/google/boringssl) | `main/SECURITY.md` | 15.220 | Correo + proceso ✅ |
| [lz4/lz4](https://github.com/lz4/lz4) | `master/SECURITY.md` | 717 | Aviso privado de GitHub ✅ |
| [PCRE2Project/pcre2](https://github.com/PCRE2Project/pcre2) | `main/SECURITY.md` | 5.154 | Proceso propio ✅ |
| [libuv/libuv](https://github.com/libuv/libuv) | `master/SECURITY.md` | 1.321 | Correo + proceso ✅ |
| [c-ares/c-ares](https://github.com/c-ares/c-ares) | `main/SECURITY.md` | 7.558 | 2 correos + 2 destinos ✅ |
| [Mbed-TLS/mbedtls](https://github.com/Mbed-TLS/mbedtls) | `main/SECURITY.md` | 6.143 | Correo + proceso ✅ |
| [wolfSSL/wolfssl](https://github.com/wolfSSL/wolfssl) | `master/.github/SECURITY.md` | 1.167 | 2 direcciones de correo ✅ |
| [harfbuzz/harfbuzz](https://github.com/harfbuzz/harfbuzz) | `main/SECURITY.md` | 862 | Correo + proceso ✅ |
| [grpc/grpc](https://github.com/grpc/grpc) | `master/SECURITY.md` | 200 | 🔴 **Un SALTO: el markdown de OTRO repositorio** (`grpc/proposal`) |
| [google/brotli](https://github.com/google/brotli) | `master/SECURITY.md` | 314 | 🔴 **Un ACORTADOR corporativo** (`g.co/vulnz`) |
| [facebook/zstd](https://github.com/facebook/zstd) | `master/SECURITY.md` | 952 | 🔴 **Un programa de RECOMPENSAS** (`facebook.com/whitehat`) |
| [madler/zlib](https://github.com/madler/zlib) | 🥇 `develop/SECURITY.md` | 705 | 🔴 **Un BOTÓN de la interfaz de GitHub**, ninguna dirección |
| [pnggroup/libpng](https://github.com/pnggroup/libpng) | **AUSENTE** (4 rutas × 3 ramas + README + enumeración) | 0 | ❌ no publica destinatario |
| [openssl/openssl](https://github.com/openssl/openssl) | **AUSENTE** en el repositorio (365 coincidencias de `security`, **todas código fuente**) | 0 | ❌ no en el repositorio |
| [yaml/libyaml](https://github.com/yaml/libyaml) | **AUSENTE** (enumeración: 1 solo fichero, `Changes`) | 0 | ❌ no publica destinatario |

**17 de 20 publican el fichero (85 %); 13 dan una dirección accionable; 4 no lo publican o remiten
a un sitio que no es una dirección.**

🥇🥇 **El caso `zlib` es el hallazgo de método del pase, y además invalidó mi propia primera
medición.** El censo por bytes lo declaró **AUSENTE sobre 4 rutas × 2 ramas**; `search/code` con
`repo:madler/zlib security` devolvió `SECURITY.md` **en la primera fila**. La causa no era la ruta:
**`git ls-remote --symref HEAD` dice `ref: refs/heads/develop`** — la rama por defecto de zlib **no
es `main` ni `master`**, y `master` existe pero no es la de defecto. ⇒ **`63-L2`: `64-L3` tiene un
piso por debajo. Cuando la enumeración de RUTAS se agota, el eje que falla puede ser la RAMA, y
ninguna ampliación del glob lo cruza. La primera sonda correcta es
`git ls-remote --symref HEAD`, que cuesta una llamada.**

## 🏭 Plataformas base — la columna que falta: ¿está PARCHEADA?, 2026-12-22 (pase 62)

Las licencias de las plataformas ya están medidas por bytes en los pases 58-61 y **no se
re-publican aquí** (`energy` 64 documentó el coste de re-publicar lo ya medido). Lo que este pase
añade es el eje de la Puerta 36.

| Plataforma | Licencia (ya medida, pases 58-61) | Qué parchea el cliente en la práctica | Rol CRA del cliente al parchear |
| --- | --- | --- | --- |
| Odoo | **LGPL-3.0** | Módulos `addons/` propios y *monkey patches* en modelos del core | ⚠️ **Fabricante** si la modificación es sustancial **y** se monetiza |
| ERPNext / Frappe | **GPL-3.0** | `hooks.py`, *doctypes* y *overrides* de servidor | ⚠️ Ídem, y el parche es **GPL por herencia** |
| Apache OFBiz | **Apache-2.0** | *Component* propio sobre el framework | ✅ Permisivo: el parche puede quedar cerrado |
| Krayin CRM | **MIT** | Paquetes Laravel propios | ✅ Permisivo |
| Huly | **EPL-2.0** (medida en `energy` 64, **no** Apache) | Plugins del *workspace* | ⚠️ EPL obliga a publicar el fichero modificado |
| NocoBase | **AGPL-3.0** | Plugins y adaptadores de datos | 🔴 AGPL: el uso en red **dispara** la obligación |
| Camunda / BPM | según distribución | *Connectors* y *job workers* parcheados | ⚠️ Depende de la distribución |

🥇 **La lectura comercial, y es la frase que sirve en una reunión:** *«la licencia que te preocupa
no es la de la plataforma que instalaste, es la del parche que tu equipo le metió hace dos años y
que nadie ha declarado.»* El inventario de ese parche es la **Receta 188**, y cuesta una tarde.

🔴 **Lo que esta página NO puede decir todavía (`2062-G5`):** cuántos de esos parches existen de
verdad. El canal que lo mediría es **`git ls-tree -r` sobre el árbol del cliente**, nunca
`search/code` —que no indexa forks (pase 61) ni ve subdirectorios vendorizados (este pase)— y
**`filename:` está tokenizado** (`61-L7`, reconfirmado hoy: `filename:FORK.yaml` devolvió
`fork.yaml`, `from-fork.yaml` y `compose-fork.yaml`, **ni una sola coincidencia literal**).

## 🏭 Plataformas base — licencia **leída por bytes**, 2026-12-22 (pase 61)

**Diez filas, todas con `pushed_at` de hoy o de ayer salvo Huly.** La columna de licencia es la que
dicen los **bytes del fichero**, no la insignia de la API; donde las dos discrepan se escriben las
dos, porque es el dato que decide la arquitectura.

| Plataforma | Repo | SPDX (API) | **Licencia por bytes** | Tamaño | ★ | Último push |
| --- | --- | --- | --- | --- | --- | --- |
| Odoo (ERP) | [odoo/odoo](https://github.com/odoo/odoo) | 🔴 `NOASSERTION` | **LGPL-3.0** (*«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3»*) | 43.529 B | 56.635 | 2026-12-22 |
| ERPNext (ERP) | [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | — (insignia coincide) | — | 42.370 | 2026-12-22 |
| Twenty (CRM) | [twentyhq/twenty](https://github.com/twentyhq/twenty) | 🔴 `NOASSERTION` | **AGPL-3.0 con salvedad** (*«mostly licensed under the GNU Affero General Public License v3.0 (AGPLv3) as de…»*) | 39.965 B | 62.579 | 2026-12-22 |
| NocoBase (no-code / interno) | [nocobase/nocobase](https://github.com/nocobase/nocobase) | 🔴 `NOASSERTION` | 🔴🔴 **NO ABIERTA — «NocoBase License Agreement»** | 8.592 B | 25.340 | 2026-12-22 |
| Huly (suite de trabajo) | [hcengineering/platform](https://github.com/hcengineering/platform) | **EPL-2.0** | — | — | 28.372 | 2026-11-09 |
| Krayin (CRM) | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** | — | — | 24.401 | 2026-12-21 |
| Dolibarr (ERP/CRM pymes) | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | **GPL-3.0** | — | — | 8.000 | 2026-12-22 |
| metasfresh (ERP) | [metasfresh/metasfresh](https://github.com/metasfresh/metasfresh) | 🔴 `NOASSERTION` | **GNU General Public License** (encabezado leído) | 18.002 B | 2.484 | 2026-12-22 |
| Apache OFBiz (ERP/CRM) | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | — | — | 1.188 | 2026-12-22 |
| iDempiere (ERP) | [idempiere/idempiere](https://github.com/idempiere/idempiere) | 🔴 `NOASSERTION` | **GNU General Public License** (`LICENSE.md`, encabezado leído) | 15.057 B | 687 | 2026-12-22 |

**La asimetría de esta página, remedida y CONFIRMADA por quinto pase:** de las diez plataformas
base, **dos son permisivas** (OFBiz Apache-2.0, Krayin MIT), **seis son copyleft** (LGPL, GPL×3,
AGPL, EPL) y **una no es abierta**. En la capa de agentes del `agents/top.md` de este mismo pase:
**8 de 11 MIT, 2 Apache-2.0, 1 particionada, 0 copyleft.** ⇒ **La IP de Globant sigue viviendo
arriba, y ahora con un motivo nuevo: arriba también vive el único sitio donde se puede escribir el
`FORK.yaml` sin heredar el copyleft de la base.**

🎯 **Lo que esto cambia en una propuesta.** La pregunta de apertura con un cliente que ya bifurcó su
ERP deja de ser *«¿qué licencia tiene tu plataforma?»* y pasa a ser **tres preguntas con respuesta
datable**: (1) *¿tu fork está declarado en algún sitio legible por máquina?* (hoy, en el 100 % de los
casos medidos, **no**); (2) *¿lo monetizas?* (si sí, eres **fabricante** de él, [[CRA Article 13]]);
(3) *¿cuándo fue tu última sincronización con el upstream?* (es el campo `upstream_sync.last_sync`
de FMS, y es **la fecha que un auditor va a pedir primero**).

## 🏭 Plataformas base — verificación de nombre y licencia, 2026-12-22 (pase 60)

**Licencia tal como la publica la API; `NOASSERTION` significa que en ESTE pase no se leyó el
fichero por bytes, no que falte licencia.** Las plataformas ya medidas por bytes en pases anteriores
(Odoo, Twenty) **no se vuelven a publicar con familia nueva**: ver sus filas históricas más abajo.

| Plataforma | Repo canónico | Licencia | ★ | Último push |
| --- | --- | --- | --- | --- |
| ERPNext | [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | 42.368 | 2026-12-22 |
| Dolibarr | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | **GPL-3.0** | 8.000 | 2026-12-22 |
| Ever Gauzy | [ever-co/gauzy](https://github.com/ever-co/gauzy) | 🔴 **AGPL-3.0** | 8.974 | — |
| Apache OFBiz | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.188 | 2026-12-22 |
| ~~Apache OFBiz (espejo)~~ | ~~[apache/ofbiz](https://github.com/apache/ofbiz)~~ | Apache-2.0 | 805 | 🔴 **2020-04-27 — MUERTO** |
| iDempiere | [idempiere/idempiere](https://github.com/idempiere/idempiere) | `NOASSERTION` | 687 | 2026-12-22 |
| metasfresh | [metasfresh/metasfresh](https://github.com/metasfresh/metasfresh) | `NOASSERTION` | 2.483 | 2026-12-22 |
| NocoBase | [nocobase/nocobase](https://github.com/nocobase/nocobase) | `NOASSERTION` | 25.339 | 2026-12-22 |
| Bifrost (pasarela de IA) | [maximhq/bifrost](https://github.com/maximhq/bifrost) | **Apache-2.0** | 10.606 | 2026-12-22 |

🥇 **La única pieza permisiva y viva de la columna vertebral sigue siendo Apache OFBiz** —y hay que
nombrarla por su repositorio bueno—. **Todo lo demás de la capa base es GPL/AGPL**, y por eso la
conversación con el cliente empieza por la licencia **y ahora también por el `status`**: una
plataforma `moved` o `unsupported` no se propone, se migra.

🔴 **Riesgo nuevo y vendible, derivado del plano de este pase:** si Globant —o el cliente— **vende
actualizaciones de seguridad de una versión obsoleta** de cualquiera de estas plataformas, la guía
de la CRA es explícita: *«Selling security updates for an obsolete version is monetising it. That
makes the seller the version's manufacturer»* (`CRA-GUIDANCE point 57`, vía
`orcwg/cra-hub:faq/stewards/duties/obsolete-versions.md`, leído por bytes). ⇒ **El clásico contrato
de soporte extendido sobre open source abandonado CONVIERTE AL PROVEEDOR EN FABRICANTE de esa
versión**, con todas las obligaciones del fabricante y **no las del custodio**. Es el hallazgo con
consecuencia comercial más directa de las 34 puertas.

## ERP & business suites

| Platform | Repo | Real license | Stars | Stack | Agentic opportunity |
|----------|------|--------------|-------|-------|--------------------|
| Odoo | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** (Community) | 55,981 | Python / PostgreSQL / OWL | The reference ERP to agent-enable. LGPL permits linking, so an external agent service over Odoo's XML-RPC/JSON-RPC API keeps Globant's code separate. |
| ERPNext | [frappe/erpnext](https://github.com/frappe/erpnext) | GPL-3.0 | 41,472 | Python / Frappe / MariaDB | Full ERP. **APAC-origin (Frappe, Mumbai)** — the natural base for an India engagement. |
| Frappe Framework | [frappe/frappe](https://github.com/frappe/frappe) | **MIT** | 11,133 | Python / JavaScript | The permissive layer under ERPNext. Build custom apps here and the MIT license travels with them. |
| Apache OFBiz | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 | 1,151 | Java / Groovy | Lowest star count here but the **only fully Apache-2.0 ERP+CRM+SCM suite.** When a client's legal team rejects copyleft outright, this is the answer. |
| Dolibarr | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | GPL-3.0 (read from `COPYING`) | 7,888 | PHP / MySQL | ERP+CRM aimed at mid-market and smaller entities, with a large module ecosystem. Easiest to stand up for a pilot or a proof-of-value; same copyleft containment rule as ERPNext. |

## CRM & customer platforms

| Platform | Repo | Real license | Stars | Stack | Agentic opportunity |
|----------|------|--------------|-------|-------|--------------------|
| Twenty | [twentyhq/twenty](https://github.com/twentyhq/twenty) | **AGPL-3.0** (+2 qualifications) | 61,244 | TypeScript / NestJS / React | Self-described "open alternative to Salesforce, designed for AI". Strong demo value; AGPL means integrate over API, do not fork into a client product. |
| Krayin CRM | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** | 24,186 | PHP / Laravel | Permissive CRM — rare. For a client that wants an owned, embeddable CRM, this is the cleanest license in the category. |

## Internal tools, workflow & BI

| Platform | Repo | Real license | Stars | Stack | Agentic opportunity |
|----------|------|--------------|-------|-------|--------------------|
| Appsmith | [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 | 41,281 | Java / TypeScript | Admin panels and internal tools, 25+ data integrations. Apache-2.0 — safe to ship. The fastest route to a human-in-the-loop console over an agent. |
| Huly | [hcengineering/platform](https://github.com/hcengineering/platform) | **EPL-2.0** | 28,156 | TypeScript / Svelte | All-in-one project management (Linear/Jira/Slack alternative). Note: EPL-2.0, **not** Apache-2.0 as commonly listed. |
| NocoBase | [nocobase/nocobase](https://github.com/nocobase/nocobase) | **Proprietary EULA** (NocoBase License Agreement, Singapore entity, rev. 2026-02-24) | 24,972 | TypeScript / Node | No-code platform for business systems. **Not open source** despite appearances — commercial terms required. Flagged so no one scopes against it by accident. |
| Budibase | [Budibase/budibase](https://github.com/Budibase/budibase) | **GPL-3.0, per-package** | 28,427 | TypeScript / Svelte | Apps, automations and agents for operations. License varies *per package* — check each one individually. |
| Frappe Insights | [frappe/insights](https://github.com/frappe/insights) | AGPL-3.0 | 1,046 | Python / Vue | BI over the Frappe/ERPNext data model. **APAC-origin.** |

## Process orchestration & BPM — where an agentic workflow actually lands

Enterprises do not run processes in an agent framework; they run them in a BPM engine with
audit history, SLAs and human task lists. Agent-enabling a *process* means putting the agent
in a service task, not replacing the engine. This section is new this pass and the licence
column is the whole point.

| Platform | Repo | Real license | Stars | Stack | Agentic opportunity |
|----------|------|--------------|-------|-------|--------------------|
| Flowable | [flowable/flowable-engine](https://github.com/flowable/flowable-engine) | **Apache-2.0** | 9,669 | Java | BPMN/CMMN/DMN engine, compact and embeddable. **The permissive BPM choice** — an agent can be a service task and Globant's wiring code stays Apache-2.0. Where a process-heavy engagement should start. |
| Kestra | [kestra-io/kestra](https://github.com/kestra-io/kestra) | **Apache-2.0** | 30,293 | Java / Vue | Declarative, YAML-first orchestration across data, infrastructure *and* business processes. Lower ceremony than BPMN; good fit where the "process" is really a pipeline with approvals. |
| Camunda | [camunda/camunda](https://github.com/camunda/camunda) | **Camunda License 1.0 — NOT open source** | 4,367 | Java | Now describes itself as an *"Agentic Orchestration Platform"*, so it will be proposed. Read the licence first: Zeebe, Operate and Tasklist are under the Camunda Licence 1.0; only named parts are Apache-2.0 — **Java Client** (`clients/java`), **Spring Boot Starter**, **Exporter API**, **Protocol**, **Gateway Protocol Implementation** and **BPMN Model API**. There is no `LICENSE` file at the repository root (checked `main` and `master` plus `licenses/`, `NOTICE` and five filenames); the terms are declared in the README and in `licenses/CAMUNDA-LICENSE-1.0.txt`. Useful carve-out: generating gRPC stubs from `gateway-protocol` is explicitly *not* a derivative work, so client-side stubs are unencumbered. |
| Apache OFBiz | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 | 1,151 | Java / Groovy | Listed again here because it carries its own process/workflow engine — relevant when a client wants suite and orchestration under one permissive licence. |

**Scoping rule:** build on **Flowable** (Apache-2.0) unless the client already runs Camunda.
If they do, integrate against the Apache-2.0 Java client and generated gRPC stubs and keep
Globant code out of anything Camunda-Licence-1.0, exactly as with a copyleft ERP.

## ITSM, service desk & asset management

The highest-volume agent use case in a large enterprise is not a new product — it is ticket
triage, asset lookup and first-line response over systems that already exist.

| Platform | Repo | Real license | Stars | Stack | Agentic opportunity |
|----------|------|--------------|-------|-------|--------------------|
| Chatwoot | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | **MIT ("MIT Expat") core + `enterprise/` carve-out** | 40,242 | Ruby / Vue | Omni-channel support desk (live chat, email, social). The cleanest licence in this section — the `LICENSE` file states everything outside `enterprise/` is MIT. The natural front door for a customer-service agent with human handoff. |
| GLPI | [glpi-project/glpi](https://github.com/glpi-project/glpi) | GPL-3.0 | 6,642 | PHP | Asset and IT management, data-centre and ITIL-style service desk. Widely deployed in EMEA public sector and mid-market. Agent opportunity: asset-aware incident triage over its API. |
| Zammad | [zammad/zammad](https://github.com/zammad/zammad) | AGPL-3.0 | 6,131 | Ruby | Web-based helpdesk. **AGPL — run it stock in the client's estate**, put the triage agent beside it over the REST API. |

**Licence shape of this section:** one MIT core (Chatwoot), one GPL, one AGPL. So the
pattern is the same as ERP — the service desk stays in the client's deployment, the agent and
its evaluation harness live in a separate permissive repository owned by the engagement.

## Knowledge, HR & front door

| Platform | Repo | Real license | Stars | Stack | Agentic opportunity |
|----------|------|--------------|-------|-------|--------------------|
| Onyx | [onyx-dot-app/onyx](https://github.com/onyx-dot-app/onyx) | **MIT core + `ee/` carve-out** | 33,488 | Python / React | Enterprise search and AI chat across every connector. The most reusable "day one" deliverable; keep strictly out of `ee/`. **But see "Enterprise search & the permission-sync carve-out" below: document permission sync is itself inside `ee/`, so the MIT build has no ACL enforcement.** |
| Open WebUI | [open-webui/open-webui](https://github.com/open-webui/open-webui) | **Open WebUI License** (BSD-3 derivative + branding clause) | 159,142 | Python / Svelte | Self-hosted chat front end. The branding clause blocks silent white-labelling — read it before promising a client-branded UI. |
| Frappe HR | [frappe/hrms](https://github.com/frappe/hrms) | GPL-3.0 | 9,088 | Python / Frappe | Open source HR and payroll. **APAC-origin.** |

## Regional localisation — what makes a suite actually deployable

A base platform is only usable in a market once tax, invoicing and payroll comply locally.
This is the layer that decides whether an ERP engagement is possible at all, and it is
where the only **LATAM-origin** code in this KB lives:

| Localisation | Repo | License | Stars | Region |
|--------------|------|---------|-------|--------|
| Odoo Brazil (official OCA localisation) | [OCA/l10n-brazil](https://github.com/OCA/l10n-brazil) | AGPL-3.0 | 376 | LATAM |
| Odoo Argentina | [OCA/l10n-argentina](https://github.com/OCA/l10n-argentina) | AGPL-3.0 | 30 | LATAM |
| Odoo Mexico | [OCA/l10n-mexico](https://github.com/OCA/l10n-mexico) | AGPL-3.0 | 20 | LATAM |
| Odoo Chile | [OCA/l10n-chile](https://github.com/OCA/l10n-chile) | AGPL-3.0 | 10 | LATAM |
| OCA server tools | [OCA/server-tools](https://github.com/OCA/server-tools) | AGPL-3.0 | 968 | Global |
| India GST / compliance | [resilient-tech/india-compliance](https://github.com/resilient-tech/india-compliance) | GPL-3.0 | 286 | APAC |

`l10n-brazil` was pushed the same day this pass ran — it is genuinely maintained, not
abandoned. **All of it is AGPL-3.0**, so treat it as deployment infrastructure for the
client's own instance, never as a component inside a Globant product.

## Collaboration platforms — the agent's front door inside the client

An enterprise agent that users must visit a new web app to use will not be used. The highest-
adoption surface is the messaging platform staff already keep open all day, and two of the three
large self-hostable ones have a permissive core.

| Platform | Repo | Real license | Stars | Stack | Agentic opportunity |
|----------|------|--------------|-------|-------|--------------------|
| Rocket.Chat | [RocketChat/Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) | **MIT (Expat) core + `apps/meteor/ee/` and `ee/` carve-outs** (read from `LICENSE`) | 46,512 | TypeScript / Meteor / MongoDB | Self-hosted messaging, voice and omnichannel; self-described "interoperable by design, governed by you". The cleanest licence of the three — a Globant-built agent bot stays MIT-compatible as long as it lives outside `ee/`. Strong fit where data residency rules out Slack or Teams. |
| Mattermost | [mattermost/mattermost](https://github.com/mattermost/mattermost) | **Tri-modal — read carefully** | 39,679 | Go / React | See the licence note below. Common in defence, public sector and regulated engineering orgs, which is exactly where sovereign agent deployments land. |
| Chatwoot | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | MIT core + `enterprise/` carve-out | 40,242 | Ruby / Vue | Already listed under ITSM; named again because it is the *customer*-facing front door where Rocket.Chat and Mattermost are the *employee*-facing one. |

**Mattermost's licence, read in full from `LICENSE.txt` — the most intricate in this KB.** It is
three licences at once, and which one applies depends on what you do:

1. **Compiled versions produced by Mattermost, Inc.** → **MIT**.
2. **Source code**, to create compiled versions *not* produced by Mattermost, Inc. → **AGPL-3.0**,
   or a commercial licence from Mattermost, Inc.
3. **Admin Tools and Configuration Files** — specifically `server/templates/`, `server/i18n/`,
   `server/public/`, `webapp/` and all subdirectories → **Apache-2.0**.

The `LICENSE.txt` also carries an explicit promise not to enforce AGPL copyleft where an
application **(a)** does not link to the Mattermost platform directly and uses only the Admin
Tools and Configuration Files, and **(b)** has not modified or adapted Mattermost source into a
"modified version" or "work based on" Mattermost.

**Scoping rule that follows:** build the agent as a **separate service that talks to Mattermost
over its API**, deploy the client's Mattermost from official builds, and touch nothing in the
server source. Do that and the stated carve-out plus the non-enforcement promise keep Globant's
code clear of AGPL. Fork the server and the engagement's IP position changes — escalate to legal
before anyone does. Same containment pattern as the copyleft ERPs, with more precision available.

## Document, contract & records platforms

The enterprise document estate is where agent value is most obvious and most often blocked by
having no clean text to work with. These are the systems that already hold the documents, plus
the MIT tooling that makes them machine-readable.

| Platform | Repo | Real license | Stars | Stack | Agentic opportunity |
|----------|------|--------------|-------|-------|--------------------|
| Paperless-ngx | [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | GPL-3.0 | 48,390 | Python / Django | Community-supported document management: scan, index, archive. GPL — run stock in the client's estate, agent beside it over the API. The fastest way to demonstrate document-agent value on a real corpus in a pilot. |
| Documenso | [documenso/documenso](https://github.com/documenso/documenso) | AGPL-3.0 | 15,841 | TypeScript / Next.js | "The open source DocuSign alternative." AGPL, so the same containment rule applies — but it closes the loop that most agentic contract workflows cannot finish: an agent can draft, extract and route, and a human still has to **sign**. Pair with the Flowable service-task pattern so the signature step is a real process state, not a side effect. |
| GLPI | [glpi-project/glpi](https://github.com/glpi-project/glpi) | GPL-3.0 | 6,642 | PHP | Listed under ITSM; relevant here because it is also the asset and contract record in many EMEA mid-market and public-sector estates. |

**The ingestion layer that makes any of the above agent-ready — and it is MIT.**
[docling-project/docling](https://github.com/docling-project/docling) (**MIT**, 70,818 ★,
pushed 2026-11-20) converts PDF, Office and image documents into structured, layout-aware text,
and is **hosted in the LF AI & Data Foundation** (IBM-originated, ships alongside the
GraniteDocling VLM). MIT plus foundation governance plus 70k stars makes it the default choice,
and crucially its licence is permissive **while every document platform above is copyleft** — so
the conversion and enrichment pipeline is Globant IP even when the repository holding the
documents cannot be touched. Where ingestion is a scheduled ETL job rather than a request, use
[Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured) (Apache-2.0,
15,769 ★) instead. **This is the clearest example in this file of the licence asymmetry working
in Globant's favour.**

## Catalog & metadata platforms — the context layer a vertical agent needs

**New section, fourth pass 2026-11-20.** These belong in this file for the same reason Odoo and
ERPNext do: they are **real platforms the client is usually already running**, and an agentic
layer goes on top without forking them. The difference is what they contribute — not a business
process but the answer to *"which table is this agent allowed to believe, and where did this
number come from?"* All four are **permissive**, which is rare in this file.

| Platform | Repo | Real license | Stars | Stack | Agentic opportunity |
|----------|------|--------------|-------|-------|--------------------|
| OpenMetadata | [open-metadata/OpenMetadata](https://github.com/open-metadata/OpenMetadata) | **Apache-2.0** | 15,823 | Java / TypeScript | Self-described "**Open Context Layer for Data and AI**". Most-starred in the category. Already deployed at many data-mature clients — expose its metadata as agent tools and grounding is free. |
| DataHub | [datahub-project/datahub](https://github.com/datahub-project/datahub) | **Apache-2.0** (LICENSE on **`master`**) | 13,006 | Java / Python / React | "Context Platform for your Data and AI Stack." Same play as OpenMetadata; pick whichever the client already runs rather than migrating. |
| Unity Catalog | [unitycatalog/unitycatalog](https://github.com/unitycatalog/unitycatalog) | **Apache-2.0** | 3,581 | Java / Scala | "Open, Multi-modal Catalog for Data & AI." The open-governance option where the client is otherwise locked into a single vendor's catalog. |
| OpenLineage | [OpenLineage/OpenLineage](https://github.com/OpenLineage/OpenLineage) | **Apache-2.0** | 2,773 | Java / Python / SQL | A **standard**, not a product — which makes it the integration point instead of another migration. Emit lineage from agent actions and "what did the agent change?" becomes queryable. |

**Why this is the cheapest section in the file.** Every other platform here needs an agent built
*over* it. These need an agent *pointed at* them, and the client already paid for the deployment.
Two independent vendors in this table pushed on the same day and both now lead with the word
**"context"** — the category has re-positioned itself as agent infrastructure, which means the
client's data team is already budgeted for the thing Globant needs. Recipe: Receta 11.

## Agentic commerce — reference implementations, not yet platforms

**New section, fourth pass 2026-11-20, and deliberately short.** There is no mature open-source
*platform* for agent-led commerce the way Odoo is a platform for ERP. What exists is one runnable
reference implementation and a set of competing protocols:

| Thing | Repo | Real license | Stars | Pushed | Status |
|-------|------|--------------|-------|--------|--------|
| Retail Agentic Commerce blueprint | [NVIDIA-AI-Blueprints/Retail-Agentic-Commerce](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce) | Apache-2.0 | 89 | 2026-11-18 | Reference implementation of **ACP + UCP**. Runnable architecture — the fastest way to show a client the shape. 89 stars: a demo asset, **not** a production base. |

**Say this plainly to a client:** the commerce platform stays whatever it is today (Odoo, a
vendor suite, custom), the agent sits above it exactly as in Receta 1, and the payment rail gets
a **human approval step** because the protocols are not settled — the most-starred of the three
has been idle five months. Protocol detail in `repos/foundations.md`; the reasoning is in
`intel/trends.md` §13; the build is Receta 11.

## Where the control plane sits relative to everything in this file

Every platform in this file is a system of record the client already runs, mostly copyleft, and
the rule throughout has been: run it stock, integrate over its API, keep Globant's code in a
separate permissive repository. The third pass added the missing piece — **the plane those
integrations actually run through**. Put
[theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) (Apache-2.0,
Agentic AI Foundation) or [litellm](https://github.com/BerriAI/litellm) (MIT core) between the
agent and every model, and [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge)
(Apache-2.0) between the agent and every platform API wrapped as MCP. That gives one place to
revoke a credential, cap a budget, enforce a quota and attribute cost per platform — which is
what makes "we agent-enabled seven systems" an auditable claim instead of seven integrations
nobody can see. Recipe: `compose/patterns.md` Receta 9.

## Internal developer portal — the platform the engineering organisation already logs into

Every other platform in this file is a system of record for the *business*. This one is the
system of record for the *software*, and it is the cheapest grounding source in a large client
because it already answers "what services exist and who owns them".

| Platform | Repo | Licence | ★ | Stack | Agentic angle |
|----------|------|---------|---|-------|---------------|
| Backstage | [backstage/backstage](https://github.com/backstage/backstage) | Apache-2.0 | 34,891 | TypeScript / React | CNCF developer-portal framework; software catalog, ownership, tech docs, scaffolder templates. The catalog is a ready-made, already-trusted grounding graph for an engineering agent. |
| Spotify Portal AI plugins | [spotify/portal-ai-plugins](https://github.com/spotify/portal-ai-plugins) | Apache-2.0 | 3,302 | TypeScript | Puts the Portal CLI inside coding agents: catalog search, service briefings from ownership/health/incident data, and action invocation **with help, dry-run and explicit confirmation**. Last push 2026-10-23. |

**Order of operations:** before proposing a new catalog for an engineering agent, ask whether
Backstage is already running. If it is, the ownership graph is free, politically accepted, and
better maintained than anything a six-week project will build. If it is not, this file's
`DataHub`/`OpenMetadata` rows remain the answer for data, not for services.

## Where the agent's user interface sits relative to everything in this file

The collaboration-platform section above covers the agent's **front door** — Slack, Mattermost,
a chat surface the user goes *to*. The layer found in the fifth pass is different: the agent
renders *inside* the business application the user is already in — the ERP screen, the ticket
form, the CRM record.

That distinction decides the deliverable:

- **Chat front door** (Slack/Mattermost/Open WebUI): fastest to ship, best for knowledge
  retrieval and Q&A, and it requires the user to leave their work to ask a question.
- **In-app generative UI** (AG-UI / A2UI / json-render / openui — see `repos/foundations.md`):
  the agent proposes an action as native components *in the screen where the work happens*.
  More integration work, far higher adoption, and the only shape in which an agent can realistically
  replace a step in a process rather than comment on it.

**The warning that belongs in this file specifically.** Open WebUI's licence already blocks
silent white-labelling (row above). The in-app layer has a different and larger risk: the
standalone-chat-shell projects in that category are being **archived** —
[Chainlit/chainlit](https://github.com/Chainlit/chainlit) (Apache-2.0, 12,498 ★) among them.
If a client's vertical deployment has a Chainlit front end, that is an archived dependency
sitting in front of a production system, and the README does not say so. Check for it in
discovery; it is a credible, dated reason to open a modernisation conversation.

**For a vertical platform specifically**, the integration point is almost always the platform's
own component library: an ERPNext or Odoo screen that renders an agent's proposal using the
suite's own widgets looks like part of the product; the same proposal in a floating chat bubble
looks like a bolt-on and gets switched off after the pilot.

## Cómo customizar con AI — the pattern that survives the license

1. **Do not fork the base platform.** Run it stock; copyleft stays contained in the
   client's own deployment.
2. **Expose it as tools, not as a database.** Wrap the platform's existing API behind an
   MCP server and put [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge)
   (Apache-2.0) in front as the gateway and registry.
3. **Put the agent layer in a separate, permissive repo** — CrewAI / LangGraph / Agno.
   This is where Globant's IP lives and it stays MIT/Apache.
4. **Give the agent an identity, not a shared key** — Keycloak for identity, OPA or Cerbos
   for which tools it may call.
5. **Keep the human in the loop on writes.** Reads can be autonomous; anything that
   mutates an ERP record goes through an Appsmith (Apache-2.0) approval console.
6. **Localise last and separately.** Pull the OCA `l10n-*` module for the target country
   into the client's deployment; never vendor it into Globant code.
7. **Gate every skill the agent is given.** Platform vendors now publish agent skill
   bundles — [dbt-labs/dbt-agent-skills](https://github.com/dbt-labs/dbt-agent-skills)
   (Apache-2.0, 766 ★) and [NVIDIA/skills](https://github.com/NVIDIA/skills) (Apache-2.0,
   4,095 ★) are both real and useful. They are still third-party code that executes with
   the agent's permissions: scan with [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector)
   (Apache-2.0) and gate with [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator)
   (Apache-2.0) in CI before any of it reaches an environment that can write to an ERP.
   See `compose/patterns.md` Receta 7.
8. **Put the agent in a service task, not in place of the engine.** If the client has a BPM
   engine, the process stays there and keeps its audit trail; the agent is one step inside it
   (Flowable, Apache-2.0). This is what makes "agentic" auditable to a process owner.

---

## BI & analytics platforms — the vertical an enterprise data agent plugs into

**Added sixth pass, 2026-11-20.** This file already had Superset under "Internal tools,
workflow & BI." That single row understated a whole category: the client almost always
*already owns* a BI platform, and the agent engagement is to put a question-answering surface
in front of it, not to replace it. The licence spread in this category is unusually wide, so
the containment pattern matters more here than almost anywhere else in this file.

| Platform | Licence (verified by reading the file) | ★ | Customisation posture |
|----------|---------------------------------------|---|----------------------|
| [apache/superset](https://github.com/apache/superset) | Apache-2.0 | — (already catalogued above) | The permissive default. Embed, fork, re-skin, ship. |
| [evidence-dev/evidence](https://github.com/evidence-dev/evidence) | **MIT** | 7.1k | "BI as code": reports are SQL + markdown in git. The best fit when the *agent* should author or modify a report, because a pull request is a reviewable artefact and a dashboard click is not. |
| [lightdash/lightdash](https://github.com/lightdash/lightdash) | **MIT except `packages/backend/src/ee/`** | 6.2k | Open core, dbt-native, self-described "agentic BI". Build against the MIT paths and **pin the `/ee` exclusion in the build** so it cannot drift in during an upgrade. |
| [metabase/metabase](https://github.com/metabase/metabase) | **AGPL-3.0 outside `enterprise/`**, Metabase Commercial Licence inside | 50.4k | The one most clients already run, and the one with the strongest copyleft. **Deploy and configure it; do not embed or modify it inside something Globant delivers as the client's own product.** Put the agent *beside* it — reading the same semantic layer — rather than inside it. |

**The pattern that survives the licence here is the same one this file already states, applied
to a specific trap:** the agent does **not** integrate into the BI tool. Both the BI tool and
the agent read the **same semantic layer** (`cube-js/cube` or `dbt-labs/metricflow`). That one
decision does three things at once — it keeps the agent's numbers identical to the dashboard's
numbers, it keeps Globant's code out of an AGPL process, and it means swapping the BI tool later
does not touch the agent. If the agent is built *into* Metabase, the client has an AGPL
obligation and a rewrite the next time they change BI vendor.

---

## Enterprise search & the permission-sync carve-out — read this before quoting an "open source Glean" (added seventh pass, 2026-11-20)

Enterprise search over the client's own document estate is one of the most requested
agentic deliverables, and the open-source answer everyone reaches for is
[onyx-dot-app/onyx](https://github.com/onyx-dot-app/onyx) — which this KB already lists in
`agents/top.md` Tier 2 as "MIT core + `ee/` enterprise carve-out", 33,488 ★. That row was
correct and is unchanged. What it did not say is **which feature is inside the carve-out**,
and the answer changes the engagement.

**Verified at file level this pass, on `main`, over `raw.githubusercontent.com`:**

| Path probed | Result | Meaning |
|-------------|--------|---------|
| `backend/ee/onyx/external_permissions/__init__.py` | **200** | The permission-sync package exists — **inside `ee/`**. |
| `backend/ee/onyx/external_permissions/sharepoint/doc_sync.py` | **200** | SharePoint document-permission sync: enterprise-licensed. |
| `backend/ee/onyx/external_permissions/google_drive/doc_sync.py` | **200** | Google Drive document-permission sync: enterprise-licensed. |
| `backend/onyx/external_permissions/__init__.py` | **404** | **There is no copy outside `ee/`.** The MIT tree does not contain this capability at all. |

And the root `LICENSE` states the boundary in its own words: *"All content that resides under
'ee' directories of this repository is licensed under the Onyx Enterprise License"* — naming
`backend/ee/LICENSE`, `web/src/app/ee/LICENSE` and `web/src/ee/LICENSE` — with everything
outside those directories "available under the 'MIT Expat' license".

**Probing seventeen candidate connector names, eleven have a `doc_sync.py` under `ee/`:**
`sharepoint`, `google_drive`, `confluence`, `jira`, `slack`, `gmail`, `teams`, `github`, `box`,
`linear`, `hubspot`. That is a **verified lower bound, not a count** — secondary blogs claim 12,
13 and 16 and do not agree, and the directory listing could not be enumerated from this
environment (repository scope), so this KB states the eleven it proved and does not pick a
number it cannot support.

**So what — and this is the commercially decisive sentence of the pass.** The single feature
that stops an enterprise search agent from overserving documents is precisely the feature
carved out of the MIT licence. A client who self-hosts "open source Onyx" to keep their
documents in-house gets retrieval over **everything that was ingested, flat, for every user**.
The privacy-motivated choice and the oversharing failure mode are the *same decision*, and the
client will not discover it until someone asks the agent a question about a colleague's salary.

**The three honest paths, which is what an engagement lead should be able to say in the room:**

1. **Buy the Onyx Enterprise Edition / Cloud.** The capability exists, it is theirs, it is not
   a Globant build. Fastest, and the correct recommendation when the client's connectors are
   the eleven proved above.
2. **Build the entitlement boundary on the permissive stack** — the components are in
   `repos/foundations.md` under "The entitlement boundary", and the build is
   `compose/patterns.md` **Receta 16**. This is the right answer when the client's systems are
   *not* mainstream connectors (a mainframe, a regional ERP, a government filing portal), which
   is exactly the LATAM and public-sector situation in `intel/market.md`.
3. **Ship the MIT build scoped to a genuinely flat corpus** — published policies, product
   documentation, the handbook. Legitimate, cheap, and honest, *provided* it is written down
   that the corpus is flat by design and no entitled content may enter it. This is the one that
   silently becomes option 2 when the pilot succeeds and someone connects SharePoint.

**Never quote path 3 and then let SharePoint be added without re-pricing.** That transition —
from flat corpus to entitled corpus — is the whole of Receta 16, and it is not a configuration
change.

---

## Integration platforms — the system the client already runs, and the cheapest agent surface they own (added eighth pass, 2026-11-21)

Every vertical in this file — ERP, CRM, ITSM, BPM, collaboration — is reached from
outside through an integration layer. In most enterprises of the size Globant sells
to, **that layer is already deployed, already connected and already owned by a team
with a change process.** Treating it as a platform to agent-enable, rather than
something to work around, is the single largest cost reduction available in a Receta 1
engagement.

| Plataforma | Repo | Licencia | Stars | Qué es | Cómo se customiza con AI |
|---|---|---|---|---|---|
| Apache Camel | [apache/camel](https://github.com/apache/camel) | Apache-2.0 (byte-read, 11,357 B) | 6,419 ★ | The enterprise integration runtime: 300+ components for SAP, Salesforce, JDBC, JMS, FTP, mainframe and message buses, expressed as routes. | **`camel-ai-tool` turns an existing route into a tool** callable from LangChain4j, Spring AI, OpenAI-shaped clients and any MCP client at once; `camel-mcp-server` publishes them; `camel-ai-resource` exposes a route as a read-only MCP resource; `camel-a2a` speaks A2A. No new integration code. |
| Conductor | [conductor-oss/conductor](https://github.com/conductor-oss/conductor) | Apache-2.0 (11,309 B) | 32,494 ★ | Netflix-origin workflow orchestration, now community-governed. | Agent steps as workers in an existing workflow definition, with the orchestration decision staying in Conductor rather than in the prompt. |
| Dapr | [dapr/dapr](https://github.com/dapr/dapr) | Apache-2.0 (11,411 B) | 26,212 ★ | CNCF. State, pub/sub, bindings and workflow as sidecar APIs. | [dapr/dapr-agents](https://github.com/dapr/dapr-agents) makes each agent a durable workflow and an actor — the write survives a restart. |

### Why this is a *different* claim from the one in `compose/patterns.md` Receta 1

Receta 1 agent-enables an ERP by writing an MCP server in front of it. That is correct
and still the right answer when no integration layer exists. But where one does:

- The connections, credentials and network paths **already exist and are already
  approved**. The security review you would otherwise run for a new MCP service has
  mostly been run already, years ago, for the route.
- The transformations **already encode the client's business rules** — field mappings,
  validation, the reason invoice posting needs three fields the API docs do not
  mention. A hand-written MCP server starts from the API; a Camel route starts from the
  accumulated institutional knowledge of how that API is actually used here.
- There is **an owning team with a change process**. This matters more than it sounds:
  the commonest reason an agent pilot stalls in month three is that nobody owns the
  integration it depends on.

**Star counts mislead badly here**, and this file's own trend 11 predicted it: Camel at
6,419 ★ is far below the agent frameworks, and it is the most enterprise-ready thing in
this table. The star count measures developer enthusiasm; Camel's constituency is
integration architects, who do not star repositories.

### What to check before quoting this

1. **Camel version.** The unified `camel-ai-tool` and the built-in MCP server are
   recent (the 4.2x line). A client on 4.8 or 3.x does not have them, and an upgrade
   across a Camel major is a project in itself. **Ask for the version before the
   proposal, not after.**
2. **The artefact name is `camel-mcp-server`.** Apache's blog says "camel-mcp"; the
   tree does not contain that. Verified by reading `components/camel-ai/pom.xml`.
3. **Routes are not tools just because they can be published.** A route that posts a
   financial transaction must not be exposed as a tool without the write-boundary
   controls in **Receta 17** — least of all on the strength of an MCP
   `destructiveHint`, which the specification itself says clients must treat as
   untrusted.

## Supply-chain platforms — the system of record for "what are we running" (added ninth pass, 2026-11-24)

Every other platform in this file is something the *client already runs* that an agent can plug into.
This section is the exception that proves the rule: **it is the platform a client with an agent estate
usually does not run yet**, and it is the one that every governance claim in `intel/trends.md` and every
regulatory deadline in `intel/market.md` silently depends on.

The `repos/foundations.md` AI-BOM section produces inventory documents. **Until this pass the KB had
nothing that *operates* them.** The difference matters commercially: generating an SBOM is a
deliverable you hand over once; running the platform that re-evaluates it against tomorrow's
advisories is **a managed service with a renewal**.

| Platform | Licence (byte-read) | ★ | Last commit | What it is, and why it is the customisable base |
|---|---|---|---|---|
| [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | Apache-2.0 | 4.5k | 2026-11-23 | **The Odoo-shaped entry in this layer**: an OWASP flagship "intelligent Component Analysis platform" with a server, UI, API and policy engine that ingests CycloneDX SBOMs and **continuously re-evaluates them as new advisories land**. The AI angle is not a fork: [`cdxgen`](https://github.com/CycloneDX/cdxgen) emits an **AI-BOM** (prompt files, AI services, **MCP configs**, model metadata) and **submits it directly to a Dependency-Track server**, so the client's existing component-analysis platform becomes the AI inventory with no new system. Caveat read from its own page: the repo page does **not** advertise ML-BOM/AI-BOM support — the AI capability lives in the *generator*, so **validate the round-trip before quoting it**. |
| [guacsec/guac](https://github.com/guacsec/guac) | Apache-2.0 | 1.6k | 2026-11-24 | The graph layer above it: SBOMs **and attestations** (CycloneDX, SPDX, in-toto ITE6, DSSE, SLSA, CSAF/OpenVEX) normalised into one queryable graph. Use it for the questions Dependency-Track cannot answer because they span systems — *"which deployed agents contain this component?"* Its own page states identifiers are often absent and linking is **heuristic**, so ingestion errors occur: a graph for investigation, not an authoritative register. |
| [stacklok/toolhive](https://github.com/stacklok/toolhive) | Apache-2.0 | 2.4k | 2026-11-23 | "Enterprise-grade platform for running and managing MCP servers." The **runtime enforcement point** — the place a server that failed admission can actually be refused rather than merely flagged. |
| [agentic-community/mcp-gateway-registry](https://github.com/agentic-community/mcp-gateway-registry) | Apache-2.0 | 1.1k | 2026-11-23 | Gateway **and** registry with OAuth and **security scanning at registration**, holding unsafe servers, agents and skills for review. AWS-oriented (EKS/ECS/EC2, Bedrock). **The architecture to copy is admission control at registration time**, not inspection at runtime — by runtime the credential has already been handed over. |

### The retired entry, kept deliberately

[NimbleBrainInc/mpak](https://github.com/NimbleBrainInc/mpak) (Apache-2.0) was an MCP package registry
with bundle signing, GitHub-OIDC provenance and an **L1–L4 trust ladder** ("Basic / Standard /
Verified / Attested"). It was **archived by its owner on 2026-11-23** — the day before this pass — with
`registry.mpak.dev` to be shut down and its servers moved to a vendor catalogue. It is listed here, in
a platforms file, **because its trust ladder is the best articulation of this layer's maturity model
that this pass found, and it is now a design reference rather than a dependency.** Do not build on it.
Do borrow the ladder when a client asks what "trusted MCP server" should mean contractually.

### What to check before quoting any of this

1. **Dependency-Track is a platform, so it has platform costs** — a database, an upgrade path, an owner.
   It is not a CLI you add to CI. Scope it as a system, or the engagement under-runs on effort.
2. **The AI-BOM round-trip is the thing to pilot in week one**: `cdxgen aibom` → Dependency-Track
   ingest → policy violation on an unapproved model or MCP server. If that loop closes on the client's
   real repositories, the rest of the governance story is credible. If it does not, say so early —
   `cdxgen`'s own page warns `--component-type` alone does **not** enable model discovery.
3. **None of these prove authorship.** They operate inventories and graphs. Publisher identity for MCP
   servers comes from the registry's namespace verification (DNS/OIDC) and artefact identity comes from
   `cosign` — see `repos/foundations.md` and `compose/patterns.md` Receta 18.

---

## The platform the containment layer plugs into — the client's existing Kubernetes, not a new product (added tenth pass, 2026-11-24)

Every other section of this file names a *system of record* an agent can be put on top of — an ERP,
a CRM, an ITSM, a BPM engine, a collaboration suite. This section names the platform the agent
itself **runs on**, because the tenth pass established that containment is not a product you install
beside those systems: it is a set of controls you attach to a cluster the client already operates.

**The commercial consequence is unusually favourable.** There is nothing to license, nothing to
procure and no new vendor to onboard — which also means there is no product budget to raise. The
engagement is funded as platform engineering, and the artefacts are CRDs, policies and rulesets in
the client's own GitOps repository.

### What the client already has, and what has to be true for this to be a short engagement

| Prerequisite | Why it decides the estimate | How to check before quoting |
|---|---|---|
| A Kubernetes estate the client controls nodes on | Isolation runtimes are installed per node and surfaced as a `RuntimeClass`. On a fully managed platform where node configuration is closed, `gVisor` may be the only option available — it needs **no hardware virtualisation** — and Kata/Firecracker may be off the table | Ask which `RuntimeClass` values exist today; if the answer is none, add a node-pool work package |
| A CNI that can express egress policy | Default-deny egress is the control that makes every other one load-bearing. Cilium supplies an **egress gateway** and therefore a fixed, allowlistable exit IP; a CNI without egress-gateway support changes the design | `kubectl get pods -n kube-system` and ask which CNI; confirm whether `CiliumEgressGatewayPolicy` or an equivalent exists |
| An admission controller already in the cluster | Kyverno or Gatekeeper is what makes "no agent pod without a `RuntimeClass` and a default-deny policy" mechanically unskippable rather than a runbook step | If one is present, this work package is policy authoring only — days, not weeks |
| Gateway API v1.5.0 CRDs | `kubernetes-sigs/agent-sandbox` requires the full Gateway API v1.5.0 CRD bundle for gateway-based client connections | `kubectl get crd \| grep gateway.networking.k8s.io` and check the bundle version |

### The one platform question worth asking before anything else

**Is there a supported downstream build?** Red Hat is reported (developers.redhat.com, July 2026) to
publish a **downstream build of the upstream `kubernetes-sigs/agent-sandbox` project**. **This is
secondary-sourced — the host could not be fetched in this session — and it should be verified for
any OpenShift engagement, because it changes the conversation completely.** A supported downstream
build means the client's platform vendor carries the support burden for the sandbox layer, and the
engagement becomes configuration against a supported product rather than integration of an upstream
subproject. On AKS, `Azure/kars` documents **Kata with AMD SEV-SNP** as an option, which is the
confidential-computing answer where the client's requirement is that the *operator* cannot read the
sandbox's memory.

### Where this sits relative to everything else in this file

The agent reaches the systems in the sections above **through** this layer, which means the order of
work is fixed and worth stating to a client who wants to start with the visible thing:

1. **Containment** (this section) — the cluster the agent runs in, with its four controls.
2. **Entitlement** (the enterprise-search carve-out section) — who the agent is acting for.
3. **The write channel** (the integration-platform section) — how its action reaches the ERP, CRM or
   ITSM named in this file.
4. **The surface** (the collaboration-platform and generative-UI sections) — where the employee
   meets it.

Steps 2, 3 and 4 are all demonstrable without step 1, and that is exactly why pilots stall at the
security review. **Containment is the step with no demo and the shortest critical path.**

## Platforms that were invisible to a GitHub-only inventory (added eleventh pass, 2026-11-24)

Every platform row in this file before this pass lived on `github.com`. That was an unmeasured
habit rather than a judgement, and this pass measured it: **314 of 314 addresses on one forge.** The
rows below are real, running enterprise platforms that were missing for that reason alone.

### On GitLab — verified, with the licence read rather than inferred

| Platform | Repo | Real licence | Stars | Default branch | Last activity | Agentic opportunity |
|---|---|---|---|---|---|---|
| **Mayan EDMS** | [mayan-edms/mayan-edms](https://gitlab.com/mayan-edms/mayan-edms) | **GPL-2.0-only** (byte-read from `LICENSE`; API said `other`) | **683** | `master` | **2026-11-24** | *"Advanced enterprise … DMS."* Belongs beside Paperless-ngx in the document section above, and is the **more enterprise-shaped** of the two (workflows, metadata, cabinets). Same containment rule as every copyleft platform here: agent beside it, over the API. Pair with **docling** (MIT) for ingestion and the conversion pipeline stays Globant IP. |
| **GitLab CE** | [gitlab-org/gitlab](https://gitlab.com/gitlab-org/gitlab) | **MIT** | **6,209** | `master` | 2026-11-24 | A platform the client very often already self-hosts, with a **permissive** community edition — rare in this file. The agent surface is the one place in the estate where an agent already holds credentials: CI. See `gitlab-opencode` in `agents/top.md`. |
| **Flectra** | [flectra-hq/flectra](https://gitlab.com/flectra-hq/flectra) | GPL-3.0 | 252 | **`3.0`** | **2026-07-15** (~4 months idle) | Odoo-lineage ERP+CRM. Listed for completeness of the ERP map; **lead with Odoo or ERPNext** unless a client is already on Flectra. Quote the idleness honestly. |
| **Dokos** | [dokos/dokos](https://gitlab.com/dokos/dokos) | GPL-3.0-or-later | 39 | **`develop`** | 2026-11-24 | ERPNext derivative on the Dodock/Frappe low-code framework, **French-origin and actively developed** — the EMEA-localised sibling of the APAC-origin ERPNext above. Where ERPNext's India-first localisation is the objection, this is the answer. |

**Read the default-branch column before cloning.** Across the GitLab projects verified this pass the
default branch was `master`, `main`, `develop` **and `3.0`**. The habit of assuming `main` and
falling back to `master` fails on Flectra outright; GitLab returns the branch in the same API call
as the licence.

### Mayan EDMS carries a constraint this file has not recorded before, and it is not the licence

Its `LICENSE` file states the copyleft grant and then adds two things no other platform in this KB
declares:

- a **US Copyright Office registration** — *"Registered … under Registration No. TX 8-577-731"*; and
- **registered trademarks** — *"The name 'Mayan EDMS' and the Mayan EDMS logo are registered
  trademarks of Roberto Rosario, U.S. Reg. Nos. 7,889,160 and 7,889,166. This is a copyright license
  and grants no rights in those trademarks. Their use is governed by `TRADEMARK_POLICY.md`."*

**Why this changes a proposal rather than a code review.** The GPL question ("may we modify and
deploy it?") and the trademark question ("may we call it that?") have different answers here. A
white-labelled or client-branded deployment is the normal shape of a Globant delivery, and for this
platform the branding is governed by a separate policy document and registered marks — while the
registered copyright strengthens the author's enforcement position on the code. Neither fact blocks
anything; both belong in the legal annex **before** someone proposes "our DMS, built on Mayan".
This is the first platform in this file where the **brand**, not the licence, is the binding
constraint.

## The sovereign workplace estate — the layer an agent is deployed *into* (added eleventh pass, 2026-11-24)

The forge audit pointed at a gap this file had in plain sight. The collaboration section above
covers **chat** (Rocket.Chat, Mattermost, Chatwoot) and the document section covers **document
repositories**. Neither covers the **workplace suite** — files, project, wiki, groupware — which is
where European sovereignty programmes actually land and where enterprise knowledge work actually
sits. All three rows verified 2026-11-24 via `gh api search/repositories`.

| Platform | Repo | Real licence | Stars | Last push | Agentic opportunity |
|---|---|---|---|---|---|
| **Nextcloud** | [nextcloud/server](https://github.com/nextcloud/server) | **AGPL-3.0** | **37,621** | 2026-11-24 | The default self-hosted file and groupware platform in European public sector and mid-market. AGPL, so the standing rule applies with force: **agent as a separate service over the API**, never a fork. The highest-volume source of real client documents available for a pilot. |
| **OpenProject** | [opf/openproject](https://github.com/opf/openproject) | GPL-3.0 | **17,676** | 2026-11-24 | Project and portfolio management, German-origin, heavily used in regulated and public-sector estates. The natural place for an agent that reads status and drafts reporting — which is the single most requested internal agent in this KB's experience of the category. |
| **XWiki** | [xwiki/xwiki-platform](https://github.com/xwiki/xwiki-platform) | **LGPL-2.1** | 1,336 | 2026-11-24 | The enterprise wiki, and **the most permissive licence of the three** — LGPL permits linking, so an extension can be built against it without the AGPL/GPL containment dance. Lowest stars, best licence position: the inverse ranking is the point. |

**Why this trio and not an arbitrary three.** They are the components European sovereign-workplace
procurement bundles together, and that bundling is why they belong in one section rather than three
scattered rows. The commercially useful observation is the **licence gradient inside one deployment**:
AGPL-3.0 for files, GPL-3.0 for project, LGPL-2.1 for wiki. An agent that spans the suite crosses
three copyleft regimes in a single engagement, so the integration must be **one external service
talking to three documented APIs** — the asymmetry rule this file already states, applied three times
at once.

### Named leads this session could not verify, recorded as leads and not as findings

- **openDesk** — the German sovereign-workplace programme that bundles components of exactly the kind
  above. Its source is hosted on **openCoDE** (`gitlab.opencode.de`), which **refuses connection from
  this session** (`CONNECT tunnel failed, 403`). No licence, version, component list or activity claim
  is made here. It is named so a future pass with a wider network policy knows where to look, and so
  that an EMEA engagement lead who hears the name from a client knows the KB has not assessed it.
- **Tryton** — a full ERP whose canonical home is `foss.heptapod.net`, also refused. Its GitHub
  presence, [tryton/tryton](https://github.com/tryton/tryton), is explicitly *"Mirror of tryton"*,
  247★, and reports **no licence** — so the mirror cannot be used to establish the licence either.
  **Not usable as a proposal base from this session's evidence.** This is the cleanest illustration in
  the KB of the difference between *"we looked and it is not there"* and *"we could not look"*.

### Where these rows sit relative to the rest of this file

The ERP/CRM map at the top of this file is now **complete across both reachable forges** for the
suites a client is likely to name: Odoo, ERPNext, OFBiz, Dolibarr, Krayin, Huly on GitHub; Flectra,
Dokos, Mayan EDMS, GitLab CE on GitLab. The workplace suite is new and sits **above** the catalog
layer and **beside** the chat layer: chat is where the employee talks to the agent, the workplace
suite is what the agent reads and writes while they do.

---

## Twelfth pass, 2026-11-24 — the base model as a vertical platform, and the licence that decides whether you may customise it

This file exists because of a simple proposition: a real system you can customise beats a greenfield
build. **Odoo, ERPNext and Tryton are in here for that reason — and an open-weights model is the same
kind of asset.** It is a platform you fine-tune, quantise, distil and redistribute. Which of those
four verbs you are permitted to perform is **not** a property of the model's quality; it is a property
of its licence, and for weights that licence is **not** in the `LICENSE` file.

Every licence below was byte-verified from `raw.githubusercontent.com` on **2026-11-24**.

| Base model | Origin / region | Weights licence | May you fine-tune and ship the result? |
|---|---|---|---|
| **Salamandra** ([langtech-bsc/salamandra](https://github.com/langtech-bsc/salamandra)) | Barcelona Supercomputing Center — **EMEA** | **Apache-2.0**, `LICENSE` 11,357 B | **Yes, unconditionally.** No AUP, no download gate, no inherited base licence, no naming obligation. Strong Iberian-language coverage. **The default recommendation for a European client who wants a non-US base** |
| **OLMo** ([allenai/OLMo](https://github.com/allenai/OLMo)) | AI2 — **North America** | **Apache-2.0**, `LICENSE` 11,359 B | **Yes.** And uniquely among the families probed, training data and code are published too, so it survives an OSAID-style openness test rather than merely an "open weights" claim |
| **Qwen3** ([QwenLM/Qwen3](https://github.com/QwenLM/Qwen3)) | Alibaba — **APAC** | **Apache-2.0**, per `README.md:397`; **no `LICENSE` file in the repo** | **Yes** — but expect to defend it, because the repository looks unlicensed to a scanner. Keep the README line in the engagement file |
| **NVIDIA Cosmos** ([NVIDIA/Cosmos](https://github.com/NVIDIA/Cosmos)) | NVIDIA — **North America** | **OpenMDW-1.1**, `LICENSE` 2,619 B | **Yes, and outputs are explicitly unrestricted.** Caveat: no SPDX identifier, so the client's SBOM tooling will report it as unlicensed. Budget one conversation with their security team |
| **SEA-LION** ([aisingapore/sealion](https://github.com/aisingapore/sealion)) | AI Singapore — **APAC** | **Depends on the checkpoint** — MIT where possible, otherwise Llama 3 or Gemma terms (`README.md:88`) | **Only after resolving the specific checkpoint.** The project's own paper claims "fully open MIT"; the README and the Gemma-variant card disagree. Excellent Southeast-Asian language coverage, so it is worth the resolution work |
| **Latam-GPT** (`latam-gpt/Llama-3.1-70B-LatamGPT-SFT-1.0`) | CENIA, Chile — **LATAM**; launched 2026-02-10 | **Llama 3.1 Community License** *(secondary-sourced; model card host unreachable from this session)* | **Yes, subject to Meta's terms** — which means the AUP, the "Llama" naming obligation and the 700M-MAU clause travel with it. Reported free to companies and public institutions, >300B tokens |
| **Apertus** (EPFL + ETH Zurich + CSCS) | Swiss AI Initiative — **EMEA**; v1.5 released 2026-07-24 | Reported **Apache-2.0 + a separate Apertus LLM Acceptable Use Policy**; v1.5 weights **gated** (login + acceptance) | **Probably yes, with an AUP to read.** Sources disagree on whether the AUP binds redistribution of unmodified weights. **The download gate is a procurement fact**: an air-gapped client cannot `wget` it |
| **Gemma** ([google-deepmind/gemma](https://github.com/google-deepmind/gemma)) | Google — **North America** | **UNRESOLVED.** Repo `LICENSE` is Apache-2.0 **for the code**; `README` states no licence at all | **Do not commit this week.** Secondary sources split on whether Gemma 4 moved to Apache-2.0 in April 2026 while 1–3 remain under the Gemma Terms of Use. `ai.google.dev` does not resolve from this session |

### The inheritance rule, because it is the one that catches people

**A fine-tune cannot be freer than its base.** Two of the three "sovereign" models above are
derivatives of US base models and inherit those licences in full. When a client says *"we want to
build on the national model"*, the resolution order is:

1. **The base model's licence** — and its acceptable-use policy, which is part of the licence.
2. **The fine-tune's own licence**, which can only add restrictions, never remove them.
3. **Any download gate**, which is not a licence term but will still stop an air-gapped deployment.

"It is a sovereign model" is a claim about the training data and the language coverage. **It carries
no information about the licence**, and in the LATAM case it is specifically a Meta licence.

### How this pairs with the ERP and CRM platforms above

The pairing a client will actually ask for is **Odoo or ERPNext plus a model that may be customised
and redistributed**. For an EMEA engagement that is **Salamandra (Apache-2.0)**; for an air-gapped one
it is Salamandra or OLMo, because both can simply be downloaded; for a LATAM engagement where
Spanish and Portuguese quality is decisive, Latam-GPT is the strongest linguistic option **and the
Llama terms must be in the statement of work**. The gate that produces this determination in a
repeatable way is **Receta 23** in `compose/patterns.md`.

---

## Thirteenth pass, 2026-11-24 — the platform's own delete does not delete, and the GDPR module for the open-source ERP is not open source

This file has mapped the suites a client already runs for twelve passes: which are permissive,
which are copyleft, which localise for LATAM, which the agent can sit beside. It has never asked the
one question a privacy review asks first: **when the client clicks delete in this platform, what
happens to the bytes?** The answer, measured in source code rather than taken from a vendor page,
changes how every erasure commitment in a proposal must be worded.

### The finding, read from the code at `SuiteCRM/SuiteCRM`

SuiteCRM is the open-source CRM most often proposed as the permissive-adjacent alternative to
Salesforce, and this KB did not hold it. It is held now, with the property that matters:

| Platform | Repo | Licence | Stars | Default branch | Last push |
|---|---|---|---|---|---|
| **SuiteCRM** | [SuiteCRM/SuiteCRM](https://github.com/SuiteCRM/SuiteCRM) | **AGPL-3.0** | 5,877 | **`hotfix`** | 2026-11-04 |
| SuiteCRM Core (v8 line) | [SuiteCRM/SuiteCRM-Core](https://github.com/SuiteCRM/SuiteCRM-Core) | **AGPL-3.0** | 290 | **`hotfix`** | 2026-11-04 |

**Read from `data/SugarBean.php` at `hotfix`, line 5313 — this is the delete path for every bean in
the system:**

```php
public function mark_deleted($id)
{
    ...
    $this->deleted = 1;
    $this->mark_relationships_deleted($id);
    ...
    $query = "UPDATE $this->table_name set deleted=1 , date_modified = '$date_modified' where id='$id'";
    $this->db->query($query, true, "Error marking record deleted: ");
```

**A delete in SuiteCRM is an `UPDATE`.** The row stays, every column stays, and the method
immediately above it in the same file is `mark_undeleted()` — the platform ships the inverse
operation, which is proof the bytes were never gone. This is the SugarCRM lineage's `deleted` flag,
inherited by every module.

**Why this is the most consequential row in this file for an agent engagement.** The agent does not
read the CRM through the CRM's UI. It reads through SQL, a CDC stream, a lakehouse table or a vector
index built from an extract — **and none of those honour a `deleted=1` convention unless somebody
wrote the filter.** So the standard failure is not exotic: a customer exercises erasure, a
support rep confirms it in the CRM, and the agent keeps answering questions from the record for as
long as the embedding lives. The platform is behaving exactly as documented. The erasure
commitment is what was wrong.

**What to do, in the order that survives an audit:** (1) treat `deleted=1` as *withdrawn from the
application*, never as erased; (2) make hard deletion or in-place anonymisation an explicit,
scheduled job with its own log; (3) assert in a test that every downstream consumer — CDC sink,
lakehouse table, vector index — drops the record, and **re-query to prove absence** rather than
trusting the cascade. The full seven-place cascade is in `repos/foundations.md`; the build is
Receta 25.

> **Generalise it before quoting any platform in this file.** Soft delete is the default in the
> whole ERP/CRM tradition, not a SuiteCRM defect — the pattern is a `deleted`, `active` or
> `archived` column. **Odoo, ERPNext, Dolibarr and Axelor each need the same check run against
> their own ORM before an erasure claim is made about them.** This pass verified it for SuiteCRM
> from source and did **not** verify it for the others, so no claim is made about them here. That
> is a measured gap and the next pass's cheapest work.

### Axelor — the one suite in this file that ships data-subject machinery

| Platform | Repo | Licence | Stars | Default branch | Last push |
|---|---|---|---|---|---|
| **Axelor Open Suite** | [axelor/axelor-open-suite](https://github.com/axelor/axelor-open-suite) | **AGPL-3.0** | 989 | **`master`** | 2026-11-24 |

Axelor is a French-origin ERP+CRM (**EMEA-origin**, which matters for the sovereignty argument in
`intel/market.md`) and it is the only suite encountered in this pass whose own documentation
describes a GDPR module with a **processing register**, **access requests**, **deletion requests**
and **pseudonymisation or anonymisation on request** — the Fides feature set, inside the ERP,
maintained by the vendor.

> **Licence resolved from bytes, and it went the copyleft way.** The search API reports
> **`NOASSERTION`** for `axelor/axelor-open-suite`. `LICENSE` at `master` opens: *"Axelor is
> published under the GNU AFFERO GENERAL PUBLIC LICENSE, Version 3 (AGPLv3)."* **AGPL-3.0** — the
> same containment rule this file already applies to ERPNext and Dolibarr: an external agent
> service over the published API, never a fork. In the same pass, `kiprotect/klaro`'s identical
> `NOASSERTION` resolved to **BSD-3-Clause**. One badge, two opposite answers, one pass — see
> `intel/trends.md`.

**The caveat that stops this becoming a recommendation.** 989 stars against Odoo's 56,064 and
ERPNext's 41,596. Axelor is a **credible answer to a specific objection** — "our ERP has to handle
data-subject requests natively, and we are in the EU" — not a general-purpose replacement. Lead
with Odoo or ERPNext; bring Axelor when the privacy requirement is the deciding one.

### The licence trap in this layer, and it is in the module ecosystem

The retention and purge functionality for the open-source ERP is sold as community modules, and
**at least one prominent "GDPR storage-limitation / retention + purge" module for Odoo is published
under OPL-1 — the Odoo Proprietary License.** A module that implements Article 5(1)(e) storage
limitation, with legal holds and an immutable audit log of deletions, is exactly the component a
client wants, and taking it means **a proprietary dependency sitting at the centre of the
compliance story** in an otherwise LGPL-3.0 deployment.

**So the erasure engagement on Odoo is a build, not an install** — and that is a defensible,
quotable position rather than a disappointment: the retention policy is client-specific anyway, the
audit log is the deliverable, and an AGPL/LGPL-clean implementation is a smaller work package than
the proprietary licence review it replaces.

> **Verification limit, declared.** `apps.odoo.com`, `store.suitecrm.com` and `docs.axelor.com` all
> fail to resolve from this session (outside its allowed network domains, probed once each). The
> **module licence (OPL-1), the Axelor GDPR feature list and the SuiteCRM vendor commentary are
> therefore search-snippet-level, not primary.** Everything in the tables above — repository path,
> licence, stars, default branch, push date — and **the `mark_deleted` source listing** are
> byte-verified from reachable primaries. Check the module licence on the store page before
> quoting it to a client.

## Accessible component systems — the cheapest way to make an agent UI conformant (added fourteenth pass, 2026-11-24)

> The pattern this file is built on — *start from something that already works* — has an exact
> analogue in accessibility, and it is the highest-leverage finding of this pass for a build team.
> **Do not hand-roll the agent's chat surface.** Two government design systems already carry the
> accessibility testing an enterprise would otherwise pay for, and one of them is MIT.

| Platform | Repo | Licence (byte-read) | Origin | Why it is the starting point |
|---|---|---|---|---|
| **GOV.UK Frontend** | https://github.com/alphagov/govuk-frontend | **MIT** (Crown Copyright, Government Digital Service) | **EMEA (UK)** | npm `govuk-frontend` 6.6.0, 2026-10-15. Components tested against real assistive technology by a government that is legally obliged to get it right. MIT means it ships in a client artifact with no conditions beyond attribution |
| **U.S. Web Design System** | https://github.com/uswds/uswds | **Mixed — resolve before use** | North America | npm `@uswds/uswds` 3.14.0, 2026-08-18, SPDX field `SEE LICENSE IN LICENSE.md`. Byte-read of that file: US-Government works are public domain, but it states explicitly that **"a few parts of this project are not in the public domain"**. Section 508-aligned, and the reference set for US public-sector work |
| **ARIA Authoring Practices Guide** | https://github.com/w3c/aria-practices | **W3C Software *and* Document License** | Global (W3C) | The patterns themselves. Note the difference from `w3c/wcag`, which is under the W3C **Document** Licence with no modification right — the APG licence *does* cover software use |

### The `NOASSERTION` rule, applied again and landing in the middle

The eighth pass established that `NOASSERTION` is the **absence of a verdict**, to be resolved by
byte-read in both directions — and that four such badges turned out permissive. USWDS is the first
case this KB has measured where the honest answer is **neither**: a public-domain core with
declared non-public-domain parts. The resolution is not "permissive" or "restricted" but
*"enumerate the parts before shipping"*. Record it that way in the client's OSS review.

### What the client already has, and what this changes

- If the client's front end is already on GOV.UK Frontend or USWDS (any UK or US public-sector
  engagement, and a surprising number of regulated private ones), **the agent's UI inherits a
  tested component layer** and the work shrinks to the streaming behaviour, which no component
  library can give you (`compose/patterns.md`, Receta 27).
- If it is on a generic component library, the accessibility of the chat surface is **unowned**,
  and that is the finding to put in front of the engagement lead on day one.
- The assistive technology itself is part of the client's estate and is **not** something you
  deliver: `nvaccess/nvda` is GPL-2.0-or-later, VoiceOver and JAWS are proprietary. You drive them
  in a test job (`repos/foundations.md`, this pass); you never bundle them.

## Dónde se declara el número: ninguna suite abierta trae módulo ESG (added fifteenth pass, 2026-11-24)

> **El informe de sostenibilidad es un entregable de la suite, no de una herramienta aparte** — pero
> en el open source permisivo ese módulo **no existe**, y eso es precisamente el hueco vendible.

Licencias, estrellas y `default_branch` leídos el 2026-11-24; las dos `NOASSERTION` resueltas por
lectura byte a byte del `LICENSE`.

| Plataforma | Licencia real | ★ | `default_branch` | Estado del módulo de sostenibilidad |
|---|---|---|---|---|
| [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** (byte-read; la API dice `NOASSERTION`) | 56 065 | **`20.0`** | **No hay módulo ESG nativo.** Lo que se documenta es construirlo con *dashboards* y *spreadsheets* — configuración, no módulo |
| [frappe/erpnext](https://github.com/frappe/erpnext) | GPL-3.0 | 41 597 | `develop` | Sin módulo de sostenibilidad encontrado |
| [cortezaproject/corteza](https://github.com/cortezaproject/corteza) | Apache-2.0 | 2 192 | **`2026.9.x`** | Sin módulo. **La única suite Apache-2.0 de la tabla** — y por eso la base preferente cuando hay que extender |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 | 1 151 | **`trunk`** | Sin módulo. ERP de la ASF, permisivo |

**Por qué `odoo/odoo` aparecía como `NOASSERTION`:** su `LICENSE` empieza con el preámbulo *"For
copyright information, please see the COPYRIGHT file"* antes del texto de la LGPLv3, y eso basta
para que el clasificador de GitHub no emita veredicto. **LGPL-3.0 confirmada por lectura directa**,
coherente con el modelo Community/Enterprise que esta KB ya tenía registrado.

**Y la observación de método que esta tabla hace sola:** cuatro suites, cuatro `default_branch`
distintos — `20.0`, `develop`, `2026.9.x`, `trunk` — y **ninguno es `main`**. La regla T86 del pase
19 de `energy-kb` se confirma fuera de su industria: iterar `main`/`master` a ciegas falla en las
cuatro, y la rama viene en la **misma** llamada que la licencia.

### La trampa del pase, y es de nombre

`crbnos/carbon` — 2 860★, push 2026-11-24, aparece **arriba** en cualquier búsqueda que combine
`carbon` con `ERP`. **No es una herramienta de huella de carbono.** Es un **ERP/MES/QMS de
manufactura** (cotización, MRP, inventario, planta, trazabilidad por lote/serie sobre un esquema
Postgres, con API REST y servidor MCP). La lectura byte a byte de su `LICENSE` dice, literalmente,
que *"everything in this repository is licensed under the GNU Affero General Public License, version
3 **only**"* **salvo** los *Enterprise files*, que van bajo la **Carbon Commercial License**.

Es decir: **AGPL-3.0-only + carve-out comercial**, y además la palabra del nombre no describe el
dominio. Dos formas de equivocarse en un solo repo. Se registra explícitamente porque es falsable en
treinta segundos de README — igual que AMIRIS no era un agente LLM en `energy-kb`.

> **Lo interesante es que sí tiene servidor MCP.** Como *vertical agentizable* de manufactura es un
> candidato legítimo; lo que no es, es la capa de medición ambiental. Dos fichas distintas para un
> mismo repo.

### El hueco, declarado como tal

Se buscó específicamente un módulo ESG/huella **permisivo** acoplable a una suite abierta y **no se
encontró**. Lo más cercano es `lxzxl/carbonink` (**MIT, 4★, push 2026-10-09**): contabilidad GHG de
escritorio, local-first y *offline*, que produce un inventario ISO 14064-1 y expone un servidor MCP
sobre el inventario. **4★ no es una base para un cliente**, pero la forma —inventario local +
MCP— es exactamente la que un agente necesita, y por eso se cita.

**Conclusión para un *engagement*:** el módulo de declaración ambiental sobre la suite abierta del
cliente es **trabajo a construir**, no software a configurar, y el formato de salida ya está
decidido por el regulador (XBRL vía `Arelle/Arelle`, Apache-2.0 — ver `repos/foundations.md`). Esa es
la oportunidad, y es de las pocas de esta KB donde el *build* no compite contra un open source
maduro.

### La pieza LATAM de esta capa, y es real

`EquipoAnaliticaXM/API_XM` — **MIT, 75★, push 2026-11-10, `default_branch=master`**. Librería Python
de acceso a **SIMEM.co** y **SINERGOX/XM**, los sistemas de información del operador del sistema
eléctrico **colombiano**. No es contabilidad de carbono: es el **dato de red nacional** con licencia
permisiva, que es justamente lo que falta para calcular un factor de intensidad local sin heredar
ODbL de Electricity Maps. Es el hallazgo LATAM del pase y se detalla en `intel/market.md`.

---

## Sixteenth pass, 2026-11-24 — the translation management system: the platform that decides whether the agent's prose is allowed to ship

> This file's governing rule has held for fifteen passes: **the base platforms are copyleft, the
> agent layer is permissive, so Globant's IP belongs in the agent layer over a documented API.**
> This layer obeys that rule, and then adds a twist the file has not recorded before — **the one
> permissive platform here is also the least popular**, so the usual "pick the most-starred base
> platform" instinct lands on exactly the wrong row.

### Why a TMS is a vertical platform and not a library

A translation management system is the **system of record for approved wording**: it holds the
source strings, the translations, the glossary, the translation memory, the reviewer's sign-off and
the audit trail of who changed which sentence. That makes it the same *kind* of thing as the ERP and
CRM rows above — something the client may already run, with a documented API, that an agent layer
can sit on top of. It is **not** the thing that translates; that is the engine layer in
`repos/foundations.md`.

The agentic pattern is the same one this file has recommended since the first pass, with the
approval step restored: **the agent proposes wording, the TMS holds it as an unapproved
suggestion, a human reviewer approves it, and only approved strings reach production.** An agent
that writes customer-facing prose straight into the product has skipped the only control in this
layer.

| Platform | Licence (verified 2026-11-24) | Stars | Last push | Why it is a starting point | Licence verdict for Globant |
|---|---|---|---|---|---|
| [mozilla/pontoon](https://github.com/mozilla/pontoon) | **BSD-3-Clause** | 1,679★ | 2026-11-24 | Mozilla's own platform, running Mozilla's own localisation at scale for over a decade. Translation memory, per-locale permissions, reviewer workflow | ✅ **The recommendation.** The only fully permissive TMS in this layer — embeddable, extendable, re-licensable, no copyleft and no `ee/` |
| [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | **GPL-3.0** (byte-read) | 6,180★ | 2026-11-24 | The category leader: widest file-format coverage, tight git integration, large self-hosted install base — **the one a client most likely already runs** | ⚠️ **Fine to run and integrate, not to embed.** Hosting it internally and calling its API is not distribution; linking its code into a client product is |
| [tolgee/tolgee-platform](https://github.com/tolgee/tolgee-platform) | **Apache-2.0 *except* `ee/` = non-commercial** (byte-read) | 4,162★ | 2026-11-24 | In-context editing of UI strings — genuinely the best developer experience in the layer | ❌ **Do not quote it.** See the carve-out below |
| [ever-co/traduora](https://github.com/ever-co/traduora) | **AGPL-3.0** | 2,140★ | 2026-11-24 | API-first and light — the easiest to drive programmatically | ⚠️ **AGPL network clause.** Exposing it as a service to the client's users triggers source obligations. Internal-only, or not at all |
| [translate/translate](https://github.com/translate/translate) | **GPL-3.0** | 988★ | 2026-11-24 | Translate Toolkit: format conversion **plus `pofilter`** — programmatic QA checks over translated files | ⚠️ Use as a **CLI in a pipeline** (a separate process, invoked, not linked), which is how its copyleft stays contained |

### The carve-out to read before quoting Tolgee — the onyx pattern, second occurrence

An aggregator in this pass described Tolgee as *"self-hosting is fully open-source"*. Its root
`LICENSE` says otherwise, in its own third line:

> *"Tolgee monorepo uses multiple licenses … All content that resides under the **`"ee/"` and
> `"/webapp/src/ee"`** directory of this repository, is licensed under the license defined in
> `"ee/LICENSE"`. Content **outside** of the above mentioned directories … defaults to the
> **"Apache License 2.0"**."*

And `ee/LICENSE` is the **Tolgee EE License version 1**: *"non-commercial purposes only"*, *"you may
not provide the software to third parties as a hosted or managed service"*, *"you may not … disable,
or circumvent the license key functionality"*.

**Two separate consequences, both commercial:** Globant **may not use `ee/` features in paid client
work at all**, and **may not run Tolgee as a managed service for a client** where that service
exposes `ee/` functionality. This is the **seventh pass's `onyx-dot-app/onyx` finding repeated** —
permissive headline, enterprise features fenced into `ee/`, and the fence is invisible to a licence
badge. The seventh pass called it a one-off. It is now a pattern with two instances, and the
check-before-quoting step belongs in every scoping call:
**`curl raw.githubusercontent.com/<org>/<repo>/<branch>/ee/LICENSE` before the platform goes in a deck.**

### The inversion this layer adds to the file's governing rule

Everywhere else in this file, the most popular platform is a reasonable starting point and the
licence is the thing to check. Here, **popularity and licence point in opposite directions**:

| Rank by stars | Platform | Licence | Usable as a Globant deliverable? |
|---|---|---|---|
| 1 | Weblate — 6,180★ | GPL-3.0 | Run it, integrate over its API — do not embed |
| 2 | Tolgee — 4,162★ | Apache-2.0 **+ non-commercial `ee/`** | **No** |
| 3 | ever-traduora — 2,140★ | AGPL-3.0 | Internal only |
| **4** | **Pontoon — 1,679★** | **BSD-3-Clause** | ✅ **Yes, without conditions** |

The permissive answer is **last by stars** and **first by licence**. The same inversion holds one
layer down in `repos/foundations.md`: LibreTranslate is the most-starred engine (17,840★) and AGPL,
while `argos-translate` (MIT, 6,691★) **is the same engine** without the AGPL API wrapper.

### How the agent layer attaches — and where it must not

**Attach here:** the TMS's API — read untranslated strings, write **suggestions**, read the
glossary, read the translation memory. Every TMS above exposes this, and suggestions are a
first-class concept in the data model precisely because machine output has always needed review.

**Do not attach here:** the approval endpoint. An agent that approves its own suggestions converts
the one human control in this layer into a logging step. If the client wants volume, the correct
move is **auto-approving a measured, named subset** — e.g. strings whose reference-free QE score
clears a threshold *and* whose glossary terms all validate — with the rest queued for a human.
That subset is a decision the client's legal and brand owners make, **not** a default, and it is
written down in Receta 30.

### Where this sits relative to the rest of this file

Every platform already in this file is a **source of strings** for this one. The ERP's invoice
templates, the CRM's email templates, the ITSM's ticket macros, the knowledge platform's articles,
the collaboration platform's bot replies — each is customer-facing prose that a region's language
law can reach. The fiscal localisation section above (`OCA/l10n-argentina`, `l10n-brazil`,
`l10n-chile`, `l10n-mexico`) is the **false friend to keep straight**: in the ERP world "l10n" means
*tax rules and invoice layouts*; in this layer it means *language*. Both are now in this KB. An
Odoo deployment can be fully `l10n-brazil` compliant on tax and still be in breach of a
Portuguese-language service duty, because they are different obligations with the same nickname.

### What to check before quoting any of this

1. **Does the client already run a TMS?** If it is Weblate, the engagement is an integration, not a
   platform build — and that is a cheaper, better engagement.
2. **If not, propose Pontoon** and say why in licence terms, because the client's engineers will ask
   why not the 6,180★ option.
3. **Probe `ee/`** on any platform before it reaches a deck.
4. **Confirm which regions the client's prose is served into** — that determines whether this is a
   product-quality project or a compliance project. `intel/market.md` has the duties by region.
5. **Never quote the approval step as automatable** without naming the measured subset and getting
   the client's brand and legal owners to sign off on its boundary.

---

## Decimoséptimo pase — 2026-11-24 — la capa de plataforma del documento fiscal

> La pregunta de este archivo es siempre la misma: **¿qué sistema real se puede customizar con AI
> encima?** En el plano fiscal la respuesta tiene una trampa que conviene ver antes de elegir: **las
> dos plataformas de facturación más estrelladas del ecosistema no son open source en el sentido que
> necesita una entrega alojada.**

### Las plataformas de facturación: estrellas altas, licencias que excluyen el alojamiento

| Plataforma | Repo | Licencia (leída byte a byte) | ★ | Rama por defecto | Veredicto para entrega |
|---|---|---|---|---|---|
| **Invoice Ninja** | [invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja) | **Elastic License 2.0** (`LICENSE`, **3 891 B**) | 10 617 | `v5-stable` | ❌ **No para servicio gestionado.** ELv2 prohíbe *«provide the software to third parties as a hosted or managed service»*. Insignia: `NOASSERTION` — **y era honesta** |
| **Akaunting** | [akaunting/akaunting](https://github.com/akaunting/akaunting) | **Business Source License 1.1** (texto de MariaDB, `LICENSE.txt`, **3 654 B**) | 10 338 | `master` | ⚠️ **Uso en producción permitido con exclusiones.** El *Additional Use Grant* enumera los usos prohibidos; hay que leerlo contra el modelo de entrega concreto antes de prometer nada |
| **Invoicerr** | [invoicerr-app/invoicerr](https://github.com/invoicerr-app/invoicerr) | **AGPL-3.0** | 735 | **`dev`** | ⚠️ Copyleft de red: aceptable si el cliente la opera él mismo, no si Globant la aloja como SaaS multicliente |
| **ERPNext** | [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | 41 602 | **`develop`** | ⚠️ Ya en la KB. El dato **nuevo** es la rama: `develop`, no `main` |
| **Apache OFBiz** | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1 151 | **`trunk`** | ✅ Ya en la KB. La **única suite permisiva** de esta tabla; rama `trunk` |

**Tercera aparición de la Elastic License 2.0 en esta red de KBs** (tras el hallazgo de
`sovity/edc-ce` en automotive) y **la lectura byte a byte volvió a ser necesaria**: la insignia de
GitHub dice `NOASSERTION` en los dos casos de arriba, y detrás hay **dos licencias distintas con dos
consecuencias comerciales distintas**. Ninguna de las dos es «open source roto»; las dos son
**decisiones de negocio del proyecto** que hay que respetar y presupuestar.

### El patrón real: la plataforma es el libro mayor, la conformidad es una capa aparte

Ninguna de las plataformas de arriba *es* el cumplimiento fiscal. En todas, la conformidad entra por
**módulos de localización** o por **librerías externas**, y ahí es donde se decide el proyecto:

- **Odoo** → módulos `OCA/l10n-*` (**AGPL-3.0**). Para Brasil, [`OCA/l10n-brazil`](https://github.com/OCA/l10n-brazil)
  (376★, push 2026-11-24, **rama por defecto `19.0`**) y, por debajo,
  [`akretion/nfelib`](https://github.com/akretion/nfelib) (**MIT**) — sus especificaciones NF-e y
  CT-e se **regeneraron el 2026-11-03** para la reforma. ⚠️ *Fecha a nivel de snippet del issue
  tracker del proyecto.*
- **Cualquier ERP + Perú** → [`thegreenter/greenter`](https://github.com/thegreenter/greenter)
  (**MIT**, 378★) con [`giansalex/lycet`](https://github.com/giansalex/lycet) (**MIT**) como fachada
  REST: la **única pila nacional LATAM completamente permisiva** encontrada en este pase.
- **Cualquier ERP + EMEA** → [`phax/phase4`](https://github.com/phax/phase4) /
  [`phax/phoss-ap`](https://github.com/phax/phoss-ap) (**Apache-2.0**) para el transporte AS4/Peppol
  y [`itplr-kosit/validator`](https://github.com/itplr-kosit/validator) (**Apache-2.0**) con su
  configuración XRechnung para la validación. **Las reglas CEN que hay debajo son EUPL-1.2**: se
  **referencian**, no se incrustan, si el producto final debe quedar permisivo.
- **Cualquier ERP + México** → [`phpcfdi/sat-ws-descarga-masiva`](https://github.com/phpcfdi/sat-ws-descarga-masiva)
  (**MIT**, 198★) para la conciliación contra el SAT, y `nodecfdi/cfdi-core` (**MIT**) para armar el
  comprobante.

> **La frase que debería entrar en toda propuesta de ERP agéntico de este plano:** el agente puede
> leer, extraer, conciliar, proponer y validar; **la emisión del documento fiscal la firma un humano
> o un PAC/proveedor acreditado.** No es una cautela de producto: en Malasia la *guideline* v4.8
> exige la firma del emisor o de su proveedor de servicios, y en los regímenes de autorización
> previa de LATAM **un reintento automático puede crear un segundo documento fiscal**.
> ⚠️ *Obligaciones de fuente secundaria; detalle y matices en `intel/market.md`.*

## Decimoctavo pase — 2026-11-24 — la capa de plataforma del calendario

> Tema: **dónde vive el día laborable dentro de un sistema que el cliente ya tiene.** La pregunta de
> este pase no es «¿qué calendario instalamos?» sino **«¿qué objeto del ERP decide si el martes es
> laborable, y quién lo mantiene?»**.

### Las aplicaciones de calendario: estrellas altas y licencias que excluyen el alojamiento

| Plataforma | Repo | Licencia (verificada 2026-11-24) | ★ | Qué es |
|---|---|---|---|---|
| Rallly | [lukevella/rallly](https://github.com/lukevella/rallly) | **AGPL-3.0** | 5 368 | Programación de reuniones por votación (alternativa a Doodle). Push **hoy**. |
| Radicale | [Kozea/Radicale](https://github.com/Kozea/Radicale) | **GPL-3.0** | 5 249 | Servidor **CalDAV/CardDAV** ligero. La pieza que da al agente un calendario propio sin Google ni Microsoft. |
| Easy!Appointments | [alextselegidis/easyappointments](https://github.com/alextselegidis/easyappointments) | **GPL-3.0** | 4 502 | Reserva de citas con disponibilidad por proveedor. |
| Nextcloud Calendar | [nextcloud/calendar](https://github.com/nextcloud/calendar) | **AGPL-3.0** | 1 200 | Calendario sobre Nextcloud; CalDAV completo. Push **hoy**. |
| Cal.com | ya en la KB | **AGPL-3.0** | — | Alternativa a Calendly. |

**CINCO DE CINCO SON GPL O AGPL, Y ESO ES UN PATRÓN ESTRUCTURAL, NO UNA CASUALIDAD.** El pase
diecisiete midió exactamente el mismo reparto en el transporte AS4/Peppol —Oxalis-NG (EUPL-1.1+),
Holodeck B2B y OpenAS2 (GPL-3.0), Domibus (EUPL-1.2), con una sola pila permisiva viva—. **Dos capas
sin relación entre sí, el mismo resultado: la biblioteca es permisiva y la aplicación de cara al
usuario es recíproca.**

**Qué significa AGPL-3.0 para un engagement, dicho sin rodeos:** la cláusula de red alcanza al
**uso en red**, así que alojar una versión modificada para un cliente **puede obligar a ofrecer el
código correspondiente a los usuarios de ese servicio**. No es un impedimento —hay clientes para
quienes es irrelevante, y el autoalojamiento sin modificar no genera obligación de publicar— pero
**va en la sección de riesgos de la propuesta, no en el anexo técnico**, y la alternativa permisiva
de esta capa es **presentación, no servidor**: [`fullcalendar/fullcalendar`](https://github.com/fullcalendar/fullcalendar)
(**MIT**, 20 790★) pinta el calendario y no lo almacena.

### El patrón real: el calendario laborable es un objeto del ERP, y ahí es donde se customiza

Las tres plataformas que esta KB ya tenía son el sitio correcto para esta capa, y por eso se vuelven
a listar con la rama verificada y no con la licencia como única nota:

| Plataforma | Repo | Licencia | ★ | Rama por defecto | El objeto que decide el día laborable |
|---|---|---|---|---|---|
| Odoo | [odoo/odoo](https://github.com/odoo/odoo) | insignia `NOASSERTION` (Community LGPL / Enterprise propietaria — ya registrado) | 56 070 | **`20.0`** | El calendario de recursos y la lista de festivos por compañía: define horas laborables, turnos y ausencias, y de ahí cuelgan plazos, nóminas y planificación. |
| ERPNext | [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | 41 603 | **`develop`** | La **Holiday List** por empresa y la asignación de calendarios a empleados y proyectos. |
| Apache OFBiz | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1 151 | **`trunk`** | El único **permisivo** de los tres, y el que permite redefinir el calendario de la empresa sin restricción de licencia. |

**La recomendación concreta, y es la que cambia el presupuesto:** **no construya un servicio de
calendario nuevo.** En un cliente con ERP, la lista de festivos y el horario laboral **ya existen,
ya están aprobados por RR. HH. o por finanzas y ya son los que usan nómina y facturación**.
Duplicarlos en el agente crea **dos verdades que divergen en el primer festivo autonómico**. El
patrón correcto es: **el agente lee el calendario del ERP como fuente, y usa
[`vacanza/holidays`](https://github.com/vacanza/holidays) (MIT) o
[`focus-shift/jollyday`](https://github.com/focus-shift/jollyday) (Apache-2.0) solo para los países
donde el ERP no tenga lista cargada** — declarándolo como tal, no como respaldo silencioso.

### Qué comprobar antes de cotizar cualquier cosa de esta sección

1. **La versión de `tzdata`, CLDR e ICU de la imagen** donde corre la plataforma, y el `zic` con que
   se compiló (ver el hallazgo del `NEWS` de tzdb en `repos/foundations.md`: `zic` **2023d-2026a** en
   modo `slim` produce un TZif que hace ignorar una transición real).
2. **Quién mantiene la lista de festivos** y con qué cadencia. Si la respuesta es «se cargó al
   implantar», está desactualizada.
3. **Si la plataforma guarda *offset* o guarda zona.** Un `-03:00` almacenado no sobrevive a un cambio
   de regla; un `America/Santiago` sí.
4. **Si el cliente opera en Canadá o Cuba**, el riesgo es **presente, no teórico**: los cambios de
   2026 entraron en vigor entre marzo y el **1 de noviembre de 2026**, hace tres semanas.

## La plataforma que el cliente ya tiene y que ningún pase anterior nombró: el sistema de registro heredado (added nineteenth pass, 2026-11-24)

Este archivo lleva dieciocho pases listando plataformas que un cliente **podría**
adoptar: ERP abiertos, CRMs, BPM, ITSM, portales, catálogos. Ninguno nombró la
plataforma sobre la que de verdad corre el negocio de un cliente enterprise y que **no
se va a reemplazar en el plazo de un engagement**: z/OS, IBM i y SAP ECC/S/4HANA. La
pregunta vendible no es "¿qué plataforma abierta ponemos?", es **"¿qué puede alcanzar un
agente de la plataforma que ya está ahí, y con qué licencia?"**

### Las tres plataformas heredadas, y la capa abierta que cada una tiene encima

| Plataforma del cliente | Canal de acceso que ya existe | Capa abierta utilizable (verificada 2026-11-24) | Licencia de esa capa |
|---|---|---|---|
| **SAP ECC / S/4HANA (ABAP)** | ADT sobre HTTP (el mismo que usa Eclipse) | `abapGit` (1984★) + `abaplint` (323★) + `SAP/abap-cleaner` (697★) + `code-pal-for-abap` (444★) + 4 servidores MCP (88–215★) | **MIT y Apache-2.0** — la capa heredada mejor cubierta del mundo |
| **IBM i / AS-400 (RPG, Db2 for i)** | Mapepire (socket SQL) | `codefori/vscode-ibmi` (430★, MIT) + clientes Mapepire (Apache-2.0) + `mcp-server-db2i` (30★, MIT) | **MIT / Apache-2.0**, con el **servidor** Mapepire en GPL-3.0 |
| **IBM Z / z/OS (COBOL, CICS, DB2, JCL)** | Zowe REST sobre z/OSMF | `zowe-cli` (139★) + `zowe-mcp` (25★) + `galasa` (16★) + che4z COBOL LSP (119★) + `zopen` (399 repos) | **EPL-2.0** en casi todo; **Apache-2.0** en `zopen` y en las utilidades de Open Mainframe Project |

**La consecuencia de precio.** Un engagement SAP arranca con herramientas permisivas y
maduras. Un engagement z/OS arranca con herramientas **EPL-2.0** y con una capa agéntica
que prácticamente no existe (un sample de 234★ y un servidor MCP de 25★). **No se cotizan
igual, y el criterio "MIT/Apache/BSD" de esta KB no se puede cumplir en z/OS: hay que
declarar EPL-2.0 al cliente desde la primera reunión.**

### El ERP abierto no es el reemplazo del ERP heredado — es el destino greenfield

Para el patrón "Sidecar o Greenfield" que `intel/market.md` registra como el camino
dominante de modernización de core bancario en LATAM, la plataforma destino abierta y
permisiva verificada sigue siendo:

- **Apache OFBiz** — https://github.com/apache/ofbiz (Apache-2.0, verificado por
  `git ls-remote` el 2026-11-24): suite de ERP/CRM/e-commerce/SCM/MRP en Java. Es la
  única suite ERP de peso con licencia **Apache-2.0** — la mayoría del resto del espacio
  (ERPNext, Dolibarr) es GPL, y eso cambia qué se puede entregar como producto.

**Advertencia de mercado, no de licencia:** en una modernización real, el ERP abierto
casi nunca es el destino de un COBOL bancario. El destino es un servicio Java/Spring o
.NET a medida, y OFBiz entra cuando lo que se reemplaza es un ERP departamental, no el
core. No vender OFBiz como "el destino del mainframe".

### Lo que hay que preguntar antes de prometer cualquier cosa de esta sección

1. **¿El estate expone ya una API remota?** (ADT activo en SAP; z/OSMF habilitado en Z;
   Mapepire instalado en IBM i). Si la respuesta es no, el primer entregable es
   **habilitar ese canal**, no un agente — y eso lo aprueba el equipo de seguridad del
   cliente, no el de desarrollo.
2. **¿Puede correr el toolchain en la caja?** En z/OS esa pregunta tiene respuesta
   abierta y barata: `zopencommunity` (Apache-2.0) tiene ports de bash, git, make, perl y
   la zoslib. Es la primera cosa que vuelve ejecutable cualquier plan posterior.
3. **¿Cómo llega el código fuente a nosotros?** Si viene de z/OS, probablemente venga
   comprimido con TERSE/AMATERSE y hace falta
   `openmainframeproject/tersedecompress` (Apache-2.0) para abrirlo. Suena trivial;
   bloquea el día 1.
4. **¿Hay un sistema de pruebas que pruebe equivalencia?** El framework abierto de unit
   testing de COBOL (`openmainframeproject/cobol-check`) está **archivado desde
   2026-05-28**. La alternativa real es golden-master contra GnuCOBOL (LGPL-3.0). Si el
   cliente espera "los tests existentes", hay que saber que en COBOL muchas veces **no
   existen**, y que construirlos es parte del alcance.

## La plataforma que decide si el agente puede darse de baja: IGA, IdM y el operador que guarda su memoria (added twentieth pass, 2026-11-24)

> La entrada "con forma de Odoo" de esta capa no es un ERP: es el **sistema de gobierno de
> identidades (IGA)** que el cliente ya tiene o que va a tener que tener. Se personaliza, se le
> escriben conectores y se le pone IA encima — y es el único lugar donde la baja de un agente
> puede quedar demostrada. Hasta este pase, esta KB no nombraba ni uno.

| Plataforma | Repo | Licencia (leída byte a byte) | ★ | pushed | Qué se puede construir encima |
|---|---|---|---|---|---|
| **Apache Syncope** | [apache/syncope](https://github.com/apache/syncope) | Apache-2.0 | 349 | 2026-11-24 | La opción **sin asteriscos** de esta capa: gestión de identidades de la ASF, con conectores, sincronización de directorios y aprovisionamiento. Permisiva de verdad, gobernanza de fundación, y se le escriben conectores propios en Java. Es la base recomendable cuando el entregable incluye código que Globant distribuye |
| **authentik** | [goauthentik/authentik](https://github.com/goauthentik/authentik) | **MIT excepto `authentik/enterprise/`** (badge `NOASSERTION`) | 26,448 | 2026-11-24 | IdP moderno y el más adoptado de la tabla. **En la parte MIT**: proveedor SCIM de salida (`authentik/providers/scim/` + comando `scim_sync`), fuente SCIM de entrada (`authentik/sources/scim/`, 41 archivos), y las primitivas `Actor` / `ActorPolicyInheritance`. **Fuera de la parte MIT**: el modelo `Agent` y la caducidad por inactividad (`authentik/enterprise/lifecycle/expiration/`) |
| **midPoint** | [Evolveum/midpoint](https://github.com/Evolveum/midpoint) | **EUPL-1.2 o posterior**; **docs CC BY-NC-ND 4.0** | 556 | 2026-11-24 | La única IGA *completa* del grupo (gobierno, certificación de accesos, recertificación), v4.12.0 en desarrollo, origen **EMEA** (Evolveum, Eslovaquia) y uso declarado en sector público europeo. **Copyleft**: entra solo con el visto bueno de legal, y su documentación **no se puede adaptar** en un entregable |
| **CloudNativePG** | [cloudnative-pg/cloudnative-pg](https://github.com/cloudnative-pg/cloudnative-pg) | Apache-2.0 | 9,657 | 2026-11-24 | El operador donde vive, en la práctica, la **memoria del agente** (Postgres + pgvector, ya en esta KB). Es la plataforma que convierte "¿cuál es el RPO de lo que el agente recuerda?" en una respuesta configurable: archivado de WAL y PITR declarativos |
| **Velero** | [velero-io/velero](https://github.com/velero-io/velero) | Apache-2.0 | 10,386 | 2026-11-24 | La plataforma de backup/restore y **migración** del namespace completo del agente, con hooks pre/post por pod. Nombre canónico `velero-io`, no `vmware-tanzu` |

### Lo que diferencia a estas cinco de un producto comercial de IGA

SailPoint, Saviynt, Okta y Microsoft Entra resuelven esto y son los nombres que el cliente ya
conoce — ninguno estaba en esta KB tampoco. La razón para empezar por las cinco de arriba no es
el precio: es que **el ciclo de vida de un agente no es el de un empleado**, y en una plataforma
abierta se puede modelar. En concreto, tres cosas que hay que escribir a mano en cualquier caso:

1. **El disparador.** El alta/baja de un humano la dispara RRHH. **La de un agente la dispara un
   pipeline de despliegue**, y ningún flujo de gobierno escucha ahí. Hay que conectar el pipeline
   al IGA, y eso es integración, no configuración.
2. **El dueño.** Todo agente necesita un humano responsable y una política de qué pasa cuando ese
   humano se va: ¿se traspasa, se rota la credencial, se da de baja? En authentik esa decisión
   tiene nombre (`MIRROR`/`COPY`/`NONE`, ver `agents/top.md`).
3. **La prueba.** La baja sin evidencia no sirve en una auditoría. Aquí se engancha OSCAL, que
   esta KB ya tiene desde el pase 8: la certificación periódica de identidades no humanas
   produce exactamente el tipo de artefacto que OSCAL representa.

> **Advertencia de open-core, con la medida de este pase.** Tres productos de esta KB usan la
> **misma frase** en su `LICENSE` — *"Portions of this software are licensed as follows"* — y
> **cada uno dibuja la línea en un sitio distinto**: `onyx` carvea el *permission sync* (pase 7),
> `authentik` carvea el modelo `Agent` y la caducidad por inactividad, e `Infisical`
> **no** carvea el ciclo de vida de identidades de máquina (está en la parte MIT, con pruebas
> e2e de limpieza de huérfanas y de alerta de caducidad). Procedimiento, no predicción: cuando
> el `LICENSE` empiece con esa frase, listar el directorio carveado con
> `git ls-tree -r HEAD --name-only` y comprobar si **la función que el engagement necesita** está
> dentro. Son tres minutos y cambia el presupuesto.

## El borde telefónico — la plataforma que el cliente ya tiene y en la que el agente no puede vivir (added twenty-first pass, 2026-11-24)

> Licencias leídas byte a byte de `LICENSE`/`COPYING` el **2026-11-24** vía
> `raw.githubusercontent.com` (la API de GitHub está denegada en esta sesión).

Un contact centre empresarial ya corre sobre una de estas plataformas. La asimetría de licencia
que este fichero viene señalando desde el tercer pase **es más extrema aquí que en ERP o ITSM**:
el borde telefónico es copyleft casi sin excepción, y la única excepción permisiva es también la
más joven.

| Plataforma | Repo | Licencia real | Pila | Oportunidad agéntica |
|---|---|---|---|---|
| **Asterisk** | [asterisk/asterisk](https://github.com/asterisk/asterisk) | **GPL-2.0**, doble licencia negociable con Sangoma US Inc. | C | El motor de telefonía de facto. **Integrar por AMI/ARI (API externa), nunca como módulo cargable** — ver el aviso de abajo |
| **FreeSWITCH** | [signalwire/freeswitch](https://github.com/signalwire/freeswitch) | **MPL-1.1** | C | Conmutador. MPL es copyleft *por fichero*: un módulo nuevo en fichero propio no contamina, pero un parche a un fichero existente sí |
| **Kamailio** | [kamailio/kamailio](https://github.com/kamailio/kamailio) | **GPL-2.0** | C | Proxy SIP de alto volumen. Se habla por protocolo: el agente nunca se enlaza con él |
| **OpenSIPS** | [OpenSIPS/opensips](https://github.com/OpenSIPS/opensips) | **GPL-2.0** | C | Igual que Kamailio en postura de licencia y de integración |
| **FreePBX** | [FreePBX/framework](https://github.com/FreePBX/framework) | **GPL-3.0** (35,146 B) | PHP / Asterisk | Sistema telefónico de empresa, **no** un contact centre: la gestión de campañas, el marcador y la supervisión de agentes hay que añadirlos |
| **jambonz** | [jambonz/jambonz-feature-server](https://github.com/jambonz/jambonz-feature-server) + [jambonz-api-server](https://github.com/jambonz/jambonz-api-server) | **MIT** | Node.js / drachtio | **La única fila permisiva de esta tabla.** CPaaS auto-alojable: el webhook de llamada es el punto de enganche natural del agente, y el código que Globant escriba encima sigue siendo de Globant |
| **drachtio** | [drachtio/drachtio-server](https://github.com/drachtio/drachtio-server) | **MIT** | C++ | El servidor SIP bajo jambonz. MIT hasta la señalización |
| **LiveKit + SIP** | [livekit/livekit](https://github.com/livekit/livekit) + [livekit/sip](https://github.com/livekit/sip) | **Apache-2.0** ambos | Go | La ruta que **evita Asterisk por completo**: SIP entra en `livekit/sip`, sale como WebRTC, y el agente ([livekit/agents](https://github.com/livekit/agents), Apache-2.0) nunca toca código GPL |
| **OpenVoiceOS** | [OpenVoiceOS/ovos-core](https://github.com/OpenVoiceOS/ovos-core) | Apache-2.0 | Python | Asistente de voz on-prem para planta, almacén o kiosko: el caso en que la nube no es opción |

### El aviso de Asterisk, citado de su propio `LICENSE` (no de un resumen)

> «Asterisk is distributed under the GNU General Public License version 2 and is also available
> under alternative licenses negotiated directly with Sangoma US Inc. **If you obtained Asterisk
> under the GPL, then the GPL applies to all loadable Asterisk modules used on your system as
> well**, except as defined below.»

**Esto decide la arquitectura de la primera semana.** Un conector de IA escrito como **módulo
cargable de Asterisk** es obra derivada bajo GPL-2.0 y, si el entregable se distribuye al cliente,
arrastra la obligación de código fuente. El mismo conector escrito como **proceso aparte que habla
ARI/AMI por socket** no lo es. La diferencia entre las dos formas es de un día de trabajo al
principio y de una renegociación de contrato al final. Sangoma puede conceder licencia alternativa
— es una **negociación comercial**, no una casilla de configuración, y hay que abrirla antes del
SOW, no después.

### La consecuencia para el posicionamiento

La tabla se lee en una sola frase: **el borde telefónico es de otro, y el único camino limpio de
extremo a extremo es `livekit/sip` + `livekit/agents` (Apache-2.0) o jambonz (MIT).** Si el cliente
ya tiene Asterisk o FreeSWITCH — y lo habitual es que sí — la arquitectura correcta no es tocar su
conmutador: es **puentear una troncal SIP** hacia el agente permisivo y dejar el conmutador intacto.
Eso también es el argumento comercial más fácil de defender en la sala, porque no pide tocar el
sistema del que depende el negocio hoy.

## La plataforma vista desde la tenencia — qué significa «multi-empresa» en el ERP que el cliente ya tiene (added twenty-second pass, 2026-11-24)

**Por qué este apartado existe:** en todos los pases anteriores las plataformas de este fichero se
describieron por *funcionalidad* (ERP, CRM, ITSM, IdM). Ninguno preguntó la cosa que decide si el
agente puede servir a dos clientes del cliente: **¿la plataforma aísla por inquilino, y dónde vive
ese límite?** Es la diferencia entre un despliegue y N despliegues, y por tanto entre un margen y
otro.

**La distinción que hay que hacerle decir al cliente en la primera reunión**, porque los ERP la
confunden sistemáticamente:

- **Multi-empresa (multi-company)** = varias entidades legales **dentro de un mismo inquilino**,
  con plan de cuentas y consolidación compartidos. Los usuarios de A **pueden** ser configurados
  para ver B. Es contabilidad, no aislamiento.
- **Multi-inquilino (multi-tenant)** = clientes **mutuamente invisibles**, idealmente sin un
  camino de configuración que los una.

**Casi todo el ERP open source del mercado es lo primero y se vende como lo segundo.** Odoo,
ERPNext y Dolibarr (todos ya catalogados en este fichero en pases anteriores, con sus licencias
allí registradas) implementan **multi-empresa**; el aislamiento duro entre clientes se obtiene
**por base de datos o por instancia**, no por una casilla. Para un agente eso tiene una
consecuencia concreta y medible: **si el aislamiento es por instancia, el agente necesita una
credencial, un índice y un presupuesto por instancia** — y ahí es donde entran las piezas que
este pase verificó (`customer_hierarchy` de LiteLLM para el presupuesto, cuotas de Kafka para el
vecino ruidoso, `partition_key`/`is_tenant` para el índice).

**La capa de identidad es la que sí resuelve esto de forma permisiva, y está en el core:**

| Plataforma | Licencia (verificada este pase) | Dónde vive el límite entre inquilinos |
|---|---|---|
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 (`LICENSE.txt` byte a byte), 38,0k ★ | **Dos modelos, y hay que elegir a conciencia:** *realm por inquilino* (aislamiento máximo, IdP y federación propios por cliente, pero degrada con cientos de realms) u **Organizations dentro de un realm** — `server-spi/.../OrganizationModel.java`, **en el core**. Organizations es lo que escala a miles; realm-por-inquilino es lo que exige un cliente regulado que quiere su propio IdP. |
| [apache/pulsar](https://github.com/apache/pulsar) | Apache-2.0, 15,4k ★ | **La plataforma de mensajería con tenencia nativa**: el inquilino es parte del espacio de nombres del *topic*, con API de administración propia (`Tenants.java`). Si el cliente ya tiene Pulsar, **ya tiene inquilinos**. |
| [nats-io/nats-server](https://github.com/nats-io/nats-server) | Apache-2.0, 21,1k ★, CNCF | La **`Account`**: aislamiento por defecto, y `exports`/`imports` explícitos para cruzarlo. Es el modelo más estricto de los tres, y el único donde compartir **obliga** a declarar qué se comparte. |
| [apache/kafka](https://github.com/apache/kafka) | Apache-2.0, 34,3k ★ | **No tiene inquilinos**: tiene ACLs, *topics* con prefijo y **cuotas por principal** (`ClientQuotaManager`). La tenencia se *construye* encima por convención — y conviene decirlo así en una propuesta, porque es trabajo facturable que el cliente cree que viene de fábrica. |

> **Lo que no se encontró, dicho explícitamente:** **ninguna plataforma vertical open source
> (ERP/CRM/ITSM) de las catalogadas en este fichero documenta aislamiento por inquilino a nivel
> de fila con RLS forzada.** Se buscó y no está. Quien lo necesite lo construye en Postgres
> (`FORCE ROW LEVEL SECURITY` + `tenant_id` por transacción, ver `repos/foundations.md`), y eso
> es exactamente el entregable de la **Receta 44**.

## La plataforma de correo — y el reparto de licencias que ya es una ley de esta KB (added twenty-third pass, 2026-11-24)

> El agente empresarial no manda correo «desde la nada»: lo manda desde una plataforma que el
> cliente ya tiene o que hay que desplegar. Estas son las reales, verificadas el **2026-11-24**.

| Plataforma | Licencia **resuelta** · ★ · rama | Qué es, y para qué sirve con IA encima |
|---|---|---|
| [apache/james-project](https://github.com/apache/james-project) | **Apache-2.0** · 1.054 ★ · `master` | **La única plataforma de correo completa y permisiva de esta tabla.** Servidor Java con API de *mailets*: la lógica se inserta **en la ruta del mensaje**, que es exactamente donde tiene que vivir una política de agente (clasificar, redactar PII, exigir aprobación, firmar). Es el «Odoo del correo» para este estudio: base permisiva customizable. |
| [postalserver/postal](https://github.com/postalserver/postal) | **MIT** · 16.975 ★ · `main` | Plataforma de entrega entrante y saliente con panel y API. Sustituye a un proveedor de envío cuando el requisito es que el correo **no salga de la infraestructura del cliente**. |
| [docker-mailserver/docker-mailserver](https://github.com/docker-mailserver/docker-mailserver) | **MIT** · 19.776 ★ · `master` | Pila completa (Postfix + Dovecot + rspamd + OpenDKIM) empaquetada en contenedores. **La vía corta a un entorno de pruebas realista**, con la autenticación ya cableada. |
| [Mailu/Mailu](https://github.com/Mailu/Mailu) | `NOASSERTION` → **MIT** (`LICENSE.md` 1.273 B) · 7.638 ★ · `master` | Servidor de correo como imágenes Docker, con panel de administración. |
| [mail-in-a-box/mailinabox](https://github.com/mail-in-a-box/mailinabox) | **CC0-1.0** · 15.481 ★ · `main` | Despliegue «en un clic» de SMTP y todo lo demás. **CC0 es renuncia de derechos, no una licencia permisiva al uso**: no concede patentes ni incluye descargo de garantía, igual que el dominio público del pase dieciséis. |
| [mautic/mautic](https://github.com/mautic/mautic) | `NOASSERTION` → **GPL-3.0** (en la **línea 91** de un `LICENSE.txt` compuesto de 38.326 B) · 11.103 ★ · **`7.x`** | **La automatización de marketing open source de referencia**: campañas, segmentos, *drip*. Es la plataforma vertical sobre la que un cliente ya manda correo masivo. **Copyleft**: se integra, no se forkea dentro de un producto. |
| [knadh/listmonk](https://github.com/knadh/listmonk) | **AGPL-3.0** · 24.446 ★ · `master` | **La más estrellada de toda esta capa.** Gestor de listas y *newsletters*, binario único. AGPL. |
| [pentacent/keila](https://github.com/pentacent/keila) | **AGPL-3.0** · 2.269 ★ · `main` | *Newsletter* en Elixir. AGPL. |

### El reparto, y es la tercera confirmación independiente en tres pases consecutivos

**La biblioteca es permisiva y la aplicación de cara al usuario es recíproca.** Medido en esta capa:
las **bibliotecas** de autenticación y los **servidores** son MIT/Apache-2.0/BSD
(`go-msgauth`, `mailauth`, `mox`, `james`, `haraka`, `postal`, `chasquid`, `rspamd`), mientras que
**las aplicaciones con las que un humano manda campañas son copyleft sin excepción**: Mautic
(GPL-3.0), listmonk (AGPL-3.0), Keila (AGPL-3.0) e `inbox-zero` (AGPL-3.0) — **cuatro de cuatro**.

El pase diecisiete midió el mismo reparto en el transporte **AS4/Peppol**; el dieciocho, en las
**aplicaciones de calendario** (cinco de cinco copyleft). **Tres capas sin relación entre sí y el
mismo resultado**, que ya se puede enunciar como regla de posicionamiento y no como anécdota:
**lo que Globant puede empaquetar dentro de un producto es la tubería; lo que el cliente ve como
«la aplicación» hay que construirlo o integrarlo a distancia.** La excepción permisiva de esta capa
es **Apache James**, y por eso es la pieza que vale la pena conocer bien.

> **Lo que no se encontró, dicho explícitamente:** **ninguna** de estas plataformas trae un
> **DKIM por inquilino con rotación de selector** —lo que haría falta para que un agente firme en
> nombre de N clientes finales sin compartir clave— ni un **inyector de cabeceras RFC 8058** que un
> test pueda afirmar. Se buscó y no está. Es el mismo tipo de hueco de producto que el pase
> veintiuno midió para la etiqueta audible: **hay que construirlo**, y es la Receta 46.

---

## La plataforma de firma — la que el cliente ya compró, y el reparto de licencias que ya es una ley de esta KB (added twenty-fourth pass, 2026-11-24)

> Todo cliente empresarial **ya tiene** firma electrónica, y casi siempre es DocuSign o Adobe.
> La pregunta de un *engagement* no es «¿qué plataforma elegimos?», sino **«¿sobre qué podemos
> poner un agente sin heredar una licencia que nos impida entregarlo?»**. Las cinco plataformas
> libres reales de esta capa, verificadas el 2026-11-24 con licencia leída byte a byte:

| Plataforma | Licencia (byte a byte) · último commit | Qué es, y qué significa para un estudio |
|---|---|---|
| [documenso/documenso](https://github.com/documenso/documenso) | **AGPL-3.0** (`LICENSE` **34.523 B**) · 2026-11-23 · `main` | La alternativa libre a DocuSign más conocida. **Única dirección de este pase que ya estaba en la KB** (2 apariciones). **AGPL ⇒ alcanza al servicio en red**, que es la forma de entrega. |
| [docusealco/docuseal](https://github.com/docusealco/docuseal) | **AGPL-3.0** (`LICENSE` **34.520 B**) · 2026-11-23 · `master` | Rellenado de formularios y firma. Mismo régimen. |
| [OpenSignLabs/OpenSign](https://github.com/OpenSignLabs/OpenSign) | **AGPL-3.0** (`LICENSE` **35.051 B**) · 2026-11-20 · `staging` | Igual. Nótese la rama por defecto `staging`, no `main`. |
| [hanzoai/sign](https://github.com/hanzoai/sign) | **AGPL-3.0** (`LICENSE` **34.523 B**) · 2026-11-21 · `main` | Igual. |
| [varops/signed-md](https://github.com/varops/signed-md) | **AGPL-3.0** (`LICENSE` **34.020 B**) · **2026-11-24** · `develop` | **La única nativa de agentes** (16 herramientas MCP) y la única con la puerta humana en el servidor. Mismo régimen. |

### El reparto, y es la **quinta** confirmación independiente en pases consecutivos

**Cinco de cinco aplicaciones de firma son AGPL-3.0. Cero excepciones.** Enfrente, en la misma
capa y verificado en el mismo día: **las bibliotecas y los servidores son permisivos o LGPL** —
`pyHanko` (MIT), `bc-java` (MIT), `pdfbox` (Apache-2.0), `c2pa-rs`/`c2patool`/`c2pa-python`/
`c2pa-js` (MIT), `synthid-text` (Apache-2.0), `credo-ts`/`multipaz`/`sd-jwt-python` (Apache-2.0),
`web-bot-auth` (Apache-2.0), `cfssl` (BSD-2-Clause), `smallstep/certificates` (Apache-2.0),
`uts-server` (MIT), `esig/dss` (LGPL-2.1), `OpenSC` (LGPL-2.1), `EJBCA-CE`/`SignServer-CE`
(LGPL-2.1).

El pase 17 lo midió en el transporte AS4/Peppol, el 18 en las aplicaciones de calendario, el 22 en
la tenencia y el 23 en el correo. **Con este pase son cinco capas sin relación técnica entre sí y
el mismo reparto, y a estas alturas no es una observación: es una regla de diseño de oferta.**

> **Lo empaquetable es la tubería; la aplicación con la que un humano hace el acto jurídico es
> recíproca.** Y en esta capa la regla tiene una consecuencia más afilada que en las otras cuatro,
> porque **el acto jurídico es precisamente el que no se puede automatizar** (ver el reparto
> firma/sello en `agents/top.md`): la pieza AGPL es la pieza donde está la persona. **No es una
> coincidencia de licencias, es que el humano y el copyleft viven en el mismo sitio.**

### La plataforma que el agente debería usar y que nadie llama «plataforma»

**`Keyfactor/signserver-ce` (LGPL-2.1, 2026-08-26)** es, de todo lo anterior, lo único diseñado
para que **una máquina** sostenga la clave: firma en servidor, clave en HSM, sin humano en el
bucle. Es la implementación del **sello**, no de la firma. **Que no aparezca en ninguna lista de
«alternativas a DocuSign» es el síntoma**: las listas comparan productos para personas, y el sello
no es un producto para personas. Edición *community*, con el reparto CE/EE de siempre — **cuarta
vez que esta KB mide que lo que se licencia es la operación y no la función** (Onyx: *permission
sync* sólo en `ee/`; Weaviate: licencia partida; Stalwart: multi-tenencia y SCIM en Enterprise;
SignServer/EJBCA: CE frente a EE).

---

## Vigesimoquinto pase — 2026-11-24 — la capa de plataforma de la contraparte: registros públicos, no productos

> La diferencia con todas las capas anteriores de este fichero: aquí **la «plataforma» no es un
> sistema que el cliente ya corre, sino un registro público que el cliente ya consulta a mano** —
> o que paga a un proveedor para que consulte por él. Eso cambia el patrón de venta.

### Lo que existe como plataforma desplegable, con la licencia leída del fichero

| Plataforma | Licencia | ★ | Qué es, y qué se customiza encima |
|---|---|---|---|
| [moov-io/watchman](https://github.com/moov-io/watchman) | Apache-2.0 | 527 | Servicio de screening desplegable: descarga y parsea **US CSL (con BIS Entity List), OFAC, EU CSL, UK CSL, FinCEN 311**. **Es la única pieza de esta capa que es a la vez permisiva y autosuficiente en datos**, porque las listas de gobierno no tienen dueño comercial. Fijar *tagged release* |
| [opensanctions/yente](https://github.com/opensanctions/yente) | MIT (código) | 189 | API de casado desplegable **on-premise como *KYC appliance***. El binario es MIT; **los datos que lo hacen útil, no** (ver abajo) |
| [openaleph/openaleph](https://github.com/openaleph/openaleph) | MIT | 167 | Plataforma de investigación: documentos no estructurados + datos estructurados + enlace de entidades sobre el esquema FtM. Mantenida por **DARC** |
| [artefactual/archivematica](https://github.com/artefactual/archivematica) | **AGPL-3.0** | 528 | Preservación digital de largo plazo, basada en estándares. **El lado de la retención** de esta misma frontera: la decisión de screening es el registro que tiene que sobrevivir. **No es Apache, aunque sea la respuesta estándar**, y **no hace eDiscovery** — no tiene retención legal ni revisión |
| [openownership/visualisation-tool](https://github.com/openownership/visualisation-tool) | Apache-2.0 | — | Render de estructuras de titularidad. La pieza de UI que hace vendible el grafo |

### El patrón real de esta capa: el registro es el libro mayor, el screening es una capa aparte

Es el mismo patrón que el decimoséptimo pase encontró en el documento fiscal, y aquí aparece por
segunda vez con otra forma:

```
[ Registro público / lista oficial — de un tercero, NO desplegable, cambia varias veces por semana ]
            ↓   ingesta versionada y fechada  (watchman, register-ingester-*)
[ Grafo de contrapartes del cliente — FtM + BODS + LEI, en la infraestructura del cliente ]
            ↓   resolución de entidades con estado "sin decidir"  (nomenklatura)
[ Decisión + evidencia — preservada, no sobrescrita  (Archivematica o el WORM del cliente) ]
            ↓
[ Capa de agente — MIT/Apache, IP de Globant: explica, reconcilia, escala a humano ]
```

**La frase que decide el alcance:** el cliente no necesita *una herramienta de screening* — casi
siempre ya paga una. Necesita **que la decisión sea reproducible seis meses después**, con la
versión de la lista que estaba vigente ese día. Eso es ingesta fechada y preservación, y es un
entregable de datos, no de IA.

### Los registros públicos como plataforma, con su régimen de acceso — que es lo que decide si el proyecto es posible

| Registro | Régimen de acceso | Lo que implica para el diseño |
|---|---|---|
| **GLEIF / Global LEI Index** | **Datos CC0**; API `https://api.gleif.org/api/v1` **gratuita y sin autenticación ni API key**; búsqueda por nombre, LEI, BIC, ISIN y **estructuras de relación corporativa**; refresco ~3×/día; espejos en AWS Open Data | **El único identificador global de contraparte sin problema de licencia.** ~3,4 M entidades / 235 jurisdicciones (conteo de tercero contra la API en vivo el 2026-08-21, por tanto aproximado). **No se encontró repositorio oficial de GLEIF en GitHub** — la superficie de integración es una API y un fichero masivo, no una librería que vendorizar |
| **Registros de titularidad real de la UE** | **Cerrados al público.** El TJUE (**WM y Sovim**, C-37/20 y C-601/20, **22-nov-2022**) anuló el acceso del público general; **AMLD6, Directiva (UE) 2024/1640**, lo reconduce a un test de **«interés legítimo»** | **El grafo de titularidad que el agente necesita está legalmente cerrado en EMEA.** Por eso los *ingesters* Apache-2.0 sobre registros que **sí** publican (UK PSC, Eslovaquia) valen más que cualquier *scraper* |
| **UK Companies House PSC** | Publica; `register-ingester-psc` / `register-sources-psc` (**Apache-2.0**) | La ruta EMEA practicable hoy |
| **Open Supply Hub** | [opensupplyhub/open-supply-hub](https://github.com/opensupplyhub/open-supply-hub), **MIT**, 23 ★ | Identidad **a nivel de instalación productiva** — la contraparte **física** debajo de la legal. Se unió a la red **GODIN** de GLEIF en **julio de 2026** |

**El dato de 2026 que un lead debe tener en la cabeza:** en la **República Checa el Ministerio de
Justicia desactivó el acceso público al registro de titularidad real el 17-dic-2025**, y
Luxemburgo e Irlanda ya lo habían restringido a profesionales con interés legítimo o a sujetos
obligados. La tendencia va **hacia el cierre**, no hacia la apertura. Un diseño que asuma lectura
pública del registro europeo **no es desplegable**.

### La trampa de este pase en esta capa, y es la inversa de la regla que gobierna el fichero

La regla de este fichero dice: **las plataformas base son copyleft, la capa de agente es
permisiva, y la IP de Globant va arriba.** Aquí se cumple **con una excepción que invierte el
riesgo**: en `openownership/*` lo copyleft **no es la plataforma, es el validador**.

- **Apache-2.0:** el estándar **BODS** (esquema), `visualisation-tool`, `register-ingester-psc`,
  `register-sources-psc`, `register-common`, `register-sources-bods`.
- **AGPL-3.0:** `bodspipelines`, `bods-gleif-pipeline` (**el puente GLEIF → BODS**),
  `bods-uk-psc-pipeline`, `enricher`, `beneficial-ownership-explorer`, y **`lib-cove-bods`, el
  validador oficial de conformidad**.

**Qué hacer con eso:** desplegar `lib-cove-bods` **como servicio de validación separado que el
cliente opera** —exactamente el trato que este fichero da a una plataforma base copyleft— y **no
enlazarlo** dentro del *pipeline* que Globant pretende poseer. Es un estándar permisivo con
validador de referencia copyleft: la conformidad se comprueba **por frontera de proceso**.

Y una más, en el mismo sitio: el `LICENSE` de `lib-cove-bods` **excluye explícitamente el tema
visual y el logo de BODS**. La licencia del código no te da la marca.

### Y la plataforma que **no** existe, declarada como hueco

**La clasificación aduanera/arancelaria no tiene plataforma abierta verificada.** La API oficial
del *Trade Tariff* del Reino Unido existe y está documentada, y fuentes secundarias de 2026 nombran
`trade-tariff/trade-tariff-backend` como su *backend* abierto; en esta sesión devolvió **404 en la
página del repo y 404 en `raw.githubusercontent.com` para `README.md` en `main` y `master`**. No se
escribe la fila. **Si un engagement necesita clasificación HS, hoy es desarrollo o un proveedor
comercial, no una base abierta que customizar.**

### Dónde encaja esto con el resto del fichero

El ERP y el CRM de las secciones de arriba **ya tienen un maestro de proveedores y de clientes**.
Esta capa **no lo reemplaza**: le añade un atributo —*¿puedo operar con esta entidad hoy?*— que
**caduca en días** y cuya respuesta hay que poder reconstruir con la lista de entonces. La
integración correcta es **al maestro de terceros del ERP**, por API documentada, nunca a su base
de datos, y el agente vive en su propio repositorio permisivo.

## Vigesimosexto pase — 2026-11-25 — la plataforma del interruptor: el sistema que el cliente ya compró para apagar funciones, y en el que el agente debería declararse

> **El patrón de esta KB, aplicado una vez más:** no se construye un panel de control de agentes.
> **Se declara el agente como una funcionalidad más en la plataforma de *feature management* que el
> cliente ya tiene**, y así el interruptor del agente queda donde el equipo de operaciones ya mira,
> con el rastro de auditoría que ya existe y el proceso de cambio que ya está aprobado.
>
> Y aquí el reparto de licencias **vuelve a ser la ley de esta KB**, con una vuelta de tuerca: en
> esta capa la base **no** es copyleft y el agente permisivo. Hay **tres mecanismos distintos** de
> puerta comercial, y **sólo uno se detecta leyendo el fichero `LICENSE`**.

| Plataforma | Repo | Licencia real (leída byte a byte) | ★ | Stack | Oportunidad agéntica |
|-----------|------|-----------------------------------|---|-------|---------------------|
| **Flagsmith** | [Flagsmith/flagsmith](https://github.com/Flagsmith/flagsmith) | **BSD-3-Clause** (de `LICENSE.md`) | 9,5k | Python/Django + React | **La base permisiva más limpia de la capa.** Árbol medido: **cero directorios `ee/`/`enterprise/`**. Lo de pago no está en el repo. Declarar cada capacidad del agente como *flag* con segmentación por cliente final. **La respuesta cuando legal rechaza copyleft.** |
| **GO Feature Flag** | [thomaspoignant/go-feature-flag](https://github.com/thomaspoignant/go-feature-flag) | **MIT** | 2,1k | Go | *«100% Open Source — built on OpenFeature.»* **Sin núcleo de pago alguno.** Ligero: el interruptor cabe en un *sidecar* junto al agente, sin base de datos nueva. La opción para un piloto que debe nacer gobernado. |
| **Unleash** | [Unleash/unleash](https://github.com/Unleash/unleash) | **AGPL-3.0-or-later** (2 oráculos) | 14,3k | Node/TypeScript + Postgres | El líder de la capa. **Integrar sobre su API, nunca forkear dentro del producto del cliente** (misma regla que Odoo/ERPNext en este fichero). **Su reparto de funciones es el dato comercial del pase: `kill switches`, *gradual rollouts* y *audit logs* en abierto; RBAC, *change requests*, SSO y SCIM en Enterprise.** |
| **GrowthBook** | [growthbook/growthbook](https://github.com/growthbook/growthbook) | **MIT Expat excepto 3 rutas** (`LICENSE` propio en cada una, probado 200/200/200) | 8,7k | TypeScript + Mongo | Flags + experimentación + analítica. **Usable como motor de flags; NO como base de la capa agéntica:** los **289 de 7.020 ficheros (4,1%)** propietarios contienen `services/agent-handler.ts`, `services/aiStepPolicy.ts`, `sandbox/sandbox-*.ts`, *contextual bandits* y `models/VectorsModel.ts`. Producción exige **asientos pagados**. |
| **FeatBit** | [featbit/featbit](https://github.com/featbit/featbit) | **MIT** en `LICENSE`, **pero con clave de licencia en ejecución** | 2,0k | .NET + Angular | Autoalojable, MIT limpio y **cero directorios propietarios** — y aun así *«certain features require a valid license key»* (`LicenseVerifier.cs`, `LicenseFeatures.cs`, `GetLicenseQuota.cs`). **Interesante para clientes .NET**, pero la puerta hay que negociarla, no auditarla. |
| **Flipt** | [flipt-io/flipt](https://github.com/flipt-io/flipt) | **FCL-1.0 (MIT Future License)** — **no es OSS hoy**; `rpc/` y SDK Go **sí son MIT** | 5,0k | Go | **Rama por defecto `v2`.** *Git-native*: los flags se versionan y ramifican **con el código**, que es la mejor idea de la capa para un cliente con GitOps. **Se puede hablar con su servidor; no empotrarlo.** Convierte a MIT a los 2 años. |
| **Keep** | [keephq/keep](https://github.com/keephq/keep) | **MIT excepto `ee/`** (13 de 2.755 ficheros, sólo gestores de identidad) | 12,6k | Python + Next.js | *«Open-source AIOps and alert management platform.»* **La plataforma de guardia viable**, y la única: las dos famosas están archivadas. La build MIT es funcional; **se pierde SSO empresarial** (Auth0/AzureAD/Keycloak viven en `ee/`). |

> **Aviso de inventario, porque el README de Keep lo omite:** anuncia *«Enterprise Ready: full
> authentication support (SSO, SAML, OIDC, LDAP)»* y *«granular access control (RBAC, ABAC)»*
> **sin decir que tres de esos proveedores de identidad están en el directorio no-MIT.** Medido
> sobre el árbol, no deducido del texto.

### Las dos plataformas que el cliente va a nombrar y que ya no existen

| Plataforma | Repo | Licencia | ★ | Estado medido |
|-----------|------|----------|---|---------------|
| Grafana OnCall | [grafana-cold-storage/oncall](https://github.com/grafana-cold-storage/oncall) | **AGPL-3.0** | 3,9k | **ARCHIVADO.** Último commit **2026-03-24** (rama `dev`). Grafana remite a **Cloud IRM** — es decir, **la ruta de salida es SaaS, no autoalojada.** |
| Netflix Dispatch | [Netflix/dispatch](https://github.com/Netflix/dispatch) | Apache-2.0 | 6,5k | **ARCHIVADO.** Último commit **2025-09-02**. Su README **invita a forkear**: permisiva, viable, **pero es asumir el mantenimiento y hay que cotizarlo.** |

> **Para una propuesta de respaldo humano del agente:** la respuesta es **Keep**, y conviene
> llevar a la reunión el dato de que las dos alternativas que el cliente leyó en un blog **son de
> sólo lectura desde marzo de 2026 y septiembre de 2025 respectivamente.** Un pase que sólo lea el
> banner de GitHub le habría dado a OnCall tres meses más de vida de los que tuvo (ver T98).

### Dónde se enchufa esto en lo que el cliente ya corre

Igual que la capa de contención (décimo pase) se enchufa al Kubernetes existente y no a un
producto nuevo, el interruptor se enchufa a **tres cosas que ya están desplegadas**:

1. **El clúster.** [`open-feature-operator`](https://github.com/open-feature/open-feature-operator)
   (Apache-2.0, 319 ★) convierte los flags en un **CRD `FeatureFlag`**: el interruptor pasa a
   GitOps y hereda **el RBAC del clúster**, que es justo la pieza que Unleash cobra. **Es la vía
   permisiva para tener control de acceso sobre el interruptor sin pagar RBAC.**
2. **El *pipeline* de despliegue.** [`argoproj/argo-rollouts`](https://github.com/argoproj/argo-rollouts)
   (Apache-2.0, 3,6k ★) si el cliente usa Argo CD; [`fluxcd/flagger`](https://github.com/fluxcd/flagger)
   (Apache-2.0, 5,4k ★, **CNCF graduado**) si usa Flux. **Flagger es el menos invasivo** —CRD
   `Canary` al lado del `Deployment`—, lo que importa cuando no se puede tocar el manifiesto.
3. **La plataforma de alertas.** Keep o [`robusta-dev/robusta`](https://github.com/robusta-dev/robusta)
   (MIT, 3,1k ★) por debajo, con **HolmesGPT** (Apache-2.0, 4,0k ★, CNCF Sandbox) encima para la
   investigación. **Ninguna pieza nueva en el catálogo del cliente: Prometheus ya está.**

### Lo que no hay, dicho como hueco

**No existe plataforma abierta que gobierne agentes como tales** — con inventario de agentes,
política por inquilino, interruptor con aprobación y dossier de evidencia en un solo producto. Lo
que existe es **una plataforma de *feature flags* a la que se le puede declarar el agente como
funcionalidad**. Esa es la propuesta honesta, y es más barata y más auditable que construir el
panel. Lo que Globant aporta es **el mapeo** —capacidad del agente ↔ flag ↔ inquilino ↔ estado
seguro— y **el estado seguro**, que ninguna de estas plataformas define.


## CMDB, gestión de activos y mesa de servicio — las plataformas del límite del cambio (añadido en el vigesimoséptimo pase, 2026-11-28)

Plataformas reales, desplegadas, **customizables con AI por encima** — el criterio de este fichero.
Todas verificadas vivas el 2026-11-28 con `git ls-remote` y licencia leída byte a byte.

| Plataforma | Repo | Licencia **leída** | ★ | Stack | Qué es y cómo se ataca con AI |
|---|---|---|---|---|---|
| **NetBox** | [netbox-community/netbox](https://github.com/netbox-community/netbox) | **Apache-2.0** (10.174 B) | **21.963** | Django + Postgres | **La fuente de verdad de red de referencia del mercado abierto.** Permisiva, así que **se puede forkear y redistribuir dentro del producto del cliente**. El proveedor ya mantiene un **MCP de sólo lectura** (Apache-2.0): el agente consulta el inventario sin tocarlo. |
| **Nautobot** | [nautobot/nautobot](https://github.com/nautobot/nautobot) | **Apache-2.0** (10.174 B) | 1.651 | Django + Postgres | Alternativa con **ecosistema de *apps*** (golden-config, ssot, device-lifecycle). Rama por defecto **`develop`**. La vía cuando el cliente necesita *intended state* y reconciliación, no sólo inventario. |
| **Infrahub** | [opsmill/infrahub](https://github.com/opsmill/infrahub) | **Apache-2.0** (11.340 B) | 555 | Grafo + CI | **La única que trata el cambio como un *commit*:** control de versiones y flujos CI integrados sobre los datos de infraestructura. Rama **`stable`**. Tiene MCP (Apache-2.0) y *agent skills* (Apache-2.0) **del proveedor**. |
| **Ralph** | [allegro/ralph](https://github.com/allegro/ralph) | **Apache-2.0** (11.351 B) | 2.533 | Django | **La única CMDB permisiva a escala para activos de centro de datos y *back office*.** Origen EMEA (Allegro, Polonia). Rama **`ng`**. **Es la respuesta a «no podemos aceptar AGPL».** |
| **BlueKing CMDB** | [TencentBlueKing/bk-cmdb](https://github.com/TencentBlueKing/bk-cmdb) | **MIT** (34.497 B) | 5.772 | Go + Vue | CMDB de operación a escala de Tencent. **MIT**, concedido en el primer párrafo de un fichero de 34 KB lleno de avisos de terceros. Origen APAC; documentación mayoritariamente en chino — **coste de adopción real para un equipo hispanohablante**. |
| **Snipe-IT** | [grokability/snipe-it](https://github.com/grokability/snipe-it) | **AGPL-3.0** (34.519 B) | **15.278** | PHP/Laravel | El inventario de activos de TI más desplegado del mundo abierto. **AGPL: integrar por su API, nunca forkear dentro del producto del cliente** (misma regla que Odoo/ERPNext/Unleash en este fichero). Hay **MCP MIT de terceros** (`jameshgordy/snipeit-mcp`, 41 ★) — **la vía correcta**: el agente habla por API y la AGPL no contamina. |
| **iTop** | [Combodo/iTop](https://github.com/Combodo/iTop) | **AGPL-3.0** (34.520 B, en `license.txt`) | 1.226 | PHP | **CMDB + ITSM en un solo producto**, muy implantado en el sector público y mediana empresa EMEA. Rama **`develop`**. Misma regla AGPL. |
| **GLPI** | [glpi-project/glpi](https://github.com/glpi-project/glpi) | GPL-3.0 | 6.680 | PHP | *(Ya estaba en este fichero)*. Se reencuadra: además de mesa de servicio, es **el registro de activos y contratos** contra el que un agente de cambio debe reconciliar. |
| **Znuny** | [znuny/Znuny](https://github.com/znuny/Znuny) | GPL-3.0 | 616 | Perl | Mesa de ayuda (heredero de OTRS). Relevante como **destino del ticket de cambio** cuando el cliente no tiene ServiceNow. |
| **FreeITSM** | [edmozley/freeitsm](https://github.com/edmozley/freeitsm) | **MIT** (1.066 B) | 140 | — | Commit **2026-11-28**. **Permisivo**, joven. Útil como **base de prototipo o de demo** en una propuesta; no como reemplazo de GLPI/iTop en producción. |

### La regla de licencia de esta capa, dicha sin adornos

**El inventario de red es permisivo; el inventario de negocio es AGPL salvo dos excepciones
(`allegro/ralph` y `bk-cmdb`).** Consecuencia práctica para una propuesta:

1. Si el cliente quiere **AI sobre su inventario de red** → se construye sobre NetBox/Nautobot/
   Infrahub con libertad total, incluida redistribución.
2. Si quiere **AI sobre su estado de activos y servicios** → **Ralph** si puede migrar y necesita
   permisiva; **integración por API** sobre Snipe-IT/GLPI/iTop si ya los tiene (lo normal).
3. **Lo que Globant aporta no es la plataforma** —está resuelta y es gratis— **sino el expediente del
   cambio** (Receta 57): el registro que prueba quién propuso, quién aprobó, cuál era el estado
   pretendido y qué derivó. Ninguna de estas plataformas lo produce con forma de evidencia, y el
   **art. 12 del AI Act** lo va a exigir con fecha.

## Vigesimoctavo pase — 2026-11-29 — el límite del empleado: **7 de 7 suites de RR.HH. son copyleft y aquí no hay ni una excepción permisiva**

El pase 27 dejó escrita una regla: **la fuente de verdad es permisiva cuando inventaría una red y
copyleft cuando inventaría el negocio**, con dos excepciones a escala (`allegro/ralph` Apache-2.0 y
`bk-cmdb` MIT). Este pase la prueba en una vertical sin ninguna relación técnica con la anterior
—**el inventario de personas**— y el resultado es **más limpio y peor para quien quiera empaquetar**:
siete plataformas medidas, **cero permisivas**, y **ninguna excepción a escala**.

| Plataforma | Repo | Licencia (leída byte a byte) | ★ | Último commit | Qué es, y qué se le pone encima |
|---|---|---|---|---|---|
| **Frappe HR** | [frappe/hrms](https://github.com/frappe/hrms) | **GPL-3.0** (`license.txt`, **minúscula**, 34 916 B) | 9 124 | 2026-11-28 | **Ya estaba en esta KB** (se actualiza: 9 088 → 9 124 ★). RR.HH. y nómina sobre Frappe/ERPNext. **Rama por defecto `develop`, no `main`** |
| **Horilla** | [horilla/horilla-hr](https://github.com/horilla/horilla-hr) | **LGPL-2.1** (26 526 B) | 1 531 | 2026-11-28 | HRMS Django completo (reclutamiento, onboarding, asistencia, nómina). **Estaba indexado como `horilla-opensource/horilla`: cambiaron organización Y nombre** (T107). **Rama por defecto `2.0`** |
| **OrangeHRM** | [orangehrm/orangehrm](https://github.com/orangehrm/orangehrm) | **GPL-3.0** (35 823 B) | 1 164 | 2026-11-20 | La suite de RR.HH. clásica en PHP; su módulo de reclutamiento es secundario. La nube de pago **no publica precio** (cotización, mínimo 25 empleados, según comparativas) |
| **OpenCATS** | [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | **DOBLE: MPL-2.0 + CATS Public License 1.1a** (`LICENSE.md`, 43 229 B) | 789 | 2026-11-16 | **El único ATS autónomo autohospedado vivo.** Resucitado: liberó v0.10.0 el 2026-06-23 tras años casi dormido; las comparativas advierten que la reactivación **depende de un contribuidor** |
| **Odoo (Recruitment / HR)** | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3** (community) | — | — | **Ya estaba en esta KB.** ERP-first: pesa demasiado si sólo se quiere un ATS, y resuelve el resto del backoffice si ya está puesto |
| **Kimai** | [kimai/kimai](https://github.com/kimai/kimai) | **AGPL-3.0** (34 523 B) | 5 187 | 2026-11-28 | Registro de tiempo autohospedado. Entra en el plano porque **la hora trabajada es el dato con el que se evalúa a la persona** |
| **ActivityWatch** | [ActivityWatch/activitywatch](https://github.com/ActivityWatch/activitywatch) | **MPL-2.0** (`LICENSE.txt`, 16 726 B) | 19 873 | 2026-11-22 | El seguimiento de actividad más estrellado del mundo abierto, **y está diseñado para el lado del trabajador** (los datos se quedan en su máquina). Es la pieza que **la Directiva 2024/2831 obliga a declarar** si la usa el empleador |

### La lectura que hay que llevar a la reunión

**(a) No existe la suite de RR.HH. permisiva.** Sobre siete plataformas: dos GPL-3.0, una LGPL-2.1,
una LGPL-3, una AGPL-3.0, una MPL-2.0 y una **doble**. En CMDB (pase 27) había dos excepciones a
escala; **aquí hay cero**. Consecuencia de presupuesto, dicha sin adorno: **el sistema de registro
de personas se adopta y se extiende, no se empaqueta dentro de un producto cerrado** — y lo que se
entrega encima (el agente, el expediente de sesgo, el conector) **sí** puede ser permisivo, porque
las piezas de medición lo son (`fairlearn` MIT, `aedt-audit` Apache-2.0) y los conectores MCP
también (`Workday/ai-conversation-bridge` Apache-2.0 del propio proveedor).

**(b) La licencia de OpenCATS no es un valor, es una disyunción, y es nueva en esta KB.** Su
`LICENSE.md` empieza diciendo *«This application is available under two licenses»*: el código de
OpenCATS va en **MPL-2.0** y **el código original del "CATS Project" de 2007 va en CATS Public
License Version 1.1a**, descrita por el propio fichero como *«a modified Mozilla Public License»*.
`CATS Public License` daba **0 apariciones** en esta KB antes de este pase: **clase de licencia
nueva, la 23ª**. Antes de prometer una extensión de OpenCATS hay que saber **de qué mitad del árbol**
sale el fichero que se va a tocar, y eso **no** se resuelve leyendo un campo SPDX (GitHub lo reporta
`NOASSERTION`, correctamente).

**(c) El dato que falta en las tres suites, y es el mismo que la norma pide.** Ninguna de las cuatro
suites de contratación trae **tasas de selección por categoría, *impact ratio* ni el vocabulario de
la auditoría**, y **se midió en el código, no en la intuición**: `search/code` sobre
`frappe/hrms`, `horilla/horilla-hr`, `orangehrm/orangehrm` y `opencats/OpenCATS` con
`"adverse impact"`, `"impact ratio"` y `"selection rate"` da **12 ceros sobre 12 consultas**
(índice de la rama por defecto; ninguno de los cuatro es un fork, así que el límite de T94 no
aplica). Es la misma ausencia que en la capa de agentes. **El ATS guarda la etapa; no guarda por qué.** Ese es el hueco del expediente (Receta
60), y es el que hace que un ATS abierto sea un punto de partida y no una solución.

## Vigesimonoveno pase — 2026-11-29 — quote-to-cash: **el tier de CPQ NO EXISTE en open source**, y el de cobranza tampoco

> Regla de este fichero: una plataforma entra si es **real, instalable y personalizable con IA
> encima**. Lo que no existe **se declara vacío con la medición al lado**, nunca se rellena.

### 🟢 La plataforma del plano, y es la única permisiva y viva: **Kill Bill**

[`killbill/killbill`](https://github.com/killbill/killbill) — **Apache-2.0** (11.357 B leídos),
**5.873 ★**, rama **`master`** (N66: la rama por defecto no es `main`), último commit **2026-11-25
por un humano**. Plataforma de **suscripción y pagos** con arquitectura de **plugins**, en Java,
con más de una década de operación. Es el **Odoo de este plano**: se adopta y se le construye encima.

⚠️ **Y una advertencia que hay que verificar antes de prometer, porque la fuente es un competidor:**
una comparativa de **Flexprice** (competidor directo) afirma que **el núcleo de Kill Bill consume
uso PRE-AGREGADO y necesita un plugin —o el añadido de pago *Aviate*— para eventos crudos.**
**No se pudo corroborar contra la documentación de Kill Bill: se registra como NO VERIFICADO.** Si
el engagement depende de ingesta de eventos crudos, **esa es la primera pregunta técnica del
proyecto**, no un detalle de implementación. (Y el medidor de eventos crudos que esta KB **ya
tiene** es `openmeterio/openmeter`, Apache-2.0 — ver la Receta de este pase.)

### Las plataformas reales que NO son proponibles como base cerrada, con el motivo exacto

| Plataforma | Licencia LEÍDA | ★ | Por qué queda fuera |
|---|---|---|---|
| [getlago/lago](https://github.com/getlago/lago) | **AGPL-3.0** (34.523 B) | 10.937 | 🔴 **La #1 del tier.** Copyleft de **RED**, y un motor de facturación se despliega **exactamente** como servicio en red: el art. 13 de la AGPL se dispara en el caso de uso normal, no en uno exótico |
| [flexprice/flexprice](https://github.com/flexprice/flexprice) | **AGPL-3.0** (34.590 B) | 6.875 | Igual. Origen **India** (SQUIRRELLY TECHNOLOGIES PVT LTD) |
| [meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) | **AGPL-3.0** (34.523 B) | 1.372 | Igual |
| [billabear/billabear](https://github.com/billabear/billabear) | **FCL-1.0-ALv2** (4.236 B) | 760 | 🔴 **Fuente disponible, NO open source** |
| [ever-co/gauzy](https://github.com/ever-co/gauzy) | **AGPL-3.0** | 8.909 | Suite ERP/CRM/HRM con facturación. Copyleft de red |

🔴 **EL DATO ESTRUCTURAL DEL TIER, Y ES EL INVERSO DEL RESTO DE ESTA KB: aquí la cabeza del mercado
es COPYLEFT y lo permisivo es la minoría.** Suma de estrellas del tier: **~20.000 ★ en AGPL/GPL/FCL
frente a 5.873 ★ en Apache-2.0.** En los planos de CMDB, observabilidad o gateway de esta KB la
proporción va al revés. **Y el motivo es económico, no ideológico: un motor de facturación es el
sitio donde el dinero cambia de manos, así que su autor tiene el máximo incentivo para impedir que
un hiperescalador lo revenda** — la propia Lago lo dice en su blog.

### 🔴 TIER CONFIRMADO VACÍO (1): **CPQ — configure, price, quote**

**No existe un CPQ open source.** Medido con dos instrumentos independientes:

- **Registro (`gh api search/repositories`, orden por estrellas):** el tope es
  [`SalesforceLabs/CPQB2BConnector`](https://github.com/SalesforceLabs/CPQB2BConnector) con **8 ★,
  SIN fichero de licencia y último push en 2021** — y es un **conector** a un CPQ propietario, no un
  CPQ. Debajo: `CriverCPQ` 2 ★ sin licencia · `washmoredevelopment/erpnext_cpq` **1 ★ AGPL-3.0** ·
  `Komatsu-CPQ` 1 ★ sin licencia · `metalwork-cpq-dms` 1 ★ · `bcortesb/CPQ-Project` **0 ★** ·
  `lens_cpq` 0 ★ sin licencia. **Ninguno pasa de 8 ★ y ninguno de los útiles tiene licencia.**
- **Directorios de producto:** listan «Sculptor CPQ» como open source **y no hay repositorio ni
  licencia que lo confirme** (⚠️ no adoptado); **Odoo CPQ** aparece como open source en un sitio y
  como *«no estrictamente open source»* en otro — y Odoo Community es **LGPL-3**, ya en esta KB. Los
  repos de «Configure-to-Win» son **hojas de cálculo y plantillas** (una calculadora de *price
  waterfall*, un diccionario de KPIs de CPQ), **no configuradores**.

**Se escribe como tier vacío: la cotización configurada es, hoy, construcción a medida sobre un
motor de facturación — no personalización de una plataforma.** **No volver a sondear buscando una
plataforma de CPQ.**

### 🔴 TIER CONFIRMADO VACÍO (2): **cobranza y cuentas por cobrar (AR / collections)**

`accounts receivable collections` → tope en **11 ★** y es una **colección de consultas SQL de
Navision de 2019** (`thedatacrew/Navision-SQL-Queries`, MIT). Después: `ResolveAI` 6 ★ **sin
licencia** · `billing-ai` 3 ★ **sin licencia** · y **cuadros de mando de prácticas de analítica
financiera a 1–2 ★**. En español/portugués el cero **sobrevive al cambio de idioma** (T88):
`facturacion suscripciones cobranza` → **0 repos** · `faturamento assinaturas cobranca` → **0 repos**
· `cobranza morosidad` → tope **1 ★** con `Unlicense` y es un análisis de cartera.
**Y el término inglés del oficio (`dunning`) no es ni buscable** porque colisiona con el apellido de
**Ted Dunning** (T113). **Ausencia de oferta, no de necesidad** — con el agravante de que
`ResolveAI` y `billing-ai`, los dos únicos agentes de cobranza, **son inutilizables por licencia**.

### Lo que SÍ se puede poner encima, y ya está en esta KB

El sustrato contable permisivo existe y es nuevo para este fichero:
[`devaccuracy/ledgerforge`](https://github.com/devaccuracy/ledgerforge) (**Apache-2.0**, 212 ★,
libro mayor de **partida doble** para movimiento de dinero AI-native) y, para el envoltorio fiscal,
**todo lo que esta KB ya tiene** (`Peppol`, `EN 16931`, `Factur-X`, `XRechnung`, y en LATAM `CFDI`,
`NF-e`, `DIAN`, `SUNAT`, `yafipws`). **La pila completa existe por tramos; lo que no existe es el
tramo del medio en una sola plataforma permisiva.**

## Trigésimo pase — 2026-11-30 — las plataformas del acuerdo: **el sistema de registro permisivo ya existe y nadie lo vende como CLM**

**El hallazgo de plataforma del pase, y es el inverso del pase 29.** En quote-to-cash el tier de CPQ
simplemente **no existía** en open source. Aquí sí existe, pero **está escondido dentro de un ERP**:
**Apache OFBiz modela `Agreement` como entidad de primera clase** —con sus términos, sus ítems y su
relación con partes, productos y pedidos— bajo **Apache-2.0**, con commit del **2026-11-28** y
**1.150 ★**. Ningún artículo de «CLM open source» lo menciona, porque OFBiz se cataloga como ERP.
**Para un cliente que necesita el expediente contractual unido al pedido y a la factura, el sistema
de registro permisivo ya está comprado.**

### El mapa real, por lo que la licencia permite hacer

| Plataforma | Licencia (leída) | ★ | Último commit | Qué es, y qué permite la licencia |
|---|---|---|---|---|
| [Apache OFBiz](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.150 | **2026-11-28** | ERP/CRM de la ASF con **`Agreement`, términos e ítems ya modelados**, más pedidos, facturación e inventario. **Permisiva: se puede empaquetar, alojar y revender.** Rama `trunk`. Plugins en [ofbiz-plugins](https://github.com/apache/ofbiz-plugins). |
| [Mayan EDMS](https://github.com/mayan-edms/Mayan-EDMS) | **Apache-2.0** (API: `NOASSERTION`) | 851 | ⚠️ **2026-05-23** | Repositorio documental con metadatos, **estados de workflow** y OCR: el archivo del contrato firmado. **Permisiva** — el `NOASSERTION` es un fallo del detector (copyright antepuesto al texto Apache). ⚠️ **6 meses sin commit.** |
| [Nuxeo](https://github.com/nuxeo/nuxeo) | **Apache-2.0** | 709 | **2026-11-30** | ECM de nivel empresarial, **permisivo y con commit hoy**. Rama por defecto **`2025`**. La alternativa viva a Mayan cuando el volumen documental es grande. |
| [docassemble](https://github.com/jhpyle/docassemble) | **MIT** | 1.019 | **2026-11-25** | Entrevistas guiadas que **ensamblan el documento**: el tramo de *redacción asistida* del ciclo, y el único permisivo y mantenido. |
| [OpenContracts](https://github.com/JSv4/OpenContracts) | **MIT** | **1.6 k** | — | Análisis documental con **grafos de citación**, anotación, extracción y **servidor MCP**: el tramo de *lectura* del ciclo, permisivo. |
| [EU DSS](https://github.com/esig/dss) | **LGPL-2.1** | 1.052 | 2026-11-04 | **Building block oficial de la Comisión Europea** para crear y **validar** AdES. Copyleft débil: se enlaza sin contaminar el producto. **La única pieza de la capa de ejecución que un producto propietario puede usar.** |
| [Documenso](https://github.com/documenso/documenso) | **AGPL-3.0** | **15.956** | **2026-11-30** | La cabeza del mercado libre de firma. **Copyleft de red: alojarlo como servicio obliga a liberar.** Se despliega *para* el cliente, no se revende. |
| [DocuSeal](https://github.com/docusealco/docuseal) | **AGPL-3.0** | **19.198** | 2026-11-23 | Ídem, y el más estrellado. ⚠️ **Listas «awesome» muy citadas lo etiquetan MIT: es falso.** |
| [OpenSign](https://github.com/OpenSignLabs/OpenSign) | **AGPL-3.0 + excepción** | 7.364 | 2026-11-28 | Licencia **compuesta** (un directorio aparte, terceros con la suya, el resto AGPL). Hay que leerla entera antes de prometer nada. |
| [LibreSign](https://github.com/LibreSign/libresign) | **AGPL-3.0** | 852 | **2026-11-29** | Firma **dentro de Nextcloud**: la vía natural donde el cliente ya tiene Nextcloud desplegado. |
| [OpenCLM](https://github.com/bytecrunch-io/openclm) | **AGPL-3.0** | **4** | 2026-11-03 | El único CLM «completo» libre (redlining, aprobaciones, firma, PDF sellado) — **y tiene 4 estrellas.** No es una base, es una referencia de alcance. |
| [ContraxSuite](https://github.com/LexPredict/lexpredict-contraxsuite) | **AGPL-3.0** | — | — | Análisis contractual veterano. Copyleft de red; se mira el modelo de datos, no se integra en producto. |

### La conclusión de plataforma, dicha como la necesita una propuesta

**El ciclo completo existe por tramos permisivos, salvo uno.** Lectura (**OpenContracts**, MIT),
modelado (**Accord Project**, Apache-2.0), redacción (**docassemble**, MIT), registro
(**OFBiz**, Apache-2.0), archivo (**Nuxeo**/**Mayan**, Apache-2.0) y **validación** de firma
(**EU DSS**, LGPL-2.1) se pueden combinar en un producto alojado. **El único tramo sin salida
permisiva es la creación de la firma**: ahí las cuatro opciones con mercado son AGPL-3.0. La
consecuencia para una propuesta es concreta y no es una objeción: **la firma se integra con el
proveedor que el cliente ya paga** (DocuSign, Adobe, Clicksign, eMudhra, Yousign…) **o se despliega
AGPL en la infraestructura del cliente**, y el valor que Globant construye y conserva está en los
otros cinco tramos — que son justamente donde está la obligación, y donde no hay nadie.

---

## 🏭 Trigesimoprimer pase (2026-11-30) — el sistema de registro del activo físico: **un solo proyecto creíble y es AGPL-3.0**

El gradiente de licencia de este plano **no va por función, va por DISTANCIA AL SENSOR**, y eso es
nuevo respecto del gradiente por capa que midió el pase 11 del KB de retail:

| Capa | Distancia a la máquina | Licencia dominante | Tamaño de la oferta | Veredicto |
|------|------------------------|--------------------|---------------------|-----------|
| Sensor y protocolo | **cero** | **Permisiva** (MIT / Apache-2.0) | Enorme: 1.436-17.561 ★, con commits de esta semana | Se puede construir |
| Plataforma IIoT (cima) | una | 🔴 **BSL 1.1** | 39.711 ★ entre dos | **No se puede desplegar a escala sin comprar** |
| Sistema de registro (CMMS, orden de trabajo) | dos | **Copyleft de red (AGPL-3.0)** | **Un** proyecto creíble, 881 ★ | Se despliega, no se empaqueta |
| Fiabilidad y matemática RAMS | dos | **Permisiva (BSD-3)** | **58 ★**, y 3,5 meses sin commit | Se puede construir, hay que mantenerlo |
| Seguridad de máquinas y conformidad legal | tres — **es donde está el deber** | **ninguna: sin fichero de licencia** | **0 ★** | **No existe** |

### El sistema de registro, verificado

| Plataforma | Repo | Licencia (leída del fichero) | ★ | Commit real | Qué es |
|------------|------|------------------------------|---|-------------|--------|
| Atlas CMMS | [Grashjs/cmms](https://github.com/Grashjs/cmms) | **AGPL-3.0** (34.522 B) | 881 | 2026-11-21 | **El único CMMS abierto creíble del registro**: órdenes de trabajo, activos, preventivos, inventario de repuestos, móvil. 259 forks. |
| MantPro | [AnabasaSoft/MantPro](https://github.com/AnabasaSoft/MantPro) | **AGPL-3.0** (34.523 B) | 10 | 2026-11-28 | CMMS **en español**, activo esta semana. Huso **+01:00** → origen EMEA, no LATAM. |
| project-maintenance (Laravel/Filament) | [liberusoftware/project-maintenance-laravel-filament](https://github.com/liberusoftware/project-maintenance-laravel-filament) | MIT (1.072 B, en `LICENSE.md`) | 75 | 2026-11-29 | **La opción permisiva más mantenida** — y es un módulo Filament, no una suite. |
| Open-Source-CMMS | [SuperCMMS/Open-Source-CMMS](https://github.com/SuperCMMS/Open-Source-CMMS) | MIT (1.066 B) | 46 | **2026-05-31** | MIT llano pero **seis meses sin commit**. Huso +05:30 (APAC). |
| trier-os | [DougTrier/trier-os](https://github.com/DougTrier/trier-os) | MIT (1.067 B) | 19 | 2026-09-18 | Sistema de operaciones de taller, MIT. Huso −05:00 (NA). |
| odoo-eam | [codup/odoo-eam](https://github.com/codup/odoo-eam) | ⚠️ **sin fichero de licencia** (escalera de 13 nombres) | 94 | 2020-10-29 | Módulo EAM para Odoo, **muerto desde 2020** y **rama por defecto `12.0`**. 94 ★ que no se pueden usar. |

**LA RESTRICCIÓN DE COMPRA, DICHA EN UNA FRASE:** lo que toca el sensor es permisivo y enorme; **lo
único que guarda la orden de trabajo con calidad de producto es AGPL-3.0**; y lo que toca la ley no
existe. **Se puede construir el camino al actuador y no se puede empaquetar el registro de lo que se
hizo con él.** Es la misma forma que el pase 11 de retail encontró en la obligación laboral
—«lo que podemos construir no puede almacenar nada»— **en un plano que no comparte ni un repositorio
con aquél**: segunda industria independiente con el mismo gradiente.

### La capa que la ley exige, y que está vacía

| Artefacto | Repo | Licencia | ★ | Commit real | Por qué se tabula aun siendo inservible |
|-----------|------|----------|---|-------------|------------------------------------------|
| safemachine-ce | [albertolantaron/safemachine-ce](https://github.com/albertolantaron/safemachine-ce) | 🔴 **ninguna — 0 bytes, 13 nombres probados** | **0** | 2026-11-06 | **El único repositorio de marcado CE de máquinas que devuelve el registro entero.** Existe, es reciente, y **no concede nada**. Huso +01:00 (EMEA). |
| Smart-LOTO-Safety-System | [AnandGuptaDev/Smart-LOTO-Safety-System](https://github.com/AnandGuptaDev/Smart-LOTO-Safety-System) | MIT (1.075 B) | 0 | 2026-05-25 | Bloqueo y etiquetado «inteligente» con licencia limpia: **punto de partida real, producto no**. |
| factory-twin-starter | [2-Dude-Studios/factory-twin-starter](https://github.com/2-Dude-Studios/factory-twin-starter) | MIT (1.071 B) | 1 | 2026-11-14 | Andamiaje de gemelo digital de planta, MIT, nacido este mes. |

**TERCERA CONFIRMACIÓN DE LA MISMA ESTRUCTURA EN TRES PLANOS SEGUIDOS, Y AHORA CON CONSECUENCIA
FÍSICA.** Pase 26: la capacidad de apagar es gratis y el gobierno de quién apaga es el producto.
Pase 28: el conector para decidir sobre una persona es permisivo y mantenido, y el artefacto que
prueba que la decisión fue lícita tiene 3 ★. **Pase 31: el agente puede escribir en el PLC con
cinco MCP permisivos, y el expediente que prueba que la máquina quedó segura no tiene ni fichero de
licencia.** La diferencia es que aquí **el fallo no produce una reclamación, produce un lesionado**.

### 🟧 T117 — «asset management» en GitHub significa **gestión de carteras**, y en plano vacío el orden por estrellas ordena lo ajeno

La cabeza `work order management` devuelve en su top-5
`chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020` (**328 ★**, robótica escolar FTC),
`jettbrains/-L-` (176 ★) y una tienda de joyería en PHP; y
`Musonda2day/Asset-Portfolio-Management-usingDeep-Reinforcement-Learning-` (95 ★) es de activos
**financieros**. **Quinta y sexta confirmación de la flota** de que en un plano vacío el orden por
estrellas ordena lo ajeno (tras `redesigned-pancake` y `Major-project-list` en retail), y **riesgo de
medición por deriva semántica** de la misma clase que el `workforce` que ya significa flota de
agentes.

**Y CUATRO TRAMPAS DE SUBCADENA EN UN SOLO PASE, CON LA PEOR AL FINAL:** `EAM` daba **237** con
`grep -oFi` y **0** con `grep -oEw` (son `team`, `upstream`, `veeam`, `norteamérica`); `Infor` daba
**101** y **0** (`informe`, `información`, `informar`); `LOTO` daba **14** y **0** (`piloto`); y
**`ESG` daba 172 y sólo 5 son reales — 101 son `riesgo`, 29 son `sesgo` y 21 son `holmesgpt`.**
**El ruido de `ESG` es `sesgo`, que es la palabra del plano del pase anterior**: el corpus no sólo
contamina la medición con el idioma, **la contamina con su propia historia**. Octavo pase consecutivo
de la flota con trampa de subcadena.

## 🧾 Trigesimosegundo pase (2026-11-30) — las plataformas del siniestro: **una sola, a 13 ★, y su licencia elige el tribunal de Berna**

> **Plano:** el límite del siniestro. La pregunta de esta carpeta es siempre la misma: *¿qué sistema
> que el cliente ya reconoce se puede customizar con una capa agéntica encima?* **En este plano la
> respuesta es casi vacía, y es un hallazgo, no un hueco de búsqueda.**

| Plataforma | Repo | Licencia **leída del fichero** | ★ | Última escritura | Qué es, y qué encaja encima |
|---|---|---|---|---|---|
| **openIMIS** | [openimis/openimis-be_py](https://github.com/openimis/openimis-be_py) | **AGPL-3.0 por referencia + descargo de garantía + limitación de responsabilidad + CLÁUSULA DE FORO (Berna, derecho público suizo)** — 1.852 B | **13** | 2026-11-30 | Gestión de seguro de salud (afiliación, pólizas, prestaciones, reclamaciones). Usado en esquemas de aseguramiento público. **Rama por defecto `develop`.** Encima encaja: triaje de reclamaciones, detección de duplicados, extracción documental. **Pero es AGPL-3.0: una capa agéntica acoplada en red arrastra la obligación de fuente, y la cláusula de foro significa que el pleito se discute en Berna** |
| **Oasis Loss Modelling Framework** | [OasisLMF/OasisLMF](https://github.com/OasisLMF/OasisLMF) | **BSD-3-Clause** (1.529 B) | 174 | 2026-11-30 | Plataforma de modelización de pérdidas de catástrofe. **La única plataforma permisiva del plano.** Encima encaja: agentes que parametrizan escenarios y explican el resultado de una corrida. **Límite: modela la pérdida AGREGADA, no la reclamación individual** |
| **OpenQuake Engine** | [gem/oq-engine](https://github.com/gem/oq-engine) | **AGPL-3.0** (34.519 B) | 473 | 2026-11-30 | Motor de peligrosidad y riesgo sísmico de la Global Earthquake Model Foundation. El sistema de referencia del riesgo físico catastrófico. **Copyleft de red, y es el más estrellado de la capa** |

### El hueco, declarado y medido — no es que no se buscara

`policy administration insurance core system in:name,description` devuelve **4 repos y el mayor tiene
2 ★** (`anuskagithub/Smart-Health-Insurance-Management-System`, 2 ★;
`vishnu11032000/Policy-Administration-System`, 0 ★; `NorrieF/b2b-life-insurance-manager`, 0 ★;
`saedabaid/SmartTrust`, 0 ★): **cuatro proyectos de portafolio personal, ninguno un sistema.**
`insurance in:name stars:>300` devuelve **dos repos en todo GitHub** y los dos son **corpus de
preguntas y respuestas en chino** (`chatopera/insuranceqa-corpus-zh` 1.072 ★;
`shuzi/insuranceQA` 467 ★, **última escritura 2017-01-16**).

**Conclusión para esta carpeta, y es una regla:** donde los pases anteriores encontraron un Odoo, un
ERPNext, un NetBox o un Grashjs/cmms —algo que el cliente ya reconoce— **aquí no hay un «Odoo del
seguro» abierto.** La consecuencia de arquitectura es directa: **en un engagement de siniestros, el
sistema de registro será propietario (Guidewire, Duck Creek, Sapiens, el core del asegurador) y la
aportación abierta de Globant va encima, en la capa de expediente y de medida** —`trillian`/`tessera`
(Apache-2.0) para el registro producible, `chainladder-python` (MPL-2.0) para la provisión, la AIID
(Apache-2.0) para el precedente. **El patrón no es «empezar de algo que ya funciona»: es «envolver lo
que no se puede tocar».** Es la primera vez en 32 pases que esta carpeta no puede ofrecer una base.

## 🗣️ Trigesimotercer pase (2026-12-01) — las plataformas del canal: **la licencia de la plataforma líder PROHÍBE el entregable que un cliente pediría, y castiga el fork desatendido en la pantalla del denunciante**

### Las plataformas reales del plano

| Plataforma | Repo | Licencia leída del fichero | ★ | Personalizable con IA encima | Límite duro |
|---|---|---|---|---|---|
| **GlobaLeaks** | https://github.com/globaleaks/globaleaks-whistleblowing-software | **AGPL-3.0 + términos §7(b) y §7(c)** — 41.172 B `0492c2f65ef0` | 1.530 | Sí, **por fuera del programa** | Los términos §7, abajo. Es el único con pretensión explícita de 2019/1937 + ISO 37002 y figura en el catálogo de OSS de la Comisión |
| **SecureDrop** | https://github.com/freedomofpress/securedrop | **AGPL-3.0** — 34.629 B `f89cc87755a0` | 3.899 | Sí, por RPC | Modelo de amenaza de prensa, no de empresa: el coste operativo (Qubes, aire separado) no lo absorbe un cliente corporativo medio |
| **Hush Line** | https://github.com/scidsg/hushline | **AGPL-3.0** — 34.523 B `8486a10c4393` | 140 | Sí | Multi-inquilino y ligero; cubre la admisión, **no** el expediente de investigación |
| **OpenWhistle** | https://github.com/openwhistle/OpenWhistle | **GPL-3.0** — 35.149 B `3972dc9744f6` | 11 | Sí | 11 ★ y un solo mantenedor visible — riesgo de proveedor único, pero **es el único escrito contra el texto de la Directiva y la HinSchG** |

### *** EL HALLAZGO CENTRAL DEL PASE: LOS TÉRMINOS §7 DE GLOBALEAKS, LEÍDOS LÍNEA A LÍNEA ***

El fichero `LICENSE` de GlobaLeaks tiene **778 líneas frente a las 661 del AGPL-3.0 canónico**. Las **117 líneas extra** son `ADDITIONAL TERMS PURSUANT TO SECTION 7 OF AGPLv3`, otorgados por Hermes Center for Transparency and Digital Human Rights y Whistleblowing Solutions I.S. SRL. La etiqueta de la API dice `AGPL-3.0` y **es verdadera pero incompleta**: SPDX no tiene forma de expresar esto.

**§7(b) — atribución en CADA pantalla, y el *white-label* no es una opción de configuración:**
- el programa muestra atribución de autor en cada pantalla de interfaz, con **«Powered by GlobaLeaks»**;
- toda obra que lo contenga debe incluir un acceso **prominente y conveniente** a los Appropriate Legal Notices, en forma separada y distinta de los textos de licencia, y **de prominencia equiparable** a otras atribuciones;
- la forma gráfica (el logo «Powered by GlobaLeaks») debe preservarse mientras sea **técnicamente factible y no obstructiva**; al hacer clic debe **dirigir a globaleaks.org**;
- tamaños de fuente e iconos **proporcionados** a la interfaz;
- **quitar la atribución exige consentimiento ESCRITO de Whistleblowing Solutions I.S. SRL.**

→ **Consecuencia comercial directa: marcar el portal con la identidad del cliente no es una tarea de CSS, es una negociación con un tercero italiano.** Un SOW que prometa «portal de denuncias con la marca del cliente» sobre GlobaLeaks modificado se firma en falso.

**§7(c) — el aviso de material modificado, y la CLÁUSULA DE CADUCIDAD A 6 MESES:**
- toda versión modificada redistribuida debe mostrar, **en cada pantalla**, el Modified Material Notice: *«This server is running a modified version of the GlobaLeaks software version VERSION_NUMBER released on RELEASE_DATE. Download the modified version of the source code.»*, con hipervínculo visible al código fuente modificado;
- `VERSION_NUMBER` y `RELEASE_DATE` deben ser los de la versión **oficial** sobre la que se basa la modificación;
- **y aquí está el filo:** si el material modificado **no se mantiene al día dentro de los 6 meses** siguientes a la primera release oficial posterior, el aviso **debe cambiar** y leer *«...which has not been updated for more than 6 months and might include security vulnerabilities. Download the modified version of the source code.»*;
- el aviso debe estar **claramente visible**, proporcionado, y **en el idioma de la interfaz**.

### Por qué esto muerde a una consultora más que a cualquier otro licenciatario

En un canal de denuncias **la interfaz ES el producto**, porque lo único que el denunciante puede evaluar antes de hablar es si confía en la pantalla. La licencia convierte un fork desatendido en **una advertencia de seguridad impresa a los propios denunciantes a los que el canal existe para proteger** — en su idioma, con tamaño proporcionado, en cada pantalla.

Eso tiene tres consecuencias que no son jurídicas sino de diseño de engagement:

1. **El mantenimiento deja de ser una línea de SLA y pasa a ser una obligación de licencia cuyo incumplimiento es VISIBLE AL USUARIO FINAL.** Ningún otro límite de licencia de esta KB se manifiesta en la pantalla del beneficiario; los demás se discuten entre abogados.
2. **Choca con el propio deber.** La Directiva exige canales que las personas puedan usar con confianza; un banner de «might include security vulnerabilities» deprime la denuncia. Es decir: **incumplir la licencia y degradar el cumplimiento del deber son el mismo acto.**
3. **La forma correcta del engagement se invierte respecto del instinto habitual.** No se *forkea* y se personaliza: **se despliega GlobaLeaks SIN MODIFICAR** y se factura configuración, hospedaje, operación, proceso, formación y **la capa de triaje por fuera del programa**. El código del cliente vive en otro proceso y habla por RPC/API; así no hay «material modificado», no hay Modified Material Notice y no hay cláusula de 6 meses.

→ Regla para la propuesta: **sobre este plano no se vende producto personalizado, se vende operación y la capa de alrededor.** Y el límite AGPL es **más fuerte** que el LGPL-3 que esta flota aceptó para `openeducat`: el límite HTTP/RPC de Odoo no salva aquí; integrar **desde un servicio separado**, nunca vendorizando fuente en un entregable propietario.

### Lo que NINGUNA plataforma del plano cubre — y es la mitad facturable

Las cuatro gestionan **la admisión y el expediente**. Ninguna determina:
- si la organización **está en ámbito** (umbral de 50 empleados, con las variaciones de cada transposición nacional);
- si el **plazo** corre y dónde está (acuse ≤ 7 días, respuesta ≤ 3 meses — cifras citadas por fuente secundaria, ver advertencia en `intel/market.md`);
- si un hecho relatado es **infracción del AI Act** y por tanto entra por el art. 87;
- si una acción de personal posterior es **represalia** — que en Japón desde hoy es materia **penal**, y donde toda acción adversa dentro de un año **se presume** represalia;
- y la **aritmética de registro** que un inspector pediría.

Mercado propietario a desplazar, nombrado y no tabulado: NAVEX, Case IQ, Ethico, Whispli, EQS Integrity Line, Convercent. Todos venden exactamente el triaje que el open source no tiene.

## Trigesimocuarto pase, 2026-12-01 — **la vertical de ITAM: cuatro sistemas reales, larga implantación, y los cuatro paran en la misma frontera**

Cuarta vez que esta KB mira una vertical operativa y **primera para el deber de licencia de software comercial**. Son sistemas reales, con años de despliegue empresarial, personalizables y con API — el equivalente de Odoo/OpenMRS/Moodle para este plano:

| Plataforma | Repo | Licencia | ★ | Escrito | Qué cubre de serie |
|---|---|---|---|---|---|
| **Snipe-IT** | [grokability/snipe-it](https://github.com/grokability/snipe-it) | **AGPL-3.0** | 15.305 | 2026-12-01 | Activos, asignación a personas, **licencias por asiento**, vencimientos. API REST madura; **dos servidores MCP ya existentes** (ver `agents/top.md`). ⚠️ Vive en `grokability/`, no en `snipe/`. |
| **GLPI** | [glpi-project/glpi](https://github.com/glpi-project/glpi) | **GPL-3.0** | 6.699 | 2026-12-01 | Activos + CMDB + ITIL service desk + **tracking de licencias y auditoría de software**. Pareja histórica de OCS Inventory. Muy implantado en **Brasil y EMEA**. |
| **iTop** | [Combodo/iTop](https://github.com/Combodo/iTop) | **AGPL-3.0** | 1.228 | 2026-12-01 | CMDB/ITSM con repositorio de licencias; fuerte en modelado de relaciones. |
| **OCS Inventory NG** | [OCSInventory-NG/OCSInventory-Server](https://github.com/OCSInventory-NG/OCSInventory-Server) | **GPL-2.0** | 406 | 2026-08-25 | Inventario automático de hardware/software por agente. Consola: [ocsreports](https://github.com/OCSInventory-NG/OCSInventory-ocsreports) (GPL-2.0, 256 ★). |

> **⚠️ EL LÍMITE DE LICENCIA DE ESTA VERTICAL ES MÁS DURO QUE EL DE CUALQUIER OTRA DE LA FLOTA, Y HAY QUE DECIRLO EN EL SOW.** Las cuatro son **copyleft**, dos de ellas **de red (AGPL-3.0)**. No hay **ni una** opción permisiva en toda la capa de plataforma — un patrón que esta flota ya vio en openeducat (LGPL-3) y en OCA/fleet (AGPL-3.0), y aquí es **4 de 4**. El límite HTTP/RPC que salva a los módulos de Odoo **no salva aquí**: se integra **por API desde un servicio separado** y **no se vendoriza fuente en un entregable propietario**. La única pieza de la capa de descubrimiento que admite entregable propietario es `osquery` (dual, se elige Apache-2.0).

**LA MITAD FACTURABLE ES LA QUE NINGUNA CUBRE, y es la misma división que education y automotive encontraron.** Las cuatro gestionan **el activo y el asiento**: qué hay instalado, en qué máquina, asignado a quién, con qué fecha de vencimiento. **Ninguna de las cuatro determina:**

- si la instalación detectada **está dentro del derecho de uso que el cliente compró** — porque eso depende del contrato, no del equipo;
- la **métrica del fabricante**, que no es contable desde el inventario: **Oracle Java SE se mide por EMPLEADO** (incluidos, según fuentes secundarias concordantes, contratistas y consultores que nunca tocan Java) y **SAP Digital Access cuenta NUEVE TIPOS DE DOCUMENTO** creados en el núcleo, no usuarios;
- el **uso indirecto**: qué integración, storefront, EDI o robot creó un documento licenciable;
- qué parte del parque es **shelfware** reclamable frente a qué parte es **déficit** que hay que comprar;
- y la **aritmética de posición** que un fabricante aceptaría como respuesta a una notificación de auditoría.

**El mercado propietario a desplazar, nombrado y NO tabulado** (sin dirección git verificable): Flexera, Snow Software, ServiceNow SAM, Eracent, OpenLM, Licenseware, Sassafras. Y **la asimetría comercial del plano**: la práctica de auditoría de Oracle/SAP **solo está documentada por consultoras que viven de defenderla** — no hay contrapeso independiente, lo que hace de este un dominio donde **el cliente paga por asesoría cuyo único proveedor de información es la parte interesada**. Ahí hay sitio para un entregable auditable y reproducible.

## Trigesimoquinto pase, 2026-12-02 — **la plataforma a la que se migra puede CAMBIAR SU CONCESIÓN POR ANUNCIO, y la versión en la que estás decide qué concesión te aplica**

> El plano de este pase es **la salida** (ver `intel/market.md`). Y la pregunta que lo aterriza aquí es la que ningún comparador de ERP responde: **si migro a esta plataforma, ¿qué me ataría a ella?** La respuesta está en el fichero de licencia, y en tres de nueve casos **no es la que dice la etiqueta.**

| Plataforma | Repo | Licencia REAL (leída por bytes) | ★ | Lo que la etiqueta no dice |
|---|---|---|---|---|
| Odoo (Community) | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** — raíz `LICENSE` 43.529 B `abc09dad5f84` | 56.261 | **La API dice `NOASSERTION`.** Ver el defecto de escalera abajo. |
| ERPNext | [frappe/erpnext](https://github.com/frappe/erpnext) | GPL-3.0 | 41.791 | Copyleft fuerte; el ERP permisivo de escala **no existe**. |
| Dolibarr | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | GPL-3.0 | 7.917 | — |
| Krayin CRM | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** — 1.078 B `a76aa4a4405c` | 24.246 | **El CRM permisivo del plano, y la etiqueta es verdadera.** |
| Twenty CRM | [twentyhq/twenty](https://github.com/twentyhq/twenty) | **TRES concesiones en un fichero** — 39.965 B `caece25ff05e` | 61.795 | ⚠️ Ver abajo: `NOASSERTION` **correcto por una vez**. |
| NocoBase | [nocobase/nocobase](https://github.com/nocobase/nocobase) | **Apache-2.0 incorporado por referencia + términos suplementarios** — `LICENSE.txt` 13.764 B `b6a4a492ae94` | 25.100 | ⚠️ **El hallazgo del pase.** Ver abajo. |
| Huly | [hcengineering/platform](https://github.com/hcengineering/platform) | **EPL-2.0** — 14.197 B `8c349f80764d` | 28.244 | ⚠️ **Los roundups de 2026 dicen «Apache License 2.0». Es FALSO**, verificado por bytes. |
| Supabase | [supabase/supabase](https://github.com/supabase/supabase) | Apache-2.0 | 115.750 | Y tiene **ruta de auto-hospedaje agéntica** (ver `agents/top.md`). |
| Apache OFBiz | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 | 1.155 | ERP+CRM permisivo de verdad, **y con 1.155 ★**: el precio de la permisividad en este nicho es la masa crítica. |

### ⚠️ NocoBase — **la relicencia fue HACIA la permisividad y aun así reduce la libertad práctica**

Esta KB lleva varios pases registrando el movimiento contrario (pase 31: «la oferta más visible del plano se fue a Business Source License»). **Aquí el vector apunta al revés y el resultado sigue siendo una atadura.** Medido por bytes y corroborado por el propio proveedor:

1. **El cambio ocurrió y fue hacia permisiva:** NocoBase pasó de **AGPL-3.0 a Apache-2.0**, embarcado en **v2.0.3 (febrero 2026)** según su propio blog.
2. **La palabra `AGPL` aparece CERO veces** en el `LICENSE.txt` actual. Cualquier cita de «NocoBase es AGPL-3.0» está obsoleta — **incluida la propia FAQ comercial de NocoBase**, que a fecha de este pase sigue diciéndolo. *El proveedor se contradice a sí mismo.*
3. **La concesión es Apache-2.0 por referencia, no por texto:** cláusula 4.2 — «The Community Edition is open source software. This Agreement **incorporates and references the full text of the Apache License, Version 2.0**». Cláusula 4.3: lo que añade la Commercial Edition **no** está bajo Apache-2.0.
4. **Y encima hay términos suplementarios que Apache-2.0 no impone:** cláusula **5.2** — «It is not allowed to remove or change the NocoBase statement "AI + NocoBase" and "Build reliable business systems", or its link to nocobase.com, **at the bottom left of the interface**»; **5.3** y **7.1** — no se permite quitar ni alterar ninguna declaración de propiedad intelectual en el código; **6.6** — quitar esa marca **requiere licencia comercial**. En la versión china, los términos suplementarios **prevalecen sobre Apache-2.0 donde haya conflicto**.
5. **El agravante estructural:** «The Company reserves the right to formulate and modify this Agreement from time to time… The changed Agreement **will automatically take effect once it is announced, without further individual notification**.» Y es **versionado**: «applies to NocoBase 3 and later versions. NocoBase 2 and earlier versions are **independent products**».
6. **La primera línea del fichero es una FECHA:** `Updated Date: November 16, 2026`. La web del proveedor dice que el acuerdo se actualizó el **7 de noviembre de 2026**; **el fichero del repo es NUEVE DÍAS más nuevo que la fecha que declara la web.** Cuando las dos no concuerdan, **el artefacto que obliga es el que viene con el código.**

→ **Consecuencia directa para un encargo de Globant, y es inmediata:** un despliegue **marca blanca para un cliente** —exactamente lo que se construye en este negocio— **incumple la cláusula 5.2 por defecto**, porque lo primero que se hace es quitar la marca del proveedor. La etiqueta `Apache-2.0` es **verdadera e insuficiente**, y es la dirección peligrosa precisamente porque **nadie audita una etiqueta permisiva.** Es el mecanismo que el pase 33 documentó en `globaleaks` (AGPL + términos del §7: *etiqueta verdadera pero incompleta*) **trasladado al lado permisivo del espectro, donde no hay sospecha que lo active.**

→ Y es la **segunda licencia con fecha** del inventario de la flota, tras la BUSL-1.1 de `energy`. Pero la asimetría importa: **la BUSL tiene fecha de CONVERSIÓN** (vence hacia Apache y el calendario juega a favor); esta tiene **fecha de ACTUALIZACIÓN** (la revisa el licenciante y el calendario juega en contra). **Hay que guardar la fecha y el sha, no la etiqueta.**

### ⚠️ Twenty CRM — un fichero, tres concesiones, y los derechos **no se pueden determinar desde la raíz**

El `LICENSE` raíz (39.965 B) empieza: «This project is **mostly** licensed under the GNU Affero General Public License v3.0 (AGPLv3)… **with two qualifications**»:

1. Ficheros marcados `/* @license Enterprise */` **no** están bajo AGPLv3, sino bajo términos comerciales definidos **al final del mismo fichero**.
2. Paquetes nombrados (`twenty` CLI, `twenty-sdk`, `twenty-client-sdk`, `create-twenty-app`, `twenty-shared`, `twenty-ui`, `packages/twenty-apps`) están bajo **MIT**.
3. Al resto se le aplica AGPLv3 **más una ADDITIONAL PERMISSION UNDER AGPLv3 SECTION 7 (Twenty Application Exception)**.

**Medido en el clon, no asertado: 934 de 47.917 ficheros rastreados llevan el marcador `@license Enterprise`** — un 1,9 %. Y no son periféricos: están ahí `engine/permissions/record-event-permissions-read.service.ts` y los comandos de migración de facturación. **El sistema de permisos y la facturación son la parte comercial de un repo que se presenta como AGPLv3.**

→ **Aquí `NOASSERTION` es la respuesta CORRECTA**: SPDX no puede expresar esta concesión, y por primera vez en esta KB la etiqueta ausente no es un defecto del detector sino una descripción fiel. **El instrumento operativo no es el fichero de licencia: es un `grep` de 934 ficheros.** Quien vendorice el árbol embarca código comercial sin saberlo.

### ⚠️ El defecto de escalera: **`COPYRIGHT` no es `COPYING`**

La raíz de `odoo/odoo` empieza con **un puntero, no con una concesión**: `For copyright information, please see the COPYRIGHT file.` La concesión está en la línea 3 (`Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3`), y los 43.529 B se explican porque incluye LGPL **y** GPL completas. Por eso la API dice `NOASSERTION`: la línea 1 es una frase de prosa.

**Y el destino del puntero existe: `COPYRIGHT`, 433 B `86e49232d216`.** Pero **mi propia escalera de búsqueda no lo encontró**, porque cubría `LICEN[CS]E|COPYING|NOTICE` — y **`COPYRIGHT` no es `COPYING`: son dos palabras distintas que comparten siete letras.** Me corregí en el mismo pase al no encontrar el fichero que la línea 1 nombraba. **Regla para la flota: la escalera debe incluir `COPYRIGHT*` además de `COPYING*`.** No es la referencia colgante de `p988` (aquí el destino existe y dice la verdad); es un **hueco del glob** que deja sin resolver el ERP más estrellado del mundo.

## Trigesimosexto pase, 2026-12-03 — **la capa de plataforma del impuesto mínimo global: el dato vive en el ERP y NINGÚN ERP ABIERTO lo produce**

El cálculo GloBE no parte de la contabilidad fiscal ordinaria: parte de los **estados financieros consolidados** del grupo, jurisdicción por jurisdicción, y el consenso de las fuentes de este pase es que **el cuello de botella no es la norma, es el dato**. Una fuente lo dice sin rodeos: el mayor obstáculo de los departamentos fiscales en 2026 no es entender la legislación, sino **reunir el volumen de datos que exige la GIR**.

### Lo que existe, y es propietario

| Plataforma | Licencia | Qué cubre del plano, según su propia documentación |
|---|---|---|
| Oracle Cloud EPM — módulo Pillar Two | Propietaria | Recolección automatizada desde sistemas origen **más recolección manual** donde no llega. La propia ficha de producto admite las dos vías |
| Lucanet — Pillar 2 | Propietaria | Sus notas de versión declaran la **GIR** como «standardized XML report under the OECD Pillar 2 rules», y una versión posterior añade **presentación de GIR y de informes QDMTT a las administraciones** |
| EY GloBE Engine | Propietaria (servicio) | Solución en nube para *compliance*, *provision* y planificación Pilar Dos |

### Lo que NO existe, y está medido, no supuesto

| Plataforma abierta | Licencia | `pillar two` / `QDMTT` / `GloBE Information Return` en su árbol |
|---|---|---|
| Odoo (Community) | LGPL-3.0 | **0 / 0 / 0** (los 244 aciertos de `GloBE` son el icono y traducciones — ver `repos/foundations.md`) |
| ERPNext | GPL-3.0 | **0** (`pillar two repo:frappe/erpnext` = 0) |
| Apache OFBiz | Apache-2.0 | No se localizó módulo de consolidación multi-jurisdiccional GloBE — **declarado como hueco de mi cobertura**, no como ausencia probada |
| Dolibarr | GPL-3.0 | Ídem — no buscado en profundidad en este pase |
| Huly Platform | Apache-2.0 | Fuera de ámbito (gestión de trabajo, no consolidación financiera) |
| Krayin CRM | MIT | Fuera de ámbito (CRM) |
| NocoBase | AGPL-3.0 | Fuera de ámbito como ERP; útil como capa de formularios sobre datos ya calculados |

**Censo de catálogo, por si quedaba duda:** `odoo pillar two` → 0 repos, `erpnext pillar two` → 0, `odoo globe minimum tax` → 0, `pillar 2 tax engine` → 0, `globe information return xml` → 0 repos (el término sólo encuentra homónimos: joyería, vacaciones urbanas y un repo de prácticas de informática con 232★), `suppleringsskatt` → 1 (el de la administración noruega).

### La forma vendible, y es distinta de la de las verticales anteriores de esta KB

La frontera es nítida y repite el patrón que esta KB ya encontró en ITAM (pase 34) y en la salida de nube (pase 35), pero con un hueco **más profundo**: aquí no hay ni plataforma abierta ni módulo de pago de terceros. En `retail` el rebate de proveedor al menos existía como *add-on* comercial sobre Odoo; aquí **no hay add-on**.

Y la razón es la de siempre en esta KB: **no hay dataset público que envolver.** La GIR de un grupo es su mapa fiscal íntegro por jurisdicción — ETR, impuestos cubiertos, exclusión por sustancia, participaciones — y no se publica en ningún sitio. Lo único público del plano es **el esquema** (OCDE) y **un fichero de muestra** (Noruega, sin licencia).

**Consecuencia de alcance para una propuesta:** el entregable no es «un módulo de Pilar Dos para el ERP del cliente». Es **un pipeline de datos de entidades** que se alimenta del sistema de consolidación que el cliente ya tiene, y cuya primera salida es la GIR. Una de las fuentes de este pase lo formula exactamente así: convertir la primera presentación en **el arranque de un pipeline permanente de datos de entidades**, no en un proyecto de una vez. Eso es lo que se vende, y además es lo que sobrevive al cambio de esquema de septiembre de 2026.

## Trigesimoséptimo pase, 2026-12-04 — **la capa de plataforma del arrendamiento: aquí SÍ hay un ERP abierto que lo hace, y por eso la pregunta cambia de «¿existe?» a «¿con qué licencia?»**

El pase 36 cerró con que **ningún** ERP abierto produce el artefacto del plano fiscal, y añadió que la causa estructural (regla del pase 8) es que no hay conjunto de datos público que envolver. **Este plano ROMPE ese patrón por primera vez en cuatro industrias, y la causa es medible: el dato de un arrendamiento NO es confidencial de grupo como una GIR — vive en un contrato bilateral que el propio arrendatario posee, y el cálculo está íntegramente especificado en una norma pública.** Hay dataset que envolver: el propio contrato.

| Plataforma | Licencia | ¿Produce el artefacto del plano? | Medido |
|---|---|---|---|
| **Carbon** ([crbnos/carbon](https://github.com/crbnos/carbon)) | **AGPL-3.0** + reserva propietaria `.ee.` / `packages/ee/` | **SÍ — arrendatario y arrendador** | Módulo completo en `purchasing/ui/Leases/` (clasificación, previsualización de comienzo, previsualización de asiento, anulación manual de clasificación, eventos), `lease-math.ts`, `lease-months.ts`, `lessor-lease.ts`, pruebas de ciclo de vida y de pasivos. 2.879★, commit **hoy**. |
| **Odoo** ([odoo/odoo](https://github.com/odoo/odoo)) | LGPL-3.0 | **NO — sólo la cuenta de mayor** | `IFRS 16` 14 aciertos y `right-of-use` 11, **y al muestrearlos son TODOS plantillas `l10n_*` de plan de cuentas** (18 países). `ASC 842` 0. **Da el sitio, no el número.** |
| **ERPNext** ([frappe/erpnext](https://github.com/frappe/erpnext)) | GPL-3.0 | **NO** | `IFRS 16` 0, `ASC 842` 0, `right-of-use` 1. |
| **Dolibarr** ([dolibarr/dolibarr](https://github.com/dolibarr/dolibarr)) | GPL-3.0 | **NO** | 0 / 0 / 0. **Hueco declarado por el pase 36, ahora cerrado en cero.** |
| **Apache OFBiz** ([apache/ofbiz-framework](https://github.com/apache/ofbiz-framework)) | Apache-2.0 | **NO** | 0 / 0 / 0. **Hueco declarado por el pase 36, ahora cerrado en cero.** |

**Consecuencia para la venta, y es distinta de la del pase 36:** allí no existía ni *add-on* de terceros y todo lo utilizable era propietario. **Aquí existe una implementación abierta completa y el obstáculo NO es la ausencia sino la CONCESIÓN:** AGPLv3 obliga a liberar la fuente de un servicio derivado accesible en red. ⇒ **Carbon es la opción correcta para un cliente que acepta autoalojar y liberar, y es referencia de diseño gratuita para todos los demás; para un entregable propietario el camino es el kernel MIT (`hanzili` + `sarvesh172000`, Receta 91), no el ERP.**

### La capa de IA del plano es la capa de extracción, y es donde el abierto está más flojo

Las herramientas de *lease abstraction* (sacar partes, plazos, escalones de renta, opciones y fechas críticas del PDF del contrato) son **todas propietarias** entre las que el mercado nombra: MRI Contract Intelligence (orientada explícitamente a abstraer para ASC 842 / IFRS 16 con integración a ERP), Yardi Smart Lease (dentro de Voyager), Trullion. En abierto y **permisivo** sólo hay tres repos, los tres de 0★: [`regional-specter/LeaseGuard`](https://github.com/regional-specter/LeaseGuard) (**MIT**, 2026-09-15, LLM de 8B *fine-tuned* para inmobiliario comercial), [`darrshangovender/lease-abstract`](https://github.com/darrshangovender/lease-abstract) (**MIT**, 2026-10-30, arrendamiento residencial sudafricano **con cita por campo**) y [`salmanrazzaq-94/document-llm-lab`](https://github.com/salmanrazzaq-94/document-llm-lab) (**Apache-2.0**). Todo lo demás de esa consulta carece de licencia.

⚠️ **CIFRAS DE PROVEEDOR QUE NO SE VERIFICARON Y POR TANTO NO SE CITAN COMO HECHO:** 90–300 USD por contrato y 1–4 semanas en externalización manual; 5–20 segundos frente a 2–4 horas por contrato de 30–120 páginas. Provienen de páginas comerciales. **Y EL HUECO QUE IMPORTA: no se localizó NINGÚN banco de pruebas independiente de exactitud de extracción de arrendamientos.** Las propias fuentes de proveedor coinciden en que hace falta revisión humana y que ningún sistema interpreta una cláusula ambigua. ⇒ **Un banco de pruebas público de exactitud por tipo de cláusula es un entregable vendible y no existe (Receta 93).**

## Trigesimoctavo pase, 2026-12-04 — **la capa de plataforma de la retribución: aquí la pregunta no es «¿existe un sistema abierto?» sino «¿por qué el que TIENE las bandas salariales no tiene el sexo?»**

Tres sistemas de RR. HH. abiertos, reales, con implantación y con commit en las últimas 48 horas. Todos se pueden tomar como punto de partida y todos paran en la misma frontera.

| Plataforma | Repo | ★ | Licencia **verificada por bytes** | Último commit | Qué trae del plano | Dónde para |
|---|---|---|---|---|---|---|
| **Frappe HR** | `github.com/frappe/hrms` | 9.197 | **GPL-3.0** (`license.txt`, 34.916 B, rama `develop`) | 2026-12-04 | RR. HH. **y nómina** completas: el dato salarial y el dato de sexo están los dos dentro | `"pay gap"` = **0**. Su único agregado por sexo es `gender_diversity_ratio`: **ratio de plantilla**. No cruza sexo × retribución |
| **Horilla** | `github.com/horilla/horilla-hr` | 1.541 | **LGPL-2.1** (26.526 B, rama `2.0`) | 2026-12-04 | Motor de informes con el sexo como dimensión de filtro (122 aciertos) | `"pay gap"` = **0**. El sexo filtra; nunca pondera una media salarial |
| **MintHCM** | `github.com/minthcm/minthcm` | 440 | **AGPL-3.0** (35.182 B, rama `master`) | 2026-12-03 | ⚠️ **`legacy/modules/SalaryRanges/`: implementa la BANDA SALARIAL del art. 5**, y se anuncia «with AI agents» | **No tiene el sexo en el modelo de datos.** Sus 41 aciertos de `gender` son CSS de FontAwesome vendorizado |

**La frontera común, y es más precisa que en los pases 36 y 37.** En el pase 36 (impuesto mínimo global) ningún ERP abierto producía el artefacto porque **no tenía el dato**. En el 37 (arrendamientos) uno sí lo producía (`crbnos/carbon`). Aquí ocurre algo distinto y peor: **el dato está dentro, entero, en dos de las tres plataformas** —Frappe HR lleva la nómina y el expediente de la persona en la misma base— **y el cruce no está escrito.** No es una carencia de datos ni de madurez: es que **nadie ha pedido ese informe al proveedor**, porque quien lo necesita (el empleado, art. 7) no es quien elige el software.

**Lo que esto significa para un engagement, y es la ventaja de este plano sobre los dos anteriores:** no hay que construir un sistema ni migrar uno. **Hay que escribir un informe sobre una base de datos que ya tiene las dos columnas.** En Frappe HR el trabajo es un *DocType* de informe + el motor de descomposición; en MintHCM hay que **añadir el campo de sexo antes de poder calcular nada**, y eso cambia el orden de magnitud del presupuesto. **La due diligence de la primera semana es exactamente esa: ¿la plataforma del cliente tiene el sexo, tiene el salario, y están en el mismo sistema?** (Receta 94.)

⚠️ **Nota de concesión, crítica aquí:** las tres son copyleft — **GPL-3.0, LGPL-2.1 y AGPL-3.0**. Para `minthcm` la AGPL alcanza el **uso en red**: un portal donde el empleado ejerce el derecho del art. 7 es precisamente uso en red, así que **la obligación de ofrecer la fuente se activa con el caso de uso central del plano.** De las tres, **LGPL-2.1 (Horilla) es la única que permite una capa agéntica propietaria encima sin discusión**; para las otras dos la capa de agente debe vivir en un proceso separado y hablar por API. Esto no es una nota a pie: **decide la arquitectura del entregable** y es la segunda vez en la KB (tras el pase 31) que el caso de uso del plano activa por sí mismo la cláusula de red.

## Trigesimonoveno pase, 2026-12-05 — **la capa de plataforma del aviso de licitación: aquí SÍ existe un sistema nacional abierto de verdad, y su fork de PRODUCCIÓN devolvió el titular del copyright a la plantilla vacía**

**La diferencia con los tres pases anteriores, dicha de entrada.** En el pase 36 (impuesto mínimo global) ningún ERP abierto producía el artefacto porque **no tenía el dato**. En el 37 (arrendamientos) uno sí lo producía. En el 38 (retribución) el dato estaba dentro y **el cruce no estaba escrito**. **Aquí ocurre algo que no había ocurrido: existe una plataforma abierta, completa, de escala nacional, en producción, que hace exactamente el trabajo del plano.** Y el problema no es de capacidad: es de concesión y de gobierno del código.

| Plataforma | Licencia (leída por bytes) | Qué es realmente | ★ |
|---|---|---|---|
| [openprocurement/openprocurement.api](https://github.com/openprocurement/openprocurement.api) | **Apache-2.0** (11.342 B `7ee68552cae5`) | **El toolkit de contratación electrónica más completo en abierto**: API REST por procedimiento, subasta inversa, licitación multietapa. Base técnica de Prozorro. **Commit del 2026-12-05** | 117 |
| [ProzorroUKR/openprocurement.api](https://github.com/ProzorroUKR/openprocurement.api) | **Apache-2.0** (11.358 B `cfc7749b96f6`) | **El fork que corre el sistema nacional ucraniano.** 121.350 KB frente a 6.154 KB del upstream: aquí está la realidad de producción | 27 |
| [open-contracting/data-registry](https://github.com/open-contracting/data-registry) | **BSD-3-Clause** | Registro buscable de conjuntos de datos de contratos públicos: la pieza de «catálogo» que ningún portal nacional ofrece | 6 |
| [OpenDataServices/cove](https://github.com/OpenDataServices/cove) | ⚠️ **SIN FICHERO DE LICENCIA** (17/17) | **El validador con el que se comprueba si un OCDS publicado es conforme.** 46 ★ y **sin concesión acreditada** | 46 |
| [open-contracting/credere](https://github.com/open-contracting/credere) | **BSD-3-Clause** | Facilita la participación de **micro, pequeñas y medianas empresas** en la contratación: la única pieza abierta que mira al oferente pequeño | 5 |

***!!! EL HALLAZGO DE GOBIERNO, Y ES DE LOS QUE DECIDEN UNA DUE DILIGENCE: EL UPSTREAM NOMBRA A SU TITULAR Y EL FORK DE PRODUCCIÓN DEL ESTADO LO BORRÓ. !!!***

Los dos ficheros son Apache-2.0 y difieren en **16 bytes**, en la **línea 190**, dentro de la plantilla del `APPENDIX`:

```
openprocurement/openprocurement.api :   Copyright 2019 Quintagroup
ProzorroUKR/openprocurement.api     :   Copyright [yyyy] [name of copyright owner]
```

**El upstream lo rellenó con el nombre del contratista privado que escribió el toolkit. El fork por el que pasa la contratación pública de un país entero lleva el marcador sin rellenar:** en la instancia **desplegada**, **nadie está nombrado como otorgante de la concesión**. ⇒ **Para un engagement esto no es cosmético. Si el cliente es una administración que quiere partir de Prozorro, la pregunta «¿de quién recibo el permiso?» no tiene respuesta en el repositorio que efectivamente va a clonar, y la tiene en el que no va a clonar.** Es la forma decimoctava del defecto de licencia de esta flota, y **refina T164 de `energy` 32** («*para componer dos repos de una organización, léanse ambos ficheros de licencia, no la organización*») con un caso peor: **aquí no son dos organizaciones distintas con dos textos distintos, es el MISMO texto en dos estados de relleno, y el estado vacío es el que está en producción.**

**La frontera común de las cinco, y es la que vende.** Las cinco sirven **al comprador**. `credere` es la única que mira al oferente, y mira a su **financiación**, no a su oferta. **No hay ninguna plataforma abierta del lado de la empresa que licita**: ni gestión del expediente de oferta, ni biblioteca de respuestas reutilizables, ni control de admisibilidad antes del envío, ni calendario de plazos preclusivos. **El ERP no lo cubre:** se re-verificó este pase que Odoo cubre el ciclo **compra** (RFQ, pedido, aprobaciones multinivel) y que lo de licitación llega **por módulos de terceros** sobre Odoo 11/13, y que ERPNext se queda en solicitud de material + RFQ + cotización de proveedor, **sin módulo formal de licitación**. ⇒ **Decimoquinta confirmación consecutiva de que no hay ERP abierto que cubra el artefacto del plano** — y la primera en que el hueco no está en el ERP sino en que **todo el open source del plano se escribió para el lado que publica, no para el lado que responde**.

⚠️ **Nota de concesión, y aquí es favorable por una vez:** el núcleo (OpenProcurement, Apache-2.0) y la cadena OCDS (BSD-3-Clause / MIT) **permiten una capa agéntica propietaria encima sin discusión alguna**. Es la capa de plataforma **mejor licenciada** que ha catalogado esta KB desde el pase 35. **El riesgo no está en la licencia del código: está en los dos ficheros que no la tienen** (`OpenDataServices/cove`, 46 ★, el validador) **y en el titular en blanco del fork de producción.**

## Cuadragésimo pase, 2026-12-06 — **la capa de plataforma de la declaración de deforestación: la DECIMOSEXTA comprobación consecutiva NO encuentra ausencia, y eso es noticia — el ERP abierto SÍ cubre el artefacto de este plano, con CINCO módulos, y los cinco son PROPIETARIOS sobre el núcleo abierto**

**Por qué este pase rompe una serie.** Quince pases consecutivos de esta KB han cerrado con la misma frase: *«no hay ERP abierto que cubra el artefacto del plano»*. **La decimosexta comprobación da un resultado distinto y más incómodo: la cobertura existe, es abundante, y está del otro lado de la licencia.** El catálogo de aplicaciones de Odoo ofrece **al menos cinco módulos EUDR** para las versiones 18, 19 y 20, y uno de ellos implementa el canal obligatorio completo.

| Módulo / plataforma | Base | Concesión | Qué cubre del plano |
|---|---|---|---|
| `hoa_eudr_compliance` (Odoo 20) | Odoo | ⚠️ **Odoo Proprietary License (OPL-1)** | **El canal completo y la pieza más avanzada que se localizó en cualquier plataforma:** **TRACES API V4** — presentar, **enmendar dentro de 72 horas**, retirar y refrescar declaraciones, con los servicios web **SOAP oficiales firmados con WS-Security** |
| `mn_eudr` (Odoo 19) | Odoo Community **y** Enterprise | ⚠️ **OPL-1** | Trazabilidad por productor, **cribado a través de Whisp y Global Forest Watch**, y API REST. Su ficha declara las fechas **30-dic-2026** y **30-jun-2027** |
| `eudr_kvs` (Odoo 20) | Odoo | ⚠️ **OPL-1, 199 USD** (incluye un «EUDR Lite» gratuito) | Declaraciones de diligencia debida para importadores y comerciantes |
| `sprintit_eudr` (Odoo 18) · `cerevantix_eudr_deforestation_due_diligence` (Odoo 18) | Odoo | ⚠️ **Catálogo propietario** | Diligencia debida de deforestación sobre el ciclo de compra |
| [`francodesystems/sourevo-odoo`](https://github.com/francodesystems/sourevo-odoo) | Odoo 17-20 | 🔴 **SIN LICENCIA** en los 17 nombres | **El único que está en GitHub**, y es un *shim*: conecta Inventario y Compras de Odoo con **Sourevo**, un servicio comercial que es quien realmente posee las credenciales y presenta la DDS a TRACES por su API oficial. ⚠️ **Odoo Online no puede instalar módulos con código Python**, así que exige instancia propia |

⇒ ***!!! LA LECTURA CORRECTA DE LA SERIE, Y CORRIGE CÓMO ESTA KB HA ESTADO CONTANDO: «no existe» y «existe pero no es componible» son hallazgos DISTINTOS y la KB los había estado fundiendo en el mismo renglón. Aquí el artefacto regulado SÍ está implementado sobre el ERP abierto más implantado del mundo, y la barrera no es técnica ni de madurez: es que el modelo OPEN-CORE de Odoo empuja justo este módulo al lado propietario del catálogo. Para un engagement, eso no cierra la puerta — la cambia de sitio: no hay que ESCRIBIR el conector, hay que decidir si se COMPRA uno a 199 USD, se licencia OPL-1, o se construye propio contra la API publicada. !!!***

### Lo instalable y permisivo que SÍ existe, con su frontera dicha

- **`agstack/tracefoodchain`** (**Apache-2.0 canónico**, 11.357 B `c71d239df917`, 4 ★, commit del 2026-12-01): app y webapp Flutter para trazar bienes a lo largo de la cadena alimentaria. **Es la plataforma mejor licenciada del plano y la que permite capa propietaria encima sin discusión.**
- **INATrace** — el backend ([`agstack/inatrace-backend`](https://github.com/agstack/inatrace-backend), 12 ★, commit del 2026-12-04) es **MPL-2.0** (16.726 B `3f3d9e0024b1`): copyleft débil por fichero, **aísla bien pero no es permisivo**. ⚠️ **Y el meta-repo que lo presenta como producto ([`agstack/inatrace`](https://github.com/agstack/inatrace)) NO TIENE LICENCIA**, igual que una fuente lo describe como *«100 % open-source»*: **la descripción comercial y los bytes del índice no concuerdan.**
- **WHIMO**, del European Forest Institute: [`whimo`](https://github.com/EuropeanForestInstitute/whimo) (**MIT**, `LICENCE` 1.076 B `207e67110b13`), [`whimo-backend`](https://github.com/EuropeanForestInstitute/whimo-backend) (**MIT** 1.077 B `1ee16d03782f`) y [`whimo-android`](https://github.com/EuropeanForestInstitute/whimo-android) (**MIT** 1.079 B `2d3881c935c6`). App de seguimiento origen-destino desplegable por cada organización.
- **El par del lado exportador**, que es el entregable más barato del plano: [`agstack/TerraTrac-field-app`](https://github.com/agstack/TerraTrac-field-app) (**MIT**, captura **sin conexión**, punto si <4 ha y polígono si >4 ha) + [`agstack/TerraTrac-validator-portal`](https://github.com/agstack/TerraTrac-validator-portal) (**MIT**, riesgo vía **API de WHISP** e informe para el exportador). ⚠️ **Concedentes DISTINTOS en cada mitad** (*The AgStack Foundation* y *TechnoServe*): para componer el producto hay que pedir permiso **dos veces, a dos entidades**.

### Los ceros de la capa de plataforma, medidos

- **ERPNext: no se localizó ningún módulo EUDR.** La búsqueda dirigida devolvió exclusivamente material de Odoo. ⇒ **Hueco declarado, no ausencia probada.**
- **Dolibarr** aparece sólo como ERP abierto genérico, **sin contenido EUDR**.
- **No existe ningún módulo EUDR de código abierto para ningún ERP.** El único que está en una forja (`sourevo-odoo`) **no tiene licencia** y además delega el acto regulado en un SaaS de pago. ⇒ **Decimosexta confirmación de que el acto de cumplimiento no es componible desde abierto — pero por primera vez en esta KB el motivo es la LICENCIA DEL MÓDULO, no la inexistencia del módulo.**
- ⚠️ **Conflicto de fuente resuelto por medición, y es contra una institución del propio plano:** el listado de herramientas del **European Forest Institute** describe **WHISP** como *«free … but proprietary (not open-source)»*. **Es falso:** [`forestdatapartnership/whisp`](https://github.com/forestdatapartnership/whisp) tiene `LICENSE` **MIT de 1.064 B `466c206a8aa2`**, leído hoy. El informe de geolocalización del propio EFI (dic-2025) **sí** lo describe como abierto. ⇒ **La misma institución se contradice entre dos de sus publicaciones, y la que está en su página de herramientas —la que un cliente leería primero— es la equivocada. NO SE CITE UN LISTADO DE HERRAMIENTAS COMO FUENTE DE LICENCIA: CUESTA UN `curl` COMPROBARLO.**

### La frontera común, y es la que vende

**Las plataformas abiertas de este plano sirven al PRODUCTOR y al EXPORTADOR: captura de parcela, validación de geometría, cribado de riesgo, trazabilidad de lote.** Ninguna sirve al **obligado**: **no hay plataforma abierta que lleve el libro mayor de las declaraciones de un operador europeo** —el expediente por lote, el número de referencia recibido, su asociación al despacho aduanero (**C716**), la cadena de números de referencia heredados de los proveedores aguas arriba, ni el vencimiento de la obligación de conservar. **Ese registro es exactamente lo que los cinco módulos de Odoo venden, y lo venden propietario.** ⇒ **El hueco limpio no es el motor de riesgo (existe, es MIT, es de la FAO): es EL LIBRO MAYOR DEL OBLIGADO** (Receta 104).

## Cuadragesimoprimer pase, 2026-12-06 — **la capa de plataforma del ajuste en frontera por carbono: DECIMOSÉPTIMA comprobación del ERP, y por SEGUNDA vez consecutiva no encuentra ausencia sino PROPIEDAD — el módulo existe, cubre la declaración anual y los certificados, y es OPL-1**

### La comprobación, hecha con el método que cerró el pase 40 (T86)

**La pregunta no es «¿hay ERP abierto que lo haga?» sino «¿hay módulo que lo haga, y bajo qué concesión?», y el catálogo de aplicaciones de la plataforma es una fuente DISTINTA de GitHub.** Aplicado aquí:

| Plataforma | Módulo CBAM | Concesión | Lo que afirma cubrir |
|---|---|---|---|
| **Odoo** 17 / 18 / 19 | **EU CBAM Compliance Manager**, de **FlexigoTech** (`flexigo_cbam_compliance` en el catálogo de aplicaciones) | **OPL-1 (propietaria)** | Seguimiento de importaciones, cálculo de emisiones, **certificados** y **declaración anual**. El proveedor afirma que funciona sobre Community y sobre Enterprise |
| **ERPNext** | **NO LOCALIZADO** | — | ⚠️ **HUECO DECLARADO, NO AUSENCIA PROBADA.** Las consultas no devolvieron ningún módulo CBAM para ERPNext ni para su mercado; eso no prueba que no exista |
| **Odoo / ERPNext, núcleo abierto** | — | LGPL-3 / GPL-3 | **Ninguno de los dos trae el artefacto.** El núcleo conoce la factura de importación y el código de mercancía; **no conoce la instalación de origen ni las emisiones implícitas** |

⇒ **SEGUNDA CONFIRMACIÓN CONSECUTIVA DE `T86`, Y EN UN PLANO DISTINTO:** el pase 40 encontró **cinco** módulos EUDR propietarios en el mismo catálogo; aquí encuentra **uno** de CBAM, y cubre precisamente las dos cosas que el código abierto del plano **no** cubre (la declaración anual y los certificados). **«No existe» y «existe propietario» siguen siendo hallazgos distintos, y la propuesta que exigen es distinta: aquí el entregable es la DECISIÓN —comprar, licenciar o construir contra el esquema publicado— y el argumento es la propiedad del dato de emisiones, que es dato de un TERCERO (el proveedor extranjero) y no del cliente.**

⚠️ **INSTRUMENTO, PARA QUE EL PRÓXIMO PASE NO GASTE LA LLAMADA: `apps.odoo.com` NO RESUELVE desde esta red** (igual que `eur-lex.europa.eu`, ya constatado, y que `taxation-customs.ec.europa.eu`, constatado hoy). **El método de `T86` funciona sólo a través de BÚSQUEDA, no de descarga: la ficha del catálogo no se puede leer por bytes desde aquí, y por tanto la licencia OPL-1 y las versiones soportadas son AFIRMACIONES DEL PROVEEDOR tal como las devolvió la búsqueda, no medidas por mí.**

### La frontera común, y es la que vende

**Las plataformas y piezas abiertas de este plano sirven al que CALCULA. Ninguna sirve al que PRESENTA.** El cálculo es público —la fórmula de emisiones implícitas, los valores por defecto, el recargo, el precio de referencia del certificado— y por eso está implementado hasta en una granja de repositorios. **La presentación está detrás de UUM&DS, en un portal humano, y su esquema máquina-legible publicado describe el informe trimestral que el régimen definitivo ya sustituyó.**

- **El hueco limpio es el EXPEDIENTE POR INSTALACIÓN:** CBAM se declara por instalación de origen, no por proveedor ni por envío. Ningún ERP abierto tiene esa entidad, y el módulo propietario la vende.
- **El segundo hueco, y es el que tiene fecha:** el devengo del pasivo de certificados contra la tenencia trimestral del **50 %** a lo largo de 2026, para una factura que se paga en **2027**. **El año de importación ya está corriendo y se liquida con precios de referencia que ya existen.**
- 🔵 **Lo que sí se puede tomar y adaptar:** [`kaimeter/kaimeter`](https://github.com/kaimeter/kaimeter) (**Apache-2.0**, auditable por diseño) para el libro mayor, y [`greencalculus/greencalculus-calculator-demo`](https://github.com/greencalculus/greencalculus-calculator-demo) (**MIT**) para la fórmula. **Las dos juntas son un punto de partida permisivo real — y es la primera vez en este plano que esta KB puede decir eso.**

## Cuadragesimosegundo pase, 2026-12-07 — **la capa de plataforma del pasaporte digital de producto: DECIMONOVENA comprobación del ERP, y por TERCERA vez consecutiva no encuentra ausencia sino ASIMETRÍA — el módulo abierto existe, tiene TRES SEMANAS, CERO estrellas y NINGÚN fichero de licencia; el de pago exige Odoo Enterprise**

**La comprobación ritual de esta KB, por decimonovena vez: ¿cubre el ERP abierto el artefacto de este plano?** Los pases 40 y 41 rompieron la racha de dieciséis «ausencias» y encontraron **propiedad** (módulos propietarios sobre núcleo abierto). **Este pase encuentra una tercera forma, y es peor para el cliente que las dos anteriores.**

| Plataforma | Qué cubre del DPP | Licencia | Veredicto |
|---|---|---|---|
| [`bezurbriggenGH/odoo-digital-product-passport`](https://github.com/bezurbriggenGH/odoo-digital-product-passport) | Módulo para **Odoo 18**: huella de carbono (materiales + fabricación + transporte), indicadores de circularidad, **página pública por QR en `/passport/<token>` SIN login** y endpoint **JSON** máquina-legible | 🔴 **SIN FICHERO DE LICENCIA** (0/10 sondas) | **El único módulo DPP abierto de Odoo que existe.** Creado **2026-11-17**, push **2026-12-07 (hoy)**, **0★**. Tres semanas de vida y sin licencia ⇒ **inutilizable para un cliente institucional tal como está**, y arreglable con un correo al autor. |
| `as_digital_product_passport` (apps.odoo.com, v19.0) | DPP sobre lote o número de serie | **Propietaria, ~56,82 USD** | ⚠️ **Exige Odoo *Enterprise Edition*.** No verificado por esta KB: **`apps.odoo.com` NO RESUELVE desde esta red** (consistente con los pases 40 y 41) y la versión, el precio y el requisito son afirmaciones del proveedor tal como las devolvió la búsqueda. |
| PrestaShop *Digital Product Passport (DPP)* | DPP para e-commerce | **Propietaria** | Addon de marketplace. Mismo caveat de verificación. |
| [`open-dpp/open-dpp`](https://github.com/open-dpp/open-dpp) | **Plataforma DPP completa**, no módulo de ERP | 🟠 **AGPL-3.0** (34.523 B / `8486a10c4393`) | **La única plataforma del plano VIVA** (push 2026-12-07, 19 forks). **AGPL-3.0 con cláusula de red: si el cliente la expone como servicio, el copyleft alcanza su integración.** |
| Eclipse Tractus-X / Catena-X | Visor DPP de dataspace industrial | **Apache-2.0** | 🔴 **Congelado desde 2025-09-18.** Ver `repos/foundations.md` de este pase. |

⇒ ***!!! LA TERCERA FORMA, Y ES LA QUE HAY QUE SABER ANTES DE PROMETER NADA: EN LOS PASES 40 Y 41 EL MÓDULO DEL DEBER EXISTÍA Y ERA PROPIETARIO —malo, pero COMPRABLE Y SOPORTADO. AQUÍ EL MÓDULO ABIERTO EXISTE, ES FUNCIONAL, ESTÁ VIVO HOY… Y NO TIENE LICENCIA, QUE JURÍDICAMENTE ES PEOR QUE PROPIETARIO: sin licencia no hay concesión de derechos en absoluto, así que un cliente no puede ni desplegarlo internamente. La alternativa de pago, además, no corre sobre Odoo Community: exige la edición Enterprise, de modo que el «ERP abierto» NO cubre este deber por NINGUNA de las dos vías !!!***

🔵 **Y el detalle del módulo abierto que confirma la Puerta 16 en la capa de plataforma, por tercera vez en este pase:** lo que implementa es **`/passport/<token>` SIN LOGIN** — es decir, **exactamente y sólo el nivel PÚBLICO** del pasaporte. **No implementa el nivel «operador económico» ni el nivel «autoridad», que son los que el ESPR escalona por rol.** La parte del deber que exige saber **quién pregunta** no está implementada en abierto en ninguna de las cinco filas de esta tabla. **El nivel sin roles se regala; el nivel con roles se cobra o no existe.**

## Puerta 17 — la capa vertical de la revocación (pase 43, 2026-12-07)

**El encaje con los sistemas reales, que es el único sitio donde esto se vende.** La revocación no es un producto: es un **plano que cruza** los sistemas verticales que esta KB ya tiene censados. Las plataformas personalizables donde la Puerta 17 aterriza, con licencia verificada:

| Plataforma | Repo | Licencia | ★ | Qué papel juega en la revocación |
|---|---|---|---|---|
| **Authelia** | [`authelia/authelia`](https://github.com/authelia/authelia) | **Apache-2.0** | **29.9k** | Portal SSO+MFA, **OpenID Certified™**. Es el **relying party** que una señal CAEP puede obligar a cerrar sesión |
| **Pomerium** | [`pomerium/pomerium`](https://github.com/pomerium/pomerium) | 🟡 Apache-2.0 (código) / **modified Apache-2.0** (builds oficiales) | 5.1k | Proxy consciente de identidad y **contexto** — el sitio natural para reevaluar en cada petición |
| **midPoint** | [`evolveum/midpoint`](https://github.com/evolveum/midpoint) | Apache-2.0 | — | **IGA**: es la pieza vertical que sabe de *joiner/mover/leaver* y campañas de revisión — y la que esta KB tenía sin usar en este plano |
| **Apache Syncope** | [`apache/syncope`](https://github.com/apache/syncope) | Apache-2.0 | — | Gestión de identidades y aprovisionamiento sobre sistemas destino |
| **Keycloak** | [`keycloak/keycloak`](https://github.com/keycloak/keycloak) | Apache-2.0 | — | IdP: emisor de sesión y de token, **el que tendría que ser transmitter y no lo es** |
| **Ory Hydra** | [`ory/hydra`](https://github.com/ory/hydra) | Apache-2.0 | — | Servidor OAuth2/OIDC: punto donde vive la revocación de token |

🔴 **El hueco vertical del plano, dicho como oportunidad y no como queja: NINGUNA de estas plataformas es hoy un *transmitter* SSF.** Keycloak, Zitadel, Authelia y Hydra **emiten** sesiones y tokens; **ninguna publica un flujo CAEP** que avise a terceros cuando esa sesión muere. Y en abierto **no existe transmisor de producción** (`easyssf` lo admite en su README; lo único declarado transmisor es `nevzatcirak/sharedsignals`, 4★). ⇒ **«Convertir el IdP del cliente en transmitter SSF» es un trabajo de integración de semanas, con norma final publicada, cero producto en abierto y una obligación regulatoria que ya aplica.** Es exactamente la forma de encargo que este KB existe para detectar.

⚠️ **Y el aterrizaje en el ERP/HRIS, que es donde empieza el *leaver* de verdad:** la KB ya tiene [`frappe/hrms`](https://github.com/frappe/hrms), [`horilla/horilla-hr`](https://github.com/horilla/horilla-hr), [`orangehrm/orangehrm`](https://github.com/orangehrm/orangehrm) y [`odoo/odoo`](https://github.com/odoo/odoo). **El evento «esta persona se va» nace en el HRIS, no en el IdP** — y hoy viaja por SCIM (estado) en vez de por SSF (señal). **El patrón nuevo está cableado en `compose/patterns.md` de este pase.**

⚠️ **Trampa de nomenclatura que hay que registrar aquí:** censar `SSF` en una KB enterprise devuelve **`SuccessFactors`** (el HRIS de SAP). Es un homónimo **especialmente peligroso en esta vertical** porque SuccessFactors *sí* es el sistema donde nace el *leaver*: el ruido cae **dentro del tema correcto**. El censo válido es `shared signals` / `CAEP`.

## Puerta 18 — las verticales del DEBER QUE OBLIGA AL PRODUCTOR (pase 44, 2026-12-07) — **el único plano de esta KB en el que personalizar un ERP ajeno CONVIERTE AL INTEGRADOR EN SUJETO OBLIGADO**

**El giro que hace a esta vertical distinta de las 43 anteriores:** en todas ellas «partir de algo que ya funciona y poner agentes encima» era una decisión de **arquitectura**. Aquí es una decisión de **responsabilidad legal**. En España, la AEAT extiende la obligación de **declaración responsable al autodesarrollo**: si el sistema de facturación es propio o desarrollado a medida, **el usuario actúa como productor** — y quien lo escribió responde del encadenado, de la inalterabilidad y del registro de eventos. ⇒ 🔴 **Personalizar el módulo de facturación de un Odoo para un cliente español no es «añadir una vertical»: es ASUMIR UN DEBER REGULATORIO. Esto cambia el contrato, no sólo el diseño.**

### Las plataformas reales de este plano, verificadas

| Plataforma / módulo | Licencia (cuerpo leído) | ★ | Push | Rama | Qué es, y qué asume quien lo toca |
|---|---|---|---|---|---|
| [`Dolibarr/dolibarr`](https://github.com/Dolibarr/dolibarr) + [`garacil/verifactu`](https://github.com/garacil/verifactu) | 🔴 **GPL-3.0** (`COPYING` **33.587 B** / `121ec2ad8885`, cabecera leída: *«Version 3, 29 June 2007»*) | 23 | 2026-11-05 | `main` | **El módulo VERI\*FACTU para Dolibarr.** La ruta ERP más directa del deber español — y **copyleft fuerte**: el módulo contamina la distribución del conjunto. |
| [`francodesystems/odoo-verifactu-mcp`](https://github.com/francodesystems/odoo-verifactu-mcp) | ✅ **MIT** (**1.098 B** / `8ac95886a0b5`) | 0 | 2026-11-14 | `main` | ★★★ **El ÚNICO puente agente↔ERP del plano: expone el estado Veri\*Factu y SII de un Odoo a un agente, en MIT.** Cero estrellas y es la pieza arquitectónicamente más valiosa de la vertical. |
| [`Vorstieg/registrierkasse`](https://github.com/Vorstieg/registrierkasse) | ⚠️ **SIN LICENCIA** (GitHub `NONE`) | 9 | 2026-05-23 | ⚠️ **`18.0`** | Caja registradora **conforme a la RKSV austríaca construida sobre Odoo**. Vivo, útil, y **sin licencia** ⇒ no empotrable. Su rama por defecto es una versión de Odoo, no `main`. |
| [`SMEWebify/WebErpMesv2`](https://github.com/SMEWebify/WebErpMesv2) | ⚠️ **LGPL-3.0** (`master/LICENSE` **7.652 B** / `e3a994d82e64`) | **229** | **2026-12-07** | ⚠️ **`WEM-2.0`** | ERP/MES abierto para chapa, mecanizado y moldes, de presupuesto a factura. **Empujado el día de este pase.** LGPL ⇒ enlazable, no empotrable sin ceder el módulo. |
| [`A-Trust/RKSV`](https://github.com/A-Trust/RKSV) | ✅ **MIT** (**1.064 B** / `c72b11e254d9`) | 25 | 2026-11-04 | `main` | **El prestador ACREDITADO publica su interfaz en MIT.** Lo que publica es cómo HABLAR con el estatuto, nunca el estatuto. |
| [`Odoo-Austria/odoo-addons`](https://github.com/Odoo-Austria/odoo-addons) | ⚠️ **SIN LICENCIA** (GitHub `NONE`) | 13 | ⛔ **2019-09-24** | ⚠️ **`10.0`** | Localización austríaca de Odoo. **Muerta desde 2019, sobre Odoo 10.** Se registra para que nadie la proponga: la RKSV cambió y esto no. |

### 🔴 La conclusión de vertical, y es incómoda

**No existe un ERP abierto que traiga el deber del productor resuelto en ninguna de las seis jurisdicciones medidas.** Lo que existe son **módulos de localización**, y su estado es el peor de los posibles para un integrador:

- la ruta ERP más completa (`garacil/verifactu`, Dolibarr) es **GPL-3.0**;
- la segunda (`Vorstieg/registrierkasse`, Odoo/RKSV) **no tiene licencia**;
- la localización austríaca oficiosa está **muerta desde 2019**;
- y la única pieza **MIT** que une agente y ERP tiene **cero estrellas**.

⇒ 🟢 **Decimonovena confirmación consecutiva de que NO HAY ERP ABIERTO DE UTILITY/FISCAL completo** — y la primera vez que la causa es identificable con precisión: **el módulo que cumple el deber es exactamente el módulo que el fabricante del ERP comercializa como extensión de pago en cada país, porque es el único que exige mantenimiento normativo continuo.** Odoo, Dolibarr y sus pares venden la localización fiscal precisamente porque el deber **caduca y se renumera**, y eso no se regala.

⚠️ **Trampa de nomenclatura que hay que registrar aquí, y es doble en este plano:** censar `SII` en una KB enterprise devuelve el **Servicio de Impuestos Internos de Chile** (y en `repos/foundations.md:2346` ya estaba, con el núcleo DTE chileno **AGPL-3.0**), no el *Suministro Inmediato de Información* español; y censar `TSE` devuelve el **Tribunal Superior Eleitoral de Brasil**, no la *Technische Sicherheitseinrichtung* alemana. **Los dos homónimos caen DENTRO del dominio fiscal correcto**, que es lo que los hace peligrosos: el ruido no se distingue por el tema. Los censos válidos son `KassenSichV` / `TR-03153` para Alemania y `suministro inmediato informacion` para España.

## Puerta 19 — las verticales del DEBER CON RELOJ (pase 45, 2026-12-08) — **el RELOJ existe en abierto y está en el sitio que nadie mira: el motor de SLA del ITSM. ONCE plataformas medidas, CERO permisivas — el único software libre que sabe contar un plazo es TODO copyleft**

La pregunta de este plano a la capa vertical no es *«¿hay un ERP de ciberseguridad?»* sino **«¿qué plataforma que el cliente YA TIENE sabe vencer un plazo y escalar cuando se le pasa?»**. La respuesta es nítida y nadie la busca ahí: **el motor de SLA/SLT de un gestor de incidencias de TI.**

| Plataforma | Repo | Licencia | ★ | Empuje | Qué aporta a la Puerta 19 |
|---|---|---|---|---|---|
| **GLPI** | [glpi-project/glpi](https://github.com/glpi-project/glpi) | **GPL-3.0** | 6.721 | 2026-12-07 | ITSM + inventario. **Motor de SLA/SLT con escalada automática por tiempo transcurrido.** El reloj del plano, ya desplegado en miles de clientes. |
| **Zammad** | [zammad/zammad](https://github.com/zammad/zammad) | **AGPL-3.0** | 6.183 | 2026-12-07 | Mesa de ayuda con SLA y disparadores temporales. AGPL: condiciona cualquier servicio. |
| **iTop** | [Combodo/iTop](https://github.com/Combodo/iTop) | **AGPL-3.0** | 1.233 | 2026-12-03 | CMDB + ITSM. **SLT por tipo de ticket**, que es la forma más cercana a «un plazo por régimen». |
| **Znuny** | [znuny/znuny](https://github.com/znuny/znuny) | **GPL-3.0** | 621 | 2026-12-04 | Heredero de OTRS. Ticketing con escalada por tiempo. |
| **OpenCTI** | [OpenCTI-Platform/opencti](https://github.com/OpenCTI-Platform/opencti) | `NOASSERTION` | 10.530 | 2026-12-08 | Inteligencia de amenazas. **El techo de estrellas de la capa, y su licencia no la resuelve el badge.** |
| **MISP** | [MISP/MISP](https://github.com/MISP/MISP) | **AGPL-3.0** | 6.756 | 2026-12-07 | Compartición de indicadores. El canal entre pares, no el canal al regulador. |
| **Shuffle** | [Shuffle/Shuffle](https://github.com/Shuffle/Shuffle) | **AGPL-3.0** | 2.509 | 2026-12-07 | SOAR: automatización de respuesta. Donde vive el flujo, no el plazo. |
| **DFIR-IRIS** | [dfir-iris/iris-web](https://github.com/dfir-iris/iris-web) | **LGPL-3.0** | 1.660 | 2026-11-10 | Gestión colaborativa de casos de respuesta. **La LGPL es la menos invasiva de las once.** |
| **Cortex** | [TheHive-Project/Cortex](https://github.com/TheHive-Project/Cortex) | **AGPL-3.0** | 1.657 | 2026-10-20 | Motor de análisis de observables y respuesta activa. |
| **IntelMQ** | [certtools/intelmq](https://github.com/certtools/intelmq) | **AGPL-3.0** | 1.145 | 2026-04-28 | Tubería de recolección para equipos de CERT. Rama por omisión `develop`. |
| **TheHive** | [TheHive-Project/TheHive](https://github.com/TheHive-Project/TheHive) | **AGPL-3.0** | 3.953 | **2025-07-25** | 🔴 **DESCONTINUADO.** Ver abajo. |

### 🔴🔴 EL LÍDER POR ESTRELLAS DE LA GESTIÓN DE INCIDENTES ESTÁ MUERTO, Y LLEVA DIECISÉIS MESES MUERTO

[`TheHive-Project/TheHive`](https://github.com/TheHive-Project/TheHive) (**3.953★**) es el nombre que cualquiera citaría al proponer respuesta a incidentes en abierto. **Su último empuje es del 2025-07-25** y su propia descripción de GitHub dice que **está descontinuado**. **Dieciséis meses y medio sin un commit, en el plano en que la norma se endurece cada trimestre.** Su satélite `Cortex` (1.657★) tuvo empuje en 2026-10-20 y sigue vivo.

⇒ ***!!! **AQUÍ ESTÁ LA LECCIÓN TRANSFERIBLE Y VALE PARA LAS DOCE INDUSTRIAS: EN UNA CAPA REGULADA, LA FECHA DE ÚLTIMO EMPUJE NO ES UN INDICADOR DE SALUD, ES UN INDICADOR DE **RIESGO LEGAL**. Un ERP abandonado deja de ganar funciones; un expediente de cumplimiento abandonado deja de seguir el PLAZO cuando el regulador lo cambia — y en este plano el plazo cambió en 2026 en al menos cuatro jurisdicciones. CENSA EL EMPUJE ANTES DE LAS ESTRELLAS, Y EN UN PLANO CON FECHAS, CÉNSALO PRIMERO.*** !!!*** 🟢 **Y la sustitución es barata porque existe y es la MENOS copyleft de la capa: `dfir-iris/iris-web` (1.660★, LGPL-3.0, empuje 2026-11-10).**

### 🥇🥇 VIGÉSIMA COMPROBACIÓN DE LA AUSENCIA DE VERTICAL PERMISIVO, Y LA PRIMERA EN QUE EL RECUENTO ES ONCE DE ONCE

**Licencias de las once plataformas: GPL-3.0 ×2 · AGPL-3.0 ×6 · LGPL-3.0 ×1 · `NOASSERTION` ×1 · (y el undécimo es el descontinuado, AGPL-3.0).** **Permisivas: CERO.**

Compárese con el sustrato del mismo plano, en el bloque de `repos/foundations.md`: **el estándar y su utillaje son Apache-2.0 y MIT en seis de siete piezas.**

⇒ ***!!! **LA FRONTERA ES EXACTA Y SE PUEDE DIBUJAR CON UNA LÍNEA: LO QUE **DESCRIBE** EL INCIDENTE ES PERMISIVO; LO QUE **GESTIONA EL PLAZO** ES COPYLEFT, SIN UNA SOLA EXCEPCIÓN EN ONCE PLATAFORMAS. Y la causa es la misma que el pase 44 midió en la factura electrónica (`T106`: la licencia sigue la presencia de PRODUCTO, no la dificultad técnica): el motor de SLA es lo que tiene USUARIOS QUE PAGAN SOPORTE, el esquema no. ⇒ CONSECUENCIA DE ARQUITECTURA, NO DE OPINIÓN: **el expediente de plazos de Globant NO puede vivir DENTRO de GLPI ni de iTop si el entregable ha de ser propiedad del cliente sin contaminar; tiene que vivir AL LADO, leyendo y escribiendo por API.** Es la misma conclusión a la que llegó `energy` 37 con NetBox, por una razón distinta (allí por la MAGNITUD que faltaba, aquí por la LICENCIA que sobra), y las dos veces el patrón correcto fue *poner la pieza al lado y no tocar el esquema ajeno*.*** !!!***

### ⚠️ Trampa de nomenclatura de este plano, y es de las caras

- **`SOCI`** en una KB en castellano **no devuelve la ley australiana**: devuelve *social*, *sociedad*, *socios*, *societaria*. **35 aciertos, 0 reales** (detalle en `agents/trending.md`). El censo válido para Australia es `"Security of Critical Infrastructure"` o `SOCI Act`.
- **`CERT-In`** en GitHub **no devuelve al regulador indio**: la API tokeniza el guion y empareja *«certificate in …»*. **8.428 aciertos sin comillas, 2.039 entrecomillado, y sólo 3 reales** con `"CERT-In directions"`. **El regulador de incidentes más veloz del mundo (6 horas) es inbuscable por su propio nombre.**
- **`CISA`**, en cambio, **sí es señal**: 18 aciertos en la KB, **15 en caja alta y reales**, 3 en minúscula. No es un señuelo.
- **`CSAF`** fuera de contexto son 473 repos y sólo **26** con `"CSAF 2.0"` y **5** con `"Common Security Advisory Framework"`: **5,5 % de señal.**

### ⚠️ Lo que no comprobé de esta capa

- **No abrí el modelo de datos de ningún motor de SLA.** Que GLPI e iTop puedan representar «un plazo por régimen con su propio instante de arranque» es **inferencia a partir de su documentación de SLT, no una lectura del esquema.** Es la afirmación más cara de este bloque y la primera que habría que falsar (`1079-G2`) — y la receta de `energy` 37 dice cómo: **leer tres ficheros del modelo de datos y contar si la MAGNITUD está, no sólo la ENTIDAD.**
- **No medí el ecosistema de plugins de GLPI ni de iTop**, donde podría existir ya un módulo de plazos regulatorios.
- La licencia de **OpenCTI** (10.530★, el techo de la capa) **no se leyó en bytes**: la API dice `NOASSERTION` y **no sondeé su fichero**. Dado que este pase midió **cuatro** causas distintas de `NOASSERTION`, dejarlo sin resolver es un hueco real, no un detalle.

## Puerta 20 — las verticales del DEBER DE DEJAR MARCHAR AL CLIENTE (pase 46, 2026-12-08) — **VIGESIMOPRIMERA comprobación, y ROMPE la racha de veinte: la capa vertical de este plano es PERMISIVA-DOMINANTE, 7 de 9, justo un pase después de medir ONCE DE ONCE copyleft**

La pregunta de este plano a la capa vertical es distinta de todas las anteriores. No es *«¿qué plataforma que el cliente ya tiene cubre el deber?»* sino **«¿A DÓNDE SE VA EL CLIENTE?»** — porque el art. 25(2)(c) dice que el destino del cambio puede ser **otro proveedor, las instalaciones propias del cliente, o el borrado**. La vertical de la Puerta 20 **es el destino**, no el origen.

| Plataforma | Repo | Licencia | ★ | forks | Empuje | Qué es, y por qué está aquí |
|---|---|---|---|---|---|---|
| **Coolify** | [`coollabsio/coolify`](https://github.com/coollabsio/coolify) | **Apache-2.0** | **68.078** | 6.263 | 2026-12-08 | PaaS auto-alojado. **El techo de la capa y es PERMISIVO.** El destino «a mis propias instalaciones» del art. 25(2)(c) con experiencia de nube. |
| **Nextcloud** | [`nextcloud/server`](https://github.com/nextcloud/server) | **AGPL-3.0** | 37.768 | 5.464 | 2026-12-08 | Destino del SaaS de archivos y colaboración. El caso de salida de SaaS mejor resuelto que existe. |
| **Dokku** | [`dokku/dokku`](https://github.com/dokku/dokku) | **MIT** | 32.259 | 2.100 | 2026-12-08 | PaaS mínimo sobre un solo servidor. **La licencia más limpia de la capa.** |
| **CapRover** | [`caprover/caprover`](https://github.com/caprover/caprover) | `NOASSERTION` | 15.210 | 1.020 | 2026-12-06 | PaaS con interfaz. ⚠️ **Badge sin resolver: NO lo propongas sin leer su fichero** (este pase midió SEIS causas de `NOASSERTION`). |
| **OpenShift Origin** | [`openshift/origin`](https://github.com/openshift/origin) | **Apache-2.0** | 8.696 | 4.807 | 2026-12-08 | La distribución que la gran empresa reconoce. Destino creíble ante un comité de riesgos. |
| **KubeVirt** | [`kubevirt/kubevirt`](https://github.com/kubevirt/kubevirt) | **Apache-2.0** | 7.288 | 2.054 | 2026-12-08 | **La pieza que nadie pone en estos planos y es la que decide el IaaS:** máquinas virtuales dentro de Kubernetes. Sin ella, «equivalencia funcional» del art. 30 no cubre lo que el cliente de verdad tiene corriendo. |
| **OpenStack** | [`openstack/openstack`](https://github.com/openstack/openstack) | **Apache-2.0** | 6.088 | 1.628 | 2026-12-08 | IaaS completo. El único destino que replica el modelo de servicio del origen. |
| **Harvester** | [`harvester/harvester`](https://github.com/harvester/harvester) | **Apache-2.0** | 5.262 | 459 | 2026-12-08 | HCI sobre Kubernetes. Destino de hierro propio con plano de control moderno. |
| **CloudStack** | [`apache/cloudstack`](https://github.com/apache/cloudstack) | **Apache-2.0** | 3.147 | 1.435 | 2026-12-08 | IaaS de la Fundación Apache. Gobernanza de fundación, que es lo que pide un comité de riesgos. |

**Licencias: Apache-2.0 ×6 · MIT ×1 · AGPL-3.0 ×1 · `NOASSERTION` ×1. PERMISIVAS: SIETE DE NUEVE. Suma: 183.796★. Nueve de nueve con empuje en los últimos tres días.**

⇒ ***!!! **ROMPE LA RACHA Y LO HACE UN PASE DESPUÉS DE QUE LA RACHA SE MIDIERA EN SU PUNTO MÁS ALTO.** El pase 45 escribió «**ONCE de once copyleft, permisivas CERO**» y dedujo una frontera general: *lo que describe es permisivo, lo que gestiona es copyleft*. **Veinticuatro horas después, en el plano de al lado, la capa de plataforma sale 7 de 9 PERMISIVA.** ⇒ **La frontera del pase 45 NO era «describir contra gestionar»: era «quién tiene usuarios que pagan SOPORTE». El ITSM se vende con soporte, y por eso es copyleft; el PaaS y el IaaS abiertos se construyeron para que un HIPERESCALAR o un distribuidor los adoptara, y por eso son Apache. LA LICENCIA SIGUE AL MODELO DE NEGOCIO DEL FUNDADOR, NO A LA FUNCIÓN DEL SOFTWARE.*** !!!***

🟢 **Y la consecuencia comercial es la más directa que esta KB ha podido escribir sobre una capa vertical:** en los diecinueve planos anteriores el aviso era *«el destino es copyleft, cuidado con contaminar el entregable»*. **Aquí, por primera vez, Globant puede construir y entregar el destino COMPLETO sin una sola obligación de reciprocidad** — Coolify, Dokku, OpenShift, KubeVirt, OpenStack, Harvester y CloudStack son Apache-2.0 o MIT. **El riesgo de licencia del plano no está en el destino: está en la HERRAMIENTA QUE DOCUMENTA EL VIAJE** (ver `offramp`, AGPL + términos por referencia, en `agents/top.md`).

### 🔴 La ausencia que sí hay en esta capa, y es la que importa

**Ninguna de las nueve plataformas sabe nada del deber.** Se midió: **cero** de las nueve menciona el Data Act, el art. 25 o el plazo de 2027 en su descripción. Son destinos excelentes y **no son herramientas de cumplimiento**.

⇒ **El hueco vertical del plano, dicho en una frase: existe a dónde ir, existe con qué mover (`repos/foundations.md`, 387.572★ permisivos), y NO existe quién certifique que el viaje cumplió los plazos del art. 25.** Ese expediente son **5★ en todo el mundo**.

### ⚠️ Lo que NO comprobé de esta capa, dicho en vez de rellenado

- **No desplegué ninguna de las nueve**, ni probé un cambio real entre dos de ellas. La columna «destino creíble» es **lectura de documentación y de metadatos, no una migración ejecutada.**
- **No leí en bytes el `LICENSE` de `caprover/caprover`** (15.210★, `NOASSERTION`). Es el mismo hueco que el pase 45 dejó abierto con OpenCTI y **ya van dos pases**; con las seis causas de `NOASSERTION` que este pase documenta, es barato y debería cerrarse.
- **No medí si alguna ofrece «equivalencia funcional» en el sentido del art. 30**, que es una propiedad de PAREJAS origen-destino y no de una plataforma suelta. **Decir que KubeVirt «decide el IaaS» es un argumento de arquitectura, no una medición.**
- **No censé el ecosistema de migración de ninguna de ellas** (operadores, *importers*), donde `cloudogu` demuestra que sí hay piezas.

## Puerta 21 — de qué partir cuando el entregable es un informe al regulador (pase 47, 2026-12-10)

> Plataformas reales y vivas sobre las que montar una capa agéntica. **Licencias leídas por bytes**, no tomadas de la insignia.
> **La columna que decide la arquitectura de este plano no es la licencia: es si el corpus del regulador se descarga en bloque.**

| Plataforma | Repo | Licencia (cuerpo leído) | ★ / forks | Empuje | Qué es, y qué asume quien lo toca |
|---|---|---|---|---|---|
| **Arelle** | [`Arelle/Arelle`](https://github.com/Arelle/Arelle) | **Apache-2.0 por referencia** (3.990 B / `0ab43a73de0e`) | 266 / **361** | 2026-12-09 | **La plataforma de partida del plano entero.** Valida ESEF, SEC y taxonomías arbitrarias; se extiende por plug-ins. ⚠️ **Asume que aceptas una licencia que se resuelve en cuatro saltos y termina en una cadena de Python (`2047-R1`).** |
| **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | **1.178** / 775 | 2026-12-08 | ERP/CRM completo de la ASF: contabilidad, SCM, manufactura. **El back office del que colgar el reporte regulatorio sin heredar copyleft.** |
| **ERPNext** | [`frappe/erpnext`](https://github.com/frappe/erpnext) | 🔴 **GPL-3.0** | **42.018** / 13.770 | 2026-12-09 | ERP maduro y reconocible por el cliente. **Córrelo DE SERIE y en el despliegue del cliente**; la capa agéntica va al lado, nunca dentro. |
| **Odoo (Community)** | [`odoo/odoo`](https://github.com/odoo/odoo) | 🔴 **LGPL-3.0 leída por bytes** (43.529 B / `abc09dad5f84`; la insignia dice `NOASSERTION`) | **56.409** / 34.540 | **2026-12-10** | El ERP que el comprador ya conoce. Mismo patrón: de serie, y los agentes por fuera del proceso. |
| **Huly Platform** | [`hcengineering/platform`](https://github.com/hcengineering/platform) | ⚠️ **EPL-2.0** | **28.300** / 2.204 | 2026-11-09 | Suite de gestión de todo-en-uno; alternativa moderna cuando el cliente no tiene ERP heredado. |
| **Krayin CRM** | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | 🟢 **MIT** | **24.309** / 1.717 | 2026-12-07 | CRM Laravel **permisivo** — el único de la lista que se puede empotrar en un producto cerrado. |
| **OpenCTI** | [`OpenCTI-Platform/opencti`](https://github.com/OpenCTI-Platform/opencti) | 🔴 **DOBLE: Apache-2.0 + EE propietaria, elegida por CABECERA POR FICHERO** (20.097 B / `8a1d385be51f`) | **10.537** / 1.553 | 2026-12-09 | Plataforma de inteligencia de amenazas: el sitio natural donde aterriza un incidente TIC antes de reportarlo. ⚠️⚠️ **EL MÓDULO `playbook` (la orquestación) ES PROPIETARIO — `2047-R5`. Si tu diseño automatiza con `playbook`, tu diseño es propietario y la insignia no te avisó.** |
| **CapRover** | [`caprover/caprover`](https://github.com/caprover/caprover) | 🟢 **Apache-2.0 por referencia** (565 B / `1b8e0ab0432e`) | **15.214** / 1.020 | 2026-12-06 | PaaS autoalojado para montar el entorno del expediente. **Cerrada tras dos pases nominada (`2047-R6`): es utilizable.** |

🥇 **Y Odoo corrobora el detector de `2047-R4` por segunda vez en el mismo pase:** su `LICENSE` de 43.529 B **abre diciendo *«For copyright information, please see the COPYRIGHT file»*** — igual que Arelle remite a `COPYRIGHT.md`. ⇒ ***`COPYRIGHT` es el fichero que hay que seguir, y no aparece ni en la insignia de GitHub ni en ninguna lista de hermanos `LICENSE-*`.*** (Odoo es LGPLv3 de verdad: el fichero incluye el cuerpo LGPL completo *más* el GPL sobre el que la LGPL añade permisos, que es por lo que mide 43 KB y no 7.)

### 🔴 La advertencia de este plano, y es nueva

**En las Puertas 17-20 la pregunta de arquitectura era «¿qué licencia tiene la base?». En la Puerta 21 hay una anterior: «¿existe corpus contra el que probar lo que construyo?».**

| Si el corpus del regulador es… | Entonces… | Patrón |
|---|---|---|
| **Descargable en bloque** (SEC EDGAR, EDINET, CVM) | el sustrato te lo regalan y hay *ground truth* para probar | **Vendes ANÁLISIS.** Partes de `edgartools`/`edinet-tools` y no escribes parser. |
| **Publicado pero disperso** (ESEF, 27 OAM) | puedes escribir el fichero, pero no tienes corpus agregado para validar a escala | **Vendes CONSTRUCCIÓN + el corpus.** El agregador ES parte del entregable. |
| **No publicado** (DORA arts. 17-23 y 28) | no hay ni sustrato ni *ground truth*: **ni un validador abierto en 29 repos** | **Vendes el EXPEDIENTE y la PRUEBA**, no software reutilizable. Receta 136. |

📌 **Regla de encargo: el único artefacto de la capa A que un cliente puede adoptar hoy es el *skill* multi-régimen de [`Ansvar-Systems`](https://github.com/Ansvar-Systems/incident-reporting-navigator-skill) — y está en CC BY 4.0, que es licencia de CONTENIDO: sirve para el texto del *skill*, no te da patente ni te cubre el código que escribas alrededor.**

## Puerta 22 — de qué partir cuando el entregable es la posición de licencia (pase 48, 2026-12-10) — **VIGESIMOSEGUNDA comprobación: la vertical de este plano existe, es GRANDE y es la MISMA que el cliente ya tiene instalada — pero ninguna de las siete plataformas trae el lado del CONTRATO, solo el del INVENTARIO**

Todas verificadas hoy, 2026-12-10, y **todas las licencias leídas por bytes** cuando GitHub reportaba `NOASSERTION`.

⚠️ **Sobre el ordinal, declarado para que nadie lo repita:** la última comprobación NUMERADA de esta serie es la **VIGESIMOPRIMERA** (pase 46). **El pase 47 SÍ hizo comprobación de la vertical pero no la numeró**, así que esta serie cuenta comprobaciones *asignadas* y puede quedarse corta en una. Asigno **VIGESIMOSEGUNDA** —el siguiente ordinal libre, verificado como no usado en toda la KB— en lugar de saltar a la vigesimotercera. 🔵 (La serie ya tiene un hueco previo: hay DECIMOSEXTA, DECIMOSÉPTIMA y DECIMONOVENA, y no hay DECIMOCTAVA. **Preexistente, no mío.**)

| Plataforma | Repo | Licencia (real) | ★ | De qué se parte |
|---|---|---|---|---|
| **Odoo** (ERP/CRM) | [`odoo/odoo`](https://github.com/odoo/odoo) | **LGPL-3.0** leída por bytes (43.529 B `abc09dad5f84`); GitHub dice `NOASSERTION` | 56.419 | el ERP abierto más adoptado; **LGPL permite empotrar módulos propios sin contaminar** |
| **ERPNext** | [`frappe/erpnext`](https://github.com/frappe/erpnext) | **GPL-3.0** | 42.036 | ERP completo; copyleft fuerte: decide la arquitectura |
| **Huly** | [`hcengineering/platform`](https://github.com/hcengineering/platform) | **EPL-2.0** (14.197 B `8c349f80764d`) | 28.300 | gestión de proyectos todo-en-uno |
| **Krayin CRM** | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | **MIT** (1.078 B `a76aa4a4405c`) | 24.320 | CRM Laravel; **la única grande con licencia MIT de la tabla** |
| **GLPI** | [`glpi-project/glpi`](https://github.com/glpi-project/glpi) | **GPL-3.0** | 6.729 | activos + ITIL; **el punto de partida natural del plano en EMEA** |
| **Dolibarr** | [`Dolibarr/dolibarr`](https://github.com/Dolibarr/dolibarr) | **GPL-3.0** | 7.954 | ERP/CRM de pyme, muy implantado en Francia y España |
| **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.179 | ERP de la ASF; **la base permisiva si hay que revender el resultado** |

⚠️ **CORRECCIÓN DE FUENTE SECUNDARIA, medida:** un agregador consultado hoy afirma que **Huly** es *«fully open-source under the Apache License 2.0»*. **Es falso: es EPL-2.0**, leído por bytes (14.197 B, `8c349f80764d`, 3 *tokens* de contenido). EPL-2.0 tiene cláusula de patentes y obligación de código fuente en distribución, y **no es intercambiable con Apache-2.0 en una decisión de arquitectura**. 🔵 **Mismo agregador, misma consulta, acertó con Krayin (MIT) y con OFBiz (Apache-2.0): el problema no es la fuente entera, es que no se puede usar NINGUNA fila suya sin leer los bytes.**

### 📌 Regla de encargo de esta puerta: la vertical te da la mitad izquierda del problema y nunca la derecha

**Las siete plataformas de arriba saben qué tienes instalado. Ninguna sabe a qué tienes derecho.** El lado del derecho vive en un PDF de contrato, en un *order form* y en una hoja de cálculo del departamento de compras — **y por eso la capa C de `repos/foundations.md` tiene 0★ mientras la capa A tiene 46.938★.** 🟢 **Operativamente esto es una buena noticia, no una mala: significa que el encargo no es construir un ERP, es construir la pieza que falta ENCIMA de uno que el cliente ya tiene.** ⇒ **Recetas 143 y 145.**

🔴 **Y una vertical que NO debes adoptar, porque te prohíbe el modelo de negocio:** [`zhihua-tech/zhuatech-sam`](https://github.com/zhihua-tech/zhuatech-sam) se anuncia como plataforma comunitaria de gestión de activos de software y es **propietaria no comercial** (licencia a medida en chino, leída por bytes). **Prohíbe expresamente consultoría, formación, entrega subcontratada y licitación.** Es el único repo de esta KB que nombra las actividades de Globant una por una para vetarlas. **No lo metas en una propuesta ni como «referencia».**

## Puerta 23 — de qué partir cuando el entregable es un ACUERDO con el comité de empresa (pase 49, 2026-12-11) — **VIGESIMOTERCERA comprobación, y el régimen de esta KB ACIERTA UNA VEZ MÁS sobre una clase de actor nueva: la vertical del representante de los trabajadores EXISTE, es real y usable, y es COPYLEFT 2 DE 2**

**La serie de comprobaciones del «de qué partir» llega a la vigesimotercera.** La vigesimosegunda fue del pase 48 (posición de licencia); la ordinal libre era ésta y la asigno sin ambigüedad. ⚠️ *(La serie tiene un hueco PREEXISTENTE y declarado por el pase 48: falta `DECIMOCTAVA`. No es mío y no lo arreglo renumerando.)*

### El régimen de esta KB, puesto a prueba sobre un actor que nunca había medido

El régimen dice: **cuando el plano toca al OPERADOR, al FABRICANTE o al cliente INDUSTRIAL, el open source tiene plataformas; cuando toca al HOGAR o al CONTADOR, tiene notebooks de 0★.** Este plano toca a un actor que esta KB no había censado nunca: **el órgano de representación de los trabajadores.** El resultado:

| Plataforma | Repo | Licencia (por BYTES) | ★ | Último empuje | Qué es y por qué se parte de ahí |
|---|---|---|---|---|---|
| **BR-Sitzungsmanager** | [`tzajah/br-sitzungsmanager`](https://github.com/tzajah/br-sitzungsmanager) | **GPL-3.0** (34.285 B / `80d2e2028aa2`) | 0 | 2026-11-25 | Gestión de sesiones del comité: órdenes del día, actas, acuerdos, anexos y datos maestros (BR, SBV, JAV). **Sin servidor, sin paso de compilación, enteramente offline en el navegador y cifrado.** Emite los PDF de convocatoria, asistencia y acta conforme al BetrVG |
| **BR Manager** | [`Cloud500/br_manager`](https://github.com/Cloud500/br_manager) | **EUPL-1.2** (13.648 B / `5ad68a34b6fc`) | 0 | 2026-07-06 | Plataforma web Django 5 / PostgreSQL 16 / HTMX / Docker para el trabajo del comité. ⚠️ **Se autodeclara `Work in Progress` y, en su propia insignia, `BetrVG: pending`** |

🟢 **Las dos son reales, están vivas y hacen lo que dicen** — las leí por dentro, no por la descripción. 🔴 **Y las dos son copyleft: CERO permisivas de dos.**

📌 **Veredicto de la comprobación: el régimen acierta por quinto plano consecutivo, y gana precisión.** Hay plataformas, porque el actor es **institucional** y no doméstico. Pero son copyleft, igual que el reloj de SLA del pase 45 (once de once). ⇒ **La regla más fina que sale de aquí: el open source tiene plataformas allí donde hay un ÓRGANO con un procedimiento que cumplir, y las licencia en copyleft allí donde ese órgano es un CONTRAPODER y no un comprador.** La vertical del comité **no se empotra en producto cerrado**: se **opera para** el cliente, o se parte de la arquitectura y no del código.

### Dónde muerde el deber: lo que el cliente YA tiene instalado

El § 87(1) n.º 6 y el § 90(1) n.º 3 no se disparan sobre una plataforma de comité, sino sobre **el sistema de RRHH donde el agente va a mirar.** Ésa es la vertical que hay que inventariar en el *kickoff*:

| Plataforma | Repo | Licencia (por BYTES) | ★ | Último empuje | Nota para este plano |
|---|---|---|---|---|---|
| Horilla HR | [`horilla/horilla-hr`](https://github.com/horilla/horilla-hr) | **LGPL-2.1** (25.844 B / `9acff02f8e59`, cabecera *GNU LESSER … Version 2.1*) | 1.553 | 2026-12-10 | ⚠️ **El handle `horilla-opensource/horilla` que la flota podría recordar está RENOMBRADO** (`2049-R3`). LGPL permite módulos propios sin contaminar |
| Odoo | [`odoo/odoo`](https://github.com/odoo/odoo) | **LGPL-3.0** (42.322 B; `LESSER` ×2 confirmado por bytes) · API dice `NOASSERTION` | 56.434 | 2026-12-11 | La vertical más instalada de LATAM. **Confirmo por bytes la lectura que el pase 48 ya había hecho**; la LGPL es la licencia más favorable de las verticales grandes |
| OrangeHRM | [`orangehrm/orangehrm`](https://github.com/orangehrm/orangehrm) | GPL-3.0 | 1.166 | 2026-11-20 | Módulo de evaluación de desempeño: **supuesto de § 87(1) n.º 6 de libro** |
| Frappe HR | [`frappe/hrms`](https://github.com/frappe/hrms) | GPL-3.0 *(por la API)* | 9.233 | 2026-12-10 | ⚠️ **No pude leer el fichero por bytes**: 404 en las cinco rutas canónicas. **Divergencia API/fichero no resuelta, declarada en `2049-G6`** |
| Zammad | [`zammad/zammad`](https://github.com/zammad/zammad) | AGPL-3.0 | 6.195 | 2026-12-10 | ITSM: el motor de SLA del pase 45 vuelve a aparecer, y sigue siendo copyleft fuerte |

### 🔵 Dos verticales de deliberación que NO sirven aquí, y conviene decir por qué

[`decidim/decidim`](https://github.com/decidim/decidim) (AGPL-3.0, 1.864★) y [`loomio/loomio`](https://github.com/loomio/loomio) (AGPL-3.0, 2.639★) son plataformas maduras de democracia participativa y decisión colectiva, y la tentación de proponerlas para «digitalizar el comité» es inmediata. **No son la vertical de este plano:** el artefacto que el BetrVG exige no es una votación ni un debate, es **un acuerdo escrito entre dos partes con un procedimiento de desbloqueo** (la *Einigungsstelle*) y una **lista de asistencia y un acta con forma legal**. `br-sitzungsmanager` lo entiende y las dos AGPL no. 📌 **Regla: no confundas la deliberación con el procedimiento. Aquí se vende el procedimiento.**

## Puerta 24 — qué vertical toca el deber de mantener (quincuagésimo pase, 2026-12-11)

### El patrón real, y esta vez no es software

La Puerta 24 es la primera de esta serie cuyo cierre **no pasa por una plataforma sino por la ARQUITECTURA DEL DOCUMENTO.** La práctica alemana ya convergió en la solución, y es puramente documental:

1. **Acuerdo marco** (`Rahmenbetriebsvereinbarung`) que fija el **procedimiento** para herramientas nuevas, en vez de un acuerdo por herramienta.
2. **Anexo de herramientas** (`Tool-Anlage`) con la lista concreta de sistemas, modelos y finalidades.
3. **Regla de reenvío**: un cambio de modelo **dentro de la arquitectura descrita** modifica **el anexo**; un cambio de categoría de datos o de ubicación de alojamiento dispara **el procedimiento completo**.

📌 **Por qué importa para la venta: si la lista de herramientas está en el CUERPO del acuerdo, cada modelo nuevo es una modificación del acuerdo y hay que volver a negociarlo. Si está en un ANEXO, no.** La decisión de dónde poner la lista **vale más que cualquier herramienta que se instale encima**, y se toma una sola vez, al principio. ⚠️ Fuente: literatura de práctica alemana (despachos, consultoras y la guía de **Bitkom** de febrero de 2026), **no** texto normativo — y las fuentes **se contradicen** sobre excluir o pactar la *Nachwirkung* (ver T125).

### 🔴 TIER CONFIRMADO VACÍO (0 de 0)

**Ninguna plataforma vertical —ni de RRHH, ni de GRC, ni de gestión documental— modela un acuerdo de codecisión como objeto versionado con perímetro.** Censo: `Betriebsvereinbarung` **0**, `Dienstvereinbarung` **0**, `Rahmenbetriebsvereinbarung` **0**, `works council agreement version` **0** repos. Control positivo del mismo instrumento, **elegido de un dato medido**: `Betriebsverfassungsgesetz` **1**, `Betriebsrat` **23**, `works council` **144**.

⇒ **No hay «Odoo de la codecisión» que personalizar.** El punto de partida realista es un **gestor documental con versionado y firma** que el cliente ya tenga, más la arquitectura de anexo de arriba. Lo que **no** se debe proponer es construir la plataforma: el mercado del obligado es uno por país y el deber no obliga a tener sistema alguno.

### La frontera común, y es la que vende

La frontera de este plano está **entre el anexo y el registro de modelos.** A la izquierda, un documento firmado que nombra versiones; a la derecha, un `model registry` que ya las nombra (`model registry governance approval` 13 repos, `model drift` 5.217). **Nadie ha unido los dos lados**, y unirlos es un trabajo de días, no de meses: es la Receta 156.

## Puerta 25 — qué vertical toca el deber de conservar (quincuagesimoprimer pase, 2026-12-12) — **VIGESIMOQUINTA comprobación, y por una vez la respuesta es SÍ: la vertical de este plano EXISTE, es madura, y lleva cuarenta años haciendo exactamente lo que el AI Act pide — sólo que sobre papel. Y la pieza que parecía copyleft resulta PERMISIVA por 585 bytes**

🥇 **A diferencia de la Puerta 24, aquí sí hay «Odoo del plano».** La gestión documental y de **archivo con calendario de conservación y disposición** (*records management*) es una categoría de software de décadas, con proyectos vivos, y **el calendario de retención es su objeto nativo** — no un añadido. ⇒ **El cliente que tenga que cumplir el art. 19 probablemente ya tiene instalado algo que sabe conservar y expurgar por política; lo que no sabe es que el AI Act le acaba de dar un plazo nuevo para un objeto nuevo.**

| Plataforma | Repo | Licencia | ★ | Último empuje | Rama | Qué aporta a este plano |
| --- | --- | --- | --- | --- | --- | --- |
| **Mayan EDMS** | [`mayan-edms/mayan-edms`](https://github.com/mayan-edms/mayan-edms) | 🥇 **Apache-2.0** 🔬 **585 B** | **853** | 2026-05-23 | `master` | Gestión documental con metadatos, flujos e **índices**. **La ÚNICA permisiva de las cuatro** — y el campo de la API no lo decía (ver abajo) |
| **Archivematica** | [`artefactual/archivematica`](https://github.com/artefactual/archivematica) | **AGPL-3.0** 🔴 | **535** | 2026-12-09 | `qa/1.x` | **Preservación digital** con paquetes de información conformes a OAIS: el que mejor entiende «conservar N años y probarlo» |
| **OpenKM** | [`openkm/document-management-system`](https://github.com/openkm/document-management-system) | **GPL-2.0** 🔴 | **844** | 2026-02-23 | `master` | DMS con retención y auditoría. ⚠️ **El menos activo: sin empuje desde 2026-02-23** |
| **Alfresco Community** | [`Alfresco/alfresco-community-repo`](https://github.com/Alfresco/alfresco-community-repo) | **LGPL-3.0** 🟡 | **247** | 2026-12-11 | `master` | El repositorio de contenido con el módulo de *records management* más usado en empresa grande |

🔬 = leída por bytes. Las 4 verificadas vivas con `git ls-remote --exit-code`.

### 🥇🥇 `2051-R8` — SÉPTIMA CAUSA DE `NOASSERTION` PARA ESTA FLOTA, Y CAMBIA LA RECOMENDACIÓN

`license.spdx_id` de Mayan EDMS devuelve **`NOASSERTION`**. Leído el fichero por bytes son **585 B** y contienen **la concesión entera**:

> Copyright 2011 Roberto Rosario — *Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0* […]

⇒ **Es Apache-2.0 EN MODO AVISO: la concesión está presente y el CUERPO está ausente, referenciado por URL.** Es el hermano exacto del caso `finnus/ee-status` de `energy` (pase 47: GPL *notice-only*, 643 B), **ahora en su versión Apache y a 585 B** — y **cause #7** de la serie. 🔴 **El impacto es material, no taxonómico: sin leer los bytes, la conclusión de este pase habría sido «la vertical es COPYLEFT 4 DE 4» y la recomendación habría sido no partir de ninguna. Es 3 de 4, y la cuarta es la más estrellada y es PERMISIVA.**

🥇 **Y cierra un círculo con el pase 48.** Ese pase descubrió que el «invariante de longitud» de Apache-2.0 se rompe **cuando un proyecto hace lo que el apéndice de Apache le manda hacer**. Aquí el proyecto hizo **exactamente eso y nada más**: usó la plantilla del apéndice *como fichero de licencia completo*. ⇒ 📌 **El apéndice de Apache no sólo rompe la longitud: usado solo, rompe el CLASIFICADOR. Un proyecto que sigue al pie de la letra la instrucción oficial de Apache acaba marcado como «sin licencia determinada» por GitHub.**

### 🔴 Lo que la vertical NO trae, y es justo lo que el plano necesita

**El calendario de retención legible por máquina no existe como objeto abierto.** `records management retention schedule` → los resultados son un proyecto de estudiante a **★0** y un perfil personal. ⇒ **Las cuatro plataformas implementan el MECANISMO de retención (política, disposición, expurgo) y ninguna trae el CONTENIDO** — ni los 180 días del art. 19, ni los 5 años coreanos, ni los 3 de Colorado. 📌 **Tercera vez en este pase que aparece la misma forma: motor sin cifra** (`T141`, sustrato, vertical). **La cifra es el entregable, y es pequeño.**

### ⇒ De qué partir, en una línea

**Si el cliente ya tiene Alfresco o OpenKM, no se sustituye: se le añade el calendario.** Si no tiene nada y el entregable es un **servicio**, la ruta limpia es **Mayan EDMS (Apache-2.0)** como repositorio + la cifra del art. 19 inyectada como política, **evitando Archivematica (AGPL) salvo que el cliente acepte la licencia o el despliegue sea interno.** ⚠️ **Y no se propone Archivematica por error de lectura: es el que mejor hace preservación de los cuatro, y en un despliegue *on-premise* la AGPL no muerde. La decisión es de forma de entrega, no de calidad.**

## Puerta 26 — la frontera del incidente: la plataforma GRC no es el producto, el RELOJ lo es (pase 52, 2026-12-12)

El pase 51 situó la frontera de este plano **entre el anexo y el registro de modelos**. El pase 52 la mueve: la frontera está **entre la plataforma que REGISTRA el incidente y el reloj que calcula CUÁNDO hay que hablar de él.** Todo el sustrato vertical medido hace lo primero. **Nada del sustrato vertical hace lo segundo.**

### Lo que existe, y qué capa cubre

| Plataforma | Licencia (por bytes) | ★ | ¿Registra el incidente? | ¿Calcula el plazo desde su propio hecho generador? |
| --- | --- | --- | --- | --- |
| [`intuitem/ciso-assistant-community`](https://github.com/intuitem/ciso-assistant-community) | AGPL-3.0 (964 B) | 4.753 | ✅ y mapea DORA/NIS2 como marcos | ❌ |
| [`UnicisTech/unicis-platform-ce`](https://github.com/UnicisTech/unicis-platform-ce) | **Apache-2.0** (10.946 B) | 116 | ✅ | ❌ |
| [`SdSarthak/AegisAI`](https://github.com/SdSarthak/AegisAI) | AGPL-3.0 (1.014 B) | 103 | ✅ (orientada a IA) | ❌ |
| [`grcengineering/gigachad-grc`](https://github.com/grcengineering/gigachad-grc) | 🔴 **Elastic** (4.912 B) | 175 | ✅ | ❌ |
| [`NISD2/nis2-incident-notification-schema`](https://github.com/NISD2/nis2-incident-notification-schema) | dual (3.133 B) | 4 | ✅ el **formato** del art. 23 | ⚠️ codifica `24h`/`72h` pero no el disparador |
| [`CVasilopoulos/dora-incident-desk`](https://github.com/CVasilopoulos/dora-incident-desk) | **MIT** (1.078 B) | 0 | ⚠️ depende de Jira | ✅ **el único, y para UNA norma** |

🔴 **La fila con la licencia mejor y la cobertura peor está arriba; la fila con la cobertura buena y cero adopción está abajo.** Eso es el hueco, dicho como tabla.

### Por qué un ERP o un ITSM no resuelve esto (y es la objeción que saldrá en la reunión)

El cliente dirá que ya tiene ServiceNow o Jira y que el incidente ya se registra. **Es cierto y es irrelevante**, y hay una prueba empírica dentro del propio plano: [`ericprcgi/dora-reporting`](https://github.com/ericprcgi/dora-reporting) existe precisamente para *«DORA major incident reports (Initial) for Finansinspektionen, generated from ServiceNow»* — **alguien con ServiceNow instalado tuvo que escribir un repo aparte para poder notificar.** ⇒ 📌 **El ITSM guarda el TICKET; ninguno de los siete hechos generadores del plano es «se abrió el ticket».** El ITSM sabe cuándo se abrió el ticket; no sabe cuándo el *financial entity* **clasificó** el incidente como grave, ni cuándo el registrante **determinó la materialidad**, ni cuándo el controlador **supo que había datos personales afectados**. **Esos tres instantes son decisiones humanas registradas en ningún campo**, y de ellos cuelgan los plazos de DORA, la SEC y la ANPD respectivamente.

🥇 **La venta vertical del pase, en una frase: el producto no es un panel de incidentes, es el CAMPO QUE NO EXISTE — el sello temporal de la decisión que arranca cada reloj, y quién lo firmó.** Es lo mismo que el pase 51 encontró sobre el `S3 Object Lock` (`2051-R2`): la decisión barata y temprana la toma hoy alguien que no sabe que está tomando una decisión jurídica.

### Odoo, Dolibarr y el resto del sustrato grande

Para encargos donde el cliente opera sobre ERP abierto, la base sigue siendo la que esta KB mide desde el pase 48: **[Odoo](https://github.com/odoo/odoo) (LGPL-3.0, que permite empotrar módulos propios sin contaminar — la licencia más favorable de todas las verticales grandes) y [Dolibarr](https://github.com/Dolibarr/dolibarr) (GPL-3.0)**. ⚠️ **Ninguno de los dos trae nada del plano del incidente**: el módulo de plazos es desarrollo a medida, y por eso la `Receta 169` lo monta como capa MIT por encima y no como *fork*.

---

## Pase 53 (2026-12-13) — dónde vive el expediente que hay que rectificar

La Puerta 27 no se implementa en una herramienta de IA: se implementa **donde ya vive el expediente**. Medido en este pase, el sustrato real es de tres tipos, y **ninguno de los tres trae el reloj de la enmienda**.

| Plataforma | Repo / fuente | Licencia | Qué aporta al plano | Qué NO trae |
| --- | --- | --- | --- | --- |
| **SIGA** (expediente electrónico del gobierno brasileño) | [`projeto-siga/siga`](https://github.com/projeto-siga/siga) | — | 🥇 **Implementa la petición intercorrente**, el canal literal por el que la ANPD recibe la complementación del §3 | El cómputo de los 20 días hábiles |
| **Apache OFBiz** (ERP/CRM de suite completa) | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) ★1.182, rama **`trunk`** | **Apache-2.0** (campo) | La única suite ERP/CRM grande con licencia **permisiva**: automatización de procesos, SCM, MRP, e-commerce | Nada del plano regulatorio |
| **ERPNext** | [`frappe/erpnext`](https://github.com/frappe/erpnext) ★42.124, rama **`develop`** | **GPL-3.0** (campo) | ERP maduro y muy implantado; su fichero de licencia va en **minúsculas** (`license.txt`) | Nada del plano |
| **Odoo** | [`odoo/odoo`](https://github.com/odoo/odoo) ★56.465, rama **`20.0`** | `NOASSERTION` (campo) → **LGPL-3.0** por lectura | Permite empotrar módulos propios **sin contaminar**: la licencia más favorable del sustrato grande | Nada del plano |
| **Krayin CRM** | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) ★24.341, rama **`2.2`** | **MIT** (campo) | CRM permisivo; útil cuando el expediente a rectificar es comercial y no regulatorio | Nada del plano |

🔴 **La frontera de este plano, y es nueva respecto del pase 52: está entre el CANAL y el RELOJ.** El pase 52 situó la frontera entre el anexo y el registro de modelos. Aquí el reparto es más limpio y más vendible: **el canal de la rectificación YA EXISTE** (la petición intercorrente de `siga`, el portal de la ANPD, EDGAR para el `8-K/A`, los Formularios 1-3 japoneses del 2026-09-15), **y el RELOJ no existe en ninguna parte.** ⇒ 📌 **No se vende un canal nuevo: se vende el cálculo del vencimiento sobre el canal que el cliente ya usa.** Es más barato de implantar y mucho más difícil de discutir.

🔴🔴 **Y LA MEDICIÓN MÁS DURA DE LA TABLA, QUE NO ES SOBRE LICENCIAS SINO SOBRE LA SONDA QUE LAS LEE: `5 de 5` de estos sustratos viven en una rama por defecto NO ESTÁNDAR.** Medido con `git ls-remote --symref`, una orden, cero clones:

| Plataforma | Rama por defecto REAL |
| --- | --- |
| `apache/ofbiz-framework` | **`trunk`** |
| `frappe/erpnext` | **`develop`** |
| `odoo/odoo` | **`20.0`** |
| `krayin/laravel-crm` | **`2.2`** |
| `projeto-siga/siga` | **`develop`** |

⇒ 🔴 **Una sonda de licencias que pruebe `main` o `master` declara «sin licencia» a los CINCO sustratos empresariales de esta tabla — 124.000 estrellas combinadas.** `energy` midió este fallo en su pase 49 sobre **un** repo (`odoo/odoo` en `20.0`) y lo dejó como caso particular. **Medido aquí sobre cinco de cinco, no es un caso particular: es la norma del sustrato empresarial maduro, donde la rama por defecto es una RAMA DE RELEASE o de integración, no `main`.** 📌 **Resuelve la rama con `git ls-remote --symref` SIEMPRE, y trata `main` como la conjetura menos probable en este segmento.**

## Puerta 28 — la vertical de la REPRESENTACIÓN, y una corrección de licencia que decide la arquitectura (quincuagesimocuarto pase, 2026-12-15)

Para encargos donde el cliente necesita que **un tercero presente por su cuenta** —un
*provider* de tercer país ante una autoridad de la UE, un controlador brasileño ante la
ANPD, un emisor ante la SEC— la plataforma de partida no es la de incidentes: es la de
**gestión de poderes**. Y el censo de este pase da un resultado incómodo: **esa plataforma
no existe en abierto.** Lo que existe es sustrato de back-office sobre el que construirla.

| Plataforma | Repo | Licencia (bytes) | ★ | Por qué entra, y por dónde se corta |
| --- | --- | --- | --- | --- |
| Apache OFBiz | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.184 | ERP/CRM con modelo de **`Party` + `PartyRelationship` + `PartyRole`** ya en el núcleo: es la única base abierta censada que modela nativamente «X actúa por cuenta de Y con el rol Z y en este intervalo». 🥇 **La legitimación es un problema de modelo de partes, y OFBiz ya lo tiene resuelto.** |
| Krayin CRM | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | **MIT** | 24.350 | CRM MIT sobre Laravel. Entra por la licencia, que es la más limpia del plano, y porque la capa de contactos/organizaciones es extensible sin *fork*. **No modela apoderamiento:** eso se añade. |
| 🔴 Huly — **CORRECCIÓN DE LICENCIA** | [`hcengineering/platform`](https://github.com/hcengineering/platform) | **`EPL-2.0`**, NO Apache-2.0 🔴 | 28.339 | La fuente secundaria del plano afirma Apache-2.0. **Sus bytes dicen «Eclipse Public License - v 2.0».** Copyleft débil, con obligación de fuente por fichero modificado. **Se queda en la tabla como aviso:** si el encargo contaba con Apache, el encargo contaba mal. |
| Lectura de expediente (NA) | [`dgunning/edgartools`](https://github.com/dgunning/edgartools) | **MIT** | 2.969 | La capa de lectura del expediente ya presentado, con el formulario de sucesión incluido. Es la pieza que convierte «quién presentó» en dato consultable. |

**Cuatro filas, y una de ellas es una corrección, no una recomendación.**

🔴 **EL HUECO DE VERTICAL DE ESTE PASE, DICHO EN VEZ DE RELLENADO (`2054-G5`):** se buscó una
plataforma abierta de **gestión de mandatos regulatorios** —alta, vigencia, revocación,
prueba documental, notificación al regulador— y **no existe**. Ni en el plano del AI Act, ni
en el de la ANPD, ni en el de EDGAR. Lo más cercano es el modelo de partes de OFBiz, que es
genérico, y la gestión de códigos de acceso de EDGAR, que es propietaria de la SEC.
⇒ 🥇 **Y ahí está el encargo: el `terminate_mandate` del art. 22(4) no lo implementa nadie, y
es obligatorio.**

---

## 🚪 Puerta 29 (pase 55, 2026-12-15) — dónde se implementa realmente un mandato que caduca

La Puerta 29 **no se implementa en una herramienta de IA**: se implementa donde ya vive el registro
de quién representa a quién — la suite ERP/CRM. Licencias y `★` medidos este pase en
`search/repositories` (`2026-12-15`), verificados también con `ls-remote`.

| Plataforma | Repo | Licencia | ★ | Encaje con el plano de la Puerta 29 |
| --- | --- | --- | --- | --- |
| **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.184 | 🥇 **El encaje real.** Su modelo de partes da `PartyRelationship` con `fromDate`/`thruDate` y `roleTypeId`: **el mandato y su terminación ya son datos de primera clase.** Es la única suite permisiva de la lista |
| **ERPNext** | [`frappe/erpnext`](https://github.com/frappe/erpnext) | **GPL-3.0** 🔴 | 42.184 | Suite más completa y comunidad mayor, pero **copyleft fuerte: condiciona lo que Globant puede entregar cerrado** |
| **Odoo (Community)** | [`odoo/odoo`](https://github.com/odoo/odoo) | **NOASSERTION** 🔴 | 56.506 | El índice **no resuelve un SPDX**: el repo mezcla LGPL-3.0 (Community) con licencia propietaria (Enterprise). ⚠️ **No tratar como permisivo sin leer el `LICENSE` del módulo concreto** |
| **Twenty** | [`twentyhq/twenty`](https://github.com/twentyhq/twenty) | **NOASSERTION** 🔴 | 62.274 | CRM moderno «diseñado para IA», pero **el índice no resuelve SPDX** — mismo cuidado que Odoo |
| **Krayin CRM** | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | **MIT** | 24.350 | **La opción permisiva en CRM puro.** Laravel: rápido de extender con un modelo de representación |
| **EspoCRM** | [`espocrm/espocrm`](https://github.com/espocrm/espocrm) | **AGPL-3.0** 🔴 | 3.729 | AGPL: contamina el servicio en red. Se registra por completitud, **no se recomienda como base** |

🔴 **El dato accionable de esta tabla no son las ★: son las DOS `NOASSERTION`.** Las dos plataformas
más estrelladas de la lista (118.780 ★ sumadas) **no tienen licencia resoluble en el índice**, y el
pase 54 ya registró ese estado para `ryansmccoy/py-sec-edgar` (`2053-G7`). 🔧 **`NOASSERTION` no es
«sin licencia»: es «el índice no pudo decidir», y obliga a leer el fichero.** Cuando el cliente
pregunte «¿podemos construir encima de Odoo?», la respuesta honesta empieza por *«depende del
módulo»*.

🥇 **Recomendación de estudio, y se sostiene en lo medido, no en popularidad: OFBiz para el plano del
mandato** (es el único que ya modela relaciones entre partes con ventana temporal **y** es
Apache-2.0), **Krayin si el encargo es CRM puro y permisivo.** La receta concreta —cómo colgar la
custodia de 10 años de un `PartyRelationship` que ya caducó— es la **Receta 172**.

## 🚪 Puerta 30 (pase 56, 2026-12-17) — dónde vive de verdad un asiento que puede quedar falso

La Puerta 30 **no se implementa en una herramienta de IA**, y esta vez ni siquiera en un gestor
documental: se implementa **donde el cliente ya guarda a sus contrapartes y sus vigencias**. El
asiento que se vuelve falso al extinguirse el mandato es un **registro de partes con fechas**, y eso
ya existe en la plataforma que el cliente tiene instalada.

| Plataforma | Repo | Licencia | Encaje con el plano de la Puerta 30 |
| --- | --- | --- | --- |
| **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** · `trunk` · 1.186 ★ | 🥇 **El `PartyRelationship` con `fromDate`/`thruDate` es exactamente la forma del mandato.** Un sustituto a la brasileña se modela como **una segunda relación abierta ANTES de que cierre la primera**, y el hueco europeo se hace visible como un intervalo sin relación activa |
| **Odoo** | [`odoo/odoo`](https://github.com/odoo/odoo) | **LGPL-3.0** — `LICENSE` **43.529 B** leído (`sha256₁₂ abc09dad5f84`); el índice dice `NOASSERTION` · `20.0` · 56.554 ★ | `res.partner` + campos de vigencia; la capa agéntica va **encima vía API**, nunca en un *fork* |
| **Dolibarr** | [`Dolibarr/dolibarr`](https://github.com/Dolibarr/dolibarr) | **GPL-3.0** · `develop` · 7.986 ★ | ERP/CRM de PyME europea, que es exactamente el perfil del **despacho que actúa de representante autorizado** |
| **EspoCRM** | [`espocrm/espocrm`](https://github.com/espocrm/espocrm) | **AGPL-3.0** · `master` · 3.735 ★ | Entidades a medida con historial de cambios: sirve para el **asiento** y su auditoría |
| Políticas `rego` encima | [`ynotbhatc/rego_policy_libraries`](https://github.com/ynotbhatc/rego_policy_libraries) | **Apache-2.0** · `main` · 26 ★ | La capa **permisiva** donde ponemos el juicio, con la base copyleft corriendo **stock** por debajo |

🔴 **DATO DE ENTORNO QUE SE LLEVA UNA FILA ENTERA, Y ES DE LOS QUE AHORRAN UNA TARDE: de las cuatro
plataformas base, NINGUNA está en `main`** — `trunk`, `20.0`, `develop` y `master`. Las cuatro
respondieron `pushed_at` **2026-12-17**, así que están las cuatro vivas; lo que habría fallado es
**suponer la rama**. 📌 Séptimo pase consecutivo en que la deuda 7 (*pedir `default_branch` SIEMPRE
antes de leer bytes*) evita una ausencia falsa, y el primero en que la evita **cuatro veces a la vez**.
🔧 **Y el badge de Odoo miente en la dirección cara:** `NOASSERTION` sobre un `LICENSE` que dice
*«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3»* en su cuarta línea. El
fichero lleva un preámbulo delante del texto canónico — misma forma que el caso del pase 45 de
`automotive`, y **recuperable leyendo**, al revés que el `GRANT_BY_REFERENCE` de `energy`.

🔧 **La asimetría comercial de este fichero, otra vez y más nítida que nunca:** la base es copyleft, el
juicio es permisivo. En la Puerta 30 eso se traduce en una frase para la propuesta: **el `thruDate`
va en el ERP del cliente; la regla que decide si ese `thruDate` deja un asiento falso va en nuestro
repo Apache-2.0.**

⚠️ **Y el aviso de alcance, que es de este plano y no de la plataforma:** ninguna de estas
plataformas sabe que un asiento puede quedar **sin titular del deber de corregirlo**. Eso **no es un
defecto del producto**: es que la norma europea tampoco lo dice. Se implementa como **regla
explícita** (`Receta 173`), y se le dice al cliente que la está añadiendo él, no cumpliéndola.
