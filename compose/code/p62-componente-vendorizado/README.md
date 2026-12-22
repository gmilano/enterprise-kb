# Pase 62 — Puerta 36: ¿quién responde del componente vendorizado y modificado?

Puerta escrita y corrida **ANTES del commit**, nunca después.

- `auditoria.sh` — 12 bloques de control (C1-C12). Ejecutar: `bash auditoria.sh /home/user/enterprise-kb`.
- `c4_marker.py` — detector MARKER-AS-DATA, aislado del resto por lo que se cuenta abajo.
- `repos.tsv` — las 27 direcciones publicadas en este pase, con licencia y **canal** por el que se
  midió. Es la entrada de `C5`.

## 🥇🥇 `62-L8` — LA PUERTA CORRIGIÓ DOS VECES SU PROPIO DETECTOR, Y NINGUNA DE LAS DOS ERA UN DEFECTO DEL DATO

`C4` disparó **dos tandas de falsos positivos, de formas distintas**, y las dos se resolvieron
**re-inspeccionando las filas antes de tocar el detector** (`61-L9`, y la lección que `automotive`
pagó con 6 de 6):

1. **Primera tanda, 4 filas** (`agents/top.md:1191`, `:2994`, `agents/trending.md:5106`,
   `repos/trending.md:4260`): **cabeceras de tabla legítimas**, con separador `|---|` debajo y datos
   reales a continuación. ⇒ exención 1: *una fila seguida de separador es CABECERA, y el compilador
   nunca la lee como entidad*.
2. **Segunda tanda, 4 filas** (`agents/trending.md:4364`, `:4421`, `repos/foundations.md:1588`,
   `:1623`): `| Repo | [owner/name](url) |` — **etiquetas de fila clave-valor**. Es **exactamente la
   clase de 6-de-6 que `automotive` midió y que `energy` 64 resolvió**: *una etiqueta con un VALOR
   al lado está exenta*. La primera corrección la había perdido al estrechar por el lado equivocado.

⇒ **Las dos exenciones están ahora ASERTADAS EN CÓDIGO** (`c4_marker.py`), no descritas en prosa, que
es `64-L13`. **La regla no se relajó:** una fila de relleno sin separador debajo y sin ningún valor
en ninguna celda **sigue fallando**.

🔴 **Y el dato incómodo, publicado: las 8 filas estaban en secciones HISTÓRICAS (pases anteriores al
62), no en el texto nuevo. Firings sobre texto nuevo: 0.** El límite del «texto nuevo» se fija por
**ANCLA** (el encabezado exacto de cada sección del pase 62), **nunca por desplazamiento en bytes**
— `61-L10`, que fabricó 3 fallos cuando se intentó con `-26000`.

## Lo que esta puerta NO hace, declarado

- **No ejecuta código de terceros** (35.º pase). Lo leído de `raw.githubusercontent.com` son
  **datos**: ficheros de licencia y un JSON de SBOM.
- **No mide la vida por el código de salida de un *pipe*.** `C5`/`C6` usan `refs` (`64-L2`).
- **No lee el README de `opensbom-generator/spdx-sbom-generator`** pese a que `64-L3` lo manda
  cuando la enumeración de rutas se agota: `2062-G4`, declarado y no hecho.
