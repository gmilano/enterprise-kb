# p64 — ¿Quién paga el arreglo upstream? (Puerta 38)

Gate del pase 64, **escrita y corrida ANTES del commit** (`64-L13`: medir una convención no basta,
hay que **asertarla en código**).

- `auditoria.sh` — **13 controles. GREEN 13/13** antes del commit.
- `repos.tsv` — las 29 filas medidas: licencia por API, licencia por bytes, `symref HEAD` y **verbo**.

## Lo que la gate corrigió de este mismo pase, antes de commitear

**`C9` disparó en ROJO con 124 filas.** El orden seguido fue **inspeccionar las filas primero y
estrechar el detector después**, que es exactamente lo que la nominación de `automotive` pedía y lo
que `energy` registró como no hecho:

1. **278** de las filas marcadas van **seguidas de una fila separadora** ⇒ son cabeceras Markdown
   legítimas, no datos. Condición (a).
2. Las **6** que sobreviven a (a) son filas **clave-valor** (`| Repo | [enlace] |`,
   `| Licence | Apache-2.0 |`): etiqueta en la primera celda y **valor real** en la segunda.
   **Son las MISMAS 6 falsas positivas que `automotive` midió**, reencontradas aquí por una ruta
   distinta (adyacencia de separador en vez de lista de etiquetas). Condición (b).
3. El detector final exige **las tres** condiciones y el estrechamiento **se detiene ahí**.
   **Filas compiladas como dato: 0.**

## 🔴 Lo segundo que la gate corrigió, y es peor: cerró VERDE sobre un árbol mutilado

`C6` comprobaba **el recuento** de bloques `#### 📌 Pase` por región (4, descendentes) y lo
comprobaba bien **mientras `intel/market.md` perdía 6.780 líneas**, porque la ventana deslizante
sellada en el sobre borró, junto al bloque del pase 60, **todo el cuerpo analítico de cada región**:
esa cabecera `####` no delimita un bloque. `intel/market.md`: **9.659 → 3.103 líneas**, y la gate en
verde. ⇒ **`E64-L6`: contar marcadores no es medir lo que marcan.** Revertido (se PREPONE sin podar,
**+224 líneas, 0 borrados**) y añadido **`C13`: ningún fichero de contenido puede encoger respecto de
`HEAD`** — el control que faltaba desde hace 64 pases.

## Los tres ejes del censo de licencias (Receta 196)

| Eje | Lección | Caso medido hoy |
| --- | --- | --- |
| **Rama** | `63-L2` | `odoo/odoo` → `20.0`; `frappe/erpnext` → `develop`; `apache/ofbiz` → `trunk` |
| **Ruta** | `51-L5` / `64-L3` | `frappe/erpnext` → `license.txt`, **no** `LICENSE` |
| **README terminal** | `64-L3` ampliada | `opensourcepledge.com` → SPDX en la **línea 4 del README**, 0 ficheros en 18 sondas |
| **Redirección** | **`E64-L5`** (nueva) | `apache/ofbiz` apunta a `ofbiz-frameworks` ⇒ **`refs=0`** |

🔴 **`frappe/erpnext` necesitó cambiar RAMA y RUTA a la vez** ⇒ los ejes son ortogonales y se
componen; arreglar uno solo sigue dando 404.

## Lecciones de este pase

Se numeran **`E64-L*`** (prefijo `E` de `enterprise`) y **no `64-L*`**, porque el pase 64 de `energy`
ya publicó una serie `64-L*` y esta KB la cita por su nombre desnudo. **El prefijo resuelve una
ambigüedad real, no es cosmética.**

- **`E64-L1`** — la familia de licencia es propiedad del **VERBO**, no de la capa: medir se regala,
  pagar se protege.
- **`E64-L2`** — en un plano de oferta diminuta, el recall de un token genérico es **cero**; el token
  raro (`funding manifest`, 27 resultados) es el único canal.
- **`E64-L3`** — 🥇 **el discriminador de «vacío» y el de «no medido» son el mismo símbolo.** Toda
  sonda debe devolver un tercer estado `UNREACHABLE`.
- **`E64-L4`** — dos predicciones que comparten canal comparten modo de fallo; una meta-predicción
  sobre el signo de sus errores no puede ver lo que de verdad las mata.
- **`E64-L5`** — una nota de redirección no es una resolución: verificar con `ls-remote`.
- **`E64-L6`** — 🥇 **contar marcadores no es medir lo que marcan**; una regla de borrado derivada de
  un recuento de cabeceras es insegura por construcción. Control `C13`.
