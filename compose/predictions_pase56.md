---
industry: enterprise
region: Global
updated: 2026-12-17
---

# 🔒 Sobre sellado — pase 56 (Puerta 30)

**Sellado ANTES de la primera `WebSearch`, de la primera `search/code` y de la primera
`search/repositories` de este pase.** Sellado `2026-12-17T21:46:00Z`. Puntuación al final del pase
en `agents/trending.md`.

**Plano:** la **Puerta 30**, nominada por el pase 55 (nominación nº 2): **¿quién responde por el
periodo en que NO HUBO representante?** El pase 55 midió que el mandato muere sin sucesor
(`agents/trending.md:21`) y que el disparador de esa muerte es precisamente el incumplimiento del
proveedor (`agents/trending.md:48`). Queda sin preguntar el **hueco temporal**: entre la terminación
del art. 22(4) y la designación del siguiente, el proveedor de tercer país **sigue teniendo sistemas
en el mercado y no tiene representante**. ¿Está el sistema en infracción durante el intervalo? ¿Corre
algún plazo para renombrar? ¿Debe retirarse del mercado?

## ⚖️ LA REGLA DEL SOBRE, CORREGIDA POR DONDE DOLIÓ (nominación nº 6 del pase 55)

🔴 **LÍNEA DECLARADA COMO PERDIBLE: `P2` — Y SE DECLARA PRECISAMENTE PORQUE ES LA QUE MÁS SEGURA
ME PARECE.** El pase 55 perdió limpio en `P8` y `P9`, las regionales, **que no declaré perdibles
porque cuatro pases de mi propia KB las habían «establecido»**. La regla nueva: *declara perdible
también lo que creas MÁS seguro si la fuente de esa seguridad es tu propio historial.* Mi seguridad
sobre `P2` viene de **una sola medición de 7 espejos del pase 55, copiada, no repetida**. Por tanto
`P2` entra como perdible aunque la sienta firme. Si algún espejo del art. 22 contiene una regla
expresa del intervalo, **`P2` falla y ESE es el titular del pase.**

## 📌 REGLAS HEREDADAS APLICADAS A TODO ESTE SOBRE

- **Predicado exacto** en cada predicción numérica: consulta literal + **índice** sobre el que se
  mide (nominación nº 6 del pase 53).
- **Positivos entrecomillados como `≤ N`, nunca como `= N`; los ceros, exactos** y medidos por
  `grep` de frontera sobre bytes clonados (nominación nº 4 del pase 55, `2055-R1`/`T361`: el canal
  es **subcadena literal**, y la sonda `NOT supercadena` **no es completable**).
- **Ningún ratio de similitud de librería** (nominación nº 4 del pase 54).
- **Toda convergencia con control negativo**, declarado antes de medir (nominación nº 5 del 54).
- **Excluir el bloque de procedencia de toda región comparada** — anclar el cuerpo, nunca comparar
  cabeceras (nominación nº 5 del pase 55: la métrica premiaba a los espejos que borran su
  procedencia).
- 🆕 **MECANISMO Y CONCLUSIÓN SE SELLAN POR SEPARADO Y SE PUNTÚAN POR SEPARADO** (deuda 12 heredada
  de `energy` pase 51, donde DOS predicciones acertaron el QUÉ y fallaron el PORQUÉ por llevarlos
  sellados juntos). Cada predicción de abajo lleva **`C`** (conclusión) y **`M`** (mecanismo) como
  dos asertos puntuables.
- 🆕 **TRES EJES POR CONSULTA**: frase entrecomillada **+** AND-de-palabras **+** fragmento de
  símbolo, **en los dos sentidos** (deuda 11/13 de `energy`: `T384` probó que la frase gana tanto
  como pierde, así que ninguna forma domina y hay que declarar cuál ganó).

## ❓ LA PREGUNTA OBLIGATORIA ANTES DE SELLAR: ¿QUÉ CLASE NO ESTÁ EN LA LISTA? (deuda 4)

