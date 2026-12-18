---
industry: enterprise
region: Global
updated: 2026-12-12
---

# `p51-suelo-y-techo` — ¿tu techo de borrado perfora tu suelo legal?

Producido en el **pase 51 (Puerta 25)**. Un sistema de IA de alto riesgo tiene un
**SUELO** legal de conservación de registros y un **TECHO** de minimización de dato
personal. Este directorio implementa el invariante que los liga —la **Receta 163**—
y mide el error central del plano: **creer que el problema se arregla subiendo un
número.**

```
python3 -I suelo_y_techo.py
```

- **Sólo biblioteca estándar.** Sin red, sin dependencias.
- `python3 -I` exige `sys.path.insert(0, dirname(abspath(__file__)))`, que el
  programa hace.
- **Resultado de esta ejecución: `PASS=20 FAIL=0`.**

## Lo que mide

El invariante es una desigualdad evaluada **por objeto y por región**:
`expiry_dias >= suelo_dias_del_objeto`. Los cuatro veredictos posibles:

| Veredicto | Qué significa |
| --- | --- |
| `SUELO_PERFORADO` | la regla de ciclo de vida expira los objetos **antes** del suelo legal |
| `ART17_IMPOSIBLE` | `Object Lock` en `COMPLIANCE` **con PII en claro** ⇒ la supresión del art. 17 RGPD no se puede satisfacer borrando |
| `PLAZO_DELEGADO` | entidad financiera: por el **art. 19(2) / 26(6)-II** el plazo lo fija el derecho financiero sectorial, **no** el AI Act |
| `SIN_SUELO` | la región no tiene instrumento vigente (LATAM) |

## El dato que justifica el artefacto

`suelos.tsv` contiene los **tres suelos del mundo**, y lo que importa es que
**gobiernan tres objetos distintos** (`T141`):

| Región | Suelo | Objeto | Instrumento | Verificación |
| --- | --- | --- | --- | --- |
| EMEA | **180 d** | la **traza de ejecución** | AI Act art. 19(1) / 26(6) | **texto inglés auténtico** |
| North America | **1.095 d** | la **historia del cambio** | Colorado SB 26-189 | fuente secundaria |
| APAC | **1.825 d** | el **expediente de gobernanza** | Corea, Decreto art. 27 | fuente secundaria |
| LATAM | — | — | ninguno vigente | medido |

Las pruebas `c5` y `c6` son el corazón: **el valor por omisión del único repo del
plano que implementa la intersección es `retention.minimumDays: 180`**, y ese valor
**perfora el suelo coreano (10×) y el de Colorado (6×)**. El control `M3` lo aísla:
**el mismo número que es sano en EMEA perfora en APAC sin cambiar nada más.**

⚠️ **Y lo que el artefacto NO puede hacer, dicho aquí y no escondido:** subir el
número a 1.825 **no produce** el expediente coreano ni el *change log* de Colorado,
porque **esos objetos no los escribe ninguna biblioteca de *logging***. El programa
detecta el conflicto; **no fabrica el objeto que falta.**

## Controles de mutación (`M1`..`M6`)

Seis, y el sexto prueba la propia guarda:

- `M1` bajar `expiry` bajo el suelo **debe** perforar.
- `M2` `COMPLIANCE` + PII en claro **debe** romper el art. 17.
- `M3` **el mismo `expiry` sano en EMEA debe perforar en APAC.**
- `M4` los dos hallazgos **coexisten** (la lista sale ordenada, no colapsada).
- `M5` sector financiero **delega** el plazo: no perfora aunque `expiry` baje a 1.
- `M6` 🔴 **la guarda de mutación inerte debe DISPARAR.** `mutar()` lanza
  `AssertionError` cuando el valor nuevo es igual al viejo, porque **una mutación
  que no aterriza es indistinguible de un resolutor que no mira** — y una prueba
  que «pasa» en ese estado no ha probado nada. Guarda importada de `energy`
  (pase 47), donde cazó un anclaje mal escrito antes de publicar una conclusión
  vacía. **`M6` es la regresión de la guarda, no del detector.**

## Límites

- `suelos.tsv` tiene **una fila verificada contra texto auténtico (EMEA)** y **dos
  contra fuentes secundarias concordantes** (`2051-G4`). La columna `verificado` lo
  dice fila por fila **a propósito**: el programa no distingue la calidad de la
  fuente, y el fichero sí.
- El modelo de `Object Lock` es el **documentado**, no el **experimentado**
  (`2051-G1`). Montar un *bucket* real en `GOVERNANCE` y comprobar que el borrado
  queda auditado cuesta una hora y convertiría `c3`/`c8` en demostración.
- No hay fila de LATAM con suelo porque **no existe**, no porque no se buscara:
  `lgpd artigo 20 decisao automatizada` → **0 repos**, y el PL 2338 sigue en la
  Cámara.
