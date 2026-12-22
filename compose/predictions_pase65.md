---
industry: enterprise
region: Global
updated: 2026-12-22
---

# 🔒 Sobre sellado — pase 65 (Puerta 39)

> **Sellado ANTES de la primera búsqueda.** Nominación nº 2 del pase 64, adoptada tal cual:
> **¿QUIÉN RESPONDE SI EL MANTENEDOR ACEPTA EL PARCHE Y LO ROMPE?** El art. 13(6) del CRA obliga
> a *entregar* el arreglo a alguien —el mantenedor upstream— que no tiene deber de diligencia,
> ni sanción, ni contrato con quien se lo entrega. La Puerta 39 pregunta por el eslabón siguiente:
> **aceptado el parche, ¿de quién es la regresión?**
>
> **Dos reglas nuevas, heredadas y aplicadas en la forma de este sobre:**
> - `E64-L4` — **cada predicción declara su CANAL**, y no se sellan dos predicciones decisivas que
>   dependan del mismo host. Donde el canal se comparte, se declara explícitamente (ver `P10`).
> - `64-L12` (de `energy`, adoptada por flota) — **un número sellado sin UNIDAD sellada no es
>   falsable.** Cada predicción de abajo lleva su unidad escrita: FICHEROS, no coincidencias;
>   REGIONES, no instrumentos; FILAS, no estrellas.

## Las predicciones

| # | Canal | Predicción | Unidad sellada |
| --- | --- | --- | --- |
| `P1` | WebSearch (prensa/despacho) | **Ningún texto normativo de las cuatro regiones nombra al mantenedor que ACEPTA un parche de un tercero como parte responsable de la regresión que ese parche introduzca.** | **REGIONES con tal texto, sobre 4. Sellado: 0 de 4.** |
| `P2` | bytes del documento legal (`raw.githubusercontent` / sitio de la fundación) | **La ICLA de Apache contiene descargo de garantía EN DIRECCIÓN CONTRIBUYENTE→FUNDACIÓN y no al revés**: el contribuyente desresponsabiliza, nadie le indemniza a él. | **PRESENCIA de la raíz `indemnif`/`warrant` y su DIRECCIÓN. Sellado: presente ≥ 1 vez, dirección contribuyente→fundación, 0 cláusulas a favor del contribuyente.** |
| `P3` | `gh api search/code` | **Los textos de CLA/DCO que mencionan responsabilidad por REGRESIÓN (no garantía en general) son ≤ 2 en el corpus buscable.** | **FICHEROS, no coincidencias** (`E64-L3`: `search/code` cuenta coincidencias y fabrica presencia). **Sellado ≤ 2 ficheros.** |
| `P4` | `gh api search/repositories` | **≥ 50 % de los artefactos de CAPA AGENTE que se encuentren en este plano llevan MIT o Apache-2.0.** | **PORCENTAJE de N agentes con SPDX ∈ {MIT, Apache-2.0}. Sellado ≥ 50 %.** |
| `P5` | `git ls-remote --symref` | **Al menos una fila heredada de un pase anterior está hoy MUERTA** (`refs = 0`) o ha cambiado de nombre canónico. | **FILAS muertas entre las re-sondeadas. Sellado ≥ 1.** |
| `P6` | WebSearch regional (LATAM) | **LATAM no devuelve material normativo primario sobre responsabilidad del receptor del parche; el hueco habrá que declararlo.** | **INSTRUMENTOS primarios LATAM encontrados. Sellado = 0.** |
| `P7` | bytes del documento legal (mismo canal que `P2`) | **El DCO 1.1 no asigna responsabilidad NINGUNA: es puramente procedencia y derecho a enviar.** | **PRESENCIA de término de responsabilidad/garantía en el texto 1.1. Sellado = ausente.** |
| `P8` | `search/repositories` + bytes | **La discrepancia API↔fichero sigue siendo UNIDIRECCIONAL: toda discrepancia es la API INFRA-reportando** (`NOASSERTION` donde el fichero existe), **nunca sobre-reportando.** | **DIRECCIÓN de cada discrepancia. Sellado: 0 casos de sobre-reporte.** (6 de 6 en la flota hasta hoy.) |
| `P9` | WebSearch (primario/despacho EMEA) | **EMEA vuelve a ser la única región con obligación dura en este plano, y se queda otra vez a un paso: obliga a entregar y no nombra responsable del parche aceptado.** | **BINARIO por región: obligación presente / responsable nombrado. Sellado: EMEA = sí / no.** |
| `P10` | meta — canal compartido | **`P2` y `P7` COMPARTEN CANAL deliberadamente** (bytes de un documento legal alojado fuera de GitHub). `E64-L4` dice que eso es un modo de fallo común. **Predicción: viven o mueren JUNTAS** — si una sale NO MEDIBLE, la otra también. | **CORRELACIÓN de veredicto entre `P2` y `P7`. Sellado: mismo veredicto en la casilla «medible / no medible».** |
| `P11` | censo de ruido propio | **≥ 3 de las sondas de ruido de este pase serán COLISIONES DE REGISTRO** (sentidos informáticos vecinos: `liability` → *liabilities* contables, `indemnity` → seguros), **no homógrafos de otro dominio.** | **FILAS de censo, sobre el total sondeado. Sellado ≥ 3 filas.** |
| `P12` | hígiene / `C13` | **El control `C13` («ningún fichero de contenido encoge respecto de `HEAD`»), nominado por el pase 64 tras un borrado de 6.780 líneas, pasará en VERDE 8 de 8 a la primera.** | **FICHEROS que no encogen, sobre 8. Sellado: 8 de 8.** |

## Lo que este sobre NO predice, y por qué

- **No se re-predice nada ya ganado.** El pase 64 bajó su acierto a propósito (4 de 10) y su
  rendimiento subió. `P3` del 64 (artefactos sin SPDX) y `P8` (Brasil + compra pública) quedan
  **fuera**: ya acertaron dos veces y no informan.
- **No se predice `eur-lex`.** Inalcanzable 30 pases; volver a sellarlo es gastar una casilla en
  una certeza (`2064-G2`).
- **No se predice `curl -sI`.** Devuelve 403 contra `github.com` desde hace cinco pases
  (`2064-G8`); el paso de verificación del prompt de flota se cumple con `git ls-remote`, y eso
  se declara, no se predice.
