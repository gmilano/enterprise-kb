---
industry: enterprise
region: Global
updated: 2026-12-18
---

# Pase 58 — Puerta 32: ¿quién cobra, y con qué procedimiento?

Tres módulos sin dependencias y una batería de aserciones que los cubre.

```
python3 -I p58_test.py      # PASS=44 FAIL=0
```

Ninguna función de los pases 56 y 57 se pierde: `sancion.py` y `mudanzas.py`
siguen en `../p57-quien-paga-el-asiento/` y este pase **añade**, no reescribe.
Cada comprobación nueva **se demuestra que dispara**: por cada positivo que
`FIRE` hay un negativo que `SILENT`.

## `vigilancia.py` — el instrumento, no la cifra

La Puerta 31 encontró la cuantía. La 32 encuentra que **la cuantía y la orden de
medida correctora son dos instrumentos distintos**, y que para el custodio de
software abierto el primero está **expresamente excluido** mientras el segundo
**sigue siendo obligatorio para la autoridad**.

| Régimen | Multa | Orden correctora | Se puede cobrar |
|---|---|---|---|
| CRA, *open-source software steward* | 🔴 **NO** — art. 64(10)(b) | ✅ **SÍ** — art. 52(3) | **no** |
| CRA, fabricante | ✅ art. 64(2)-(3) | ✅ art. 52(1) | sí |
| AI Act, representante autorizado | ✅ art. 99(4)(b) | ✅ arts. 79-80 | sí **si hay autoridad** |
| North America, fiscal general | ✅ ley estatal | 🔴 **no existe** | sí, **por litigio** |

🥇 **`cobrable()` separa las DOS causas de `N = 0`, y esa independencia es el
hallazgo:** una multa necesita (a) que el instrumento alcance a esa clase de
operador y (b) que haya autoridad designada que instruya. **Fallar (a) y fallar
(b) se ven igual desde fuera —en ambos casos `N = 0`— y tienen remedios
opuestos.** `queda_obligacion_tras_eximir_la_multa()` es la corrección al pase
57 en una función: **eximir de multa no saca del procedimiento.**

## `licencia.py` — la familia, y la licencia como función del camino

**La regla de `travel` 77 («decide la línea de título») queda corregida a TRES
escalones, y los tres fallos de la línea 1 están medidos sobre bytes reales:**

| Fichero | Línea 1 | Primera línea que NOMBRA | Escalón que decide |
|---|---|---|---|
| `odoo/odoo@20.0/LICENSE` | **vacía** | **línea 4** → LGPL | 1 |
| `twentyhq/twenty/LICENSE` | **vacía** | **línea 59** → AGPL (las 58 previas son la excepción del art. 7) | 1 |
| `crewAIInc/crewAI/LICENSE` | `Copyright (c) 2025 crewAI, Inc.` | **ninguna** | **2 — la cláusula de concesión** |

`familia()` devuelve `(familia, escalón, línea)` **y el escalón se publica**: una
familia hallada por cláusula de concesión es una inferencia más débil que una
hallada por nombre, y esta KB no debe presentarlas como la misma cosa.

`ejes_de_particion()` devuelve una **lista** porque `twentyhq/twenty` tiene dos a
la vez. Los tres ejes, los tres medidos este pase:

- **por DIRECTORIO** — `microsoft/autogen`, `Significant-Gravitas/AutoGPT`,
  `langfuse/langfuse`, `mcekikj/eu-ai-act-knowledge-graph`
- **por MARCA DE FICHERO** — `twentyhq/twenty` (`/* @license Enterprise */`)
- **por PROCEDENCIA DE LA CONTRIBUCIÓN** — `modelcontextprotocol/servers`

🔴 **`expresable_en_un_campo_spdx()` devuelve `False` para cinco repos de este
pase. Toda tabla con una sola columna de licencia por fila es lossy por
construcción, esta KB incluida.**

## `identidad.py` — el oráculo de existencia que faltaba desde el pase 49

`veredicto()` desambigua el `422` en cuatro estados (`VIVO`, `MUDADO`,
`NO_INDEXADO`, `INEXISTENTE`) y `mismo_objeto()` **prueba** la identidad por SHA
de `HEAD`, que es lo que cierra `2057-G2`. Devuelve `None` —no `False`— cuando
falta un SHA, porque una ausencia no prueba nada en ninguna dirección.

**Por qué ninguno de los cuatro canales anteriores era un oráculo de existencia:**

| Canal | Contesta desde | Referente conocido-falso | Nombre mudado | Informa |
|---|---|---|---|---|
| `search/repositories` `repo:o/n` | un **índice** | `422` | `422` | ⚠️ ambiguo |
| `gh api repos/{o}/{r}` | la capa de **permisos** | `403` | `403` | 🔴 **nada** |
| `github.com` (HTML) | el **proxy** | `403` | `403` | 🔴 **nada** |
| `raw.githubusercontent.com` | un **CDN** | `404` | **`200`** | ✅ sí, con rama y fichero |
| **`git ls-remote`** | **el repositorio** | prompt de credenciales | **SHA** | ✅ **sí** |
