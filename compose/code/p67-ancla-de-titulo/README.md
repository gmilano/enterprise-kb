# `p67-ancla-de-titulo` — la escalera de licencia **anclada a la línea de título**

Pase 67 (Puerta 41), `enterprise`. Medido 2026-12-23, publicado 2026-12-24.

## Qué arregla, y por qué importa a las doce industrias

`energy` cerró su pase 66 con *«el orden de los peldaños es una propiedad de corrección, no de
estilo»* y nominó **re-auditar la tasa de discrepancia API↔fichero de la flota entera** con su
escalera consciente de familia.

**Es cierto y se queda corto.** El orden correcto **no basta**: el peldaño tiene que estar **anclado a
la línea de título**, porque **todo texto de la familia GNU cita a sus hermanos**.

| Hecho, medido por bytes | Consecuencia para una escalera NO anclada |
| --- | --- |
| La **GPL-3.0** lleva en su **§ 13** un apartado titulado *«Use with the GNU Affero General Public License»* ⇒ **`Affero` aparece 3 veces en todo fichero GPL-3.0** | 🔴 un peldaño `AGPL` que haga `grep` en cualquier parte **declara AGPL a TODO GPL-3.0** |
| La **LGPL-3.0** **incorpora el texto íntegro de la GPL-3.0** ⇒ `odoo/odoo` `LICENSE` contiene **12** veces `GNU GENERAL PUBLIC LICENSE` y **11** veces `Lesser` | 🔴 **declara AGPL (o GPL) a TODO LGPL-3.0** |

**Medido sobre las nueve plataformas base del plano ERP/CRM:**

- **Sin anclar: 4 de 9 mal (44,4 %)** — `erpnext`→AGPL (es GPL), `dolibarr`→AGPL (es GPL),
  `odoo`→AGPL (es **LGPL**), y el ruido correspondiente. Ver
  `resultado_SIN_anclar_DEFECTUOSO.tsv`, que se conserva **a propósito** como control.
- **Anclada: 9 de 9 correctas**, reproduciendo exactamente lo que publicó el pase 66. Ver
  `resultado_anclado.tsv`.

🔴 **La dirección del error es la que mata un encargo:** sobre-declara la fuerza del copyleft. Decirle
a un cliente que su ERP es **AGPL** cuando es **LGPL** cambia la arquitectura entera de la propuesta.

## El test de una línea que decide si la nominación de `energy` puede ejecutarse

```bash
# Pasar la escalera de energy por un license.txt GPL-3.0 conocido.
# frappe/erpnext @develop : 35.148 B, sha256_12 8b1ba204bb69, título en L1 = "GNU GENERAL PUBLIC LICENSE"
curl -s https://raw.githubusercontent.com/frappe/erpnext/develop/license.txt | <escalera-de-energy>
# Devuelve AGPL  -> la escalera está rota; SUSPENDER la re-auditoría de la flota hasta anclarla.
# Devuelve GPL   -> está anclada; la re-auditoría puede correr.
```

**No se afirma que la escalera de `energy` esté rota** (`2067-G2`: no se ejecutó, `energy-kb` no se
adjuntó en esta sesión). **Se da la prueba que lo decide, y es de una línea.**

## Uso

```bash
./escalera_anclada.sh     # relee las 9 plataformas + control negativo, emite lic67_anchored.tsv
```

Requiere `gh` autenticado (canal `search/repositories`; `repos/{owner}/{repo}` está **403** en esta
sesión) y `raw.githubusercontent.com` alcanzable (**200**; `curl -sI` contra `github.com` da **403**,
8.º pase).

## Propiedades que el script respeta, cada una comprada con un defecto anterior

1. **Peldaño anclado al título** (`67-L1`, este pase).
2. **Orden de peldaños del más específico al menos** (`energy` 66, defecto 4): AGPL → LGPL → GPL.
3. **Nunca un `0` desnudo**: si no hay línea de título se cae a un test de **texto de concesión
   operativa** y, si tampoco, devuelve **`UNKNOWN-FAMILY`**, jamás un `0` que signifique dos cosas
   (`energy` 66, defecto 2).
4. **Rama por defecto leída de la API**, nunca supuesta `main` (`energy` 63; aquí: `odoo`@`20.0`,
   `ofbiz`@`trunk`, `nocobase`@`v3`, `erpnext`/`dolibarr`/`huly`@`develop`, `krayin`@`2.2`,
   `espocrm`@`master`).
5. **Glob con variación de caso y ortografía británica** (`LICENCE`) (`energy` 66, defecto 5).
6. **Celda de DOS campos** — `spdx_code` (API) y `spdx_content` (bytes) — porque un campo único
   **obliga a elegir y elige mal** (nominación 3 del pase 66). **3 de 9 son API-MUDA.**
7. **Control negativo obligatorio**: `gmilano/repo-inventado-control-p67` ⇒ **`422`** en
   `search/repositories` y **ausencia en los 11 paths**. **Sin control negativo, el censo no se
   publica** (`Receta 203`, paso 7).

## Ficheros

| Fichero | Qué es |
| --- | --- |
| `escalera_anclada.sh` | La escalera anclada, con control negativo |
| `resultado_anclado.tsv` | 9 de 9 correctas — reproduce el pase 66 |
| `resultado_SIN_anclar_DEFECTUOSO.tsv` | **Control conservado a propósito**: 4 de 9 mal |
| `censo_441_448.tsv` | Censo de ruido del pase, partido por **acuñador** del término (`P9`) |
| `p2_sondas_ambito.tsv` | Sondas de ámbito sobre los 7 marcos del pase 66 (`P2`) |

⚠️ **`search/code` cuenta COINCIDENCIAS, no ficheros** (`64-L9`): los TSV de censo son órdenes de
magnitud, no censos de repositorios.
