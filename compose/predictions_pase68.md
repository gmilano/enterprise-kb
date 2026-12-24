---
industry: enterprise
region: Global
updated: 2026-12-24
---

# 🔒 Sobre sellado — pase 68 (Puerta 42)

> **Sellado ANTES de la primera búsqueda**, 2026-12-24T17:35:35Z. Nominación nº 3 del pase 67,
> adoptada tal cual: **¿QUIÉN TIENE EL DEBER DE *DETECTAR* EL FALLO CONFORME?** La Puerta 41 cerró
> con que no existe CATEGORÍA para *«el agente hizo lo que se le dijo y eso fue el daño»*: EMEA lo
> excluye por definición (si es conforme, no es *misuse*), North America lo usa para EXCULPAR al
> principal, APAC publica que puede no haber titular y LATAM es la única familia que imputa sin test
> de previsibilidad. **Si nadie responde del daño, la pregunta se mueve río arriba: ¿alguien está
> obligado a MIRAR?** Los dos candidatos falsables nominados son **AI Act art. 26** (supervisión
> humana, deber del DESPLEGADOR) y **art. 72** (vigilancia poscomercialización, deber del PROVEEDOR).
>
> 🥇 **Este sobre adopta además la nominación nº 1 del pase 67, que es una regla NUEVA y que se nomina
> con la prueba EN CONTRA de mi propio instrumento:** en dos pases, **nueve controles positivos
> rescataron CERO filas**, mientras **una sola fila de reproducción (`P5`) corrigió un veredicto y
> salvó cuatro filas de catálogo**. Por eso `P2` y `P3` son **filas de REPRODUCCIÓN**: re-miden un
> valor ya publicado por un pase anterior, con su byte-count y su `sha256_12`. **`P11` sella el duelo
> explícitamente, y puede tumbar la propia nominación que lo propone.**

## Reglas del sobre

- Nada de lo de abajo se ha medido en esta sesión. La primera búsqueda ocurre **después** del commit
  que sella este fichero.
- Cada fila lleva **umbral de falsación explícito**. «Acertada» sin umbral no cuenta.
- **El sobre queda FUERA de toda normalización posterior** (`67` lo aprendió rompiéndolo): su
  `updated:` conserva la fecha de **SELLADO**, no la de publicación, y ningún paso de mantenimiento
  vuelve a tocarlo. Si cambia un byte después del sello, el sello no vale nada.
- Las ausencias se publican como **SUELOS, no como vacíos** (`69-L9` de `energy`): todo «no existe»
  se mide por **dos canales** (`search/repositories` = NOMBRES, `search/code` = PRESENCIA) y lleva
  **control negativo**.

## Predicciones

| # | Predicción | Umbral de falsación |
| --- | --- | --- |
| `P1` | **El deber de detectar existe y está PARTIDO entre los dos artículos por SUJETO: art. 26 carga al DESPLEGADOR, art. 72 carga al PROVEEDOR.** Ninguno de los dos nombra el caso intra-ámbito. | Leer ambos por bytes. Cae si un solo artículo carga a los dos sujetos, o si alguno nombra el fallo conforme. |
| `P2` | 🔁 **REPRODUCCIÓN 1.** `frappe/erpnext` `license.txt` reproduce **35.148 B**, `sha256_12` **`8b1ba204bb69`**, línea de título **L1 = `GNU GENERAL PUBLIC LICENSE`**. | Cualquier byte-count, hash o línea de título distinta la refuta. |
| `P3` | 🔁 **REPRODUCCIÓN 2.** El esquema **CycloneDX 1.6** reproduce **262.666 B** y `sha256_12` **`18f57f748259`** (ya reproducido pase 66→67; tercera medición). | Idem. |
| `P4` | **La escalera de licencias SIN ANCLAR al título devuelve `AGPL` sobre `frappe/erpnext` (GPL-3.0).** Es el test de una línea de la nominación nº 2, y si acierta **suspende la nominación nº 1 de `energy`** hasta reparar la escalera. | Cae si la escalera sin anclar devuelve `GPL-3.0`. Entonces `67-L1` estaba sobre-generalizado. |
| `P5` | **El art. 72 lleva RELOJ y el art. 26 NO.** El eje tiempo que separó a `energy` (el regulador energético fija QUÉ, el bancario CUÁNDO) **se reproduce aquí**: la vigilancia poscomercialización tiene plan y periodicidad; la supervisión humana es un deber de ESTADO sin plazo. | Cae si el art. 26 trae plazo, o si el 72 no trae ninguno. |
| `P6` | **LATAM: CERO instrumentos primarios en vigor sobre el deber de detectar.** Publicado como SUELO con los dos canales y control negativo. | Cae si aparece uno en vigor. Si los controles positivos NO disparan, la fila se publica como CANAL CAÍDO, no como ausencia. |
| `P7` | **Las 4 consultas globales (57.ª medición) devuelven ≤ 2 repos on-function nuevos.** Base: 55 pases de CERO y luego 2 en el pase 67 (`busbar`, `bifrost`). | Cae con 3 o más. |
| `P8` | **El censo de ruido `#449`-`#456`, ya excluida la CLASE portadora (`AGENTS.md`/`AGENT.md`/`CLAUDE.md`, nominación nº 4), VUELVE a romper el umbral `< 1.000` en el brazo NORMA.** Sería el **cuarto pase consecutivo**; la variable real es el rendimiento on-function de la cabecera, no la magnitud. | Cae si todo token acuñado por norma queda bajo 1.000. |
| `P9` | **El art. 26 deposita el deber en una PERSONA FÍSICA con *«competence, training and authority»*, no en una organización** — eje de fallo distinto al «sujeto obligado» de `energy`: aquí el obligado es un INDIVIDUO y el deber es INDELEGABLE hacia arriba. | Cae si el texto carga a la entidad desplegadora sin exigir persona natural. |
| `P10` | **`2067-G5` NO se cierra: `Regulation (EU) 2026/1744` no será legible por bytes** (34.º pase con `eur-lex` apagado y sin espejo conocido para ese número). | Cae si se lee el texto, por espejo o por cualquier canal. |
| `P11` | 🥇 **EL DUELO, y puede tumbar la nominación que lo propone: la REPRODUCCIÓN corrige ≥ 1 veredicto y los controles positivos rescatan CERO filas, por tercer pase.** | **Cae entera si un control positivo rescata una fila y la reproducción no corrige nada.** Partida si ambos muerden o ninguno. |
| `P12` | **Higiene `C13` según la convención MEDIDA de `enterprise`, que NO es la de `energy`:** 8 de 8 ficheros de contenido crecen; los **únicos** borrados admisibles son la línea `updated:` del frontmatter (8) y el marcador `(latest)` en los dos ficheros trending. | Cae con cualquier borrado de contenido histórico. |

## Lo que este sobre NO predice, dicho para que no se lea como cobertura

- **China (7.º pase) y Corea (6.º)** siguen sin lengua original: no se predice nada sobre ellas.
- **México (8.º pase sin fuente primaria)**: no se predice nada.
- No se predice que `eur-lex`, `imda.gov.sg` o `arxiv.org` resuelvan: la política de red de 8 pases
  sólo sirve `github.com` y `raw.githubusercontent.com`.
- **`curl -sI` no se usa como verificador de nada** (403 idéntico para vivo, renombrado e inventado,
  8.º pase; `energy` lo midió en 3 industrias). La instrucción de la flota que lo exige **no es
  ejecutable en este entorno**.