Las clases que este plano lleva 29 puertas nombrando son: **texto normativo**, **repos**,
**plataformas** y **licencias**. La clase que **no** está en la lista y que creo que gobierna de
verdad el intervalo sin representante es **el REGISTRO: un asiento de base de datos que queda
OBSOLETO**. El art. 49 inscribe la identidad del representante en la base de datos de la UE
(`agents/trending.md:156` ya midió `Article 49(1)` como cadena presente en el articulado); si el
mandato se extingue, **el asiento sigue publicado y pasa a ser falso**, y lo que gobierna eso no es
derecho de mandato sino **mantenimiento de registro**. Segunda clase ausente, declarada y más
débil: **el seguro / la responsabilidad civil** del despacho europeo que actúa de representante.
📌 El pase 51 de `energy` nombró su clase ausente y **no acertó**; la pregunta se hace igual, y
acertarla no está garantizada.

## Las predicciones

- **`P1` (NOMINACIÓN Nº 1 — LA REAUDITORÍA DE DIRECCIONES, `2055-G8`)**
  **`C1`:** extraídas con `grep` todas las direcciones `github.com/<owner>/<repo>` distintas de este
  repositorio y pasadas por **los dos canales**, la tasa de **mudanza** (`ls-remote rc=0` **+**
  `search/repositories repo:owner/name` `NO_RESULT`) caerá **entre 1 % y 11 %** sobre una muestra de
  **≥ 40 direcciones distintas**. **Predicado: `rc=0` ∧ `NO_RESULT` = mudanza; `rc≠0` = muerta;
  ambos canales de acuerdo = viva.**
  **`M1`:** la mudanza se detecta **porque la capa HTTP de GitHub sigue el renombrado y el índice de
  búsqueda indexa sólo el nombre canónico actual** (`repos/trending.md:11`). Si la tasa sale **0 %
  sobre ≥ 40**, el 11 % del pase 55 era **artefacto de muestreo de las primeras 18** y hay que
  decirlo.

- **`P2` (EL PLANO — DECLARADA PERDIBLE, ver la regla de arriba)**
  **`C2`:** el AI Act **no contiene regla expresa del intervalo sin representante**: ni plazo para
  designar sucesor, ni deber de retirada del mercado, ni calificación del intervalo como infracción.
  **Predicado: dentro del bloque normalizado del art. 22, `without undue delay` = 0 exacto,
  `withdraw` = 0 exacto, `cease` = 0 exacto, medido por `grep` de frontera sobre bytes clonados de
  ≥ 5 espejos de dueños distintos** (el pase 55 ya probó que se consiguen 7).
  **`M2`:** sale cero **porque el deber está redactado como obligación del PROVEEDOR de designar
  (art. 22(1)), no como obligación de ESTADO CONTINUO con reloj propio** — de modo que la
  terminación deja un estado que el texto no nombra. Es la misma forma que `energy` fijó como
  *un veredicto no es propiedad del repo sino del par (repo, uso)*: aquí el deber no es propiedad
  del representante sino del par (proveedor, sistema en mercado).

- **`P3` (EL CONTRAPESO — LEY DE TRES MIEMBROS)**
  **`C3`:** aunque `C2` acierte, **al menos una región tendrá el intervalo nombrado**. Candidatas
  declaradas por orden: **Brasil** (`encarregado substituto` de la Res. CD/ANPD 18/2024,
  `intel/market.md:7454`, que por construcción **no deja hueco**) y **Corea** (AI Basic Act en vigor
  22-01-2026, designación **reportada al MSIT**, `intel/market.md:3888`).
  **`M3`:** la diferencia no es cultural sino **de forma del deber**: un régimen que obliga a
  **REPORTAR la designación a una autoridad** produce un asiento fechado, y un asiento fechado
  **hace medible el intervalo**; un régimen que sólo obliga a **TENER** representante no lo hace.
  Generaliza `T388` de `energy` (*el software abierto de cumplimiento nace donde el deber obliga a
  producir un artefacto comprobable por un tercero*) **del software al INTERVALO**.

