---
industry: enterprise
region: Global
updated: 2026-12-23
---

# 🔒 Sobre sellado — pase 66 (Puerta 40)

> **Sellado ANTES de la primera búsqueda.** Nominación nº 2 del pase 65, adoptada tal cual:
> **¿QUIÉN RESPONDE DEL COMPONENTE QUE NADIE INTEGRÓ, SINO QUE EL AGENTE ELIGIÓ EN TIEMPO DE
> EJECUCIÓN?** La Puerta 39 cerró con que la PLD imputa al integrador comercial del componente
> «bajo su control». La Puerta 40 va al único sitio donde esa doctrina se rompe: **un agente que
> resuelve una dependencia, instala un paquete o invoca una herramienta MCP en runtime no fue
> integrado por nadie en tiempo de diseño.** No hay acto de integración que imputar.

## La regla nueva que gobierna este sobre, y de dónde viene

🥇 **Nominación nº 1 del pase 65, ADOPTADA Y VINCULANTE AQUÍ: se prohíbe la predicción de ausencia
sin control positivo emparejado.** El sobre 65 cerró 9 de 12 y era **un sobre fácil**: seis de sus
doce predicciones apostaban a una AUSENCIA en un plano cuyo estado por defecto es la ausencia.
⇒ **En este sobre, toda predicción cuyo valor sellado sea 0 lleva al lado, en la MISMA fila, un
control positivo que DEBE salir distinto de 0 por el MISMO canal.** Si el control positivo sale 0,
la predicción no se apunta como acertada: se declara **CANAL CAÍDO**, que es un veredicto distinto
de «ausencia medida». Es `64-L0` de `energy` aplicada al instrumento de predicción.

Reglas heredadas que siguen vigentes:
- `E64-L4` — cada predicción declara su CANAL; dos predicciones decisivas no comparten host.
- `64-L12` — un número sellado sin UNIDAD sellada no es falsable. Cada fila lleva su unidad.
- `E65-L3` — cuando un host rechace, probar el host CONTIGUO antes de declarar ceguera.
- `65-L3` (de `energy`) — en el glob de licencias el orden es (1) variar el CASO, (2) README,
  (3) manifiesto.
- `65-L2` (de `energy`) — no sondear por el SUSTANTIVO del sujeto cuando el objeto del plano y el
  artefacto catalogado comparten sustantivo. **Aquí muerde fuerte: «agent», «tool», «runtime» y
  «resolution» son todos el vocabulario de la cosa catalogada.** Se sondea por el VERBO o el
  INSTRUMENTO.

## Las predicciones

