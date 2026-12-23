# Puerta de higiene — pase 66 (Puerta 40)

`auditoria.sh` se escribe y se corre **ANTES** del commit. Resultado final: **VERDE 46 · ROJO 0**.

## 🔴 Las TRES primeras corridas dieron ROJOS, y DOS de los tres eran FALSOS — defecto de la puerta, no del contenido

`65-L7` de `energy` dice: *«un extractor roto no da falsos VERDES, da falsos ROJOS, y acusa al pase
equivocado»*. **Este pase lo reprodujo tres veces seguidas en su propia puerta.**

| # | Rojo | ¿Real? | Causa | Qué se corrigió |
| --- | --- | --- | --- | --- |
| 1 | `C3`: «1 fila de cabecera-como-dato» en `agents/top.md:1388` | 🔴 **FALSO** | el patrón marcaba **TODA** cabecera `\| Nombre \| Repo \| Licencia \|`, incluidas las **legítimas**. La línea 1389 es `\|---\|---\|---\|`: es una **tabla**, de un pase anterior | **LA REGLA.** Ahora sólo dispara sobre cabeceras **SIN separador debajo**, con control **positivo** (sin separador → dispara) y **negativo** (con separador → no dispara) |
| 2 | `C4`: «7 de 37 filas nuevas sin licencia» | ✅ **REAL** | la tabla de medición de `P3` tenía columnas `ficheros/tracing/sbom/lockfiles` y **ninguna de licencia** | **LAS FILAS, no la regla** — un compilador lee **la FILA**, y la cabecera no viaja con ella. Se añadió columna `Licencia` a las 7 |
| 3 | `C8`: «3 `(latest)` en `agents/trending.md`» | 🔴 **FALSO** | contaba **todas** las apariciones; dos son **prosa citada** (líneas 1060 y 1077, que narran el propio defecto de `(latest)` duplicado de los pases 58-59) | **LA UNIDAD.** Ahora cuenta sólo **CABECERAS** (`^## .*(latest)`) |

🔑 **`66-L7`: de tres rojos, dos eran de la puerta y uno del contenido — y el único real se arregló
cambiando LOS DATOS, mientras los dos falsos se arreglaron cambiando LA REGLA.** Saber cuál de las dos
cosas tocar es el oficio: **tocar la regla cuando el defecto es real convierte una puerta en un
adorno**, y **tocar los datos cuando el defecto es de la regla destruye contenido legítimo de pases
ajenos.** En la corrida 1 estuve a un paso de borrar una tabla correcta del pase 56.

📌 **Y la contramedida que ya llevaba puesta y funcionó: la ASERCIÓN DE TAMAÑO de `C4`** (`37 filas en
[20,200]`). Es la que distingue *«midió y no encontró defectos»* de *«no midió nada»*. Sin ella, un
extractor que devuelva vacío sale **VERDE** por construcción.

## Controles

| Control | Qué prueba | Controles plantados |
| --- | --- | --- |
| `C1` | los 8 ficheros obligados existen y su frontmatter dice `2026-12-23` | — |
| `C2` | `region` dentro del vocabulario **CERRADO** de 5 valores | — |
| `C3` | ninguna cabecera compilable como entidad (**sin separador**) | ✅ positivo **y** negativo |
| `C4` | toda fila **NUEVA DE ESTE PASE** con URL de repo lleva licencia **en la misma fila** | ✅ positivo, negativo **y aserción de tamaño** |
| `C5` | `intel/market.md` sigue teniendo **4** regiones canónicas (`enterprise` **no** tiene `### Global`; `energy` sí) | — |
| `C6` | cada bloque `#### 📌 Pase 66` cae **dentro del span de SU región** | ✅ negativo (0 tras `## Posicionamiento Globant`) |
| `C7` | series **ascendentes** sin huecos: `T50-T52` con `T49` viva; `Receta 201-203` con `Receta 200` viva | — |
| `C8` | un solo `(latest)` **por cabecera** en cada *trending*, y es el del pase 66 | — |
| `C9` | **`C13` heredado**: ningún fichero de contenido encoge respecto de `HEAD` | — |
| `C10` | el sobre sellado no se tocó tras sellarlo | ✅ positivo (`cmp` detecta mutación de 1 byte) |

## Alcance declarado

- **Código de terceros NO EJECUTADO** (26.º pase). Leer bytes no es ejecutar: los esquemas de
  CycloneDX y SPDX se descargaron y se parsearon con `json`, **no se corrió ninguna herramienta suya**.
- Los árboles de los 7 frameworks se enumeraron con `git clone --filter=blob:none --no-checkout` +
  `git ls-tree`: **se leyeron NOMBRES DE RUTA, no contenido, y no se ejecutó nada**.
- **Unidad de `C4` declarada:** líneas **añadidas** en este pase. Este pase no responde de las filas de
  los pases 24-65, que tienen sus propias convenciones.