- **`P4` (NOMINACIÓN Nº 3 — LA RES. CD/ANPD 18/2024 EN PRIMARIO, `2055-G5`)**
  **`C4`:** el texto **NO** será localizable en primario por `search/code` con frase entrecomillada:
  **0 repos que lleven el articulado de la resolución**. `2055-G5` **seguirá abierto** y la
  inversión regional del pase 55 habrá que escribirla como *«fuentes secundarias»*.
  **`M4`:** el AI Act está en GitHub **porque los desarrolladores lo comentan como objeto de
  cumplimiento de software** (el pase 50 censó una fábrica de 1.455 repos de comentario legal); las
  resoluciones de la ANPD **no tienen esa comunidad**. ⇒ La presencia en el canal mide **la
  comunidad del instrumento, no su vigencia ni su importancia**.

- **`P5` (CONTAMINACIÓN DEL CANAL — SE PREDICE QUE VUELVE)**
  **`C5`:** al menos uno de los recuentos de este pase saldrá contaminado por subcadena.
  **Predicado ordenado y falsable fila a fila: `cease` será el MÁS sucio** (`ceased`, `decease`,
  `deceased`), **`withdraw` intermedio** (`withdrawal`, `withdrawn`), **y `vertreterlos` el más
  limpio de todos** (compuesto alemán sin homónimos de software).
  **`M5`:** la contaminación escala con **la popularidad del token como CONCEPTO DE SOFTWARE**, no
  con su longitud (corolario `T386` de `energy`: `pv` 1/10 frente a `grid` 0/10). `cease` es corto
  **y** tiene familia morfológica; `vertreterlos` es largo **y** no nombra ninguna primitiva.

- **`P6` (EL BARRIDO DE TRES EJES SOBRE UN CERO PROPIO — deuda 13 de `energy`)**
  **`C6`:** aplicadas las tres formas de consulta a **un cero que esta KB declaró con UNA sola
  forma**, el veredicto cambiará **sobre la EXISTENCIA** y **no** sobre la **oferta entregable**:
  aparecerá ≥ 1 artefacto que la forma única no alcanzó, y seguirá sin haber repo licenciado que
  lleve el plano.
  **`M6`:** cada forma **indexa una cosa distinta y ninguna domina** (`T384` de `energy`). ⇒ El cero
  de una KB es siempre *cero bajo la forma con que se midió*, y hay que escribirlo con la forma al
  lado.

- **`P7` (REGIONES — Y AQUÍ NO HEREDO NADA)**
  **`C7`:** **APAC no saldrá delgada este pase** (el pase 55 cerró Corea), pero **Corea tampoco
  tendrá plazo numerado del intervalo**: tendrá el **deber de reportar la designación** y no el
  **plazo de cobertura del hueco**. **North America seguirá sin figura de representante** y por eso
  **sin intervalo que medir** — su equivalente funcional es el **agente registrado** estatal, que es
  derecho societario, no de IA.
  **`M7`:** NA no tiene el deber **porque su prueba de cumplimiento es un expediente ante un
  regulador sectorial, no un apoderado domiciliado** (`T388`/`T375` de `energy`, y
  `intel/market.md:1749` ya lo midió para la Puerta 29).

- **`P8` (ENTORNO — CONTROL DE CANAL)**
  **`C8`: 22.º pase sin host normativo primario.** `eur-lex.europa.eu` seguirá inalcanzable **por
  política de red** (`HOST_NO_PERMITIDO`, no DNS), `www.gov.br` también (lo midió `energy` en su
  pase 51), `raw.githubusercontent.com` responderá `HTTP 200`, y `gh api repos/{owner}/{repo}`
  seguirá devolviendo **`403` fuera de `gmilano/*`, alcanzando también a las subrutas**
  (`/contents`), de modo que **no hay forma de enumerar el árbol de un repo ajeno por la API**.
  **`M8`:** es **ajuste de entorno, no carencia de investigación**, y se declara como tal; la vía
  superviviente es `search/code` + `repo:` más sondeo de rutas en `raw`.

---

**Cláusula de inmedibilidad (obligatoria, heredada del pase 50).** Si el canal no permite medir un
predicado, la predicción se puntúa **`VOID` con causa declarada y fechada**, nunca como acierto.
`require_referent()` corrió sobre **las ocho**: los referentes de `P1`, `P2`, `P3`, `P4`, `P6` y
`P7` se citan arriba **con número de línea**, verificados antes de sellar. Ninguna quedó `VOID` por
falta de referente.