| # | Canal | Predicción | Unidad sellada | 🟢 Control positivo emparejado (mismo canal) |
| --- | --- | --- | --- | --- |
| `P1` | WebSearch (prensa/despacho/primario) | **Ningún texto normativo de las cuatro regiones define «control» del integrador con precisión suficiente para alcanzar un componente resuelto en RUNTIME por un agente.** | **REGIONES con tal definición, sobre 4. Sellado: 0 de 4.** | 🟢 **≥ 2 de 4 regiones devuelven material sobre responsabilidad del integrador EN GENERAL** (demostrando que el canal sí trae doctrina de integrador). Si sale < 2 ⇒ CANAL CAÍDO, no ausencia. |
| `P2` | `gh api search/code` | **Existe ≥ 1 campo en CycloneDX o SPDX que distinga una dependencia resuelta en runtime de una declarada en build.** Es una predicción de PRESENCIA, deliberada: el pase 63 ya encontró que el campo del aviso llevaba tres años estandarizado y la KB miró al lado. | **CAMPOS nombrados en el esquema, no coincidencias de texto. Sellado ≥ 1.** | n/a — predicción de presencia, no necesita control. |
| `P3` | `raw.githubusercontent.com` (bytes) | **De los frameworks de agentes que se midan, < 50 % emiten algún manifiesto persistente de lo que instalaron o invocaron en runtime.** | **PORCENTAJE de N frameworks con artefacto de manifiesto en el repo. Sellado < 50 %.** | 🟢 **N ≥ 5 frameworks efectivamente leídos por bytes** (si N < 5 el porcentaje no es afirmable). |
| `P4` | `gh api search/repositories` | **≥ 60 % de los artefactos de capa agente/gateway que aparezcan en este plano llevan MIT o Apache-2.0.** El pase 65 midió 13 de 13 = 100 %; se sella más bajo a propósito para que la fila pueda fallar. | **PORCENTAJE de N repos con SPDX ∈ {MIT, Apache-2.0}. Sellado ≥ 60 %.** | n/a — predicción de presencia. |
| `P5` | `git ls-remote --symref` + `search/repositories` | **Al menos una fila heredada de un pase anterior está hoy muerta, renombrada o con rama por defecto distinta de `main`/`master`.** | **FILAS afectadas entre las re-sondeadas. Sellado ≥ 1.** | n/a — predicción de presencia. |
| `P6` | WebSearch regional (LATAM, es + pt) | **LATAM no devuelve instrumento primario sobre el componente elegido en runtime.** | **INSTRUMENTOS primarios LATAM. Sellado = 0.** | 🟢 **La misma consulta en es/pt devuelve ≥ 1 instrumento LATAM sobre IA o software en general** (Brasil PL 2338, LGPD, etc.). Si 0 ⇒ CANAL CAÍDO. |
| `P7` | `raw.githubusercontent.com` (bytes) | **`2065-G6` PAGADO: se medirá la proporción ICLA vs DCO vs nada sobre una muestra ≥ 10 repos, y DCO + nada superará a ICLA.** | **REPOS por categoría, sobre ≥ 10. Sellado: ICLA < 50 %.** | 🟢 **≥ 1 repo de la muestra con ICLA/CLA efectivamente hallado** (una muestra con 0 ICLA no prueba la proporción, prueba el muestreo). |
| `P8` | `search/repositories` + bytes | **Aparece al menos un repo cuya licencia la API y el fichero NO coinciden, y la discrepancia vuelve a ser la API INFRA-reportando.** El pase 65 descubrió un TERCER valor (doble concesión) que «dirección» no expresa; esta fila se sella sabiendo que su unidad puede volver a ser insuficiente. | **DIRECCIÓN de cada discrepancia. Sellado: 0 sobre-reportes.** | 🟢 **≥ 1 discrepancia de cualquier tipo encontrada** (0 discrepancias ⇒ la fila no se midió). |
| `P9` | WebSearch (primario/despacho EMEA) | **EMEA vuelve a ser la única región con obligación dura en este plano, y vuelve a quedarse a un paso: alcanza al integrador de diseño y no al resolutor de runtime.** | **BINARIO por región: obligación presente / alcanza runtime. Sellado: EMEA = sí / no.** | n/a — mitad presencia, mitad ausencia, y la mitad de presencia es su propio control. |
| `P10` | censo de ruido propio | **`65-L2` se reproducirá en forma EXTREMA: las sondas por el sustantivo del sujeto (`agent`, `tool`, `runtime`) darán ≥ 100.000 resultados y 0 on-function, y las sondas por INSTRUMENTO (`CycloneDX`, `PLD`) darán < 1.000 y ≥ 1 on-function.** | **`total_count` y aciertos on-function por sonda. Sellado: sustantivo ≥ 100.000 y 0 aciertos; instrumento < 1.000 y ≥ 1 acierto.** | 🟢 El propio brazo de instrumento (≥ 1 acierto) ES el control positivo de este par. |
| `P11` | hígiene / `C13` | **Ningún fichero de contenido encoge respecto de `HEAD`, 8 de 8, a la primera.** | **FICHEROS que no encogen, sobre 8. Sellado: 8 de 8.** | n/a — higiene. |
| `P12` | meta — sobre | **La regla nueva morderá: al menos UNA fila de ausencia de este sobre se publicará como CANAL CAÍDO en vez de como acertada.** Es la predicción que apuesta CONTRA el propio instrumento. | **FILAS declaradas CANAL CAÍDO. Sellado ≥ 1.** | n/a — meta. |

## Lo que este sobre NO predice, y por qué

- **No predice qué dirá el texto primario de la PLD.** `eur-lex` lleva 31 pases inalcanzable desde
  esta política de red; sellar su contenido sería sellar el comentario secundario.
- **No predice nada sobre China ni sobre Corea** en lengua original (`2065-G4`, `2065-G2`): cuatro
  y cinco pases sin cobertura respectivamente. Un hueco conocido no se convierte en predicción.
- **No predice el denominador del ecosistema.** `P7` mide una muestra ≥ 10 elegida a mano
  (`2065-G7`); la proporción vale para la muestra y **no se extrapola**.
- **No predice que `curl -sI` contra `github.com` funcione.** Lleva seis pases devolviendo 403 y
  `E65-L3` ya resolvió el rodeo. No se re-gasta.

## Declaraciones de este pase, hechas por adelantado

- Nadie mira esta ejecución en vivo. Cero acciones hacia fuera (0 issues, 0 PR, 0 comentarios).
- Código de terceros **no ejecutado**: leer bytes no es ejecutar.
- Toda cita normativa que no venga de un host alcanzable es **EXTRACTO SERVIDO POR EL BUSCADOR** y
  se marca así en el punto donde se usa.
